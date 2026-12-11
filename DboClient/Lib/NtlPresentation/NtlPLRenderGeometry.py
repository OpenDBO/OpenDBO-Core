# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLRenderGeometry.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLRenderGeometry.cpp` (446 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlPLRenderGeometry import *  # noqa: F403 (it is fine)

CONE_NUM_VERTICES = (10)
SPHERE_NUM_VERTICES = (32)
ARROW_NUM_VERTICES = (20)
ARROW_CYLINDER_DIAMETER = (1.5)
ARROW_CYLINDER_LENGTH = (5.0)
ARROW_CONE_SIZE = (4.0)
ARROW_CONE_ANGLE = (0.25*rwPI)

def RenderGeometryCone(pmat, prgbaColor, fConeAngle, fConeSize, bWire) -> None:
    aImVertices = [None] * CONE_NUM_VERTICES + 1  # was RwIm3DVertex[CONE_NUM_VERTICES + 1]
    aImIndices = [None] * 3 * (CONE_NUM_VERTICES * 2)  # was RwImVertexIndex[3 * (CONE_NUM_VERTICES * 2)]

    pvRight = RwMatrixGetRight(pmat)
    pvUp = RwMatrixGetUp(pmat)
    pvAt = RwMatrixGetAt(pmat)
    pvPos = RwMatrixGetPos(pmat)

    vPoint: "RwV3d" = None
    RwReal fCosValue, fSinValue, fConeAngleD
    RwV3d vdRight, vdUp, vdAt

    fConeAngleD = RwCos(fConeAngle)

    for i in range(0, CONE_NUM_VERTICES):
        fCosValue = (RwCos(i * 2 * rwPI / CONE_NUM_VERTICES) * RwSin(fConeAngle))
        fSinValue = (RwSin(i * 2 * rwPI / CONE_NUM_VERTICES) * RwSin(fConeAngle))

        RwV3dScale(vdUp, pvUp, fSinValue * fConeSize)
        RwV3dScale(vdRight, pvRight, fCosValue * fConeSize)
        RwV3dScale(vdAt, pvAt, fConeAngleD * fConeSize)

        vPoint.x = pvPos.x + vdAt.x + vdUp.x + vdRight.x
        vPoint.y = pvPos.y + vdAt.y + vdUp.y + vdRight.y
        vPoint.z = pvPos.z + vdAt.z + vdUp.z + vdRight.z

        RwIm3DVertexSetRGBA(&(aImVertices[i + 1]), prgbaColor.red, prgbaColor.green, prgbaColor.blue, prgbaColor.alpha)
        RwIm3DVertexSetPos(&(aImVertices[i + 1]), vPoint.x, vPoint.y, vPoint.z)
    RwIm3DVertexSetRGBA(&(aImVertices[0]), prgbaColor.red, prgbaColor.green, prgbaColor.blue, prgbaColor.alpha)
    RwIm3DVertexSetPos(&(aImVertices[0]), pvPos.x, pvPos.y, pvPos.z)

    iIdx = 0
    for i in range(0, CONE_NUM_VERTICES):
        aImIndices[iIdx += 1] = 0
        aImIndices[iIdx += 1] = i + 2
        aImIndices[iIdx += 1] = i + 1
    aImIndices[iIdx - 2] = 1
    for i in range(0, CONE_NUM_VERTICES):
        aImIndices[iIdx += 1] = 0
        aImIndices[iIdx += 1] = i + 1
        aImIndices[iIdx += 1] = i + 2
    aImIndices[iIdx - 1] = 1

    if bWire:
        RwD3D9SetRenderState(D3DRS_FILLMODE, D3DFILL_WIREFRAME)
    RwD3D9SetTexture(None, 0)
    if RwIm3DTransform(aImVertices, (CONE_NUM_VERTICES + 1), None, 0):
        RwIm3DRenderIndexedPrimitive(rwPRIMTYPETRILIST, aImIndices, 3 * (CONE_NUM_VERTICES * 2))
        RwIm3DEnd()
    if bWire:
        RwD3D9SetRenderState(D3DRS_FILLMODE, D3DFILL_SOLID)

