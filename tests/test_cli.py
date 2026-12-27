from typer.testing import CliRunner

from ado2gh.cli import app

runner = CliRunner()


def test_hello() -> None:
    result = runner.invoke(app, ["hello", "--name", "Saurabh"])
    assert result.exit_code == 0
    assert "Hello, Saurabh!" in result.output
