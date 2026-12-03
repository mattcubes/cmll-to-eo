---
title: EO edge recognition from CMLL notes.md

---

# EO edge recognition from CMLL notes

When finishing second block, always find and track the position of UL and UR.

Symbols show that the edges move the exact same for multiple CMLL algs.

.

**commutators**
8/42 CMLL (14.3%)
- EO stays the same
- Recognizing EOLR from these is a cake walk

H rows
U fwd slash
U back slash
L pure
L front comm
L back comm

**semi-commutators**
- these move edges but only to the left/right

S back slash (edges move counterclockwise)
As fwd slash (edges move clockwise)

**move-only algs**
7/42 CMLL (16.6%)
- these are 3-cycles and dont flip any edges
- quite easy to predict how edges will move

L diag
H columns  &
S left bar  &
As right bar
As columns  (
O adj (
O diag (*pure swap)


**3-cycle flip algs**
11/42 CMLL (26.2%)
- the most common type of CMLL
- 3 edges cycle on top and 2 of them flip
- non-cycle edge is often UL, except for T left bar, S, As algs

Pi right bar  !
L inverse   !
T columns					
U rows   “
U back row  “
T left bar  “
T right bar  *”
S checker ~		
S fwd slash  ~	
As checker {
As bwd slash {	


**flip algs**
9/42 CMLL (21.4%)
- these flip 2 edges on the top and dont change D edges
- other edges on top may also move 

H column (**flips 4 edges)
Pi back slash  >
Pi forward slash  >
Pi left bar (*pure flip+swap)
S columns
S right bar (*edges dont move)		
As left bar (*edges dont move)		
T rows %
L mirror  %

.

**D-algs** 
7/42 CMLL (16.6%)
- these flip 2 edges and can change DF
- ugliest to predict

H row  #
Pi columns  *#
Pi checker
U front row 
U checker  ^
T back row  *^
T front row (**changes DB)

.

## Probability of each EO after CMLL

**3/1**: 25%
- avg moves ~5?
**1/1**: 25%
- avg moves ~7.5
**2a/0**: 12.5%
- avg moves ~7.8
**2a/2**: 12.5%
- avg moves ~6.1
**2o/0**: 6.2%
- avg moves ~7.8
**2o/2**: 6.2%
- avg moves ~8.3
**0/0**: 3.1%
- avg moves ~3.5 ?
**4/0**: 3.1%
- avg moves ~8.2
**0/2**: 3.1%
- avg moves ~7.3
**4/2**: 3.1%
- avg moves ~10.2

3/1 and 1/1 are by far the most common

average move counts for each EO aren’t perfect
- they may not be fully accounting for AUF

best to worst eo in my opinion based on execution/move count:
0/0
3/1
2a/2
0/2
1/1
2a/0
2o/0
2o/2
4/2

## D edge recognition for all non D-algs
- With commutators it is easy to recognize the EO immediately
- Useful for all non-commutator, non D-algs: so 27/42 CMLL (64.3%)

**The amount of bad edges on the cube always adds up to an even number.**

If you see an **odd number** of bad edges on top (1 or 3), then there ~must~ ~be only one flipped~ on the D layer. 
- the EO after the CMLL must be 3/1 or 1/1 (50%)
- This is fast to recognize

If you see any **even number** of bad edges on top (0, 2, or 4), then ~DB will be the same as DF~
- DF solved means DB solved (both solved), therefore it is 2a/0, 2o/0, 0/0, or 4/0  (25%)
- DF flipped means DB flipped (both flipped), therefore it is 2a/2, 2o/2, 0/2, or 4/2  (25%)
 
.

### For all of the below recognition:

the letters and arrows designate the order in which to optimally recognize the EO
-> means the edge moves
*-> means the edge flips and moves

.

## Recognition for move-only cases
7/42 CMLL (16.7%)
- 6 of these cases are 3-cycles

Method for move-only 3-cycle cases: 
Count bad edges to recognize D (0, 1, or 2)
Look at the **NC edge** and track **one cycle edge** to recognize the EO

**NC edge** = the non-cycle top edge that ~isnt~ part of the cycle.
.

**For 0 or 4 edges on top** (12.5%): the EO case is already visible
0/0, 0/2, 4/0, 4/2

**For 1 or 3 edges on top** (50%)**:**
1/1, 3/1
- If the NC edge is ~different~ from all the cycle edges, then the EO case is already visible
- Otherwise, track the cycle edge that is ~different~ from all other edges to recognize the EO case

**For 2 edges on top** (37.5%)**:**
2a/0, 2a/2, 2o/0, 2o/2
- Track the cycle edge that is the ~same~ as the NC edge to recognize the EO case
.

**H columns  &**
NC is UF
- R -> B -> L ->

**S left bar  &**
NC is UF
- R -> B -> L ->

**O adj (**
NC is UF
- L -> B -> R ->

**As columns  (**
Nc is UF
- L -> B -> R ->


**As right bar**
NC is UB
- R -> F -> L ->

**L diag**
NC is UL
- B -> R -> F ->


***Special note for O diag (pure swap):***
UL <—> UB
NC are UF and UR

**For 0, 1, 3, 4 edges on top** (62.5%): the EO case is already visible

**For 2 edges on top** (37.5%)**:**

~2o always becomes 2a~ (18.7%)
- 2o UF/UB becomes 2a UF/UL
- 2o UL/UR becomes 2a UB/UR

If 2a bad edges are UB/UL or UF/UR (9.3%): the EO case is already visible 
- Otherwise, 2a becomes 2o (9.3%)
  - 2a UF/UL becomes 2o UF/UB
  - 2a UB/UR becomes 2o UL/UR

For fast lookahead: 
always orient 2o as UF/UB, do algorithm, then do U to setup as 2a UB/UL
always orient 2a as UB/UL to setup as 2a UB/UL
.
## Recognition for 3-cycle flip cases
11/42 CMLL (26.2%)

**NC edge** = the non-cycle top edge that ~isnt~ part of the cycle.
- T right bar: it is UR
- S/As algs: it is UB
- all six other algs: it is UL


Method:
- Recognize DF and DB
- **look at NC** and track **2 of the cycle edges** to recognize the EO
- *always check the cycle edge opposite to NC, then adjacent to NC.* 


**even number of edges on top (0, 2, 4):** (50%)
2a/0, 2a/2, 2o/0, 2o/2, 0/0, 4/0, 0/2, 4/2
 
**if opposite cycle edge is different from NC, 2a**  (12.5%)
**if opposite and adjacent are different, 2o** (12.5%)
**If 3 edges flipped, 4** (6.2%)
**If 3 edges solved, 0** (6.2%)

**odd number of edges on top (1, 3):** (50%) 
1/1, 3/1

**If at least 2 edges flipped, 3/1** (25%)
**If at least 2 edges solved, 1/1**  (25%)

.

**Pi right bar  !**        
- NC is UL
- B -> R *-> F *->
- move flip flip

**L inverse   !**   
- NC is UL
- B -> R *-> F *->
- move flip flip

**T columns**	
- NC is UL
- F -> R *-> B *->
- move flip flip

**U rows   “**
- NC is UL
- F *-> R -> B *->
- flip move flip

**U back row  “**            
- NC is UL
- F *-> R -> B *->
- flip move flip

**T left bar  “**        
- NC is UL
- F *-> R -> B *->            
- flip move flip

**T right bar**  *”      
- NC is UR
- F *-> L -> B *->
- flip move flip

**S checker ~**		  
- NC is UB
- R *-> F *-> L ->
- flip flip move

**S fwd slash ~**		
- NC is UB
- R *-> F *-> L ->
- flip flip move

**As checker  {**
- NC is UF
- L *-> B *-> R ->
- flip flip move

**As bwd slash {**	  
- NC is UF
- L *-> B *-> R ->
- flip flip move

.

## Recognition for flip cases
9/42 CMLL (21.4%)
idk if i can do anything better for these

**H column**
UF and UR flip+swap, UB and UL flip+swap

1 <—> 3
2a UF/UR <—> 2a UB/UL
2a UF/UL <—> 2a UB/UR
2o UF/UB <—> 2o UL/UR
0 <—> 4


**Pi left bar**
UL and UR flip+swap

1 UL <—> 1 UR
3 facing L <—> 3 facing R
1 UF <—> 3 facing F
1 UB <—> 3 facing B
2a UF/UL <—> 2a UF/UR
2a UB/UL <—> 2a UB/UR
0 <—> 2o UL/UR 
4 <—> 2o UF/UB


**Pi back slash and Pi forward slash**
UB and UL swap, UF and UR flip+swap

1 UF and 1 UR stay
3 facing B and 3 facing L stay
1 UB <—> 3 facing F
1 UL <—> 3 facing R
2o UF/UB <—> 2a UF/UL
2o UL/UR <—> 2a UB/UR
0 <—> 2a UF/UR
4 <—> 2a UB/UL


**S columns**
UL and UR swap, UF and UB flip+swap

3 facing F <—> 3 facing B
1 UF <—> 1 UB
1 UL <—> 3 facing R
1 UR  <—> 3 facing L
0 <—> 2o UF/UB
4 <—> 2o UL/UR
2a UF/UL <—> 2a UF/UR
2a UB/UL <—> 2a UB/UR

**S right bar**
UF and UL stay, UB and UR flip in place

3 facing F <—>  3 facing L
1 UR <—> 1 UB
1 UF <—> 3 facing R
1 UL <—> 3 facing B
2o UF/UB <—> 2a UF/UR
2o UL/UR <—> 2a UB/UL
0 <—> 2a UB/UR
4 <—> 2a UF/UL

**As left bar**
UB and UR stay, UF and UL flip in place (opposite of S right bar)

3 facing B <—>  3 facing R
1 UL <—> 1 UF
1 UB <—> 3 facing L
1 UR <—> 3 facing F
2o UL/UR <—> 2a UF/UR
2o UF/UB <—> 2a UB/UL
0 <—> 2a UF/UL
4 <—> 2a UB/UR

**T rows and L mirror**
UB -> UL -> UR *-> UF *->
- move move flip

3 facing B stays
1 UF stays
1 UL <—> 3 facing R
3 facing L —> 3 facing F —> 1 UR —> 1 UB —>
2o UF/UB —> 2a UF/UL —> 2a UF/UR —> 0 —>
2o UL/UR —> 2a UB/UR —> 2a UB/UL —> 4 —>
.
## Recognition for D cases
7/42 CMLL (16.6%)

*Method* for DF algs:
Count all bad edges to determine whether DB is flipped or solved.
Determine whether DF will flip or not (from the edge before it)
Look at 3 edges and determine the EO


H row, Pi checker, U checker, U front row
edge ~flipping~ into DF and DF are different: 
- DF/DB stays the same 
- the amount of bad edges on top can +- 2 or stay same

if they are same:
DF flipped <—> DF solved

Pi columns, T back row
edge ~moving~ into DF and DF are same: 
- DF/DB stays the same

If they are different:
DF flipped <—> DF solved



**DF flip guide:**
- numbers indicate how many bad edges on D

DFf/DBf (2) becomes DFs/DBf (1)
DFf/DBs (1) becomes DFs/DBs (0)
 DFs/DBf (1) becomes DFf/DBf (2)
DFs/DBs (0) becomes DFf/DBs (1)

solved DF becomes +1 D 
flipped DF becomes -1 D
- distinguish between DFf/DBs (becomes solved) and DFs/DBf (becomes flipped)
- if its 0 or 2 before, D bad edge always becomes 1


**For every D case, If there will be only 1 bad edge on D:**
- **If at least 2 U edges flipped, 3/1** 
- **If at least 2 U edges solved, 1/1**


**H row  #**
UF *-> DF -> UR -> UB *-> 
NC is UL

Recognize DF with UF*
Recognize from DF, UR, UL

0 or 2 bad on D:
- DFf -> 
- URf ->
- ULf -> 
- DFf/URf ->
- URf/ULf ->
- DFf/ULf ->
- All 3 cycle edges solved: 
- All 3 cycle edges flipped:

**Pi checker**
UR *-> DF -> UB *-> UF ->
NC is UL

Recognize DF with UR*
Recognize from DF, UB, UL

0 or 2 bad on D:
- DFf ->
- UBf ->
- ULf -> 
- DFf/UBf ->
- UBf/ULf ->
- DFf/ULf ->
- All 3 cycle edges solved: 
- All 3 cycle edges flipped:

**U checker  ^**
UL *-> DF -> UR -> UF *->
NC is UB

Recognize DF with UL*
Recognize from DF, UR, UB

0 or 2 bad on D:
- DFf -> 2o UL/UR
- URf -> 2a UF/UL
- UBf -> 2a UB/UL
- DFf/URf -> 2a UF/UR
- URf/UBf -> 2o UF/UB
- DFf/UBf -> 2a UB/UR
- All 3 cycle edges solved: 0
- All 3 cycle edges flipped: 4

**Pi columns**  **#*
UR -> DF *-> UF *-> UB ->  (opposite of H row)
NC is UL

Recognize DF with UR
Recognize from DF*, UF*, UL

0 or 2 bad on D:
- DFf ->
- UFf ->
- ULf -> 
- DFf/UFf ->
- UFf/ULf ->
- DFf/ULf ->
- All 3 cycle edges solved: 
- All 3 cycle edges flipped:

**T back row** *^
UR -> DF *-> UL *-> UF -> (opposite of U checker)
NC is UB

Recognize DF with UR
Recognize from DF*, UL*, UB

0 or 2 bad on D:
- DFf ->
- ULf ->
- UBf -> 
- DFf/ULf ->
- ULf/UBf ->
- DFf/UBf ->
- All 3 cycle edges solved: 
- All 3 cycle edges flipped:


***U front row*** 
UF *-> DF *-> UR -> UB -> UL -> 

Recognize DF with UF*
Then recognize from UR, UB, UL

0 or 2 bad on D:
- URf -> 2a UB/UR
- UBf -> 2o UL/UR
- ULf -> 2a UF/UR
- UBf/URf -> 2a UB/UL
- ULf/UBf -> 2a UF/UL
- ULf/URf -> 2o UF/UB
- All 3 cycle edges solved:
- All 3 cycle edges flipped: 


***T front row*** (***changes DB)***
UL *-> DB *-> UR ->
UF <—> UB

special case

Recognize DB: ULf becomes DB solved, and ULs becomes DB flipped
DF is easy to recognize

Recognize from UF, UB, UR

0 or 2 bad on D:
- UFf -> 2a UB/UR
- UBf -> 2a UF/UR
- URf -> 2o UL/UR
- UFf/UBf -> 2o UF/UB
- UBf/URf -> 2a UF/UL
- UFf/URf -> 2a UB/UL
- All 3 cycle edges solved: 0
- All 3 cycle edges flipped: 4


.

## Advanced Premoves

The idea is to do an M move before the CMLL to setup into 0/0 (the best EO), or avoid 4/2 (the worst EO)
- Premoves only work for CMLL algs that flip pieces

M moves only influence the middle 4 edges

premove options that are viable:

**M2**: swaps all M edges diagonally before the alg
**U2 M2 U2**: swaps all M edges top to bottom before the alg

maybe?
**M2 U2 M2 U2**: swaps all M edges back to front before the alg

idk:
M’ (M): hard to see since it changes for every case
M (M’) hard to see since it changes for every case
U2 M’ U2 : even worse
U2 M U2 : even worse


on flip algorithms, premoves will help always avoid a 6-flip and increase the chance of getting 0/0


6-flip alg: 
M U’ M U2 M U’ M’ U’ M U’ M

.

**3-cycle flip algs**
11/42 CMLL (26.2%)

.
**Pi right bar  ! , L inverse !, S checker ~ , S fwd slash  ~**	

2a/0 UF/UR makes 0/0
- **M2** from 1/1 UR/DB
- **U2 M2 U2** from 1/1 UR/DF
- **M2 U2 M2 U2** from 2a/0 UB/UR
- M (M’) from 1/1 UB/DB
- M’ (M') from 1/1 UF/DF
- For S algs: M’ (M) from 0/0

2a/2 UB/UL makes 4/2
- M2 avoid becomes 3/1 facing F/DF
- For S algs: M2 avoid becomes 3/1 facing R/DF

.

**T columns**	

2a/0 UB/UR makes 0/0
- **M2** from 1/1 UR/DF
- **U2 M2 U2** from 1/1 UR/DB
- **M2 U2 M2 U2** from 2a/0 UF/UR
- M (M’) from 1/1 UB/DB
- M’ (M') from 1/1 UF/DF 

 2a/2 UF/UL makes 4/2
- M2 avoid becomes 3/1 facing F/DB
.

**U rows   “   , U back row  “ , T left bar  “**

2o/0 UF/UB makes 0/0
- **M2** from 0/2
- M (M’) from 1/1 UR/DB
- M’ (M') from 2a/0 UF/UR

2o/2 UL/UR makes 4/2
- M2 avoid becomes 2a/0 UB/UL

.
**T right bar**  *”
     
2o/0 UF/UB makes 0/0
- **M2** from 0/2
- M (M’) from 1/1 UL/DB
- M’ (M') from 2a/0 UF/UL

2o/2 UL/UR makes 4/2
- M2 avoid becomes 2a/0 UB/UR
.

**As checker {, As bwd slash {**	

2a/0 UF/UL makes 0/0
- **M2** from 1/1 UL/DB
- **U2 M2 U2** from 1/1 UL/DF
- **M2 U2 M2 U2** from 2a/0 UB/UL
- M’ (M') from 0/0

2o/2 UB/UL makes 4/2
- M2 avoid becomes 3/1 facing R/DF

.

**flip algs**
9/42 CMLL (21.4%)

.
**H column (flips 4 edges)**

4/0 makes 0/0
- **M2** from 
- **U2 M2 U2** from 
- **M2 U2 M2 U2** from
- M (M') from
- M’ (M') from

0/2 makes 4/2
- M2 avoid becomes 2o/0 UF/UB

.

**Pi back slash  >**

**Pi forward slash  >**

**Pi left bar (pure flip+swap)**

**S columns**

**S right bar (edges dont move)**
	
**As left bar (edges dont move)**
	
**T rows %**

**L mirror  %**



**D-algs** 
7/42 CMLL (16.6%)

**H row  #**

**Pi columns  .#**

**Pi checker**

**U front row**

**U checker  ^**

**T back row  .^**

**T front row (changes DB)**
