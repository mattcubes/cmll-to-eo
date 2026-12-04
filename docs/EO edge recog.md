# EO edge recog from CMLL

When finishing second block, always find and track the position of UL and UR.

Symbols show that the edges move the exact same for multiple CMLL algs.

---

## Alg categories

### Pure algs — 8/42 CMLL (14.3%)

EO stays the same. Recognizing EOLR from these is a cake walk.

- H rows
- U fwd slash
- U back slash
- L pure
- L front comm
- L back comm

### Semi-pure algs — 2/42 CMLL (4.8%)

These move edges but only to the left/right.

- S back slash (edges move counterclockwise)
- As fwd slash (edges move clockwise)

### Cycle algs — 7/42 CMLL (16.6%)

These are 3-cycles and don't flip any edges. Quite easy to predict how edges will move.

- L diag
- H columns `&`
- S left bar `&`
- As right bar
- As columns `(`
- O adj `(`
- O diag (*pure swap)

### Cycle-flip algs — 11/42 CMLL (26.2%)

The most common type of CMLL. 3 edges cycle on top and 2 of them flip. Non-cycle edge is often UL, except for T left bar, S, As algs.

- Pi right bar `!`
- L inverse `!`
- T columns
- U rows `"`
- U back row `"`
- T left bar `"`
- T right bar `*"`
- S checker `~`
- S fwd slash `~`
- As checker `{`
- As bwd slash `{`

### Flip algs — 9/42 CMLL (21.4%)

These flip 2 edges on the top and don't change D edges. Other edges on top may also move.

