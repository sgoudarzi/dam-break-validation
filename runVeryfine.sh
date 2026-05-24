#!/bin/sh
# Runs ONLY study_veryfine (parallel, 16 procs) then re-plots all levels.
# Reuses existing study_coarse/medium/fine - does not touch them.
cd "${0%/*}" || exit
. ${WM_PROJECT_DIR:?}/bin/tools/RunFunctions

LEVEL=veryfine
CASE="study_${LEVEL}"
echo "=================  ${LEVEL}  (parallel)  ================="
rm -rf "${CASE}"
cp -r base "${CASE}"
cp "meshes/blockMeshDict.${LEVEL}" "${CASE}/system/blockMeshDict"
(
    cd "${CASE}" || exit
    runApplication blockMesh
    runApplication checkMesh
    restore0Dir
    runApplication setFields
    runApplication decomposePar
    runParallel interFoam
    runApplication reconstructPar
)

echo "=================  convergence (4 levels)  ================="
python3 plotConvergence.py
