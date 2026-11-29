from typer.testing import CliRunner

from gastos import app

runner = CliRunner()


def test_categoria_invalida(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    r = runner.invoke(app, ["add", "12.50", "comdia"])
    assert r.exit_code == 2
    assert "comdia" in r.output


def test_total(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    runner.invoke(app, ["add", "12.50", "comida"])
    r = runner.invoke(app, ["resumen"])
    assert "12.50" in r.output