- H column (*flips 4 edges)
- Pi back slash `>`
- Pi forward slash `>`
- Pi left bar (*pure flip+swap)
- S columns
- S right bar (*edges don't move)
- As left bar (*edges don't move)
- T rows `%`
- L mirror `%`

### D-flip algs — 7/42 CMLL (16.6%)

These flip 2 edges and can change DF. Ugliest to predict.

- H row `#`
- Pi columns `*#`
- Pi checker
- U front row
- U checker `^`
- T back row `*^`
- T front row (*changes DB)

---

## Probability of each EO after CMLL

| EO   | Chance | Avg moves to solve |
|------|--------|-----------|
| 3/1  | 25%    | ~5?       |
| 1/1  | 25%    | ~7.5      |
| 2a/0 | 12.5%  | ~7.8      |
| 2a/2 | 12.5%  | ~6.1      |
| 2o/0 | 6.2%   | ~7.8      |
| 2o/2 | 6.2%   | ~8.3      |
| 0/0  | 3.1%   | ~3.5?     |
| 4/0  | 3.1%   | ~8.2      |
| 0/2  | 3.1%   | ~7.3      |
| 4/2  | 3.1%   | ~10.2     |

- 3/1 and 1/1 are by far the most common
- Average move counts for each EO aren't perfect — they may not be fully accounting for AUF

Best to worst EO in my opinion based on execution/move count:

0/0 > 3/1 > 2a/2 > 0/2 > 1/1 > 2a/0 > 2o/0 > 2o/2 > 4/2

---

## D edge recognition for all non d-flip algs

- With pure cases it is easy to recognize the EO immediately
- Useful for all non-pure, non D-algs: so 27/42 CMLL (64.3%)

**The amount of bad edges on the cube always adds up to an even number.**

- If you see an **odd number** of bad edges on top (1 or 3), then there *must* be only one flipped on the D layer.
  - The EO after the CMLL must be 3/1 or 1/1 (50%)
  - This is fast to recognize
- If you see any **even number** of bad edges on top (0, 2, or 4), then *DB will be the same as DF*.
  - DF solved means DB solved (both solved), therefore it is 2a/0, 2o/0, 0/0, or 4/0 (25%)
  - DF flipped means DB flipped (both flipped), therefore it is 2a/2, 2o/2, 0/2, or 4/2 (25%)

### For all of the below recognition

The letters and arrows designate the order in which to optimally recognize the EO.

- `->` means the edge moves
- `*->` means the edge flips and moves

---

## Recognition for cycle cases

7/42 CMLL (16.7%)
- 6 of these cases are 3-cycles

**Method** for move-only 3-cycle cases:

1. Count bad edges to recognize D (0, 1, or 2)
2. Look at the **NC edge** and track **one cycle edge** to recognize the EO

**NC edge** = the non-cycle top edge that *isn't* part of the cycle.

- **For 0 or 4 edges on top** (12.5%): the EO case is already visible
  - 0/0, 0/2, 4/0, 4/2
- **For 1 or 3 edges on top** (50%): 1/1, 3/1
  - If the NC edge is *different* from all the cycle edges, then the EO case is already visible
  - Otherwise, track the cycle edge that is *different* from all other edges to recognize the EO case
- **For 2 edges on top** (37.5%): 2a/0, 2a/2, 2o/0, 2o/2
  - Track the cycle edge that is the *same* as the NC edge to recognize the EO case

| Alg | NC edge | Cycle |
|---|---|---|
| H columns `&` | UF | R → B → L → |
| S left bar `&` | UF | R → B → L → |
| O adj `(` | UF | L → B → R → |
| As columns `(` | UF | L → B → R → |
| As right bar | UB | R → F → L → |
| L diag | UL | B → R → F → |

### Special note for O diag (pure swap)

UL ↔ UB, NC are UF and UR.

- **For 0, 1, 3, 4 edges on top** (62.5%): the EO case is already visible
- **For 2 edges on top** (37.5%):
  - *2o always becomes 2a* (18.7%)
    - 2o UF/UB becomes 2a UF/UL
    - 2o UL/UR becomes 2a UB/UR
  - If 2a bad edges are UB/UL or UF/UR (9.3%): the EO case is already visible
  - Otherwise, 2a becomes 2o (9.3%)
    - 2a UF/UL becomes 2o UF/UB
    - 2a UB/UR becomes 2o UL/UR

For fast lookahead:
- Always orient 2o as UF/UB, do algorithm, then do U to setup as 2a UB/UL
- Always orient 2a as UB/UL to setup as 2a UB/UL

---

## Recognition for cycle-flip cases

11/42 CMLL (26.2%)

**NC edge** = the non-cycle top edge that *isn't* part of the cycle.
- T right bar: it is UR
- S/As algs: it is UB
- All six other algs: it is UL

**Method:**

1. Recognize DF and DB
2. **Look at NC** and track **2 of the cycle edges** to recognize the EO
3. *Always check the cycle edge opposite to NC, then adjacent to NC.*

- **Even number of edges on top (0, 2, 4)** (50%): 2a/0, 2a/2, 2o/0, 2o/2, 0/0, 4/0, 0/2, 4/2
  - If opposite cycle edge is different from NC, **2a** (12.5%)
  - If opposite and adjacent are different, **2o** (12.5%)
  - If 3 edges flipped, **4** (6.2%)
  - If 3 edges solved, **0** (6.2%)
- **Odd number of edges on top (1, 3)** (50%): 1/1, 3/1
  - If at least 2 edges flipped, **3/1** (25%)
  - If at least 2 edges solved, **1/1** (25%)

| Alg | NC edge | Cycle | Pattern |
|---|---|---|---|
| Pi right bar `!` | UL | B → R *→ F *→ | move flip flip |
| L inverse `!` | UL | B → R *→ F *→ | move flip flip |
| T columns | UL | F → R *→ B *→ | move flip flip |
| U rows `"` | UL | F *→ R → B *→ | flip move flip |
| U back row `"` | UL | F *→ R → B *→ | flip move flip |
| T left bar `"` | UL | F *→ R → B *→ | flip move flip |
| T right bar `*"` | UR | F *→ L → B *→ | flip move flip |
| S checker `~` | UB | R *→ F *→ L → | flip flip move |
| S fwd slash `~` | UB | R *→ F *→ L → | flip flip move |
| As checker `{` | UF | L *→ B *→ R → | flip flip move |
| As bwd slash `{` | UF | L *→ B *→ R → | flip flip move |

---

## Recognition for flip cases

9/42 CMLL (21.4%)
- there isn't any good system for these unfortunately
- can still recognize DF and DB since they aren't affected

### H column

UF <-**-> UR, UB <-*-> UL

- 1 ↔ 3
- 2a UF/UR ↔ 2a UB/UL
- 2a UF/UL ↔ 2a UB/UR
- 2o UF/UB ↔ 2o UL/UR
- 0 ↔ 4

### Pi left bar

UL <-*-> UR

NC are UF and UB

- 1 UL ↔ 1 UR
- 3 facing L ↔ 3 facing R
- 1 UF ↔ 3 facing F
- 1 UB ↔ 3 facing B
- 2a UF/UL ↔ 2a UF/UR
- 2a UB/UL ↔ 2a UB/UR
- 0 ↔ 2o UL/UR
- 4 ↔ 2o UF/UB

### Pi back slash and Pi forward slash

UB <-> UL, UF <-*-> UR

- 1 UF and 1 UR stay
- 3 facing B and 3 facing L stay
- 1 UB ↔ 3 facing F
- 1 UL ↔ 3 facing R
- 2o UF/UB ↔ 2a UF/UL
- 2o UL/UR ↔ 2a UB/UR
- 0 ↔ 2a UF/UR
- 4 ↔ 2a UB/UL

### S columns

UL <-> UR, UF <-*-> UB

- 3 facing F ↔ 3 facing B
- 1 UF ↔ 1 UB
- 1 UL ↔ 3 facing R
- 1 UR ↔ 3 facing L
- 0 ↔ 2o UF/UB
- 4 ↔ 2o UL/UR
- 2a UF/UL ↔ 2a UF/UR
- 2a UB/UL ↔ 2a UB/UR

### S right bar

UB and UR *flip in place

NC are UF and UL

- 3 facing F ↔ 3 facing L
- 1 UR ↔ 1 UB
- 1 UF ↔ 3 facing R
- 1 UL ↔ 3 facing B
- 2o UF/UB ↔ 2a UF/UR
- 2o UL/UR ↔ 2a UB/UL
- 0 ↔ 2a UB/UR
- 4 ↔ 2a UF/UL

### As left bar

UF and UL *flip in place (opposite of S right bar)

NC are UB and UR

- 3 facing B ↔ 3 facing R
- 1 UL ↔ 1 UF
- 1 UB ↔ 3 facing L
- 1 UR ↔ 3 facing F
- 2o UL/UR ↔ 2a UF/UR
- 2o UF/UB ↔ 2a UB/UL
- 0 ↔ 2a UF/UL
- 4 ↔ 2a UB/UR

### T rows and L mirror

UB → UL → UR *→ UF *→ (move move flip)

- 3 facing B stays
- 1 UF stays
- 1 UL ↔ 3 facing R
- 3 facing L → 3 facing F → 1 UR → 1 UB →
- 2o UF/UB → 2a UF/UL → 2a UF/UR → 0 →
- 2o UL/UR → 2a UB/UR → 2a UB/UL → 4 →

---

## Recognition for d-flip cases

7/42 CMLL (16.6%)

**Method** for DF algs:

1. Count all bad edges to determine whether DB is flipped or solved
2. Determine whether DF will flip or not (from the edge before it)
3. Look at 3 edges and determine the EO

**H row, Pi checker, U checker, U front row** — edge *flipping* into DF and DF are different:
- DF/DB stays the same
- The amount of bad edges on top can ±2 or stay same
- If they are same: DF flipped ↔ DF solved

**Pi columns, T back row** — edge *moving* into DF and DF are same:
- DF/DB stays the same
- If they are different: DF flipped ↔ DF solved

### DF flip guide

Numbers indicate how many bad edges on D:

- DFf/DBf (2) becomes DFs/DBf (1)
- DFf/DBs (1) becomes DFs/DBs (0)
- DFs/DBf (1) becomes DFf/DBf (2)
- DFs/DBs (0) becomes DFf/DBs (1)

- Solved DF becomes +1 D, flipped DF becomes -1 D
- Distinguish between DFf/DBs (becomes solved) and DFs/DBf (becomes flipped)
- If it's 0 or 2 before, D bad edge always becomes 1

**For every D case, if there will be only 1 bad edge on D:**
- If at least 2 U edges flipped, **3/1**
- If at least 2 U edges solved, **1/1**

### H row `#`

UF *→ DF → UR → UB *→, NC is UL

Recognize DF with UF*, then recognize from DF, UR, UL.

0 or 2 bad on D:
- DFf →
- URf →
- ULf →
- DFf/URf →
- URf/ULf →
- DFf/ULf →
- All 3 cycle edges solved:
- All 3 cycle edges flipped:

### Pi checker

UR *→ DF → UB *→ UF →, NC is UL

Recognize DF with UR*, then recognize from DF, UB, UL.

0 or 2 bad on D:
- DFf →
- UBf →
- ULf →
- DFf/UBf →
- UBf/ULf →
- DFf/ULf →
- All 3 cycle edges solved:
- All 3 cycle edges flipped:

### U checker `^`

UL *→ DF → UR → UF *→, NC is UB

Recognize DF with UL*, then recognize from DF, UR, UB.

0 or 2 bad on D:
- DFf → 2o UL/UR
- URf → 2a UF/UL
- UBf → 2a UB/UL
- DFf/URf → 2a UF/UR
- URf/UBf → 2o UF/UB
- DFf/UBf → 2a UB/UR
- All 3 cycle edges solved: 0
- All 3 cycle edges flipped: 4

### Pi columns `*#`

UR → DF *→ UF *→ UB → (opposite of H row), NC is UL

Recognize DF with UR, then recognize from DF*, UF*, UL.

0 or 2 bad on D:
- DFf →
- UFf →
- ULf →
- DFf/UFf →
- UFf/ULf →
- DFf/ULf →
- All 3 cycle edges solved:
- All 3 cycle edges flipped:

### T back row `*^`

UR → DF *→ UL *→ UF → (opposite of U checker), NC is UB

Recognize DF with UR, then recognize from DF*, UL*, UB.

0 or 2 bad on D:
- DFf →
- ULf →
- UBf →
- DFf/ULf →
- ULf/UBf →
- DFf/UBf →
- All 3 cycle edges solved:
- All 3 cycle edges flipped:

### U front row

UF *→ DF *→ UR → UB → UL →, NC is UL

Recognize DF with UF*, then recognize from UR, UB, UL.

0 or 2 bad on D:
- URf → 2a UB/UR
- UBf → 2o UL/UR
- ULf → 2a UF/UR
- UBf/URf → 2a UB/UL
- ULf/UBf → 2a UF/UL
- ULf/URf → 2o UF/UB
- All 3 cycle edges solved:
- All 3 cycle edges flipped:

### T front row (*changes DB)

UL *→ DB *→ UR →, UF ↔ UB — special case

Recognize DB: ULf becomes DB solved, and ULs becomes DB flipped. DF is easy to recognize.

Recognize from UF, UB, UR.

0 or 2 bad on D:
- UFf → 2a UB/UR
- UBf → 2a UF/UR
- URf → 2o UL/UR
- UFf/UBf → 2o UF/UB
- UBf/URf → 2a UF/UL
- UFf/URf → 2a UB/UL
- All 3 cycle edges solved: 0
- All 3 cycle edges flipped: 4
