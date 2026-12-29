"""Hardened local-only Tears of Steel demo renderer (not a general video editor).
Modified from cinematography-director; see NOTICE. Changes: validated numeric plan,
no import-time execution, portable supplied fonts, no clobber, controlled temp names,
caption expansion disabled, source preflight, bounded subprocesses. Never downloads media.
"""
import argparse
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

from timeline_shape import strict_load

W, H, CW = 1920, 800, 450


def number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and abs(value) <= 1e12 and math.isfinite(value)


def validate_plan(plan):
    """Return errors before creating any files or invoking FFmpeg."""
    errors = []
    if not isinstance(plan, dict) or not isinstance(plan.get('shots'), list) or not 1 <= len(plan['shots']) <= 100:
        return ['plan must contain 1–100 shots']
    seen = set(); total = 0
    for shot in plan['shots']:
        if not isinstance(shot, dict): errors.append('shot must be an object'); continue
        sid = shot.get('id')
        if not isinstance(sid, str) or not re.fullmatch(r'[A-Za-z0-9_-]{1,40}', sid) or sid in seen:
            errors.append('shot ids must be unique short alphanumeric labels'); continue
        seen.add(sid)
        a, b = shot.get('src_in'), shot.get('src_out')
        if not number(a) or not number(b) or not 0 <= a < b <= 86400:
            errors.append('source times must be finite, increasing and within one day'); continue
        total += b - a
        keys = shot.get('keys')
        if not isinstance(keys, list) or not 2 <= len(keys) <= 100:
            errors.append('shot needs 2–100 crop keys'); continue
        previous = None
        for key in keys:
            if not isinstance(key, dict): errors.append('crop key must be an object'); continue
            t, cx = key.get('t'), key.get('cx')
            if not number(t) or not a <= t <= b or (previous is not None and t <= previous):
                errors.append('crop key times must increase inside the source interval')
            else: previous = t
            if not number(cx) or not CW / 2 <= cx <= W - CW / 2:
                errors.append('crop centre must remain inside the 1920px source')
            if key.get('ease', 'linear') not in ('linear', 'inOut') or not number(key.get('scale', 1)) or key.get('scale', 1) != 1:
                errors.append('only linear/inOut easing and scale 1 are implemented')
        if isinstance(keys[0], dict) and keys[0].get('t') != a or isinstance(keys[-1], dict) and keys[-1].get('t') != b:
            errors.append('first/last key must coincide with source in/out')
        caption = shot.get('caption', '')
        if not isinstance(caption, str) or len(caption) > 2000:
            errors.append('caption must be text of at most 2000 characters')
        if caption and (not number(shot.get('caption_y')) or not 0 <= shot['caption_y'] <= 1):
            errors.append('caption_y must be between 0 and 1')
        window = shot.get('caption_window_src')
        if window is not None and (not isinstance(window, list) or len(window) != 2 or
                not all(number(x) for x in window) or not a <= window[0] < window[1] <= b):
            errors.append('caption window must be ordered and inside the shot')
        if not isinstance(shot.get('why', ''), str) or len(shot.get('why', '')) > 4000:
            errors.append('why must be text of at most 4000 characters')
    if total > 600: errors.append('demo is limited to ten minutes of output')
    return errors


def x_expr(shot):
    keys = shot['keys']; T = f"(t+{shot['src_in']})"
    def seg(a, b):
        u = f"(({T}-{a['t']})/{b['t'] - a['t']})"
        f = f'({u}*{u}*(3-2*{u}))' if a.get('ease') == 'inOut' else u
        return f"({a['cx']}+({b['cx']}-{a['cx']})*{f})"
    expr = str(keys[-1]['cx'])
    for a, b in reversed(list(zip(keys, keys[1:]))):
        expr = f"if(lt({T},{b['t']}),{seg(a, b)},{expr})"
    return f'max(0,min({W-CW},{expr}-{CW//2}))'


def execute(command, cwd, timeout=900):
    # argv list: no shell. Do not leak captions, private paths or media-parser logs.
    try:
        return subprocess.run(command, cwd=cwd, stdin=subprocess.DEVNULL,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              check=True, timeout=timeout)
    except (subprocess.SubprocessError, OSError) as exc:
        raise ValueError('local media tool failed; check tool/font/media compatibility') from exc


