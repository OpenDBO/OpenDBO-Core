# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlDTNode.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlDTNode.cpp` (584 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlDTNode import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGlobal import *  # noqa: F403 (it is fine)

# simulation
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

def __init__(self):
    m_bFinish = False

#/////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_pProp = None
    m_pSobObj = None
    m_fCurrTime = 0.0
    m_fPtTime = 0.0
    m_iPtIdx = 0

    m_eLookAtType = DIRECT_LOOKAT_SELF

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetLookAtSelf(self, vStartPos, vEndPos, vLookAtPos) -> None:
    RwMatrixTranslate(m_matTrans, vStartPos, rwCOMBINEPOSTCONCAT)

def SetLookAtSelfAllAxis(self, vStartPos, vEndPos, vLookAtPos) -> None:
    vSub: "RwV3d" = None
    RwV3dSubMacro(vSub, vLookAtPos, vStartPos)

    vDir: "RwV3d" = None
    RwV3dNormalize(vDir, vSub)

    CNtlMath.MathRwMatrixAssign(m_matTrans, vStartPos, vDir)

    CNtlMath.MathRwMatrixAssign(m_matTransRot, CNtlPLGlobal.m_vZeroV3, vDir)

def SetLookAtSelfYAxis(self, vStartPos, vEndPos, vLookAtPos) -> None:
    vSub: "RwV3d" = None
    RwV3dSubMacro(vSub, vLookAtPos, vStartPos)

    vSub.y = 0.0

    vDir: "RwV3d" = None
    RwV3dNormalize(vDir, vSub)

    CNtlMath.MathRwMatrixAssign(m_matTrans, vStartPos, vDir)
    CNtlMath.MathRwMatrixAssign(m_matTransRot, CNtlPLGlobal.m_vZeroV3, vDir)

def SetLookAtSelfScaleAllAxis(self, vStartPos, vEndPos, vLookAtPos) -> None:
    iTotCurveCnt = m_pProp.GetTotCurveCount()
    pCurvePt = m_pProp.GetSplineCurvePoint()

    vSub: "RwV3d" = None
    RwV3dSubMacro(vSub, vEndPos, vStartPos)
    fDist = RwV3dLength(vSub)

    RwV3dSubMacro(vSub, pCurvePt[iTotCurveCnt-1].vPos, pCurvePt[0].vPos)
    fLen = RwV3dLength(vSub)

    fScale = fDist/fLen
    vScale: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vScale, fScale, fScale, fScale)

    vDir: "RwV3d" = None
    RwV3dNormalize(vDir, vSub)
    CNtlMath.MathRwMatrixAssign(m_matTrans, vStartPos, vDir, vScale)

    CNtlMath.MathRwMatrixAssign(m_matTransRot, CNtlPLGlobal.m_vZeroV3, vDir)

def SetLookAtSelfScaleYAxis(self, vStartPos, vEndPos, vLookAtPos) -> None:
    iTotCurveCnt = m_pProp.GetTotCurveCount()
    pCurvePt = m_pProp.GetSplineCurvePoint()

    vSub: "RwV3d" = None
    RwV3dSubMacro(vSub, vEndPos, vStartPos)
    fDist = RwV3dLength(vSub)

    RwV3dSubMacro(vSub, pCurvePt[iTotCurveCnt-1].vPos, pCurvePt[0].vPos)
    fLen = RwV3dLength(vSub)

    fScale = fDist/fLen
    vScale: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vScale, fScale, fScale, fScale)

    vDir: "RwV3d" = None
    RwV3dNormalize(vDir, vSub)
    CNtlMath.MathRwMatrixAssign(m_matTrans, vStartPos, vDir, vScale)

    vDir.y = 0.0
    RwV3dNormalize(vDir, vDir)

    CNtlMath.MathRwMatrixAssign(m_matTransRot, CNtlPLGlobal.m_vZeroV3, vDir)

def SetLookAtDynamic(self, vStartPos, vEndPos, vLookAtPos) -> None:
    iTotCurveCnt = m_pProp.GetTotCurveCount()
    pCurvePt = m_pProp.GetSplineCurvePoint()

    vSub: "RwV3d" = None
    RwV3dSubMacro(vSub, vEndPos, vStartPos)
    fDist = RwV3dLength(vSub)

    RwV3dSubMacro(vSub, pCurvePt[iTotCurveCnt-1].vPos, pCurvePt[0].vPos)
    fLen = RwV3dLength(vSub)

    fScale = fDist/fLen
    vScale: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vScale, fScale, fScale, fScale)

    vDir: "RwV3d" = None
    RwV3dNormalize(vDir, vSub)
    CNtlMath.MathRwMatrixAssign(m_matTrans, vStartPos, vDir, vScale)

    m_vLookAtPos = vLookAtPos


