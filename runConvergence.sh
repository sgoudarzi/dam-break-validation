#!/bin/sh
cd "${0%/*}" || exit
. ${WM_PROJECT_DIR:?}/bin/tools/RunFunctions

# Build + run coarse, medium, fine in turn. Each is a full copy of base/
# with its blockMeshDict swapped in. Serial; fine takes a few minutes.
for LEVEL in coarse medium fine veryfine
do
    CASE="study_${LEVEL}"
    echo "=================  ${LEVEL}  ================="
    rm -rf "${CASE}"
    cp -r base "${CASE}"
    cp "meshes/blockMeshDict.${LEVEL}" "${CASE}/system/blockMeshDict"
    (
        cd "${CASE}" || exit
        runApplication blockMesh
        runApplication checkMesh
        restore0Dir
        runApplication setFields
        runApplication interFoam
    )
done

echo "=================  convergence  ================="
python3 plotConvergence.py
