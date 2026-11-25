from src.template_editor import backgrounds


def test_discover_named_backgrounds(tmp_path, monkeypatch):
    monkeypatch.setattr(backgrounds.model, 'asset_dir', lambda: tmp_path)
    folder = tmp_path / 'backgrounds'
    folder.mkdir()
    for name in ('P04_HORTA_BG_V01.png', 'P04_HORTA_BG_V02.png', 'P01_PALAVRAS_BG_V01.png', 'P11_OUTRO_BG_V01.png', 'nomes.txt', 'P04_HORTA_BG_V00.png', 'a'*64+'.png'):
        (folder / name).touch()
    assert [(p,v) for p,v,_ in backgrounds.discover({1,4})] == [(1,1),(4,2),(4,1)]
    assert len(list(folder.iterdir())) == 7
