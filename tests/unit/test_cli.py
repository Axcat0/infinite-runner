import pytest
from click.testing import CliRunner
from infinite_runner.standalone.cli import main


def test_cli_version():
    """Test CLI version command"""
    runner = CliRunner()
    result = runner.invoke(main, ["--version"])

    assert result.exit_code == 0


def test_cli_help():
    """Test CLI help"""
    runner = CliRunner()
    result = runner.invoke(main, ["--help"])

    assert result.exit_code == 0
    assert "Infinite Runner" in result.output


def test_cli_init_command():
    """Test init command"""
    runner = CliRunner()
    with runner.isolated_filesystem():
        result = runner.invoke(
            main, ["init", "--spec", "spec.txt", "--project", "test"]
        )

        # Should fail because spec.txt doesn't exist
        assert result.exit_code != 0
