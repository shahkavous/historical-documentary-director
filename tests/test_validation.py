"""Offline regression tests: shape, semantic rules, CLI privacy and repository guards."""
import copy
import importlib.util
import json
from pathlib import Path
import random
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import cdcheck
import demo_render
import projectcheck
from timeline_shape import strict_load, validate


def good():
    return {'version': 1, 'duration': 2, 'fps': 24, 'mode': [], 'adapter': 'blender',
            'shots': [{'id':'S1', 't0':0, 't1':2, 'type':'WS', 'camera':[{'move':'static'}]}]}


class TimelineTests(unittest.TestCase):
    def assertInvalid(self, value):
        errors, _ = cdcheck.check_timeline(value)
        self.assertTrue(errors)

    def test_minimal(self):
        self.assertEqual(cdcheck.check_timeline(good()), ([], []))

    def test_shipped_timelines(self):
        for path in sorted(ROOT.glob('examples*/**/timeline.json')) + [ROOT/'examples_upstream/example_timeline.json']:
            with self.subTest(path=str(path)):
                self.assertEqual(cdcheck.check_timeline(strict_load(path))[0], [])

    def test_old_semantic_selftest(self):
        cdcheck.selftest()

    def test_invalid_roots(self):
        for value in [None, [], True, 'text', 1, {}]:
            with self.subTest(value=value): self.assertInvalid(value)

    def test_bad_fps_duration(self):
        for key in ['fps', 'duration']:
            for value in [0, -1, '24', True, None, float('nan'), float('inf'), -float('inf'), 10**400]:
                with self.subTest(key=key, value=str(value)):
                    plan=good(); plan[key]=value; self.assertInvalid(plan)

    def test_fps_extremes_rejected_before_tolerance_math(self):
        for fps in [1e-320, 1001]:
            plan=good(); plan['fps']=fps; self.assertInvalid(plan)

    def test_required_and_types(self):
        for key in ['version', 'fps', 'duration', 'shots']:
            plan=good(); del plan[key]; self.assertInvalid(plan)
        for key in ['t0', 't1', 'id', 'type']:
            plan=good(); del plan['shots'][0][key]; self.assertInvalid(plan)
        for shots in [None, [], [None], ['S1']]:
            plan=good(); plan['shots']=shots; self.assertInvalid(plan)
        for version in [True, 2, '1']:
            plan=good(); plan['version']=version; self.assertInvalid(plan)

    def test_duplicate_ids(self):
        plan=good(); plan['shots'][0]['t1']=1
        plan['shots'].append({**copy.deepcopy(plan['shots'][0]), 't0':1, 't1':2})
        self.assertInvalid(plan)

    def test_camera_times_and_metadata(self):
        for event in [
            {'move':'static','t0':0}, {'move':'static','t0':1,'t1':0},
            {'move':'static','t0':0,'t1':3}, {'move':'push_in','reason':'approach','motivation':'APPROACH'},
            {'move':'push_in','t0':0,'t1':1,'reason':'   ','motivation':'APPROACH'},
            {'move':'not_a_move'}, {'move':'push_in','trigger':'  ','reason':'approach','motivation':'APPROACH'}]:
            with self.subTest(event=event):
                plan=good(); plan['shots'][0]['camera']=[event]; self.assertInvalid(plan)
        plan=good(); plan['shots'][0]['camera']=[{'move':'push_in','trigger':'on the reveal', 'reason':'approach the revealed subject','motivation':'APPROACH','ease':'inOut'}]
        self.assertEqual(cdcheck.check_timeline(plan)[0], [])

    def test_focus_times(self):
        for timing in [{'t0':0}, {'t1':1}, {'t0':1,'t1':0}, {'t0':0,'t1':3}, {}, {'trigger':' '}]:
            plan=good(); plan['shots'][0]['focus']=[{'from':'eyes','to':'map','reason':'map is revealed',**timing}]
            self.assertInvalid(plan)

    def test_holds(self):
        for window in [[1,0],[-1,1],[0,3],[0],[0,1,2],['a','b'],[[0,1],[1,3]]]:
            plan=good(); plan['shots'][0]['hold_for_text']=window; self.assertInvalid(plan)
        for window in [[],[0,1],[[0,1],[1,2]]]:
            plan=good(); plan['shots'][0]['hold_for_text']=window
            self.assertEqual(cdcheck.check_timeline(plan)[0], [])

    def test_geography(self):
        for line in [[0,0,0,0], [0,1], [0,0,1,float('nan')]]:
            plan=good(); plan['geography']=[{'scene':'a','line':line,'camera_side':1}]; self.assertInvalid(plan)
        plan=good(); g={'scene':'a','line':[0,0,1,0],'camera_side':1}
        plan['geography']=[g,g]; self.assertInvalid(plan)
        plan=good(); plan['shots'][0]['camera_xy']=[0]; self.assertInvalid(plan)

    def test_shapes_mutation_no_uncaught_errors(self):
        rng=random.Random(7128)
        atoms=[None,True,False,[],{},'x','',0,1,-1,1.2,float('nan'),float('inf')]
        for _ in range(300):
            plan=good()
            if rng.choice([True,False]): plan[rng.choice(list(plan))]=copy.deepcopy(rng.choice(atoms))
            else: plan['shots'][0][rng.choice(['id','t0','t1','camera','focus','camera_xy','hold_for_text','scene','dof'])]=copy.deepcopy(rng.choice(atoms))
            errors,warnings=cdcheck.check_timeline(plan)
            self.assertIsInstance(errors,list); self.assertIsInstance(warnings,list)

    def test_schema_unknown_keyword_fails_closed(self):
        with self.assertRaises(ValueError): validate({}, {'additionalProperties':False})


