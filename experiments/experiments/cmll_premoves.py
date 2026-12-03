from magiccube import Cube

from lib.algs import get_inverse, load_algs, results_path
from lib.cases import get_case
from lib.states import generate_starting_states

# Pure commutators
EXCLUDED_CASES = {
    "L BACK COMMUTATOR",
    "L FRONT COMMUTATOR",
    "L PURE",
    "U BACK SLASH",
    "U FORWARD SLASH",
    "H ROWS",
}

# Pre and Post Moves
SETUP_MOVES: list[tuple[str,str]] = [
    ("M", "M'"),
    ("M'", "M"),
    ("M2", ""),
    ("U2 M2 U2", ""),
    ("M2 U2 M2 U2", "")
]

def run() -> None:
    algs = load_algs()
    solved_state = generate_starting_states()[int("11111", 2)]

    cases = []
    for alg in algs:
        if alg[0] in EXCLUDED_CASES:
            continue
        for premove, postmove in SETUP_MOVES:
            cube = Cube(3, solved_state)
            cube.rotate(get_inverse(postmove))
            cube.rotate(get_inverse(alg[1]))
            cube.rotate(get_inverse(premove))
            cases.append((alg, premove, cube))

    # Save output
    lines = []
    for alg, premove, cube in cases:
        lines.append(f"{alg[0]}")
        lines.append(f"{premove}")
        lines.append(f"{cube}")

    output = "\n".join(lines) + "\n"
    print(output, end="")

    out = results_path("cmll_premoves.txt")
    out.write_text(output, encoding="utf-8")
    print(f"Saved {len(cases)} results to {out}")

if __name__ == "__main__":
    run()
