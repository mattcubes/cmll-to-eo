# Glossary
This is a glossary of new terms, symbols, and definitions that are used throughout this project. 

algorithm types
--

**Pure**: CMLL algorithms where no edges move.

**Semi-pure**: CMLL algorithms that are effectively pure since they only move all U-edges clockwise/counterclockwise.

**Cycle**: CMLL algorithms that cycle 3 U-edges and don't flip any.

**Cycle-flip**: CMLL algorithms that cycle 3 U-edges on top and flip 2 of them.

**Flip**: CMLL algorithms that flip 2 U-edges on top and don't affect D-edges.

**D-flip**: CMLL algorithms that flip 2 U-edges and affect DF.

Note: a few CMLL algorithms don't fit exactly into these definitions so they are labeled as special cases.

symbols
--

**NC**: non-cycle edge, meaning the U-edge that isn't part of a cycle.

arrows indicate the movement of an edge from one position to another.

for UF -> UR, the edge piece moves from UF on the cube to UR during the CMLL.

- *->: a star in front of the arrow means that the edge moves AND flips during the CMLL.

- <->:the edges at the two positions swap places during the CMLL.

- <-*->: the edges at the two positions swap places and flip during the CMLL.

`#`, `%`, `{` **etc:** These symbols indicate that multiple CMLL algorithms share the same edge movement. 
- A * in front of the symbol means that is a similar variation of another algorithm (either mirrored L/R or opposite movement).
