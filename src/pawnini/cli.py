import typer
from rich.console import Console

from pawnini import __version__

app = typer.Typer(
	name="pawnini",
	help="A modular binary exploitation toolkit.",
	no_args_is_help=True,
	invoke_without_command=True,
	)

console = Console()

@app.callback()
def main(
	version: bool = typer.Option(
		False,
		"--version",
		"-V",
		is_eager=True,
		help="Display pawnini version.",
		)):
	"""Pawnini - Your little pwn sandwich."""
	if version:
		console.print(f"[bold green]Pawnini[/] v{__version__}")
		raise typer.Exit()


if __name__ == "__main__" :
	app()
	
