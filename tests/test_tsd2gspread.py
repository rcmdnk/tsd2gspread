import tomllib
from pathlib import Path

from tsd2gspread import __version__


def test_version():
    pyproject = Path(__file__).parents[1] / 'pyproject.toml'
    with pyproject.open('rb') as f:
        assert __version__ == tomllib.load(f)['project']['version']
