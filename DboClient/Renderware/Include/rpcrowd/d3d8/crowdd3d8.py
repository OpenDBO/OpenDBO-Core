# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpcrowd/d3d8/crowdd3d8.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpcrowd/d3d8/crowdd3d8.c` (784 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# crowdd3d8.c
#
# D3D8 implementation of RpCrowd
#
# Uses the static billboard system (see crowdstatic.c|h).

import d3d8  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpcrowd import *  # noqa: F403 (it is fine)
from crowdcommon import *  # noqa: F403 (it is fine)
from crowdstaticbb import *  # noqa: F403 (it is fine)

#
# Defines

#
# NUMMATPERSEQ is the number of points in a sequence of an
# RpCrowdAnimation which are simultaneously referenced by materials
# of the crowd. This should be <= rpCROWDANIMATIONMAXSTEPS. Large
# numbers give a crowd more randomness, whereas smaller numbers might
# be more efficient.
NUMMATPERSEQ = rpCROWDANIMATIONMAXSTEPS
NUMCROWDMATERIALS = (rpCROWDANIMATIONNUMSEQ * NUMMATPERSEQ)

#
# Types
@dataclass  # was a struct
class _rpD3D8CrowdStaticBB:
    self.atomic: "RpAtomic" = None
    self.splitTextures: "RpCrowdTexture" = None
    /* Array of Arrays of texture pointers. */
    self.materials: "RpMaterial" = None
    /* Crowd Materials */
    self.numMatPerSeq: "RwUInt32" = None
    self.boundingBox: "RwBBox" = None
rpD3D8CrowdStaticBB = struct _rpD3D8CrowdStaticBB

@dataclass  # was a struct
class _InstancedRow:
    self.mesh: "RxD3D8InstanceData" = None
    self.row: "RwUInt32" = None


#
# Global variables

# RpCrowd device extension data
_rpCrowdDeviceDataSize = len(rpD3D8CrowdStaticBB)

#
# Local variables
InstancedRowsToRender = [None] * NUMCROWDMATERIALS  # was InstancedRow[NUMCROWDMATERIALS]
NumRows: "RwUInt32" = None

CurrentCrowd = None

#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Internal Functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# D3D8SortTriangles
#
# Purpose:   Sort the triangles indices.
#
# On entry:  indices     - Pointer to an array of indices
# numIndices  - Number of indices
int: "static" = None
def D3D8SortTriangles(pA, pB):
    pTA = pA
    pTB = pB

    sortedIndexA = [None] * 3  # was RwInt32[3]
    sortedIndexB = [None] * 3  # was RwInt32[3]
    temp: "RwInt32" = None


    RWFUNCTION( RWSTRING( "D3D8SortTriangles" ) )

    sortedIndexA[0] = pTA[0]
    sortedIndexA[1] = pTA[1]
    sortedIndexA[2] = pTA[2]

    if sortedIndexA[0] > sortedIndexA[1]:
        temp = sortedIndexA[0]
        sortedIndexA[0] = sortedIndexA[1]
        sortedIndexA[1] = temp

    if sortedIndexA[1] > sortedIndexA[2]:
        temp = sortedIndexA[1]
        sortedIndexA[1] = sortedIndexA[2]
        sortedIndexA[2] = temp

        if sortedIndexA[0] > sortedIndexA[1]:
            temp = sortedIndexA[0]
            sortedIndexA[0] = sortedIndexA[1]
            sortedIndexA[1] = temp

    sortedIndexB[0] = pTB[0]
    sortedIndexB[1] = pTB[1]
    sortedIndexB[2] = pTB[2]

    if sortedIndexB[0] > sortedIndexB[1]:
        temp = sortedIndexB[0]
        sortedIndexB[0] = sortedIndexB[1]
        sortedIndexB[1] = temp

    if sortedIndexB[1] > sortedIndexB[2]:
        temp = sortedIndexB[1]
        sortedIndexB[1] = sortedIndexB[2]
        sortedIndexB[2] = temp

        if sortedIndexB[0] > sortedIndexB[1]:
            temp = sortedIndexB[0]
            sortedIndexB[0] = sortedIndexB[1]
            sortedIndexB[1] = temp

    if sortedIndexA[0] == sortedIndexB[0]:
        if sortedIndexA[1] == sortedIndexB[1]:
            RWRETURN( sortedIndexA[2] - sortedIndexB[2] )

        RWRETURN( sortedIndexA[1] - sortedIndexB[1] )

    RWRETURN( sortedIndexA[0] - sortedIndexB[0] )