def SetData(self, pProp, pSobObj, vStartPos, vEndPos, vLookAtPos, eLookAtType) -> None:
    pDTProp = CNtlDTProp( pProp )
    m_pProp = CNtlDTSpline( pDTProp )
    m_pSobObj = CNtlSob( pSobObj )

    RwMatrixSetIdentity(m_matTrans)
    RwMatrixSetIdentity(m_matTransRot)

    m_eLookAtType = eLookAtType

    match m_eLookAtType:
        case DIRECT_LOOKAT_NOT_USE:
            break
        case DIRECT_LOOKAT_SELF:
            SetLookAtSelf(vStartPos, vEndPos, vLookAtPos)
        break
        case DIRECT_LOOKAT_SELF_ALLAXIS:
            SetLookAtSelfAllAxis(vStartPos, vEndPos, vLookAtPos)
        break
        case DIRECT_LOOKAT_SELF_YAXIS:
            SetLookAtSelfYAxis(vStartPos, vEndPos, vLookAtPos)
        break
        case DIRECT_LOOKAT_DYNAMIC:
            SetLookAtDynamic(vStartPos, vEndPos, vLookAtPos)
        break

    pCurvePt = m_pProp.GetSplineCurvePoint()
    m_vPtPos = pCurvePt[0].vPos

    pCustomData = m_pProp.GetSplineCustomData(0)
    if pCustomData and pCustomData.chSoundFile[0]:
        DBO_WARNING_MESSAGE("Play sound: " << pCustomData.chSoundFile)
        Logic_PlayGUISound(pCustomData.chSoundFile)

def SetData(self, pProp, pSobObj, vStartPos, vTransDir) -> None:
    pDTProp = CNtlDTProp( pProp )
    m_pProp = CNtlDTSpline( pDTProp )
    m_pSobObj = CNtlSob( pSobObj )

    RwMatrixSetIdentity(m_matTrans)
    RwMatrixSetIdentity(m_matTransRot)

    m_eLookAtType = DIRECT_LOOKAT_NOT_USE

    CNtlMath.MathRwMatrixAssign(m_matTrans, vStartPos, vTransDir)

    pCustomData = m_pProp.GetSplineCustomData(0)
    if pCustomData and pCustomData.chSoundFile[0]:
        Logic_PlayGUISound(pCustomData.chSoundFile)

def SetDataGroundMove(self, pProp, pSobObj, vStartPos) -> None:
    pDTProp = CNtlDTProp( pProp )
    m_pProp = CNtlDTSpline( pDTProp )
    m_pSobObj = CNtlSob( pSobObj )

    RwMatrixSetIdentity(m_matTrans)
    RwMatrixSetIdentity(m_matTransRot)

    vDir: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vDir, 0.0, 0.0, 1.0)
    CNtlMath.MathRwMatrixAssign(m_matTrans, vStartPos, vDir)

    m_eLookAtType = DIRECT_GROUND_MOVE

    pCurvePt = m_pProp.GetSplineCurvePoint()
    m_vPtPos = pCurvePt[0].vPos

    pCustomData = m_pProp.GetSplineCustomData(0)
    if pCustomData and pCustomData.chSoundFile[0]:
        Logic_PlayGUISound(pCustomData.chSoundFile)

def SetDataFlyMove(self, pProp, pSobObj, vStartPos) -> None:
    pDTProp = CNtlDTProp( pProp )
    m_pProp = CNtlDTSpline( pDTProp )
    m_pSobObj = CNtlSob( pSobObj )

    RwMatrixSetIdentity(m_matTrans)
    RwMatrixSetIdentity(m_matTransRot)

    vDir: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vDir, 0.0, 0.0, 1.0)
    CNtlMath.MathRwMatrixAssign(m_matTrans, vStartPos, vDir)

    m_eLookAtType = DIRECT_FLY_MOVE

    pCurvePt = m_pProp.GetSplineCurvePoint()
    m_vPtPos = pCurvePt[0].vPos

    pCustomData = m_pProp.GetSplineCustomData(0)
    if pCustomData and pCustomData.chSoundFile[0]:
        Logic_PlayGUISound(pCustomData.chSoundFile)

