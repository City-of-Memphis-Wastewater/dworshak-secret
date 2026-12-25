"""
Entry point for dworshak-secret Rich/Typer CLI.
"""

import sys


def run() -> None:
    try:
        import typer  # noqa: F401
    except ImportError:
        print(
            "Please install this package with the 'typer' extra "
            "to utilize the CLI.",
            file=sys.stderr,
        )
        sys.exit(1)

    from .cli import app

    app()


if __name__ == "__main__":
    run()
