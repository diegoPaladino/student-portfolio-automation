"""Catalogo local de artes-matrizes; descoberta sem escrita."""
import re
from src.template_editor import model
from src import settings

_PATTERN = re.compile(r'P(0[1-9]|10)_([A-Z0-9_]+)_BG_V([0-9]{2,})\.(png|jpe?g|webp)', re.I)


_COVER = re.compile(r'CAPA_ABERTURA_BG_V([0-9]{2,})\.(png|jpe?g|webp)', re.I)

_EXTRA = re.compile(r'(SINTESE_INDIVIDUAL|ENCERRAMENTO)_BG_V([0-9]{2,})\.(png|jpe?g|webp)', re.I)

def discover(project_ids):
    folder = model.asset_dir() / 'backgrounds'
    result = []
    folders = [folder]
    if settings.DATA == settings.ROOT / 'data':
        folders.append(settings.ROOT)
    for path in sorted(p for directory in folders if directory.is_dir() for p in directory.iterdir()):
        match = _PATTERN.fullmatch(path.name)
        cover = _COVER.fullmatch(path.name)
        extra = _EXTRA.fullmatch(path.name)
        if not (match or cover or extra) or path.is_symlink() or not path.is_file():
            continue
        project, version = ((11 if extra[1].upper() == "SINTESE_INDIVIDUAL" else 12), int(extra[2])) if extra else (0, int(cover[1])) if cover else (int(match[1]), int(match[3]))
        if project in project_ids and version > 0:
            result.append((project, version, path))
    return sorted(result, key=lambda item: (item[0], -item[1], item[2].name))


def import_named(path):
    allowed = [(model.asset_dir() / 'backgrounds').resolve()]
    if settings.DATA == settings.ROOT / 'data':
        allowed.append(settings.ROOT.resolve())
    if path.is_symlink() or path.parent.resolve() not in allowed or not any(pattern.fullmatch(path.name) for pattern in (_PATTERN,_COVER,_EXTRA)):
        raise ValueError('Caminho de arte invalido.')
    with path.open('rb') as stream:
        content = stream.read(settings.MAX_BYTES + 1)
    return model.import_background(content)