def RenderGeometryArrow(pmat, prgbaColor, fArrowSize, bWire) -> None:
    aImVertices = [None] * ARROW_NUM_VERTICES * 2  # was RwIm3DVertex[ARROW_NUM_VERTICES * 2]
    aImIndices = [None] * 3 * (2 * ARROW_NUM_VERTICES + 2 * (ARROW_NUM_VERTICES - 2))  # was RwImVertexIndex[3 * (2 * ARROW_NUM_VERTICES +	2 * (ARROW_NUM_VERTICES - 2))]

    pvRight = RwMatrixGetRight(pmat)
    pvUp = RwMatrixGetUp(pmat)
    pvAt = RwMatrixGetAt(pmat)
    pvPos = RwMatrixGetPos(pmat)

    vPoint: "RwV3d" = None
    RwReal fCosValue, fSinValue, fConeOffset
    RwV3d vdRight, vdUp, vdAt
    RwV3d vtRight, vtUp, vtAt

    RwV3dScale(vtRight, pvRight, fArrowSize)
    RwV3dScale(vtUp, pvUp, fArrowSize)
    RwV3dScale(vtAt, pvAt, fArrowSize)

    fConeOffset = ARROW_CONE_SIZE * RwCos(ARROW_CONE_ANGLE)

    while True:  # was: for(RwInt32 i = 0; i < (2 * ARROW_NUM_VERTICES); i += 2)  TODO(snake): figure out what this loop does
        fCosValue = RwCos(rwPI*i / ARROW_NUM_VERTICES)
        fSinValue = RwSin(rwPI*i / ARROW_NUM_VERTICES)

        RwV3dScale(vdUp, vtRight, fSinValue * ARROW_CYLINDER_DIAMETER)
        RwV3dScale(vdRight, vtUp, fCosValue * ARROW_CYLINDER_DIAMETER)
        RwV3dScale(vdAt, vtAt, -fConeOffset)

        # Cylinder base vertices...
        vPoint.x = pvPos.x + vdRight.x + vdUp.x + vdAt.x
        vPoint.y = pvPos.y + vdRight.y + vdUp.y + vdAt.y
        vPoint.z = pvPos.z + vdRight.z + vdUp.z + vdAt.z
        RwIm3DVertexSetPos(&(aImVertices[i]), vPoint.x, vPoint.y, vPoint.z)

        RwV3dScale(vdAt, vtAt, -(ARROW_CYLINDER_LENGTH + ARROW_CONE_SIZE))
        vPoint.x = pvPos.x + vdAt.x + vdUp.x + vdRight.x
        vPoint.y = pvPos.y + vdAt.y + vdUp.y + vdRight.y
        vPoint.z = pvPos.z + vdAt.z + vdUp.z + vdRight.z
        RwIm3DVertexSetPos(&(aImVertices[i + 1]), vPoint.x, vPoint.y, vPoint.z)

    for i in range(0, (2 * ARROW_NUM_VERTICES)):
        RwIm3DVertexSetRGBA(&(aImVertices[i]), prgbaColor.red, prgbaColor.green, prgbaColor.blue, prgbaColor.alpha)

    iIdx = 0
    while True:  # was: for(RwInt32 i = 0; i < 2 * ARROW_NUM_VERTICES;)  TODO(snake): figure out what this loop does
        aImIndices[iIdx += 1] = i += 1
        aImIndices[iIdx += 1] = i += 1
        aImIndices[iIdx += 1] = (i % (2*ARROW_NUM_VERTICES))

        aImIndices[iIdx += 1] = (i % (2*ARROW_NUM_VERTICES))
        aImIndices[iIdx += 1] = i - 1
        aImIndices[iIdx += 1] = ((i + 1) % (2*ARROW_NUM_VERTICES))
    for i in range(0, (ARROW_NUM_VERTICES - 2)):
        aImIndices[iIdx += 1] = 0
        aImIndices[iIdx += 1] = 2*(i + 1)
        aImIndices[iIdx += 1] = 2*(i + 2)
    for i in range(0, (ARROW_NUM_VERTICES - 2)):
        aImIndices[iIdx += 1] = 1
        aImIndices[iIdx += 1] = 1 + 2*(i + 2)
        aImIndices[iIdx += 1] = 1 + 2*(i + 1)

    if bWire:
        RwD3D9SetRenderState(D3DRS_FILLMODE, D3DFILL_WIREFRAME)
    RwD3D9SetTexture(None, 0)
    if RwIm3DTransform(aImVertices, (2 * ARROW_NUM_VERTICES), None, 0):
        RwIm3DRenderIndexedPrimitive(rwPRIMTYPETRILIST, aImIndices, 3 * (2 * ARROW_NUM_VERTICES + 2 * (ARROW_NUM_VERTICES - 2)))
        RwIm3DEnd()
    if bWire:
        RwD3D9SetRenderState(D3DRS_FILLMODE, D3DFILL_SOLID)

    RenderGeometryCone(pmat, prgbaColor, ARROW_CONE_ANGLE, -fArrowSize * ARROW_CONE_SIZE, bWire)