def UniformTypeUpdate(self, fElapsed) -> None:
    fUniformSpeed = m_pProp.GetUniformSpeed()
    fULen = fUniformSpeed * fElapsed

    iTotCurveCnt = m_pProp.GetTotCurveCount()
    pCurvePt = m_pProp.GetSplineCurvePoint()

    vSub: "RwV3d" = None
    RwV3dSubMacro(vSub, pCurvePt[m_iPtIdx+1].vPos, m_vPtPos)
    fCurrPtLen = RwV3dLength(vSub)

    while fULen > fCurrPtLen:
        fULen -= fCurrPtLen
        m_iPtIdx += 1
        m_vPtPos = pCurvePt[m_iPtIdx].vPos

        if m_iPtIdx >= iTotCurveCnt - 1:
            m_bFinish = True
            return

        RwV3dSubMacro(vSub, pCurvePt[m_iPtIdx+1].vPos, m_vPtPos)
        fCurrPtLen = RwV3dLength(vSub)

        pCustomData = m_pProp.GetSplineCustomData(m_iPtIdx)
        if pCustomData and pCustomData.chSoundFile[0]:
            Logic_PlayGUISound(pCustomData.chSoundFile)

    # position을 구한다.

    RwV3dSubMacro(vSub, m_vPtPos, pCurvePt[m_iPtIdx].vPos)
    fNextLen = RwV3dLength(vSub) + fULen

    RwV3dSubMacro(vSub, pCurvePt[m_iPtIdx+1].vPos, pCurvePt[m_iPtIdx].vPos)
    fDivLen = RwV3dLength(vSub)

    vPos: "RwV3d" = None
    fLerp = 1.0

    if fDivLen > 0.0:
        fLerp = fNextLen / fDivLen

    iNextPtIdx = m_iPtIdx+1

    vPos.x = pCurvePt[m_iPtIdx].vPos.x + fLerp * (pCurvePt[iNextPtIdx].vPos.x - pCurvePt[m_iPtIdx].vPos.x)
    vPos.y = pCurvePt[m_iPtIdx].vPos.y + fLerp * (pCurvePt[iNextPtIdx].vPos.y - pCurvePt[m_iPtIdx].vPos.y)
    vPos.z = pCurvePt[m_iPtIdx].vPos.z + fLerp * (pCurvePt[iNextPtIdx].vPos.z - pCurvePt[m_iPtIdx].vPos.z)

    m_vPtPos = vPos

    # 방향을 구한다.
    quat: "RtQuat" = None
    D3DXQuaternionSlerp((D3DXQUATERNION*)&quat, (D3DXQUATERNION*)&pCurvePt[m_iPtIdx].qRot, (D3DXQUATERNION*)&pCurvePt[iNextPtIdx].qRot, fLerp)
    RtQuatConvertToMatrix(quat, m_matRot)

    pMat = m_pProp.GetTransMatrix()

    RwV3dTransformPoints(vPos, vPos, 1, pMat)
    RwV3dTransformPoints(vPos, vPos, 1, m_matTrans)

    vDir: "RwV3d" = None
    RwV3dAssignMacro(vDir, m_matRot.at)

    if m_eLookAtType == DIRECT_LOOKAT_SELF_ALLAXIS or m_eLookAtType == DIRECT_LOOKAT_SELF_YAXIS:
        RwV3dTransformPoints(vDir, m_matRot.at, 1, m_matTransRot)
    elif m_eLookAtType == DIRECT_LOOKAT_DYNAMIC:
        RwV3dSubMacro(vDir, m_vLookAtPos, vPos)
        RwV3dNormalize(vDir, vDir)

    m_pSobObj.SetPosition(vPos)

    if m_eLookAtType != DIRECT_LOOKAT_NOT_USE:
        m_pSobObj.SetDirection(vDir)

