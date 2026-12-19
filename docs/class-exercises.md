# Practical Exercises — Python

The programming exercises in this repository are implemented in Python, as requested by the student. The instructor's official guide specifies C#/.NET; if the assessment requires that toolchain, confirm the expected language with the instructor.

## Announced Exercises

| No. | Exercise | Program | Documentation | Status |
|---:|---|---|---|---|
| 1 | Array Processing and Three-Element Moving Average | `src/array_processing.py` | [Guide](project-array-processing.md) | Ready |
| 2 | Network Packet Metadata Viewer (100 Packets) | `src/network_packets.py` | [Guide](project-network-packets.md) | Ready; Scapy and capture permissions required |
| 3 | Snake Game | `src/snake_game.py` | [Guide](project-mar.md) | Ready |
| 4 | Password Checker and Generator | `src/password_checker.py` | [Guide](project-password-checker.md) | Ready |
| 5 | Number Guessing Game | `src/number_guessing.py` | [Guide](project-number-guessing.md) | Ready |
| 6 | Parking Lot Management | `src/parking.py` | [Guide](project-parking.md) | Updated to use the specified tariff and license-plate/date-time input |

## Other Course Exercises

| Session | Exercise | Location | Status |
|---:|---|---|---|
| 1 | Run the sample and explore the project structure | `main.py` | Ready |
| 2 | Domain model, Enum, and repository contract | `src/fire_system/domain/` | Ready |
| 3 | Requirements and User Stories | `docs/sessions/session-03.md` | Documented |
| 4 | Use Case and Sequence Diagrams | `docs/sessions/session-04.md` | Documented |
| 5 | Layered Architecture | `src/fire_system/` | Ready |
| 6 | Clean Code and SOLID | `src/fire_system/` | Ready |
| 7 | Static Analysis and Code Review | `pyproject.toml` | Configured |
| 8 | Unit Testing and TDD | `tests/` | Ready |
| 9 | JSON, Logging, and CI | `src/fire_system/infrastructure/` and `.github/workflows/` | Ready |
| 10 | Documentation and Presentation | `README.md` and `docs/` | Ready |

## Running the Exercises

Run the following commands from the repository root:

```bash
python src/array_processing.py
python src/network_packets.py
python src/snake_game.py
python src/password_checker.py
python src/number_guessing.py
python src/parking.py
```

Install the development tools and run the test suite:

```bash
python -m pip install -e ".[dev]"
pytest -q
ruff check .
```

Scapy is included in the development dependencies for the network exercise. It can also be installed separately with:

```bash
python -m pip install -e ".[network]"
```

For each exercise, the documentation records its goal, assumptions, implementation files, run command, tests, and limitations. Illustrative output is not presented as an actual execution result.
