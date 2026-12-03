from magiccube import Cube
from enum import Enum

class Piece(Enum):
    UB = 1
    UL = 3
    UR = 5
    UF = 7
    DF = 46
    DB = 52

def get_case(cube: Cube):
    stickers = cube.get()
    oriented: dict[str, bool] = {
        "UB": stickers[Piece.UB.value] == "W",
        "UL": stickers[Piece.UL.value] == "W",
        "UR": stickers[Piece.UR.value] == "W",
        "UF": stickers[Piece.UF.value] == "W",
        "DF": stickers[Piece.DF.value] == "W",
        "DB": stickers[Piece.DB.value] == "W",
    }

    if oriented["UB"] + oriented["UL"] + oriented["UR"] + oriented["UF"] == 0:
        if oriented["DF"]:
            return "4/0"
        return "6"

    if oriented["UB"] + oriented["UL"] + oriented["UR"] + oriented["UF"] == 1:
        return "ARROW"

    if oriented["UB"] + oriented["UL"] + oriented["UR"] + oriented["UF"] == 2:
        ao = "O" if oriented["UL"] == oriented["UR"] else "A"
        if oriented["DF"]:
            return f"2{ao}/0"
        return f"2{ao}/2"

    if oriented["UB"] + oriented["UL"] + oriented["UR"] + oriented["UF"] == 3:
        return "1/1"

    if oriented["UB"] + oriented["UL"] + oriented["UR"] + oriented["UF"] == 4:
        if oriented["DF"]:
            return "SOLVED"
        return "0/2"