#
# D3D8CrowdFrustumTestBBox
RwFrustumTestResult: "static" = None
def D3D8CrowdFrustumTestBBox(camera, boundingBox):
    vect: "RwV3d" = None
    frustumPlane: "RwFrustumPlane" = None
    numPlanes: "RwInt32" = None
    testResult: "RwFrustumTestResult" = None
    distance: "RwReal" = None

    RWFUNCTION(RWSTRING("D3D8CrowdFrustumTestBBox"))

    vect = (boundingBox)
    frustumPlane = camera.frustumPlanes
    numPlanes = 6

    testResult = rwSPHEREINSIDE

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        # Check against plane
        distance = vect[1 - frustumPlane.closestX].x *
        frustumPlane.plane.normal.x +
        vect[1 - frustumPlane.closestY].y *
        frustumPlane.plane.normal.y +
        vect[1 - frustumPlane.closestZ].z *
        frustumPlane.plane.normal.z

        if distance > frustumPlane.plane.distance:
            distance = vect[frustumPlane.closestX].x *
            frustumPlane.plane.normal.x +
            vect[frustumPlane.closestY].y *
            frustumPlane.plane.normal.y +
            vect[frustumPlane.closestZ].z *
            frustumPlane.plane.normal.z

            if distance < frustumPlane.plane.distance:
                testResult = rwSPHEREBOUNDARY
            else:
                testResult = rwSPHEREOUTSIDE

                break

        # Next plane
        frustumPlane += 1
    while numPlanes -= 1:

        # Inside all the planes
        RWRETURN(testResult)

#
# D3D8InstancedDataMatSortCB
int: "static" = None
def D3D8InstancedDataMatSortCB(data1, data2):
    elem1: "InstancedRow" = None
    elem2: "InstancedRow" = None
    value: "int" = None

    RWFUNCTION(RWSTRING("D3D8InstancedDataMatSortCB"))

    elem1 = data1
    elem2 = data2

    # Sort by texture
    value = ( (elem1.row) - (elem2.row) )

    if not value:
        # Sort by vertex buffer
        value = ( (elem1.mesh.vertexBuffer) - (elem2.mesh.vertexBuffer) )

        if not value:
            # Sort by vertex buffer position
            value = ( (elem1.mesh.baseIndex) - (elem2.mesh.baseIndex) )

    RWRETURN(value)

