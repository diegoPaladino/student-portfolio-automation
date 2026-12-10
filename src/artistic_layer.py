"""Shared, versioned decorative settings; never pedagogical evidence."""
import copy
import json
import math
from src import settings

BEHAVIORS = ('auto', 'spin', 'flutter', 'hover', 'crawl', 'orbit', 'pages', 'draw',
             'bloom', 'grass', 'fly', 'rise', 'cloud', 'glow', 'twinkle', 'drift', 'sway')
LIMITS = {'x': (0, .98), 'y': (0, .98), 'width': (.06, .65), 'speed': (.2, 4),
          'amplitude': (0, 100), 'delay': (0, 60), 'depth': (0, 2),
          'rotation': (-180, 180), 'opacity': (.2, 1)}


def registry():
    return json.loads((settings.ROOT/'web/art/registry.json').read_text(encoding='utf-8'))


def validate(layer):
    if not isinstance(layer, dict) or layer.get('mode') not in ('auto', 'custom'):
        raise ValueError('Configuração artística inválida.')
    objects = layer.get('objects', [])
    if not isinstance(objects, list) or len(objects) > 12:
        raise ValueError('Use até doze objetos artísticos.')
    ids = {a['id'] for a in registry()['assets']}
    for obj in objects:
        if not isinstance(obj, dict) or obj.get('asset') not in ids or obj.get('behavior', 'auto') not in BEHAVIORS:
            raise ValueError('Objeto ou comportamento artístico inválido.')
        if obj.get('variant', 'original') not in ('original', 'warm', 'cool'):
            raise ValueError('Variação cromática inválida.')
        if obj.get('trajectory', 'auto') not in ('auto', 'sinuous', 'crossing', 'stationary'):
            raise ValueError('Trajetória inválida.')
        for key, (low, high) in LIMITS.items():
            value = obj.get(key)
            if value is not None and (type(value) not in (int, float) or not math.isfinite(value) or not low <= value <= high):
                raise ValueError('Parâmetro artístico fora do limite.')
    return copy.deepcopy(layer)


def shared_layers():
    """Reuse template snapshots/optimistic persistence, applied at viewing time to all releases."""
    from src.template_editor import model
    latest = {}
    for identifier in model.list_templates():
        try:
            template = model.load_template(identifier)
            previous = latest.get(template['project_id'])
            if previous is None or (template['version'], template['id']) > (previous['version'], previous['id']):
                latest[template['project_id']] = template
        except (OSError, ValueError):
            continue
    return {pid: validate(t['artistic_layer']) for pid, t in latest.items() if 'artistic_layer' in t}
