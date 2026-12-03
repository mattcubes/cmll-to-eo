from magiccube import Cube

from lib.algs import load_algs, results_path
from lib.cases import get_case
from lib.states import generate_starting_states

EXCLUDED_CASES = {
    "L BACK COMMUTATOR",
    "L DIAG",
    "L FRONT COMMUTATOR",
    "L PURE",
    "AS FORWARD SLASH",
    "AS COLUMNS",
    "AS RIGHT BAR",
    "S BACK SLASH",
    "S LEFT BAR",
    "U BACK SLASH",
    "U FORWARD SLASH",
    "H ROWS",
    "H COLUMNS",
    "O DIAGONAL SWAP",
    "O ADJACENT SWAP",
}


def run() -> None:
    algs = load_algs()
    states = generate_starting_states()

    cases = []
    for alg in algs:
        if alg[0] in EXCLUDED_CASES:
            continue
        for state in states:
            cube = Cube(3, state)
            cube.rotate(alg[1])
            if get_case(cube) == "6":
                cases.append((alg, state))

    lines = []
    for alg, state in cases:
        lines.append(f"{alg[0]}")
        lines.append(f"{Cube(3, state)}")

    output = "\n".join(lines) + "\n"
    print(output, end="")

    out = results_path("cmll_to_6.txt")
    out.write_text(output, encoding="utf-8")
    print(f"Saved {len(cases)} results to {out}")


if __name__ == "__main__":
    run()