def RenderGeometryBillboardSpherePlane(pmat, prgbaColor, fRadius, pCamera) -> None:
    aImVertices = [None] * SPHERE_NUM_VERTICES + 1  # was RwIm3DVertex[SPHERE_NUM_VERTICES + 1]
    aImIndices = [None] * SPHERE_NUM_VERTICES * 3  # was RwImVertexIndex[SPHERE_NUM_VERTICES * 3]

    pvRight = RwMatrixGetRight(pmat)
    pvUp = RwMatrixGetUp(pmat)
    pvAt = RwMatrixGetAt(pmat)
    pvPos = RwMatrixGetPos(pmat)

    vPoint: "RwV3d" = None

    pmatCamera = RwFrameGetLTM(RwCameraGetFrame(pCamera))
    pmatAlign = RwMatrixCreate()

    for i in range(0, SPHERE_NUM_VERTICES):
        RwV3dScale(vPoint, RwMatrixGetRight(pmatCamera), fRadius)
        RwMatrixRotate(pmatAlign, RwMatrixGetAt(pmatCamera), (360 * i / SPHERE_NUM_VERTICES), rwCOMBINEREPLACE)
        RwMatrixTranslate(pmatAlign, pvPos, rwCOMBINEPOSTCONCAT)
        RwV3dTransformPoint(vPoint, vPoint, pmatAlign)

        RwIm3DVertexSetRGBA(&(aImVertices[i]), prgbaColor.red, prgbaColor.green, prgbaColor.blue, prgbaColor.alpha)
        RwIm3DVertexSetPos(&(aImVertices[i]), vPoint.x, vPoint.y, vPoint.z)
    vPoint.x = vPoint.y = vPoint.z = 0.0
    RwMatrixTranslate(pmatAlign, pvPos, rwCOMBINEREPLACE)
    RwV3dTransformPoint(vPoint, vPoint, pmatAlign)
    RwIm3DVertexSetRGBA(&(aImVertices[SPHERE_NUM_VERTICES]), prgbaColor.red, prgbaColor.green, prgbaColor.blue, prgbaColor.alpha)
    RwIm3DVertexSetPos(&(aImVertices[SPHERE_NUM_VERTICES]), vPoint.x, vPoint.y, vPoint.z)

    iIdx = 0
    for i in range(0, SPHERE_NUM_VERTICES - 1):
        aImIndices[iIdx += 1] = SPHERE_NUM_VERTICES
        aImIndices[iIdx += 1] = i + 1
        aImIndices[iIdx += 1] = i
    aImIndices[iIdx += 1] = SPHERE_NUM_VERTICES
    aImIndices[iIdx += 1] = 0
    aImIndices[iIdx += 1] = SPHERE_NUM_VERTICES - 1

    RwD3D9SetTexture(None, 0)
    if RwIm3DTransform(aImVertices, SPHERE_NUM_VERTICES + 1, None, 0):
        RwIm3DRenderIndexedPrimitive(rwPRIMTYPETRILIST, aImIndices, SPHERE_NUM_VERTICES * 3)
        RwIm3DEnd()

    RwMatrixDestroy(pmatAlign)