def render(source, plan, out, font_cap, font_ui, ffmpeg, ffprobe):
    errors = validate_plan(plan)
    if errors: raise ValueError('; '.join(errors))
    source = Path(source).resolve(strict=True)
    font_cap = Path(font_cap).resolve(strict=True); font_ui = Path(font_ui).resolve(strict=True)
    for path in [source, font_cap, font_ui]:
        if not path.is_file(): raise ValueError('source and fonts must be local regular files')
    out = Path(out).absolute()
    if out.exists() or out.is_symlink(): raise ValueError('output directory must not already exist; nothing is overwritten')
    probe = execute([ffprobe, '-v', 'error', '-protocol_whitelist', 'file,pipe', '-select_streams', 'v:0',
                     '-show_entries', 'stream=width,height:format=duration', '-of', 'json', str(source)], source.parent, timeout=30)
    try:
        info = json.loads(probe.stdout); stream = info['streams'][0]
        duration = float(info['format']['duration'])
        if (stream['width'], stream['height']) != (W, H) or not math.isfinite(duration):
            raise ValueError('source must be the 1920x800 demo master')
        if max(s['src_out'] for s in plan['shots']) > duration:
            raise ValueError('plan exceeds source duration')
    except (KeyError, IndexError, TypeError, json.JSONDecodeError) as exc:
        raise ValueError('source video metadata is unavailable') from exc
    # Exclusive directory creation; existing output and source files cannot be clobbered.
    out.mkdir(parents=True, exist_ok=False)
    with tempfile.TemporaryDirectory(prefix='_build_', dir=out) as tmp:
        work = Path(tmp)
        shutil.copyfile(font_cap, work / 'caption.ttf'); shutil.copyfile(font_ui, work / 'ui.ttf')
        def run(args):
            return execute([ffmpeg, '-v', 'error', '-nostdin', '-n', *args], work)
        clips = {'before': [], 'after': []}; windows = []; cursor = 0
        for index, shot in enumerate(plan['shots']):
            duration = shot['src_out'] - shot['src_in']
            windows.append((index, cursor, cursor + duration)); cursor += duration
            for variant in clips:
                xe = '960-225' if variant == 'before' else x_expr(shot)
                vf = f"crop={CW}:{H}:x='{xe}':y=0"
                if variant == 'after' and shot.get('caption'):
                    cap = f'{index}_caption.txt'; (work / cap).write_text(shot['caption'], encoding='utf-8')
                    window = shot.get('caption_window_src')
                    enable = f":enable='between(t,{window[0]-shot['src_in']},{window[1]-shot['src_in']})'" if window else ''
                    vf += (f",drawtext=fontfile=caption.ttf:textfile={cap}:expansion=none:fontsize=27:fontcolor=white:"
                           f"box=1:boxcolor=black@0.55:boxborderw=12:x=(w-text_w)/2:y={shot['caption_y']}*h-text_h/2{enable}")
                filename = f'{variant}_{index}.mp4'; script = f'{variant}_{index}.filter'
                (work / script).write_text(f'[0:v]{vf},format=yuv420p[v]', encoding='utf-8')
                run(['-protocol_whitelist', 'file,pipe', '-ss', str(shot['src_in']), '-t', str(duration), '-i', str(source),
                     '-an', '-filter_complex_script', script, '-map', '[v]', '-c:v', 'libx264', '-crf', '18',
                     '-preset', 'medium', '-r', '24', filename])
                clips[variant].append(filename)
        for variant, files in clips.items():
            listing = f'{variant}.txt'
            (work / listing).write_text(''.join(f"file '{name}'\n" for name in files), encoding='utf-8')
            run(['-f', 'concat', '-safe', '1', '-protocol_whitelist', 'file,pipe', '-i', listing, '-an',
                 '-c:v', 'libx264', '-crf', '21', '-preset', 'slow', '-movflags', '+faststart', f'{variant}.mp4'])
        lines = []
        for index, a, b in windows:
            shot = plan['shots'][index]; name = f'{index}_why.txt'
            (work / name).write_text(f"{shot['id']}  {shot.get('why', '')}", encoding='utf-8')
            lines.append(f"drawtext=fontfile=ui.ttf:textfile={name}:expansion=none:fontsize=17:fontcolor=0xffb347:x=(w-text_w)/2:y=h-62:enable='between(t,{a},{b})'")
        (work / 'credit.txt').write_text('Tears of Steel | Blender Foundation | mango.blender.org | CC BY 3.0 | adapted, cropped, captioned | silent', encoding='utf-8')
        graph = ("[0:v]pad=iw+24:ih:0:0:color=0x050507[l];[l][1:v]hstack=2,pad=iw+48:ih+150:24:76:color=0x050507,"
                 "drawtext=fontfile=ui.ttf:text='AUTO CENTRE CROP':fontsize=20:fontcolor=0x9b97a6:x=24+225-text_w/2:y=34,"
                 "drawtext=fontfile=ui.ttf:text='CINEMATOGRAPHY DIRECTOR':fontsize=20:fontcolor=0xffb347:x=24+474+225-text_w/2:y=34,"
                 + ','.join(lines) + ",drawtext=fontfile=ui.ttf:textfile=credit.txt:expansion=none:fontsize=12:fontcolor=0x6f6b79:x=(w-text_w)/2:y=h-30,format=yuv420p[v]")
        (work / 'compare.filter').write_text(graph, encoding='utf-8')
        run(['-protocol_whitelist', 'file,pipe', '-i', 'before.mp4', '-protocol_whitelist', 'file,pipe', '-i', 'after.mp4',
             '-an', '-filter_complex_script', 'compare.filter', '-map', '[v]', '-c:v', 'libx264', '-crf', '22',
             '-preset', 'slow', '-movflags', '+faststart', 'compare.mp4'])
        for name in ['before.mp4', 'after.mp4', 'compare.mp4']:
            shutil.move(str(work / name), str(out / name))
    return cursor


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path); parser.add_argument('plan', type=Path); parser.add_argument('out', type=Path)
    parser.add_argument('--font-caption', type=Path, required=True)
    parser.add_argument('--font-ui', type=Path, required=True)
    args = parser.parse_args(argv)
    ffmpeg, ffprobe = shutil.which('ffmpeg'), shutil.which('ffprobe')
    if not ffmpeg or not ffprobe: parser.error('FFmpeg and ffprobe must be installed locally')
    try:
        seconds = render(args.source, strict_load(args.plan), args.out, args.font_caption, args.font_ui, ffmpeg, ffprobe)
    except (ValueError, OSError, RecursionError):
        print('ERROR render preflight/tool failed; check documented input, fonts and a new output directory', file=sys.stderr)
        return 2
    print(f'done: {seconds:.2f}s, silent before/after/compare MP4s'); return 0


if __name__ == '__main__':
    sys.exit(main())
