#!/usr/bin/env python3
"""Generate coarse/medium/fine blockMeshDict variants for the K&O dam break.

Cell counts share edges consistently across the 5 blocks:
  xL  : x-left  blocks B0,B2     xR : x-right blocks B1,B4
  yLo : y-lower blocks B0,B1     yUp: y-upper blocks B2,B3,B4
  xG  : x-gap   block  B3 (above the obstacle)
Refinement ratio ~1.5 in linear cell size between levels.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

LEVELS = {
    #          xL  xR  yLo  yUp  xG
    "coarse": (39, 36,  7,  71, 3),
    "medium": (58, 54, 10, 107, 5),
    "fine":   (87, 81, 15, 160, 8),
    "veryfine": (131, 122, 23, 240, 12),
}

TEMPLATE = """/*--------------------------------*- C++ -*----------------------------------*\\
|  OpenFOAM v2512 - K&O dam break - mesh level: {level}                        |
\\*---------------------------------------------------------------------------*/
FoamFile
{{
    version     2.0;
    format      ascii;
    class       dictionary;
    object      blockMeshDict;
}}
// * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * //

scale   0.146;

vertices
(
    (0 0 0) (2 0 0) (2.16438 0 0) (4 0 0)
    (0 0.32876 0) (2 0.32876 0) (2.16438 0.32876 0) (4 0.32876 0)
    (0 4 0) (2 4 0) (2.16438 4 0) (4 4 0)
    (0 0 0.1) (2 0 0.1) (2.16438 0 0.1) (4 0 0.1)
    (0 0.32876 0.1) (2 0.32876 0.1) (2.16438 0.32876 0.1) (4 0.32876 0.1)
    (0 4 0.1) (2 4 0.1) (2.16438 4 0.1) (4 4 0.1)
);

blocks
(
    hex (0 1 5 4 12 13 17 16)   ({xL} {yLo} 1) simpleGrading (1 1 1)
    hex (2 3 7 6 14 15 19 18)   ({xR} {yLo} 1) simpleGrading (1 1 1)
    hex (4 5 9 8 16 17 21 20)   ({xL} {yUp} 1) simpleGrading (1 1 1)
    hex (5 6 10 9 17 18 22 21)  ({xG} {yUp} 1) simpleGrading (1 1 1)
    hex (6 7 11 10 18 19 23 22) ({xR} {yUp} 1) simpleGrading (1 1 1)
);

edges ();

boundary
(
    leftWall  {{ type wall; faces ( (0 12 16 4) (4 16 20 8) ); }}
    rightWall {{ type wall; faces ( (7 19 15 3) (11 23 19 7) ); }}
    lowerWall {{ type wall; faces ( (0 1 13 12) (2 3 15 14) ); }}
    obstacle  {{ type wall; faces ( (1 5 17 13) (5 6 18 17) (2 14 18 6) ); }}
    atmosphere {{ type patch; faces ( (8 20 21 9) (9 21 22 10) (10 22 23 11) ); }}
);

mergePatchPairs ();

// ************************************************************************* //
"""

for level, (xL, xR, yLo, yUp, xG) in LEVELS.items():
    out = os.path.join(HERE, f"blockMeshDict.{level}")
    with open(out, "w") as f:
        f.write(TEMPLATE.format(level=level, xL=xL, xR=xR, yLo=yLo, yUp=yUp, xG=xG))
    ncells = (xL*yLo) + (xR*yLo) + (xL*yUp) + (xG*yUp) + (xR*yUp)
    print(f"{level:7s}: ~{ncells:6d} cells -> {os.path.basename(out)}")