#
# D3D8CrowdRenderCallback
void
def D3D8CrowdRenderCallback(repEntry, object, type, flags):
    static D3DMATRIX texMat =
        1.0, 0.0, 0.0, 0.0,
        0.0, 1.0, 0.0, 0.0,
        0.0, 0.0, 1.0, 0.0,
        0.0, 0.0, 0.0, 1.0

    cam: "RwCamera" = None
    testResult: "RwFrustumTestResult" = None
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    instancedData: "RxD3D8InstanceData" = None
    numMeshes: "RwInt32" = None
    vertexAlphaBlend: "RwBool" = None
    oldAlphaRef: "RwUInt32" = None
    lastVertexBuffer: "void" = None
    lastRow: "RwUInt32" = None
    invNumRows: "RwReal" = None
    n: "RwInt32" = None

    RWFUNCTION(RWSTRING("D3D8CrowdRenderCallback"))

    # Enable clipping if needed
    cam = RwCameraGetCurrentCamera()
    RWASSERT(cam)

    testResult = D3D8CrowdFrustumTestBBox(cam, &(CurrentCrowd.boundingBox))

    if testResult == rwSPHEREINSIDE:
        RwD3D8SetRenderState(D3DRS_CLIPPING, False)
    elif testResult == rwSPHEREBOUNDARY:
        RwD3D8SetRenderState(D3DRS_CLIPPING, True)
    else:
        RWRETURNVOID()

    # Get vertex alpha Blend state
    RwD3D8GetRenderState(D3DRS_ALPHABLENDENABLE, vertexAlphaBlend)

    # let's pretend to be a PS2
    RwD3D8GetRenderState(D3DRS_ALPHAREF, oldAlphaRef)
    RwD3D8SetRenderState(D3DRS_ALPHAREF, 128)

    # Set Last to force the call
    lastVertexBuffer = (void *)0xffffffff
    lastRow = 0xffffffff

    # Get the instanced data
    resEntryHeader = (repEntry + 1)
    instancedData = (resEntryHeader + 1)

    #
    # Data shared between meshes

    #
    # Set the Default Pixel shader
    RwD3D8SetPixelShader(0)

    #
    # Vertex shader
    RwD3D8SetVertexShader(instancedData.vertexShader)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes

    #
    # Prepare render information
    for n in range(0, numMeshes):
        InstancedRowsToRender[n].mesh = instancedData + n

    invNumRows = ((RwReal)1.) / (NumRows)

    #
    # Sort by texture
    qsort(InstancedRowsToRender, numMeshes, len(InstancedRow), D3D8InstancedDataMatSortCB)

    #
    # Render
    RwD3D8SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)

    for n in range(0, numMeshes):
        instancedData = InstancedRowsToRender[n].mesh

        if n == 0:
            # Set the texture
            RwD3D8SetTexture(instancedData.material.texture, 0)

            # Disable blending, it's set because the texture has an alpha channel
            RwD3D8SetRenderState(D3DRS_ALPHABLENDENABLE, False)

        # Set vertex alpha blend
        if instancedData.vertexAlpha:
            if not vertexAlphaBlend:
                vertexAlphaBlend = True

                # We need to force it again
                RwD3D8SetRenderState(D3DRS_ALPHABLENDENABLE, True)
                RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)

                RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
                RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)
        else:
            if vertexAlphaBlend:
                vertexAlphaBlend = False

                # Disable blending, it's set because the texture has an alpha channel
                RwD3D8SetRenderState(D3DRS_ALPHABLENDENABLE, False)
                RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)

        if lastRow != InstancedRowsToRender[n].row:
            texMat._22 = invNumRows
            texMat._32 = (InstancedRowsToRender[n].row) * invNumRows

            RwD3D8SetTransform(D3DTS_TEXTURE0, texMat)

            lastRow = InstancedRowsToRender[n].row

        # Set the stream source
        if lastVertexBuffer != instancedData.vertexBuffer:
            RwD3D8SetStreamSource(0, instancedData.vertexBuffer, instancedData.stride)

            lastVertexBuffer = instancedData.vertexBuffer

        # Set the Index buffer
        RwD3D8SetIndices(instancedData.indexBuffer, instancedData.baseIndex)

        # Draw the indexed primitive
        RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)

    RwD3D8SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

    # We need to force it again
    RwD3D8SetRenderState(D3DRS_ALPHABLENDENABLE, True)
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)

    RwD3D8SetRenderState(D3DRS_ALPHAREF, oldAlphaRef)

    RWRETURNVOID()

#
# D3D8CrowdPipeCreate
static RxPipeline *
def D3D8CrowdPipeCreate():
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("D3D8CrowdPipeCreate"))

    pipe = RxPipelineCreate()
    if pipe:
        lpipe: "RxLockedPipe" = None

        lpipe = RxPipelineLock(pipe)
        if None != lpipe:
            instanceNode: "RxNodeDefinition" = None
            node: "RxPipelineNode" = None

            #
            # Get the instance node definition
            instanceNode = RxNodeDefinitionGetD3D8AtomicAllInOne()
            RWASSERT(None != instanceNode)

            #
            # Add the node to the pipeline
            lpipe = RxLockedPipeAddFragment(lpipe, None, instanceNode, None)

            #
            # Unlock the pipeline
            lpipe = RxLockedPipeUnlock(lpipe)

            #
            # Set the pipeline specific data
            node = RxPipelineFindNodeByName(pipe, instanceNode.name, None, None)
            RWASSERT(None != node)

            #
            # Set the MatFX render callback
            RxD3D8AllInOneSetRenderCallBack(node, D3D8CrowdRenderCallback)

            RWRETURN(pipe)

        RxPipelineDestroy(pipe)

    RWRETURN(None)