class InputTests(unittest.TestCase):
    def test_strict_json(self):
        for body in ['{"a":NaN}', '{"a":Infinity}', '{"a":1e999}', '{"a":1,"a":2}', '{"a":']:
            with tempfile.TemporaryDirectory() as folder:
                path=Path(folder)/'input.json'; path.write_text(body)
                with self.assertRaises(ValueError): strict_load(path)

    def test_size_limit(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'input.json'; path.write_text(' ' * 20)
            with self.assertRaises(ValueError): strict_load(path,max_bytes=10)

    def test_cli_errors_are_private_and_nonzero(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'bad.json'; path.write_text('{PRIVATE_SENTENCE')
            for args in [[],['timeline'],['timeline',str(path)],['timeline',str(path)+'missing'],['lint',str(path)]]:
                result=subprocess.run([sys.executable,str(ROOT/'scripts/cdcheck.py'),*args],capture_output=True,text=True)
                self.assertNotEqual(result.returncode,0)
                self.assertNotIn('Traceback',result.stdout+result.stderr)
                self.assertNotIn('PRIVATE_SENTENCE',result.stdout+result.stderr)


class HygieneTests(unittest.TestCase):
    def test_secret_redaction(self):
        token='gh'+'p_'+'A'*36
        errors=projectcheck.secrets_in('token='+token,'test')
        self.assertTrue(errors); self.assertNotIn(token,' '.join(errors))
        self.assertTrue(projectcheck.secrets_in('-----BEGIN '+'PRIVATE KEY-----','test'))
        self.assertTrue(projectcheck.secrets_in('https://'+'name'+':'+'password'+'@example.invalid','test'))

    def test_svg_rejects_active_external(self):
        for svg in ['<svg><script>bad</script></svg>','<svg onload="x"/>','<svg><image href="https://example.invalid/a"/></svg>',
                    '<!DOCTYPE svg [<!ENTITY x "y">]><svg/>', '<svg><style>@import "x";</style></svg>']:
            self.assertTrue(projectcheck.svg_errors(svg,'test.svg'))
        self.assertEqual(projectcheck.svg_errors('<svg xmlns="http://www.w3.org/2000/svg"><path fill="url(#p)"/></svg>','test.svg'),[])

    def test_gitignore_private_paths(self):
        paths=['uploads/private.jpg','.env','.env.production','secrets.key','credentials.json','private.mp4','backup.zip','backups/a.json']
        for path in paths:
            result=subprocess.run(['git','check-ignore','--no-index','-q',path],cwd=ROOT)
            self.assertEqual(result.returncode,0,path)
        result=subprocess.run(['git','check-ignore','--no-index','-q','templates/timeline.schema.json'],cwd=ROOT)
        self.assertEqual(result.returncode,1)

    def test_live_markdown_links(self):
        for name in projectcheck.ROOT_DOCS:
            if (ROOT/name).exists(): self.assertEqual(projectcheck.markdown_errors(ROOT,ROOT/name),[],name)

    def test_frozen_archive(self):
        data=json.loads((ROOT/'docs/historical-iran-v18/VERIFICATION.json').read_text())
        import hashlib
        self.assertEqual(len(data['published_text_and_metadata_manifest']),132)
        for item in data['published_text_and_metadata_manifest']:
            raw=(ROOT/item['path']).read_bytes()
            self.assertEqual(len(raw),item['bytes']); self.assertEqual(hashlib.sha256(raw).hexdigest(),item['sha256'])


class RenderTests(unittest.TestCase):
    def plan(self): return strict_load(ROOT/'examples/tears_of_steel/edit_plan.json')

    def test_shipped_plans(self):
        for directory in ['examples','examples_upstream']:
            plan=strict_load(ROOT/directory/'tears_of_steel/edit_plan.json')
            self.assertEqual(demo_render.validate_plan(plan),[])
            self.assertIn('max(0,min(',demo_render.x_expr(plan['shots'][0]))

    def test_unsafe_plan_fields(self):
        for field,value in [('id','../escape'),('id','a\'b'),('src_in','0;cmd'),('src_out',float('nan')),
                            ('keys',[{'t':0,'cx':';bad'},{'t':1,'cx':0}]),('caption_y','0:bad'),('caption_window_src',[-1,0])]:
            plan=self.plan();plan['shots'][0][field]=value
            self.assertTrue(demo_render.validate_plan(plan),(field,value))
        plan=self.plan();plan['shots'][1]['id']=plan['shots'][0]['id'];self.assertTrue(demo_render.validate_plan(plan))
        plan=self.plan();plan['shots'][0]['keys'][1]['t']=plan['shots'][0]['keys'][0]['t'];self.assertTrue(demo_render.validate_plan(plan))

    def test_renderer_malformed_field_mutations(self):
        rng=random.Random(907)
        values=[None,True,False,[],{},'x',0,-1,float('nan'),float('inf'),10**400]
        for _ in range(200):
            plan=self.plan()
            if rng.choice([True,False]):
                plan['shots'][0][rng.choice(['id','src_in','src_out','keys','caption','caption_y','caption_window_src','why'])]=rng.choice(values)
            else:
                plan['shots'][0]['keys'][0][rng.choice(['t','cx','scale','ease'])]=rng.choice(values)
            self.assertIsInstance(demo_render.validate_plan(plan),list)

    def test_imports_have_no_render_side_effects(self):
        from unittest.mock import patch
        for directory in ['examples','examples_upstream']:
            spec=importlib.util.spec_from_file_location('demo_entry',ROOT/directory/'tears_of_steel/render.py')
            module=importlib.util.module_from_spec(spec)
            with patch('subprocess.run',side_effect=AssertionError('must not execute on import')):
                spec.loader.exec_module(module)

    def test_render_pipeline_mocked(self):
        from unittest.mock import patch
        calls=[]
        with tempfile.TemporaryDirectory() as folder:
            base=Path(folder);source=base/'source.mov';font=base/'font.ttf'
            source.write_bytes(b'not real video');font.write_bytes(b'not a real font')
            def fake(command,cwd,timeout=900):
                calls.append(command)
                if command[0]=='probe':
                    return subprocess.CompletedProcess(command,0,stdout=json.dumps({'streams':[{'width':1920,'height':800}], 'format':{'duration':'800'}}).encode())
                self.assertIn('-n',command);self.assertIn('-nostdin',command);self.assertIn('-an',command)
                if '-filter_complex_script' in command:
                    text=(Path(cwd)/command[command.index('-filter_complex_script')+1]).read_text()
                    if 'drawtext' in text:self.assertIn('expansion=none',text)
                (Path(cwd)/command[-1]).write_bytes(b'mocked MP4')
                return subprocess.CompletedProcess(command,0,stdout=b'')
            with patch.object(demo_render,'execute',side_effect=fake):
                seconds=demo_render.render(source,self.plan(),base/'output',font,font,'encode','probe')
                self.assertAlmostEqual(seconds,25.6)
                self.assertEqual(sorted(p.name for p in (base/'output').iterdir()),['after.mp4','before.mp4','compare.mp4'])
                with self.assertRaises(ValueError):demo_render.render(source,self.plan(),base/'output',font,font,'encode','probe')
            self.assertEqual(len(calls),18)


if __name__=='__main__': unittest.main()