def RenderGeometryBillboardSphereLine(pmat, prgbaColor, fRadius, pCamera) -> None:
    aImVertices = [None] * SPHERE_NUM_VERTICES  # was RwIm3DVertex[SPHERE_NUM_VERTICES]
    aImIndices = [None] * SPHERE_NUM_VERTICES * 2 + 4  # was RwImVertexIndex[SPHERE_NUM_VERTICES * 2 + 4]

    pvRight = RwMatrixGetRight(pmat)
    pvUp = RwMatrixGetUp(pmat)
    pvAt = RwMatrixGetAt(pmat)
    pvPos = RwMatrixGetPos(pmat)

    vPoint: "RwV3d" = None

    pmatCamera = RwFrameGetLTM(RwCameraGetFrame(pCamera))
    pmatAlign = RwMatrixCreate()

    for i in range(0, SPHERE_NUM_VERTICES):
        RwV3dScale(vPoint, RwMatrixGetRight(pmatCamera), fRadius)
        RwMatrixRotate(pmatAlign, RwMatrixGetAt(pmatCamera), (360 * i / SPHERE_NUM_VERTICES), rwCOMBINEREPLACE)
        RwMatrixTranslate(pmatAlign, pvPos, rwCOMBINEPOSTCONCAT)
        RwV3dTransformPoint(vPoint, vPoint, pmatAlign)

        RwIm3DVertexSetRGBA(&(aImVertices[i]), prgbaColor.red, prgbaColor.green, prgbaColor.blue, prgbaColor.alpha)
        RwIm3DVertexSetPos(&(aImVertices[i]), vPoint.x, vPoint.y, vPoint.z)

    iIdx = 0
    for i in range(0, SPHERE_NUM_VERTICES):
        aImIndices[iIdx += 1] = i
        aImIndices[iIdx += 1] = i + 1
    aImIndices[iIdx - 1] = 0

    aImIndices[iIdx += 1] = 0
    aImIndices[iIdx += 1] = SPHERE_NUM_VERTICES >> 1
    aImIndices[iIdx += 1] = SPHERE_NUM_VERTICES >> 2
    aImIndices[iIdx += 1] = 3 * (SPHERE_NUM_VERTICES >> 2)

    RwD3D9SetTexture(None, 0)
    if RwIm3DTransform(aImVertices, SPHERE_NUM_VERTICES, None, rwIM3D_ALLOPAQUE):
        RwIm3DRenderIndexedPrimitive(rwPRIMTYPELINELIST, aImIndices, 4 + 2 * SPHERE_NUM_VERTICES)
        RwIm3DEnd()
    RwMatrixDestroy(pmatAlign)

def RenderGeometryBillboardSphere(pmat, prgbaColor, fRadius, pCamera, bWire) -> None:
    if bWire:
        RenderGeometryBillboardSphereLine(pmat, prgbaColor, fRadius, pCamera)
    else:
        RenderGeometryBillboardSpherePlane(pmat, prgbaColor, fRadius, pCamera)

