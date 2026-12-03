"""Runner: python main.py <experiment_name>

Equivalent to `python -m experiments.<name>` — kept for convenience.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import importlib


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python main.py <experiment_name>")
        print("Available experiments:")
        for f in sorted(Path("experiments").glob("*.py")):
            if f.stem != "__init__":
                print(f"  {f.stem}")
        sys.exit(1)
    module = importlib.import_module(f"experiments.{sys.argv[1]}")
    if hasattr(module, "run"):
        module.run()
    else:
        print(f"'{sys.argv[1]}' has no run() function")


if __name__ == "__main__":
    main()
