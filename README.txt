DAM-BREAK-WITH-OBSTACLE — GRID CONVERGENCE STUDY (NHC Project 2)
================================================================

base/                 validated single-mesh case (interFoam, K&O geometry)
meshes/               three blockMeshDict resolutions + generator
  gen_mesh.py           regenerate the variants / change cell counts
  blockMeshDict.coarse  ~6.1k cells
  blockMeshDict.medium  ~13.6k cells   (matches base/)
  blockMeshDict.fine    ~30.7k cells
runConvergence.sh     builds study_{coarse,medium,fine}, runs each, then plots
plotConvergence.py     front overlay + peak Fx/P vs cell size + %-change table

USAGE
-----
  ./runConvergence.sh          # ~a few minutes total, serial
  # outputs: front_overlay.png, convergence.png, and a console table

Refinement ratio is ~1.5 in linear cell size between levels. Report the
medium->fine percentage change as your convergence figure (Project 1 reported
0.4%). If medium->fine is not yet small enough, refine once more in gen_mesh.py.

Note: this study is laminar (matches the K&O validation chain). The reference
CSVs in base/reference/ still need digitized experimental points before the
validation overlay is complete.