def TimeSequencetypeUpdate(self, fElapsed) -> None:
    m_fCurrTime += fElapsed
    m_fPtTime += fElapsed

    iTotCurveCnt = m_pProp.GetTotCurveCount()
    pCurvePt = m_pProp.GetSplineCurvePoint()

    while m_fPtTime > pCurvePt[m_iPtIdx].fTime:
        m_fPtTime -= pCurvePt[m_iPtIdx].fTime
        m_iPtIdx += 1

        if m_iPtIdx >= iTotCurveCnt-1:
            m_bFinish = True
            return

        pCustomData = m_pProp.GetSplineCustomData(m_iPtIdx)
        if pCustomData and pCustomData.chSoundFile[0]:
            Logic_PlayGUISound(pCustomData.chSoundFile)

    # position을 구한다.
    iNextPtIdx = m_iPtIdx+1

    vPos: "RwV3d" = None
    fLerp = m_fPtTime / pCurvePt[m_iPtIdx].fTime

    if fLerp < 0.0:
        fLerp = 0.0

    if fLerp > 1.0:
        fLerp = 1.0

    vPos.x = pCurvePt[m_iPtIdx].vPos.x + fLerp * (pCurvePt[iNextPtIdx].vPos.x - pCurvePt[m_iPtIdx].vPos.x)
    vPos.y = pCurvePt[m_iPtIdx].vPos.y + fLerp * (pCurvePt[iNextPtIdx].vPos.y - pCurvePt[m_iPtIdx].vPos.y)
    vPos.z = pCurvePt[m_iPtIdx].vPos.z + fLerp * (pCurvePt[iNextPtIdx].vPos.z - pCurvePt[m_iPtIdx].vPos.z)

    # 방향을 구한다.
    quat: "RtQuat" = None
    D3DXQuaternionSlerp((D3DXQUATERNION*)&quat, (D3DXQUATERNION*)&pCurvePt[m_iPtIdx].qRot, (D3DXQUATERNION*)&pCurvePt[iNextPtIdx].qRot, fLerp)
    RtQuatConvertToMatrix(quat, m_matRot)

    pMat = m_pProp.GetTransMatrix()

    RwV3dTransformPoints(vPos, vPos, 1, pMat)
    RwV3dTransformPoints(vPos, vPos, 1, m_matTrans)

    vDir: "RwV3d" = None
    RwV3dAssignMacro(vDir, m_matRot.at)

    if m_eLookAtType == DIRECT_LOOKAT_SELF_ALLAXIS or m_eLookAtType == DIRECT_LOOKAT_SELF_YAXIS:
        RwV3dTransformPoints(vDir, m_matRot.at, 1, m_matTransRot)
    elif m_eLookAtType == DIRECT_LOOKAT_DYNAMIC:
        RwV3dSubMacro(vDir, m_vLookAtPos, vPos)
        RwV3dNormalize(vDir, vDir)

    m_pSobObj.SetPosition(vPos)

    if m_eLookAtType != DIRECT_LOOKAT_NOT_USE:
        m_pSobObj.SetDirection(vDir)

def GroundMoveUniformUpdate(self, fElapsed) -> None:
    fUniformSpeed = m_pProp.GetUniformSpeed()
    fULen = fUniformSpeed * fElapsed

    iTotCurveCnt = m_pProp.GetTotCurveCount()
    pCurvePt = m_pProp.GetSplineCurvePoint()

    vSub: "RwV3d" = None
    RwV3dSubMacro(vSub, pCurvePt[m_iPtIdx+1].vPos, m_vPtPos)
    fCurrPtLen = RwV3dLength(vSub)

    while fULen > fCurrPtLen:
        fULen -= fCurrPtLen
        m_iPtIdx += 1
        m_vPtPos = pCurvePt[m_iPtIdx].vPos

        if m_iPtIdx >= iTotCurveCnt - 1:
            m_bFinish = True
            return

        RwV3dSubMacro(vSub, pCurvePt[m_iPtIdx+1].vPos, m_vPtPos)
        fCurrPtLen = RwV3dLength(vSub)

        pCustomData = m_pProp.GetSplineCustomData(m_iPtIdx)
        if pCustomData and pCustomData.chSoundFile[0]:
            Logic_PlayGUISound(pCustomData.chSoundFile)

    # position을 구한다.

    RwV3dSubMacro(vSub, m_vPtPos, pCurvePt[m_iPtIdx].vPos)
    fNextLen = RwV3dLength(vSub) + fULen

    RwV3dSubMacro(vSub, pCurvePt[m_iPtIdx+1].vPos, pCurvePt[m_iPtIdx].vPos)
    fDivLen = RwV3dLength(vSub)

    vPos: "RwV3d" = None
    fLerp = 1.0

    if fDivLen > 0.0:
        fLerp = fNextLen / fDivLen

    iNextPtIdx = m_iPtIdx+1

    vPos.x = pCurvePt[m_iPtIdx].vPos.x + fLerp * (pCurvePt[iNextPtIdx].vPos.x - pCurvePt[m_iPtIdx].vPos.x)
    vPos.y = pCurvePt[m_iPtIdx].vPos.y + fLerp * (pCurvePt[iNextPtIdx].vPos.y - pCurvePt[m_iPtIdx].vPos.y)
    vPos.z = pCurvePt[m_iPtIdx].vPos.z + fLerp * (pCurvePt[iNextPtIdx].vPos.z - pCurvePt[m_iPtIdx].vPos.z)

    m_vPtPos = vPos

    # 방향을 구한다.
    quat: "RtQuat" = None
    D3DXQuaternionSlerp((D3DXQUATERNION*)&quat, (D3DXQUATERNION*)&pCurvePt[m_iPtIdx].qRot, (D3DXQUATERNION*)&pCurvePt[iNextPtIdx].qRot, fLerp)
    RtQuatConvertToMatrix(quat, m_matRot)

    pMat = m_pProp.GetTransMatrix()

    RwV3dTransformPoints(vPos, vPos, 1, pMat)
    RwV3dTransformPoints(vPos, vPos, 1, m_matTrans)

    vDir: "RwV3d" = None
    RwV3dAssignMacro(vDir, m_matRot.at)

    RwV3dTransformPoints(vDir, m_matRot.at, 1, m_matTransRot)

    if m_eLookAtType == DIRECT_GROUND_MOVE:
        sStuff: "SWorldHeightStuff" = None
        Logic_GetWorldHeight(vPos, sStuff)

        vPos.y = sStuff.fFinialHeight

    m_pSobObj.SetPosition(vPos)
    m_pSobObj.SetDirection(vDir)

