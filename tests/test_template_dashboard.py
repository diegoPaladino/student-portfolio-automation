from pathlib import Path
from src.template_editor import dashboard, backgrounds


def test_summary_revision():
    t = dict(id='a', project_id=1, version=2, regions=[{}])
    rows = dashboard.summarize({0:'Capa', 1:'Projeto'}, [(0,1,Path('capa.png'))], [t], {'a':1})
    assert rows[0]['available'] and not rows[0]['layout']
    assert rows[1]['layout'] and not rows[1]['valid']
    assert dashboard.summarize({1:'Projeto'}, [], [t], {'a':2})[0]['valid']


def test_cover_discovery(tmp_path, monkeypatch):
    monkeypatch.setattr(backgrounds.model, 'asset_dir', lambda: tmp_path)
    folder = tmp_path / 'backgrounds'
    folder.mkdir()
    for name in ('CAPA_ABERTURA_BG_V01.png', 'CAPA_ABERTURA_BG_V02.png', 'CAPA_ABERTURA_BG_V00.png'):
        (folder / name).touch()
    assert [(p,v) for p,v,_ in backgrounds.discover({0})] == [(0,2),(0,1)]
    assert backgrounds.discover({1}) == []


def test_approval_persistence(tmp_path, monkeypatch):
    t = dict(id='a', version=1, regions=[{}])
    monkeypatch.setattr(dashboard.model, 'template_dir', lambda: tmp_path)
    monkeypatch.setattr(dashboard.model, 'load_template', lambda _: t)
    dashboard.set_approval(t, True)
    assert dashboard.approvals() == {'a':1}
    dashboard.set_approval(t, False)
    assert dashboard.approvals() == {}