#
static RpCrowd *
def D3D8StaticBBCreate(crowd, staticBB, numMatPerSeq):
    numMaterials: "RwUInt32" = None
    crowdGeom: "RpGeometry" = None
    RwFrame *frame, *baseFrame
    RwUInt32 numMeshes, n
    mesh: "RpMesh" = None
    boundingBoxPoints = [None] * 8  # was RwV3d[8]

    RWFUNCTION(RWSTRING("D3D8StaticBBCreate"))
    RWASSERT(crowd)

    # Initialize
    staticBB.splitTextures = None
    staticBB.materials = None
    staticBB.atomic = None
    staticBB.numMatPerSeq = numMatPerSeq

    numMaterials = numMatPerSeq * rpCROWDANIMATIONNUMSEQ

    # Create material array for animation cyling
    staticBB.materials = _rpCrowdStaticBBCreateCrowdMaterials(numMaterials)
    if not staticBB.materials:
        _rpCrowdStaticBBDestroy(crowd, staticBB)
        RWRETURN(None)

    # Create the crowd atomic and geometry
    staticBB.atomic = RpAtomicCreate()
    if not staticBB.atomic:
        _rpCrowdStaticBBDestroy(crowd, staticBB)
        RWRETURN(None)

    crowdGeom = _rpCrowdStaticBBCreateCrowdGeometry(crowd)
    if not crowdGeom:
        _rpCrowdStaticBBDestroy(crowd, staticBB)
        RWRETURN(None)

    # Randomly assign materials to the billboards
    _rpCrowdStaticBBAssignCrowdMaterials(staticBB.materials, numMaterials, crowdGeom)

    # Now that materials have been assigned we can unlock
    RpGeometryUnlock(crowdGeom)

    # Sort tri list
    numMeshes = crowdGeom.mesh.numMeshes
    mesh = (crowdGeom.mesh + 1)
    while True:  # was: for(n = 0; n < numMeshes; n++, mesh++)  TODO(snake): figure out what this loop does
        qsort(mesh.indices, (mesh.numIndices / 3), (3 * len(RxVertexIndex)), D3D8SortTriangles)

    # New billboard atomic needs its own frame
    frame = RwFrameCreate()
    if not frame:
        RpGeometryDestroy(crowdGeom)
        _rpCrowdStaticBBDestroy(crowd, staticBB)
        RWRETURN(None)

    # Copy the LTM from the base geometry
    RWASSERT(crowd.param.base)
    baseFrame = RpAtomicGetFrame(crowd.param.base)
    if baseFrame:
        *RwFrameGetMatrix(frame) = *RwFrameGetLTM(baseFrame)
    else:
        RwMatrixSetIdentity(RwFrameGetMatrix(frame))

    # Setup atomic
    RwFrameUpdateObjects(frame)
    RpAtomicSetFrame(staticBB.atomic, frame)
    RpAtomicSetGeometry(staticBB.atomic, crowdGeom, 0)
    RpGeometryDestroy(crowdGeom)

    # Calculate bounding box
    CurrentCrowd = staticBB

    RwBBoxCalculate(&(CurrentCrowd.boundingBox), crowdGeom.morphTarget[0].verts, crowdGeom.numVertices)

    for n in range(0, 8):
        boundingBoxPoints[n].x = (n & 1 ? CurrentCrowd.boundingBox.sup.x : CurrentCrowd.boundingBox.inf.x)

        boundingBoxPoints[n].y = (n & 2 ? CurrentCrowd.boundingBox.sup.y : CurrentCrowd.boundingBox.inf.y)

        boundingBoxPoints[n].z = (n & 4 ? CurrentCrowd.boundingBox.sup.z : CurrentCrowd.boundingBox.inf.z)

    RwV3dTransformPoints(boundingBoxPoints, boundingBoxPoints, 8, RwFrameGetLTM(RpAtomicGetFrame(CurrentCrowd.atomic)))

    RwBBoxCalculate(&(CurrentCrowd.boundingBox), boundingBoxPoints, 8)

    RWRETURN(crowd)

