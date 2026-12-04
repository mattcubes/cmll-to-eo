# Advanced Premoves

The idea is to do an M move before the CMLL to setup into 0/0 (the best EO), or avoid 4/2 (the worst EO)
- Premoves will help always avoid a 6-flip and increase the chances of getting 0/0.
- Premoves only work for CMLL algs that are not pure.
- M moves only influence the middle 4 edges. Premoves need U2 twice so that the CMLL doesn't change.

regular premove options:
--
- after the CMLL is executed, want to setup 0/0 or avoid 4/2.
- these premoves don't do anything on cycle algorithms.

**M2**: before the alg: swaps all M edges diagonally 

**U2 M2 U2**: before the alg: swaps all M edges top to bottom 

**M2 U2 M2 U2**: before the alg: swaps all M edges back to front 

MC premove options:
--
- the parathenses indicates fixing the M slice after the CMLL is executed with the premove.
- on cycle algorithms these can setup 0/0 and avoid 4/2.
- to force 0/0, after the premove and CMLL is executed there needs to be a 2o/2 UF/UB. An M slice fix will turn this into 0/0.

**M’ (M')**: before the alg: every M edge flips, cycles clockwise around the cube

**M (M’)**: before the alg: every M edge flips, cycles counterclockwise around the cube

**U2 M’ U2 (M')**: before the alg: every M edge flips, DF->UB->UF->DB

**U2 M U2 (M')**: before the alg: every M edge flips, UF->UB->DF->DB


6-flip alg for testing: 
M' U' M' U2 M' U' M U' M' U' M'

format:
- **M2** from 
- **U2 M2 U2** from 
- **M2 U2 M2 U2** from
- **M’ (M')** from 
- **M (M’)** from 
- **U2 M’ U2 (M')**:
- **U2 M U2 (M')**:

 makes 4/2
- avoid becomes 
.

**cycle algs**
--
7/42 CMLL (16.6%)

**L diag**

**H columns  &**, **S left bar  &**

**As right bar**

**As columns  (**, **O adj (**

**O diag (pure swap)**

**3-cycle flip algs**
--
11/42 CMLL (26.2%)


**Pi right bar**  ! , **L inverse** !, **S checker** ~ , **S fwd slash** ~

2a/0 UF/UR makes 0/0
- **M2** from 1/1 UR/DB
- **U2 M2 U2** from 1/1 UR/DF
- **M2 U2 M2 U2** from 2a/0 UB/UR
- M’ (M') from 1/1 UF/DF
- M (M’) from 1/1 UB/DB
- For S algs: M’ (M) from 0/0

2a/2 UB/UL makes 4/2
- **M2** avoid becomes 3/1 facing F/DF
- For S algs: **M2** avoid becomes 3/1 facing R/DF

.

**T columns**	

2a/0 UB/UR makes 0/0
- **M2** from 1/1 UR/DF
- **U2 M2 U2** from 1/1 UR/DB
- **M2 U2 M2 U2** from 2a/0 UF/UR
- M’ (M') from 1/1 UF/DF 
- M (M’) from 1/1 UB/DB

 2a/2 UF/UL makes 4/2
- **M2** avoid becomes 3/1 facing F/DB

**U rows   “   , U back row  “ , T left bar  “**

2o/0 UF/UB makes 0/0
- **M2** from 0/2
- M’ (M') from 2a/0 UF/UR
- M (M’) from 1/1 UR/DB

2o/2 UL/UR makes 4/2
- **M2** avoid becomes 2a/0 UB/UL

.
**T right bar**  *”
     
2o/0 UF/UB makes 0/0
- **M2** from 0/2
- M’ (M') from 2a/0 UF/UL
- M (M’) from 1/1 UL/DB

2o/2 UL/UR makes 4/2
- **M2** avoid becomes 2a/0 UB/UR
.

**As checker {, As bwd slash {**	

2a/0 UF/UL makes 0/0
- **M2** from 1/1 UL/DB
- **U2 M2 U2** from 1/1 UL/DF
- **M2 U2 M2 U2** from 2a/0 UB/UL
- M’ (M') from 0/0

2o/2 UB/UL makes 4/2
- **M2** avoid becomes 3/1 facing R/DF

.

**flip algs**
--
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
- **M2** avoid becomes 2o/0 UF/UB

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
--
7/42 CMLL (16.6%)

**H row  #**

**Pi columns  .#**

**Pi checker**

**U front row**

**U checker  ^**

**T back row  .^**

**T front row (changes DB)**
