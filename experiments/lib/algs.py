import csv
from pathlib import Path
from magiccube import CubeMove

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"


def load_algs() -> list[tuple[str, str]]:
    """Load (name, alg) pairs from data/cmll_algs.csv."""
    algs: list[tuple[str, str]] = []
    with open(DATA_DIR / "cmll_algs.csv", mode="r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader)  # Skip the header row
        for row in reader:
            algs.append((row[0], row[1]))
    return algs

def is_commutator(alg: str) -> bool:
    pass

def is_semicommutator(alg: str) -> bool:
    pass

def get_inverse(alg: str) -> list[CubeMove]:
    move_list = [CubeMove.create(move) for move in alg.split()]
    return [move.reverse() for move in reversed(move_list)]

def results_path(filename: str) -> Path:
    """Path to a file in results/, e.g. results_path('case6_scan.txt')."""
    RESULTS_DIR.mkdir(exist_ok=True)
    return RESULTS_DIR / filename