#
static RpCrowd *
def D3D8SetTextures(crowd, staticBB):
    mapping: "RwReal" = None
    RwUInt32 cycle, i
    anim: "RpCrowdAnimation" = None

    RWFUNCTION(RWSTRING("D3D8SetTextures"))
    RWASSERT(crowd)
    RWASSERT(staticBB)

    # Get current animation
    RWASSERT(crowd.param.anims)
    RWASSERT(crowd.currAnim < crowd.param.numAnims)

    anim = crowd.param.anims[crowd.currAnim]
    RWASSERT(anim)

    # Get current textures
    RWASSERT(crowd.currTexture < crowd.param.numTextures)

    # Find the cycle number within the animation sequence
    RWASSERT(crowd.currAnimTime >= 0.0)
    RWASSERT(crowd.currAnimTime <= anim.duration)

    cycle = RwInt32FromRealMacro((crowd.currAnimTime / anim.duration) * anim.numSteps)

    # Set current textures on all the materials
    mapping = anim.numSteps / staticBB.numMatPerSeq

    for i in range(0, staticBB.numMatPerSeq):
        RwInt32 step, j

        # Map to frame index in sequences array
        step = RwInt32FromRealMacro(i * mapping) + cycle
        if step >= anim.numSteps:
            step -= anim.numSteps

        # Set material textures for current step of each sequence
        for j in range(0, rpCROWDANIMATIONNUMSEQ):
            RwInt32 iMat, iRow

            iMat = i * rpCROWDANIMATIONNUMSEQ + j
            iRow = anim.sequences[step][j]

            InstancedRowsToRender[iMat].row = iRow

            RpMaterialSetTexture(staticBB.materials[iMat], crowd.param.textures[crowd.currTexture])

    # Set current number of rows
    NumRows = crowd.param.numTexRows

    RWRETURN(crowd)

#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Standard interface functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
RwBool
_rpCrowdDeviceOpen(void)
    engineData = CROWDENGINEGETDATA(RwEngineInstance)

    RWFUNCTION(RWSTRING("_rpCrowdDeviceOpen"))

    engineData.pipe = D3D8CrowdPipeCreate()
    if not engineData.pipe:
        RWRETURN(False)

    RWRETURN(True)

#
RwBool
_rpCrowdDeviceClose(void)
    engineData = CROWDENGINEGETDATA(RwEngineInstance)

    RWFUNCTION(RWSTRING("_rpCrowdDeviceClose"))

    RxPipelineDestroy(engineData.pipe)
    engineData.pipe = None

    RWRETURN(True)

#
RpCrowd *
_rpCrowdDeviceInitCrowd(RpCrowd *crowd)
    staticBB = CROWDGETDEVICEDATA(crowd)

    RWFUNCTION(RWSTRING("_rpCrowdDeviceInitCrowd"))
    RWASSERT(crowd)

    if not D3D8StaticBBCreate(crowd, staticBB, NUMMATPERSEQ):
        RWRETURN(None)

    staticBB.atomic.pipeline = CROWDENGINEGETDATA(RwEngineInstance).pipe
    RWASSERT(staticBB.atomic.pipeline)

    RWRETURN(crowd)

#
RwBool
_rpCrowdDeviceDeInitCrowd(RpCrowd *crowd)
    staticBB = CROWDGETDEVICEDATA(crowd)

    RWFUNCTION(RWSTRING("_rpCrowdDeviceDeInitCrowd"))
    RWASSERT(crowd)

    _rpCrowdStaticBBDestroy(crowd, staticBB)

    RWRETURN(True)

#
RpCrowd *
_rpCrowdDeviceRenderCrowd(RpCrowd *crowd)
    staticBB = CROWDGETDEVICEDATA(crowd)

    RWFUNCTION(RWSTRING("_rpCrowdDeviceRenderCrowd"))
    RWASSERT(crowd)

    CurrentCrowd = staticBB

    D3D8SetTextures(crowd, staticBB)

    # Render the atomic
    RpAtomicRender(staticBB.atomic)

    RWRETURN(crowd)
