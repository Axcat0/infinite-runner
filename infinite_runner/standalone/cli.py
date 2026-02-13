import click
from pathlib import Path
from infinite_runner.core import __version__


@click.group()
@click.version_option(version=__version__)
def main():
    """Infinite Runner - Long-running AI development system"""
    pass


@main.command()
@click.option(
    "--spec",
    type=click.Path(exists=True),
    required=True,
    help="Project specification file",
)
@click.option(
    "--project", type=click.Path(), default="./my_project", help="Project directory"
)
def init(spec: str, project: str):
    """Initialize a new project"""
    click.echo(f"Initializing project from {spec}")
    click.echo(f"Project directory: {project}")
    click.echo("Initialization not yet implemented - work in progress")


@main.command()
@click.option(
    "--project",
    type=click.Path(exists=True),
    default="./my_project",
    help="Project directory",
)
def run(project: str):
    """Run the autonomous agent"""
    click.echo(f"Running project: {project}")
    click.echo("Run command not yet implemented - work in progress")


@main.command()
@click.option(
    "--project",
    type=click.Path(exists=True),
    default="./my_project",
    help="Project directory",
)
def status(project: str):
    """Show project status"""
    click.echo(f"Status for project: {project}")
    click.echo("Status command not yet implemented - work in progress")


if __name__ == "__main__":
    main()