def GroundMoveTimeSequencetypeUpdate(self, fElapsed) -> None:
    m_fCurrTime += fElapsed
    m_fPtTime += fElapsed

    iTotCurveCnt = m_pProp.GetTotCurveCount()
    pCurvePt = m_pProp.GetSplineCurvePoint()

    while m_fPtTime > pCurvePt[m_iPtIdx].fTime:
        m_fPtTime -= pCurvePt[m_iPtIdx].fTime
        m_iPtIdx += 1

        if m_iPtIdx >= iTotCurveCnt - 1:
            m_bFinish = True
            return

        pCustomData = m_pProp.GetSplineCustomData(m_iPtIdx)
        if pCustomData and pCustomData.chSoundFile[0]:
            Logic_PlayGUISound(pCustomData.chSoundFile)

    # position을 구한다.
    iNextPtIdx = m_iPtIdx+1

    vPos: "RwV3d" = None
    fLerp = m_fPtTime / pCurvePt[m_iPtIdx].fTime

    if fLerp < 0.0:
        fLerp = 0.0

    if fLerp > 1.0:
        fLerp = 1.0

    vPos.x = pCurvePt[m_iPtIdx].vPos.x + fLerp * (pCurvePt[iNextPtIdx].vPos.x - pCurvePt[m_iPtIdx].vPos.x)
    vPos.y = pCurvePt[m_iPtIdx].vPos.y + fLerp * (pCurvePt[iNextPtIdx].vPos.y - pCurvePt[m_iPtIdx].vPos.y)
    vPos.z = pCurvePt[m_iPtIdx].vPos.z + fLerp * (pCurvePt[iNextPtIdx].vPos.z - pCurvePt[m_iPtIdx].vPos.z)

    # 방향을 구한다.
    quat: "RtQuat" = None
    D3DXQuaternionSlerp((D3DXQUATERNION*)&quat, (D3DXQUATERNION*)&pCurvePt[m_iPtIdx].qRot, (D3DXQUATERNION*)&pCurvePt[iNextPtIdx].qRot, fLerp)
    RtQuatConvertToMatrix(quat, m_matRot)

    pMat = m_pProp.GetTransMatrix()

    RwV3dTransformPoints(vPos, vPos, 1, pMat)
    RwV3dTransformPoints(vPos, vPos, 1, m_matTrans)

    vDir: "RwV3d" = None
    RwV3dAssignMacro(vDir, m_matRot.at)

    RwV3dTransformPoints(vDir, m_matRot.at, 1, m_matTransRot)

    if m_eLookAtType == DIRECT_GROUND_MOVE:
        sStuff: "SWorldHeightStuff" = None
        Logic_GetWorldHeight(vPos, sStuff)

        vPos.y = sStuff.fFinialHeight

    m_pSobObj.SetPosition(vPos)
    m_pSobObj.SetDirection(vDir)


def Update(self, fElapsed) -> None:
    if m_bFinish:
        return

    if m_eLookAtType == DIRECT_GROUND_MOVE or m_eLookAtType == DIRECT_FLY_MOVE:
        bUniformLerp = m_pProp.IsUniformLerp()
        if bUniformLerp:
            GroundMoveUniformUpdate(fElapsed)
        else:
            GroundMoveTimeSequencetypeUpdate(fElapsed)
    else:
        bUniformLerp = m_pProp.IsUniformLerp()
        if bUniformLerp:
            UniformTypeUpdate(fElapsed)
        else:
            TimeSequencetypeUpdate(fElapsed)