def RenderGeometrySpherePlane(pmat, prgbaColor, fRadius) -> None:
    aImVertices = [None] * SPHERE_NUM_VERTICES + 1  # was RwIm3DVertex[SPHERE_NUM_VERTICES + 1]
    aImIndices = [None] * SPHERE_NUM_VERTICES * 3  # was RwImVertexIndex[SPHERE_NUM_VERTICES * 3]

    pvRight = RwMatrixGetRight(pmat)
    pvUp = RwMatrixGetUp(pmat)
    pvAt = RwMatrixGetAt(pmat)
    pvPos = RwMatrixGetPos(pmat)

    vPoint: "RwV3d" = None

    pmatAlign = RwMatrixCreate()

    for i in range(0, SPHERE_NUM_VERTICES):
        RwV3dScale(vPoint, pvRight, fRadius)
        RwMatrixRotate(pmatAlign, pvUp, (360 * i / SPHERE_NUM_VERTICES), rwCOMBINEREPLACE)
        RwMatrixTranslate(pmatAlign, pvPos, rwCOMBINEPOSTCONCAT)
        RwV3dTransformPoint(vPoint, vPoint, pmatAlign)

        RwIm3DVertexSetRGBA(&(aImVertices[i]), prgbaColor.red, prgbaColor.green, prgbaColor.blue, prgbaColor.alpha)
        RwIm3DVertexSetPos(&(aImVertices[i]), vPoint.x, vPoint.y, vPoint.z)
    vPoint.x = vPoint.y = vPoint.z = 0.0
    RwMatrixTranslate(pmatAlign, pvPos, rwCOMBINEREPLACE)
    RwV3dTransformPoint(vPoint, vPoint, pmatAlign)
    RwIm3DVertexSetRGBA(&(aImVertices[SPHERE_NUM_VERTICES]), prgbaColor.red, prgbaColor.green, prgbaColor.blue, prgbaColor.alpha)
    RwIm3DVertexSetPos(&(aImVertices[SPHERE_NUM_VERTICES]), vPoint.x, vPoint.y, vPoint.z)

    iIdx = 0
    for i in range(0, SPHERE_NUM_VERTICES - 1):
        aImIndices[iIdx += 1] = SPHERE_NUM_VERTICES
        aImIndices[iIdx += 1] = i + 1
        aImIndices[iIdx += 1] = i
    aImIndices[iIdx += 1] = SPHERE_NUM_VERTICES
    aImIndices[iIdx += 1] = 0
    aImIndices[iIdx += 1] = SPHERE_NUM_VERTICES - 1

    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)

    RwD3D9SetTexture(None, 0)
    if RwIm3DTransform(aImVertices, SPHERE_NUM_VERTICES + 1, None, 0):
        RwIm3DRenderIndexedPrimitive(rwPRIMTYPETRILIST, aImIndices, SPHERE_NUM_VERTICES * 3)
        RwIm3DEnd()

    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)

    RwMatrixDestroy(pmatAlign)

def RenderGeometryQuadPlane(pmat, prgbaColor, fSizeHalfX, fSizeHalfZ) -> None:
    aImVertices = [None] * 4  # was RwIm3DVertex[4]

    pvRight = RwMatrixGetRight(pmat)
    pvUp = RwMatrixGetUp(pmat)
    pvAt = RwMatrixGetAt(pmat)
    pvPos = RwMatrixGetPos(pmat)

    vPoint: "RwV3d" = None

    vPoint.x = pvPos.x + (pvRight.x * fSizeHalfX) + (pvAt.x * fSizeHalfZ)
    vPoint.y = pvPos.y + (pvRight.y * fSizeHalfX) + (pvAt.y * fSizeHalfZ)
    vPoint.z = pvPos.z + (pvRight.z * fSizeHalfX) + (pvAt.z * fSizeHalfZ)
    RwIm3DVertexSetRGBA(&(aImVertices[0]), prgbaColor.red, prgbaColor.green, prgbaColor.blue, prgbaColor.alpha)
    RwIm3DVertexSetPos(&(aImVertices[0]), vPoint.x, vPoint.y, vPoint.z)

    vPoint.x = pvPos.x + (pvRight.x * fSizeHalfX) - (pvAt.x * fSizeHalfZ)
    vPoint.y = pvPos.y + (pvRight.y * fSizeHalfX) - (pvAt.y * fSizeHalfZ)
    vPoint.z = pvPos.z + (pvRight.z * fSizeHalfX) - (pvAt.z * fSizeHalfZ)
    RwIm3DVertexSetRGBA(&(aImVertices[1]), prgbaColor.red, prgbaColor.green, prgbaColor.blue, prgbaColor.alpha)
    RwIm3DVertexSetPos(&(aImVertices[1]), vPoint.x, vPoint.y, vPoint.z)

    vPoint.x = pvPos.x - (pvRight.x * fSizeHalfX) + (pvAt.x * fSizeHalfZ)
    vPoint.y = pvPos.y - (pvRight.y * fSizeHalfX) + (pvAt.y * fSizeHalfZ)
    vPoint.z = pvPos.z - (pvRight.z * fSizeHalfX) + (pvAt.z * fSizeHalfZ)
    RwIm3DVertexSetRGBA(&(aImVertices[2]), prgbaColor.red, prgbaColor.green, prgbaColor.blue, prgbaColor.alpha)
    RwIm3DVertexSetPos(&(aImVertices[2]), vPoint.x, vPoint.y, vPoint.z)

    vPoint.x = pvPos.x - (pvRight.x * fSizeHalfX) - (pvAt.x * fSizeHalfZ)
    vPoint.y = pvPos.y - (pvRight.y * fSizeHalfX) - (pvAt.y * fSizeHalfZ)
    vPoint.z = pvPos.z - (pvRight.z * fSizeHalfX) - (pvAt.z * fSizeHalfZ)
    RwIm3DVertexSetRGBA(&(aImVertices[3]), prgbaColor.red, prgbaColor.green, prgbaColor.blue, prgbaColor.alpha)
    RwIm3DVertexSetPos(&(aImVertices[3]), vPoint.x, vPoint.y, vPoint.z)

    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)

    RwD3D9SetTexture(None, 0)
    if RwIm3DTransform(aImVertices, 4, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA):
        RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP)
        RwIm3DEnd()

    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)

