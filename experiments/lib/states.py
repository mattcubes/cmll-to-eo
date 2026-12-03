def generate_starting_states() -> list[str]:
    sticker_map = {
        0: (37, 1),
        1: (10, 3),
        2: (28, 5),
        3: (19, 7),
        4: (25, 46),
        5: (43, 52)
    }

    states: list[str] = []

    for perm in range(1 << 5):
        cube = ["O"] * 54
        cube[4] = "W"
        cube[49] = "W"

        db = 0
        for i in range(5):
            db ^= perm % 2
            cube[sticker_map[i][perm % 2]] = "W"
            perm >>= 1
        cube[sticker_map[5][db]] = "W"

        states.append("".join(cube))

    return states
