"""Finite JSON/shape checks for the documented timeline schema; Python stdlib only.
This deliberately implements only the keywords in templates/timeline.schema.json;
it is NOT a general-purpose JSON Schema implementation. Unknown keywords fail closed.
"""
import json
import math
from pathlib import Path

ANNOTATIONS = {'$schema', 'title', 'description', 'default', 'examples', '$comment'}
SUPPORTED = ANNOTATIONS | {'type', 'const', 'enum', 'required', 'properties', 'items',
                          'minItems', 'maxItems', 'minimum', 'maximum', 'exclusiveMinimum',
                          'exclusiveMaximum', 'minLength', 'oneOf'}


def _equal(a, b):
    if isinstance(a, bool) or isinstance(b, bool):
        return type(a) is type(b) and a == b
    return a == b


def validate(value, rule, path='$'):
    unknown = set(rule) - SUPPORTED
    if unknown:
        raise ValueError('Timeline schema uses unsupported validation keywords')
    errors = []
    number = isinstance(value, (int, float)) and not isinstance(value, bool)
    if number:
        if abs(value) > 1e12 or isinstance(value, float) and not math.isfinite(value):
            return [f'{path}: number must be finite with absolute value at most 1e12']
    types = {'object': isinstance(value, dict), 'array': isinstance(value, list),
             'string': isinstance(value, str), 'number': number,
             'integer': number and (isinstance(value, int) or value.is_integer()),
             'boolean': isinstance(value, bool), 'null': value is None}
    if 'type' in rule and not types.get(rule['type'], False):
        return [f"{path}: expected {rule['type']}"]
    if 'const' in rule and not _equal(value, rule['const']):
        errors.append(f'{path}: unsupported value/version')
    if 'enum' in rule and not any(_equal(value, option) for option in rule['enum']):
        errors.append(f'{path}: value is not one of the documented choices')
    if 'oneOf' in rule and sum(not validate(value, choice, path) for choice in rule['oneOf']) != 1:
        errors.append(f'{path}: must match exactly one documented shape')
    if isinstance(value, dict):
        for key in rule.get('required', []):
            if key not in value:
                errors.append(f'{path}: missing {key}')
        for key, child in rule.get('properties', {}).items():
            if key in value:
                errors.extend(validate(value[key], child, f'{path}.{key}'))
    if isinstance(value, list):
        if len(value) < rule.get('minItems', 0):
            errors.append(f'{path}: too few items')
        if 'maxItems' in rule and len(value) > rule['maxItems']:
            errors.append(f'{path}: too many items')
        for index, child in enumerate(value):
            errors.extend(validate(child, rule.get('items', {}), f'{path}[{index}]'))
    if isinstance(value, str) and len(value.strip()) < rule.get('minLength', 0):
        errors.append(f'{path}: text must not be blank')
    if number:
        checks = [('minimum', lambda a, b: a >= b), ('maximum', lambda a, b: a <= b),
                  ('exclusiveMinimum', lambda a, b: a > b), ('exclusiveMaximum', lambda a, b: a < b)]
        for key, compare in checks:
            if key in rule and not compare(value, rule[key]):
                errors.append(f'{path}: violates {key}')
    return errors


def check_shape(timeline):
    schema = Path(__file__).resolve().parents[1] / 'templates/timeline.schema.json'
    with schema.open(encoding='utf-8') as stream:
        return validate(timeline, json.load(stream))


def duplicate_free(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate JSON object keys are not allowed')
        result[key] = value
    return result


def strict_load(path, max_bytes=8 * 1024 * 1024):
    """Bounded, local JSON read; disallow duplicate keys, NaN and Infinity."""
    def reject_constant(_):
        raise ValueError('non-finite JSON numbers are not allowed')
    with Path(path).open('rb') as stream:
        raw = stream.read(max_bytes + 1)
    if len(raw) > max_bytes:
        raise ValueError('JSON file exceeds the 8 MiB input limit')
    def finite_float(text):
        value = float(text)
        if not math.isfinite(value):
            raise ValueError('non-finite JSON numbers are not allowed')
        return value
    return json.loads(raw.decode('utf-8'), object_pairs_hook=duplicate_free,
                      parse_constant=reject_constant, parse_float=finite_float)
