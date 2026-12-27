import typer

app = typer.Typer(help="Azure DevOps to GitHub migration tool.", no_args_is_help=True)


@app.callback()
def main() -> None:
    """Azure DevOps to GitHub migration tool."""


@app.command()
def hello(name: str = "world") -> None:
    """Placeholder command to prove the CLI works."""
    typer.echo(f"Hello, {name}!")
