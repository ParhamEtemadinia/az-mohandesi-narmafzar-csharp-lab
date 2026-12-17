"""Entry point for the educational fire-system simulation."""

import logging

from fire_system.presentation.cli import run_demo


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s: %(message)s",
    )
    run_demo()