def RenderGeometryBox(pmat, pBBox, prgbaColorLine, prgbaColorPlane, fOffset, bWire) -> None:
    static RwImVertexIndex indicesLine[24] =
        0, 1, 1, 3, 3, 2, 2, 0, 4, 5, 5, 7,
        7, 6, 6, 4, 0, 4, 1, 5, 2, 6, 3, 7

    static RwImVertexIndex indicesTriangle[36] =
        0, 2, 1, 1, 2, 3, 4, 6, 0, 0, 6, 2, 5, 7, 4, 4, 7, 6,
        1, 3, 5, 5, 3, 7, 4, 0, 5, 5, 0, 1, 2, 6, 3, 3, 6, 7

    im3DVertices = [None] * 8  # was RwIm3DVertex[8]


    pVertex = im3DVertices
    for i in range(0, 8):
        RwIm3DVertexSetPos(pVertex, i & 1 ? pBBox.sup.x - fOffset: pBBox.inf.x + fOffset, i & 2 ? pBBox.sup.y - fOffset: pBBox.inf.y + fOffset, i & 4 ? pBBox.sup.z - fOffset: pBBox.inf.z + fOffset)

        RwIm3DVertexSetRGBA(pVertex, prgbaColorLine.red, prgbaColorLine.green, prgbaColorLine.blue, prgbaColorLine.alpha)
        pVertex += 1

    RwD3D9SetTexture(None, 0)

    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)
    if RwIm3DTransform(im3DVertices, 8, pmat, rwIM3D_ALLOPAQUE):
        RwIm3DRenderIndexedPrimitive(rwPRIMTYPELINELIST, indicesLine, 24)

        RwIm3DEnd()
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

    if not bWire:
        pVertex = im3DVertices
        for i in range(0, 8):
            RwIm3DVertexSetRGBA(pVertex, prgbaColorPlane.red, prgbaColorPlane.green, prgbaColorPlane.blue, prgbaColorPlane.alpha)
            pVertex += 1
        RwRenderStateSet(rwRENDERSTATECULLMODE,rwCULLMODECULLNONE)
        RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)
        if RwIm3DTransform(im3DVertices, 8, pmat, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA):
            RwIm3DRenderIndexedPrimitive(rwPRIMTYPETRILIST, indicesTriangle, 36)
            RwIm3DEnd()
        RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)
        RwRenderStateSet(rwRENDERSTATECULLMODE,rwCULLMODECULLBACK)
