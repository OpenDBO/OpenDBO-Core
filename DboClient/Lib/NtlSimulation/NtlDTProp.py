# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlDTProp.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlDTProp.cpp` (1901 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlDTProp import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlSerializer import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLResourcePack import *  # noqa: F403 (it is fine)

g_uiDTPropKey = 0

def __init__(self):
    str = "DTProp"

    chBuffer = [None] * 128  # was RwChar[128]
    sprintf_s(chBuffer, 128, "%d", g_uiDTPropKey)
    str += chBuffer
    SetName(str.c_str())

    g_uiDTPropKey += 1

    # transform
    ResetTransform()

def Load(self, s) -> "RwBool":
    chBuffer = [None] * 128  # was RwChar[128]
    byType: "RwUInt8" = None
    iSize: "RwInt32" = None

    while 1:
        if s.IsEmpty():
            return True

        s >> byType

        match byType:
            case DTPROP_SERIALIZE_NAME:
                s >> iSize
                if iSize > 0:
                    s.Out(chBuffer, iSize)
                    chBuffer[iSize] = 0
                    SetName(chBuffer)
            break
            case DTPROP_SERIALIZE_TRANSFORM:
                s >> m_fPitch
                s >> m_fYaw
                s >> m_fRoll
                s >> m_vScale.x
                s >> m_vScale.y
                s >> m_vScale.z
                s >> m_vPos.x
                s >> m_vPos.y
                s >> m_vPos.z

                CalcTransform()
            break
            case DTPROP_SERIALIZE_END:
                return True
            break


def Save(self, s) -> "RwBool":
    s << DTPROP_SERIALIZE_NAME
    s << m_strName.size()
    s.In(m_strName.c_str(), m_strName.size())

    s << DTPROP_SERIALIZE_TRANSFORM
    s << m_fPitch
    s << m_fYaw
    s << m_fRoll
    s << m_vScale.x
    s << m_vScale.y
    s << m_vScale.z
    s << m_vPos.x
    s << m_vPos.y
    s << m_vPos.z

    s << DTPROP_SERIALIZE_END

    return True


def SetName(self, pName) -> None:
    m_strName = pName

def GetName(self) -> "RwChar":
    return m_strName.c_str()

def CalcTransform(self) -> None:
    RwMatrixSetIdentity(m_matTrans)

    RwMatrixRotate (m_matTrans, CNtlPLGlobal.m_vXAxisV3, m_fPitch, rwCOMBINEPOSTCONCAT)  # Pitch
    RwMatrixRotate (m_matTrans, CNtlPLGlobal.m_vYAxisV3, m_fYaw, rwCOMBINEPOSTCONCAT)  # Yaw
    RwMatrixRotate (m_matTrans, CNtlPLGlobal.m_vZAxisV3, m_fRoll, rwCOMBINEPOSTCONCAT)  # Roll

    RwMatrixScale(m_matTrans, m_vScale, rwCOMBINEPOSTCONCAT)

    RwMatrixTranslate(m_matTrans, m_vPos, rwCOMBINEPOSTCONCAT)

def AddAngle(self, fPitch, fYaw, fRoll) -> None:
    m_fPitch += fPitch
    m_fYaw += fYaw
    m_fRoll += fRoll

    CalcTransform()

def AddScale(self, fScale) -> None:
    m_vScale.x += fScale
    m_vScale.y += fScale
    m_vScale.z += fScale

    CalcTransform()

def AddPosition(self, vAdd) -> None:
    RwV3dAdd(m_vPos, m_vPos, vAdd)

    CalcTransform()

def ResetTransform(self) -> None:
    m_fPitch = 0.0
    m_fYaw = 0.0
    m_fRoll = 0.0

    m_vScale.x = 1.0
    m_vScale.y = 1.0
    m_vScale.z = 1.0

    m_vPos.x = 0.0
    m_vPos.y = 0.0
    m_vPos.z = 0.0

    RwMatrixSetIdentity(m_matTrans)

def GetTransMatrix(self) -> "RwMatrix":
    return &m_matTrans

def GetSplineControlPointWorldPosition(self, iIdx) -> "RwV3d":
    return CNtlPLGlobal.m_vZeroV3


#//////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_bUseWorldPos = False
    m_bUniformLerp = False
    m_fUniformSpeed = 10.0

    m_pCtrlPt = None
    m_pCurvePt = None
    m_iTotCurveCnt = None
    m_ppCustomData = None

def __del__(self):
    DeAllocate()

def Load(self, s) -> "RwBool":
    CNtlDTProp.Load(s)

    DeAllocate()

    byType: "RwUInt8" = None

    while 1:
        if s.IsEmpty():
            break

        s >> byType

        match byType:
            case DTPROP_SPLINE_SERIALIZE_SHAPE:
                byShape: "RwUInt8" = None
                s >> byShape
                m_sProp.eShape = byShape
            break
            case DTPROP_SPLINE_SERIALIZE_TIME:
                s >> m_sProp.fTime
            break
            case DTPROP_SPLINE_SERIALIZE_CTRLNUM:
                s >> m_sProp.iCtrlNum
            break
            case DTPROP_SPLINE_SERIALIZE_CURVESUB:
                s >> m_sProp.iCurveSubDivision
            break
            case DTPROP_SPLINE_SERIALIZE_RADIUS:
                s >> m_sProp.fRadius
            break
            case DTPROP_SPLINE_SERIALIZE_ROTNUM:
                s >> m_sProp.iRotNum
            break
            case DTPROP_SPLINE_SERIALIZE_DIST:
                s >> m_sProp.fDist
            break
            case DTPROP_SPLINE_SERIALIZE_TOTCURVECNT:
                s >> m_iTotCurveCnt
            break
            case DTPROP_SPLINE_SERIALIZE_CTRLDATA:
                m_pCtrlPt = NTL_NEW SSplineCtrlPt [m_sProp.iCtrlNum]
            s.Out(m_pCtrlPt, len(SSplineCtrlPt)*m_sProp.iCtrlNum)
            break
            case DTPROP_SPLINE_SERIALIZE_CURVEDATA:
                m_pCurvePt = NTL_NEW SSplineCurvePt[m_iTotCurveCnt]
            s.Out(m_pCurvePt, len(SSplineCurvePt)*m_iTotCurveCnt)
            break
            case DTPROP_SPLINE_SERIALIZE_STANDARDPOS_FLAG:
                s >> m_bUseWorldPos
            break
            case DTPROP_SPLINE_SERIALIZE_STANDARDPOS:
                vStandardPos: "RwV3d" = None
                s >> vStandardPos.x
                s >> vStandardPos.y
                s >> vStandardPos.z
            break
            case DTPROP_SPLINE_SERIALIZE_UNIFORMLERP:
                s >> m_bUniformLerp
            break
            case DTPROP_SPLINE_SERIALIZE_UNIFORMSPEED:
                s >> m_fUniformSpeed
            break
            case DTPROP_SPLINE_SERIALIZE_CUSTOMDATA:
                RwInt32 iDataSize, iValidCount
                s >> iDataSize
                s >> iValidCount

                m_ppCustomData = NTL_NEW SSplineCustomData* [m_iTotCurveCnt]
                for i in range(0, m_iTotCurveCnt):
                    m_ppCustomData[i] = None

                iIdx: "RwInt32" = None

                for i in range(0, iValidCount):
                    s >> iIdx
                    m_ppCustomData[iIdx] = NTL_NEW SSplineCustomData
                    s.Out(m_ppCustomData[iIdx], iDataSize)
                break

            case DTPROP_SPLINE_SERIALIZE_END:
                return True
            break

    return True

def Save(self, s) -> "RwBool":
    CNtlDTProp.Save(s)

    s << DTPROP_SPLINE_SERIALIZE_SHAPE
    s << m_sProp.eShape

    s << DTPROP_SPLINE_SERIALIZE_TIME
    s << m_sProp.fTime

    s << DTPROP_SPLINE_SERIALIZE_CTRLNUM
    s << m_sProp.iCtrlNum

    s << DTPROP_SPLINE_SERIALIZE_CURVESUB
    s << m_sProp.iCurveSubDivision

    s << DTPROP_SPLINE_SERIALIZE_RADIUS
    s << m_sProp.fRadius

    s << DTPROP_SPLINE_SERIALIZE_ROTNUM
    s << m_sProp.iRotNum

    s << DTPROP_SPLINE_SERIALIZE_DIST
    s << m_sProp.fDist

    s << DTPROP_SPLINE_SERIALIZE_TOTCURVECNT
    s << m_iTotCurveCnt

    s << DTPROP_SPLINE_SERIALIZE_CTRLDATA
    s.In(m_pCtrlPt, len(SSplineCtrlPt)*m_sProp.iCtrlNum)

    s << DTPROP_SPLINE_SERIALIZE_CURVEDATA
    s.In(m_pCurvePt, len(SSplineCurvePt)*m_iTotCurveCnt)

    s << DTPROP_SPLINE_SERIALIZE_STANDARDPOS_FLAG
    s << m_bUseWorldPos

    s << DTPROP_SPLINE_SERIALIZE_UNIFORMLERP
    s << m_bUniformLerp

    s << DTPROP_SPLINE_SERIALIZE_UNIFORMSPEED
    s << m_fUniformSpeed

    s << DTPROP_SPLINE_SERIALIZE_CUSTOMDATA

    iValidCount = GetValidSplineCustomDataCount()
    iDataSize = len(SSplineCustomData)
    s << iDataSize
    s << iValidCount

    if m_ppCustomData:
        for i in range(0, m_iTotCurveCnt):
            if m_ppCustomData[i]:
                s << i
                s.In(m_ppCustomData[i], iDataSize)

    s << DTPROP_SPLINE_SERIALIZE_END

    return True

def Update(self, fElapsed) -> "RwBool":
    return True

def Allocate(self, pProp) -> None:
    DeAllocate()

    memcpy(m_sProp, pProp, len(SSplineProp))

    m_pCtrlPt = NTL_NEW SSplineCtrlPt [m_sProp.iCtrlNum]
    m_iTotCurveCnt = (m_sProp.iCtrlNum-1) * m_sProp.iCurveSubDivision+1
    m_pCurvePt = NTL_NEW SSplineCurvePt[m_iTotCurveCnt]

    m_ppCustomData = NTL_NEW SSplineCustomData* [m_iTotCurveCnt]

    for i in range(0, m_iTotCurveCnt):
        m_ppCustomData[i] = None

def DeAllocate(self) -> None:
    if m_pCtrlPt:
        NTL_ARRAY_DELETE(m_pCtrlPt)

    if m_pCurvePt:
        NTL_ARRAY_DELETE(m_pCurvePt)

    if m_ppCustomData:
        for i in range(0, m_iTotCurveCnt):
            if m_ppCustomData[i]:
                def NTL_DELETE(m_ppCustomData):
                    m_ppCustomData[i] = None

        NTL_ARRAY_DELETE(m_ppCustomData)
        m_ppCustomData = None

    m_iTotCurveCnt = 0

def SetData(self, pData) -> None:
    pProp = SSplineProp( pData )
    Allocate(pProp)

def ReCalcTotTime(self) -> None:
    fTotTime = 0.0

    for i in range(0, m_sProp.iCtrlNum):
        fTotTime += m_pCtrlPt[i].fTime

    m_sProp.fTime = fTotTime

def BuildLinePoint(self) -> None:
    matRot: "RwMatrix" = None
    fAngle = 360.0
    RwMatrixSetIdentity(matRot)

    for i in range(0, m_sProp.iCtrlNum):
        vPoint = [ 0, 0, m_sProp.fRadius ]
        RwV3dTransformPoint(vPoint, vPoint, matRot)

        m_pCtrlPt[i].vPos.x = 0.0
        m_pCtrlPt[i].vPos.y = m_sProp.fDist
        m_pCtrlPt[i].vPos.z = m_sProp.fRadius*i/(m_sProp.iCtrlNum - 1)

        m_pCtrlPt[i].vRot.x = 0.0
        m_pCtrlPt[i].vRot.y = 0.0
        m_pCtrlPt[i].vRot.z = 0.0

        m_pCtrlPt[i].fTime = m_sProp.fTime / m_sProp.iCtrlNum

def BuildCirclePoint(self) -> None:
    matRot: "RwMatrix" = None
    fAngle = 360.0
    RwMatrixSetIdentity(matRot)

    for i in range(0, m_sProp.iCtrlNum):
        RwMatrixRotate(matRot, CNtlPLGlobal.m_vYAxisV3, fAngle * (i / (m_sProp.iCtrlNum - 1)), rwCOMBINEREPLACE)

        vPoint = [ 0, 0, m_sProp.fRadius ]
        RwV3dTransformPoint(vPoint, vPoint, matRot)

        m_pCtrlPt[i].vPos.x = vPoint.x
        m_pCtrlPt[i].vPos.y = vPoint.y + m_sProp.fDist
        m_pCtrlPt[i].vPos.z = vPoint.z

        m_pCtrlPt[i].vRot.x = 0.0
        m_pCtrlPt[i].vRot.y = fAngle * (i / (m_sProp.iCtrlNum - 1))
        m_pCtrlPt[i].vRot.z = 0.0

        m_pCtrlPt[i].fTime = m_sProp.fTime / m_sProp.iCtrlNum



def BuildHurricanePoint(self) -> None:
    matRot: "RwMatrix" = None
    fAngle = 360.0 * m_sProp.iRotNum
    fIncDist = m_sProp.fDist/m_sProp.iCtrlNum

    for i in range(0, m_sProp.iCtrlNum):
        RwMatrixRotate(matRot, CNtlPLGlobal.m_vYAxisV3, fAngle * ((i) / (m_sProp.iCtrlNum - 1)), rwCOMBINEREPLACE)

        vPoint = [ 0, 0, m_sProp.fRadius ]
        RwV3dTransformPoint(vPoint, vPoint, matRot)
        m_pCtrlPt[i].vPos.x = vPoint.x
        m_pCtrlPt[i].vPos.y = vPoint.y + fIncDist * i
        m_pCtrlPt[i].vPos.z = vPoint.z

        m_pCtrlPt[i].vRot.x = 0.0
        m_pCtrlPt[i].vRot.y = fAngle * ((i) / (m_sProp.iCtrlNum - 1))
        m_pCtrlPt[i].vRot.z = 0.0

        m_pCtrlPt[i].fTime = m_sProp.fTime / m_sProp.iCtrlNum

    fTime = m_sProp.fTime / (m_sProp.iCtrlNum-1)

    for i in range(0, m_sProp.iCtrlNum-1):
        m_pCtrlPt[i].fTime = fTime

    m_pCtrlPt[m_sProp.iCtrlNum-1].fTime = 0.0

def BuildCurvePoint(self) -> None:
    nIdx = 0
    RwInt32 i0, i1, i2, i3

    for i in range(-1, m_sProp.iCtrlNum):
        # For each subdivision
        for j in range(0, m_sProp.iCurveSubDivision):
            if nIdx >= m_iTotCurveCnt:
                continue

            fWeightValue = 0.5
            if m_sProp.iCurveSubDivision > 0:
                fWeightValue = j / m_sProp.iCurveSubDivision

            i0 = i
            i1 = (i+1 >= m_sProp.iCtrlNum) ? m_sProp.iCtrlNum-1 : i+1
            i2 = (i+2 >= m_sProp.iCtrlNum) ? m_sProp.iCtrlNum-1 : i+2
            i3 = (i+3 >= m_sProp.iCtrlNum) ? m_sProp.iCtrlNum-1 : i+3

            if i0 < 0:
                i0 = 0
            if i1 < 0:
                i1 = 0
            if i2 < 0:
                i2 = 0
            if i3 < 0:
                i3 = 0

            D3DXVec3CatmullRom( (D3DXVECTOR3*)&m_pCurvePt[nIdx].vPos, (D3DXVECTOR3*)&m_pCtrlPt[i0].vPos, (D3DXVECTOR3*)&m_pCtrlPt[i1].vPos, (D3DXVECTOR3*)&m_pCtrlPt[i2].vPos, (D3DXVECTOR3*)&m_pCtrlPt[i3].vPos, fWeightValue )

            nIdx += 1

def BuildCurveTime(self) -> None:
    nIdx = 0

    for i in range(-1, m_sProp.iCtrlNum):
        # For each subdivision
        for j in range(0, m_sProp.iCurveSubDivision):
            if nIdx >= m_iTotCurveCnt:
                continue

            m_pCurvePt[nIdx].fTime = m_sProp.fTime / m_iTotCurveCnt

            nIdx += 1

def BuildCurveLineRotate(self) -> None:
    nIdx = 0

    for i in range(-1, m_sProp.iCtrlNum):
        # For each subdivision
        for j in range(0, m_sProp.iCurveSubDivision):
            if nIdx >= m_iTotCurveCnt:
                continue

            matRot: "RwMatrix" = None
            RwMatrixRotate(matRot, CNtlPLGlobal.m_vYAxisV3, 0.0, rwCOMBINEREPLACE)
            RtQuatConvertFromMatrix(m_pCurvePt[nIdx].qRot, matRot)

            nIdx += 1

def BuildCurveRotate(self) -> None:
    nIdx = 0
    RwInt32 i0, i1, i2, i3

    for i in range(-1, m_sProp.iCtrlNum):
        # For each subdivision
        for j in range(0, m_sProp.iCurveSubDivision):
            if nIdx >= m_iTotCurveCnt:
                continue

            fWeightValue = 0.5
            if m_sProp.iCurveSubDivision > 0:
                fWeightValue = j / m_sProp.iCurveSubDivision

            i0 = i
            i1 = (i+1 >= m_sProp.iCtrlNum) ? m_sProp.iCtrlNum-1 : i+1
            i2 = (i+2 >= m_sProp.iCtrlNum) ? m_sProp.iCtrlNum-1 : i+2
            i3 = (i+3 >= m_sProp.iCtrlNum) ? m_sProp.iCtrlNum-1 : i+3

            if i0 < 0:
                i0 = 0
            if i1 < 0:
                i1 = 0
            if i2 < 0:
                i2 = 0
            if i3 < 0:
                i3 = 0


            RwMatrix matRotate1, matRotate2
            RwMatrixRotate(matRotate1, CNtlPLGlobal.m_vXAxisV3, m_pCtrlPt[i1].vRot.x, rwCOMBINEREPLACE)
            RwMatrixRotate(matRotate1, CNtlPLGlobal.m_vYAxisV3, m_pCtrlPt[i1].vRot.y, rwCOMBINEPOSTCONCAT)
            RwMatrixRotate(matRotate1, CNtlPLGlobal.m_vZAxisV3, m_pCtrlPt[i1].vRot.z, rwCOMBINEPOSTCONCAT)

            RwMatrixRotate(matRotate2, CNtlPLGlobal.m_vXAxisV3, m_pCtrlPt[i2].vRot.x, rwCOMBINEREPLACE)
            RwMatrixRotate(matRotate2, CNtlPLGlobal.m_vYAxisV3, m_pCtrlPt[i2].vRot.y, rwCOMBINEPOSTCONCAT)
            RwMatrixRotate(matRotate2, CNtlPLGlobal.m_vZAxisV3, m_pCtrlPt[i2].vRot.z, rwCOMBINEPOSTCONCAT)

            RwReal fAngleX, fAngleY
            vRot: "RwV3d" = None

            RwV3dScale(vRot, matRotate1.at, -1.0)
            CNtlMath.LineToAngleXY(vRot, fAngleX, fAngleY)

            RwMatrixSetIdentity(matRotate1)
            RwMatrixRotate(matRotate1, CNtlPLGlobal.m_vXAxisV3, fAngleX, rwCOMBINEREPLACE)
            RwMatrixRotate(matRotate1, CNtlPLGlobal.m_vYAxisV3, fAngleY, rwCOMBINEPOSTCONCAT)

            RwV3dScale(vRot, matRotate2.at, -1.0)
            CNtlMath.LineToAngleXY(vRot, fAngleX, fAngleY)

            RwMatrixSetIdentity(matRotate2)
            RwMatrixRotate(matRotate2, CNtlPLGlobal.m_vXAxisV3, fAngleX, rwCOMBINEREPLACE)
            RwMatrixRotate(matRotate2, CNtlPLGlobal.m_vYAxisV3, fAngleY, rwCOMBINEPOSTCONCAT)

            RtQuat quat1, quat2
            RtQuatConvertFromMatrix(quat1, matRotate1)
            RtQuatConvertFromMatrix(quat2, matRotate2)

            D3DXQuaternionSlerp((D3DXQUATERNION*)&m_pCurvePt[nIdx].qRot, (D3DXQUATERNION*)&quat1, (D3DXQUATERNION*)&quat2, fWeightValue)

            nIdx += 1

def Build(self) -> None:
    i = 0
    for i in range(0, m_sProp.iCtrlNum):
        m_pCtrlPt[i].fTime = m_sProp.fTime * i
        memset(m_pCtrlPt[i].vRot, 0, len(RwV3d))

    if m_sProp.eShape == EDT_SPLINE_SHAPE_LINE:
        BuildLinePoint()
        BuildCurvePoint()
        BuildCurveTime()
        BuildCurveLineRotate()
    elif m_sProp.eShape == EDT_SPLINE_SHAPE_CIRCLE:
        BuildCirclePoint()
        BuildCurvePoint()
        BuildCurveTime()
        BuildCurveRotate()
    else:
        BuildHurricanePoint()
        BuildCurvePoint()
        BuildCurveTime()
        BuildCurveRotate()

def SetCurveRotate(self, iSx, iEx, vAt) -> None:
    if iSx >= m_sProp.iCtrlNum:
        return

    if iEx >= m_sProp.iCtrlNum:
        iEx = m_sProp.iCtrlNum

    iCurveSx = iSx*m_sProp.iCurveSubDivision
    iCurveEx = iEx*m_sProp.iCurveSubDivision

    if iEx == m_sProp.iCtrlNum:
        iCurveEx = (iEx-1)*m_sProp.iCurveSubDivision + 1


    RwV3dNormalize(vAt, vAt)

    RwReal fAngleX, fAngleY
    matRot: "RwMatrix" = None

    for i in range(iCurveSx, iCurveEx):
        if i >= m_iTotCurveCnt:
            continue

        CNtlMath.LineToAngleXY(vAt, fAngleX, fAngleY)

        RwMatrixRotate(matRot, CNtlPLGlobal.m_vXAxisV3, fAngleX, rwCOMBINEREPLACE)
        RwMatrixRotate(matRot, CNtlPLGlobal.m_vYAxisV3, fAngleY, rwCOMBINEPOSTCONCAT)

        RtQuatConvertFromMatrix(m_pCurvePt[i].qRot, matRot)

def SetCurveRotate(self, iSx, listAt) -> None:
    if iSx >= m_sProp.iCtrlNum:
        return

    it = listAt.begin()

    RwReal fAngleX, fAngleY
    vAt: "RwV3d" = None
    matRot: "RwMatrix" = None

    iCurveSx = iSx*m_sProp.iCurveSubDivision

    for i in range(0, m_sProp.iCurveSubDivision):
        if iCurveSx + i >= m_iTotCurveCnt:
            continue

        if it == listAt.end():
            return

        vAt = (*it)

        RwV3dNormalize(vAt, vAt)
        CNtlMath.LineToAngleXY(vAt, fAngleX, fAngleY)

        RwMatrixRotate(matRot, CNtlPLGlobal.m_vXAxisV3, fAngleX, rwCOMBINEREPLACE)
        RwMatrixRotate(matRot, CNtlPLGlobal.m_vYAxisV3, fAngleY, rwCOMBINEPOSTCONCAT)

        RtQuatConvertFromMatrix(m_pCurvePt[iCurveSx + i].qRot, matRot)

        it += 1

def SetCurvePointDirectRotate(self, iSx, iEx) -> None:
    if iSx >= m_sProp.iCtrlNum:
        return

    if iEx >= m_sProp.iCtrlNum:
        iEx = m_sProp.iCtrlNum

    iCurveSx = iSx*m_sProp.iCurveSubDivision
    iCurveEx = iEx*m_sProp.iCurveSubDivision

    if iEx == m_sProp.iCtrlNum:
        iCurveEx = (iEx-1)*m_sProp.iCurveSubDivision + 1


    vDir: "RwV3d" = None

    RwReal fAngleX, fAngleY
    matRot: "RwMatrix" = None

    for i in range(iCurveSx, iCurveEx):
        if i >= m_iTotCurveCnt:
            continue

        if i+1 >= m_iTotCurveCnt:
            RwV3dSubMacro(vDir, m_pCurvePt[i].vPos, m_pCurvePt[i-1].vPos)
            RwV3dNormalize(vDir, vDir)
        else:
            RwV3dSubMacro(vDir, m_pCurvePt[i+1].vPos, m_pCurvePt[i].vPos)
            RwV3dNormalize(vDir, vDir)

        CNtlMath.LineToAngleXY(vDir, fAngleX, fAngleY)

        RwMatrixRotate(matRot, CNtlPLGlobal.m_vXAxisV3, fAngleX, rwCOMBINEREPLACE)
        RwMatrixRotate(matRot, CNtlPLGlobal.m_vYAxisV3, fAngleY, rwCOMBINEPOSTCONCAT)

        RtQuatConvertFromMatrix(m_pCurvePt[i].qRot, matRot)


def SetCurveRotateInterpolation(self, iSx, iEx) -> None:
    if iSx >= m_sProp.iCtrlNum:
        return

    if iEx >= m_sProp.iCtrlNum:
        iEx = m_sProp.iCtrlNum

    iCurveSx = iSx*m_sProp.iCurveSubDivision
    iCurveEx = iEx*m_sProp.iCurveSubDivision

    if iEx == m_sProp.iCtrlNum:
        iCurveEx = (iEx-1)*m_sProp.iCurveSubDivision + 1


    vDir: "RwV3d" = None
    RwReal fAngleX, fAngleY
    matRot: "RwMatrix" = None
    iInterNum = 0
    vRot = [None] * 3  # was RwV3d[3]

    for i in range(iCurveSx, iCurveEx):
        if i >= m_iTotCurveCnt:
            continue

        if i-1 >= 0:
            RtQuatConvertToMatrix(m_pCurvePt[i-1].qRot, matRot)
            RwV3dAssignMacro(vRot[iInterNum], matRot.at)
            iInterNum += 1

        RtQuatConvertToMatrix(m_pCurvePt[i].qRot, matRot)
        RwV3dAssignMacro(vRot[iInterNum], matRot.at)
        iInterNum += 1

        if i+1 < m_iTotCurveCnt:
            RtQuatConvertToMatrix(m_pCurvePt[i+1].qRot, matRot)
            RwV3dAssignMacro(vRot[iInterNum], matRot.at)
            iInterNum += 1

        if iInterNum == 0:
            continue

        vDir.x = 0.0
        vDir.y = 0.0
        vDir.z = 0.0

        for j in range(0, iInterNum):
            vDir.x += vRot[j].x
            vDir.y += vRot[j].y
            vDir.z += vRot[j].z

        vDir.x = vDir.x / iInterNum
        vDir.y = vDir.y / iInterNum
        vDir.z = vDir.z / iInterNum

        RwV3dNormalize(vDir, vDir)

        iInterNum = 0

        CNtlMath.LineToAngleXY(vDir, fAngleX, fAngleY)

        RwMatrixRotate(matRot, CNtlPLGlobal.m_vXAxisV3, fAngleX, rwCOMBINEREPLACE)
        RwMatrixRotate(matRot, CNtlPLGlobal.m_vYAxisV3, fAngleY, rwCOMBINEPOSTCONCAT)

        RtQuatConvertFromMatrix(m_pCurvePt[i].qRot, matRot)


def InsertCustomData(self, iNewTotNum, iOldTotNum, iBeofreIdx, iAfterIdx) -> None:
    if iBeofreIdx > iNewTotNum:
        return

    if m_ppCustomData == None:
        return

    ppCustomData = NTL_NEW SSplineCustomData* [iNewTotNum]

    for i in range(0, iNewTotNum):
        ppCustomData[i] = None

    for i in range(0, iBeofreIdx):
        if i >= iOldTotNum:
            continue

        ppCustomData[i] = m_ppCustomData[i]

    for i in range(iAfterIdx, iNewTotNum):
        if i >= iOldTotNum:
            continue

        ppCustomData[i] = m_ppCustomData[iBeofreIdx+i-iAfterIdx]

    NTL_ARRAY_DELETE(m_ppCustomData)

    m_ppCustomData = ppCustomData

def RemoveCustomData(self, iNewTotNum, iOldTotNum) -> None:
    if m_ppCustomData == None:
        return

    ppCustomData = NTL_NEW SSplineCustomData* [iNewTotNum]

    for i in range(0, iNewTotNum):
        ppCustomData[i] = None

    for i in range(0, iNewTotNum):
        ppCustomData[i] = m_ppCustomData[i]

    NTL_ARRAY_DELETE(m_ppCustomData)

    m_ppCustomData = ppCustomData

def RemoveCustomData(self, iNewTotNum, iOldTotNum, iBeofreIdx, iAfterIdx) -> None:
    if m_ppCustomData == None:
        return

    ppCustomData = NTL_NEW SSplineCustomData* [iNewTotNum]

    for i in range(0, iNewTotNum):
        ppCustomData[i] = None

    for i in range(0, iBeofreIdx):
        if i >= iNewTotNum:
            continue

        ppCustomData[i] = m_ppCustomData[i]

    iCopyIdx: "RwInt32" = None
    for i in range(iBeofreIdx, iNewTotNum):
        if i >= iNewTotNum:
            continue

        iCopyIdx = iAfterIdx+i-iBeofreIdx
        if iCopyIdx >= iOldTotNum:
            continue

        ppCustomData[i] = m_ppCustomData[iCopyIdx]

    NTL_ARRAY_DELETE(m_ppCustomData)

    m_ppCustomData = ppCustomData


def InsertControlPoint(self, iIdx, pPos, pDir) -> None:
    if iIdx < 0:
        iIdx = 0

    if iIdx >= m_sProp.iCtrlNum:
        iIdx = m_sProp.iCtrlNum - 1

    m_sProp.iCtrlNum += 1

    iNewTotCurveCnt = (m_sProp.iCtrlNum-1) * m_sProp.iCurveSubDivision + 1
    pNewCtrlPt = NTL_NEW SSplineCtrlPt [m_sProp.iCtrlNum]
    pNewCurvePt = NTL_NEW SSplineCurvePt[iNewTotCurveCnt]

    InsertCustomData( iNewTotCurveCnt, m_iTotCurveCnt, (iIdx+1)*m_sProp.iCurveSubDivision, (iIdx+2)*m_sProp.iCurveSubDivision )

    iCtrlNum = iIdx+1
    iCurveNum = (iIdx+1) * m_sProp.iCurveSubDivision

    if iCurveNum >= m_iTotCurveCnt:
        iCurveNum = m_iTotCurveCnt

    memcpy(pNewCtrlPt, m_pCtrlPt, len(SSplineCtrlPt)*iCtrlNum)
    memcpy(pNewCurvePt, m_pCurvePt, len(SSplineCurvePt)*iCurveNum)

    iCtrlIdx = iIdx+2
    iCurveIdx = (iIdx+2) * m_sProp.iCurveSubDivision

    # control point position
    RwInt32 iCopyCtrlIdx, iCopyCurveIdx

    iCtrlNum = m_sProp.iCtrlNum - iCtrlNum - 1
    iCurveNum = iNewTotCurveCnt - iCurveNum - m_sProp.iCurveSubDivision

    iCopyCtrlIdx = iIdx+1
    iCopyCurveIdx = (iIdx+1) * m_sProp.iCurveSubDivision

    if iCtrlNum > 0 and iCurveNum > 0:
        memcpy(pNewCtrlPt[iCtrlIdx], m_pCtrlPt[iCopyCtrlIdx], len(SSplineCtrlPt)*iCtrlNum)
        memcpy(pNewCurvePt[iCurveIdx], m_pCurvePt[iCopyCurveIdx], len(SSplineCurvePt)*iCurveNum)

    NTL_ARRAY_DELETE(m_pCtrlPt)
    NTL_ARRAY_DELETE(m_pCurvePt)

    m_iTotCurveCnt = iNewTotCurveCnt
    m_pCtrlPt = pNewCtrlPt
    m_pCurvePt = pNewCurvePt


    iCopyCtrlIdx = iIdx
    iCtrlIdx = iIdx+1

    RwV3dAssignMacro(m_pCtrlPt[iCtrlIdx].vPos, pPos)
    SetCurveRotate(iCtrlIdx-1, iCtrlIdx, *pDir)
    m_pCtrlPt[iCtrlIdx].fTime = m_pCtrlPt[iCopyCtrlIdx].fTime

    BuildCurvePoint()

    iCurveIdx = (iIdx+1) * m_sProp.iCurveSubDivision
    iCopyCurveIdx = iIdx * m_sProp.iCurveSubDivision

    if iCurveIdx > m_iTotCurveCnt - m_sProp.iCurveSubDivision:
        iCurveIdx = iIdx * m_sProp.iCurveSubDivision

    for i in range(0, m_sProp.iCurveSubDivision):
        m_pCurvePt[iCurveIdx+i].qRot = m_pCurvePt[iCopyCurveIdx+i].qRot
        m_pCurvePt[iCurveIdx+i].fTime = m_pCurvePt[iCopyCurveIdx+i].fTime

    ReCalcTotTime()

def RemoveControlPoint(self) -> None:
    if m_sProp.iCtrlNum <= 2:
        return

    m_sProp.iCtrlNum -= 1

    iNewTotCurveCnt = (m_sProp.iCtrlNum-1) * m_sProp.iCurveSubDivision+1
    pNewCtrlPt = NTL_NEW SSplineCtrlPt [m_sProp.iCtrlNum]
    pNewCurvePt = NTL_NEW SSplineCurvePt[iNewTotCurveCnt]

    RemoveCustomData(iNewTotCurveCnt, m_iTotCurveCnt)

    memcpy(pNewCtrlPt, m_pCtrlPt, len(SSplineCtrlPt)*m_sProp.iCtrlNum)
    memcpy(pNewCurvePt, m_pCurvePt, len(SSplineCurvePt)*iNewTotCurveCnt)

    NTL_ARRAY_DELETE(m_pCtrlPt)
    NTL_ARRAY_DELETE(m_pCurvePt)

    m_iTotCurveCnt = iNewTotCurveCnt
    m_pCtrlPt = pNewCtrlPt
    m_pCurvePt = pNewCurvePt

    ReCalcTotTime()

def RemoveControlPoint(self, iIdx) -> None:
    if m_sProp.iCtrlNum <= 2:
        return

    if iIdx < 0 or iIdx >= m_sProp.iCtrlNum:
        iIdx = m_sProp.iCtrlNum - 1

    m_sProp.iCtrlNum -= 1


    iNewTotCurveCnt = (m_sProp.iCtrlNum-1) * m_sProp.iCurveSubDivision + 1
    pNewCtrlPt = NTL_NEW SSplineCtrlPt [m_sProp.iCtrlNum]
    pNewCurvePt = NTL_NEW SSplineCurvePt[iNewTotCurveCnt]

    RemoveCustomData(iNewTotCurveCnt, m_iTotCurveCnt, (iIdx) * m_sProp.iCurveSubDivision, (iIdx+1) * m_sProp.iCurveSubDivision)

    iCtrlNum = iIdx
    iCurveNum = (iIdx) * m_sProp.iCurveSubDivision
    if iCurveNum > iNewTotCurveCnt:
        iCurveNum = iNewTotCurveCnt

    if iCtrlNum > 0:
        memcpy(pNewCtrlPt, m_pCtrlPt, len(SSplineCtrlPt)*iCtrlNum)
        memcpy(pNewCurvePt, m_pCurvePt, len(SSplineCurvePt)*iCurveNum)

    iCtrlIdx = iIdx
    iCurveIdx = iIdx * m_sProp.iCurveSubDivision

    # control point position
    RwInt32 iCopyCtrlIdx, iCopyCurveIdx

    iCtrlNum = m_sProp.iCtrlNum - iCtrlNum
    iCurveNum = iNewTotCurveCnt - iCurveNum

    if iCurveNum < 0:
        iCurveNum = 1

    iCopyCtrlIdx = iIdx+1
    iCopyCurveIdx = (iIdx+1) * m_sProp.iCurveSubDivision

    if iCopyCurveIdx > m_iTotCurveCnt:
        iCopyCurveIdx = m_iTotCurveCnt - 1

    if iCtrlNum > 0 and iCurveNum > 0:
        memcpy(pNewCtrlPt[iCtrlIdx], m_pCtrlPt[iCopyCtrlIdx], len(SSplineCtrlPt)*iCtrlNum)
        memcpy(pNewCurvePt[iCurveIdx], m_pCurvePt[iCopyCurveIdx], len(SSplineCurvePt)*iCurveNum)

    NTL_ARRAY_DELETE(m_pCtrlPt)
    NTL_ARRAY_DELETE(m_pCurvePt)

    m_iTotCurveCnt = iNewTotCurveCnt
    m_pCtrlPt = pNewCtrlPt
    m_pCurvePt = pNewCurvePt

    ReCalcTotTime()

def ChangeControlPointTime(self, fSumTime) -> None:
    fCtrlTime = fSumTime / m_sProp.iCtrlNum

    for i in range(0, m_sProp.iCtrlNum):
        m_pCtrlPt[i].fTime = fCtrlTime

    fCurveTime = fSumTime / (m_iTotCurveCnt-1)

    for i in range(0, m_iTotCurveCnt):
        m_pCurvePt[i].fTime = fCurveTime

    ReCalcTotTime()

def ChangeControlPointTime(self, iSx, iEx, fTime) -> None:
    if iSx >= m_sProp.iCtrlNum:
        return

    if iEx >= m_sProp.iCtrlNum:
        iEx = m_sProp.iCtrlNum

    for i in range(iSx, iEx):
        m_pCtrlPt[i].fTime = fTime

    iCurveSx = iSx*m_sProp.iCurveSubDivision
    iCurveEx = iEx*m_sProp.iCurveSubDivision+1
    fCurveTime = fTime/m_sProp.iCurveSubDivision

    for i in range(iCurveSx, iCurveEx):
        if i < 0 or i >= m_iTotCurveCnt:
            continue

        m_pCurvePt[i].fTime = fCurveTime

    ReCalcTotTime()

def AddControlPointPosition(self, iSx, iEx, vDelta) -> None:
    if iSx >= m_sProp.iCtrlNum or iEx > m_sProp.iCtrlNum:
        return

    for i in range(iSx, iEx):
        RwV3dAdd(m_pCtrlPt[i].vPos, m_pCtrlPt[i].vPos, vDelta)

    BuildCurvePoint()

    ReCalcTotTime()

def SetControlPointPosition(self, iSx, iEx, vPos) -> None:
    if iSx >= m_sProp.iCtrlNum or iEx > m_sProp.iCtrlNum:
        return

    for i in range(iSx, iEx):
        RwV3dAssignMacro(m_pCtrlPt[i].vPos, vPos)

    BuildCurvePoint()

def SetControlPointInterpolation(self, iSx, iEx) -> None:
    if iSx < 0:
        iSx = 0

    if iSx >= m_sProp.iCtrlNum:
        iSx = m_sProp.iCtrlNum

    if iEx < 0:
        iEx = 0

    if iEx >= m_sProp.iCtrlNum:
        iEx = m_sProp.iCtrlNum

    iInterNum = 0
    vNewPos: "RwV3d" = None
    vInterPos = [None] * 3  # was RwV3d[3]

    for i in range(iSx, iEx):
        if i - 1 >= 0:
            RwV3dAssignMacro(vInterPos[iInterNum], m_pCtrlPt[i-1].vPos)
            iInterNum += 1

        RwV3dAssignMacro(vInterPos[iInterNum], m_pCtrlPt[i].vPos)
        iInterNum += 1

        if i + 1 < m_sProp.iCtrlNum:
            RwV3dAssignMacro(vInterPos[iInterNum], m_pCtrlPt[i+1].vPos)
            iInterNum += 1

        if iInterNum == 0:
            continue

        vNewPos.x = 0
        vNewPos.y = 0
        vNewPos.z = 0

        for j in range(0, iInterNum):
            vNewPos.x += vInterPos[j].x
            vNewPos.y += vInterPos[j].y
            vNewPos.z += vInterPos[j].z


        vNewPos.x = vNewPos.x/iInterNum
        vNewPos.y = vNewPos.y/iInterNum
        vNewPos.z = vNewPos.z/iInterNum

        iInterNum = 0

        RwV3dAssignMacro(m_pCtrlPt[i].vPos, vNewPos)

    BuildCurvePoint()


def AddCurveRotate(self, iSx, iEx, fFront, fYaw) -> None:
    if iSx >= m_sProp.iCtrlNum-1:
        return

    if iEx >= m_sProp.iCtrlNum:
        iEx = m_sProp.iCtrlNum-1

    iCurveSx = iSx*m_sProp.iCurveSubDivision
    iCurveEx = iEx*m_sProp.iCurveSubDivision

    mat: "RwMatrix" = None

    for i in range(iCurveSx, iCurveEx):
        if i >= m_iTotCurveCnt:
            continue

        RtQuatConvertToMatrix(m_pCurvePt[i].qRot, mat)
        RtQuatRotate(m_pCurvePt[i].qRot, mat.right, fFront, rwCOMBINEPOSTCONCAT)
        RtQuatRotate(m_pCurvePt[i].qRot, CNtlPLGlobal.m_vYAxisV3, fYaw, rwCOMBINEPOSTCONCAT)

def GetSumPointTime(self, iSx, iEx) -> "RwReal":
    fSumTime = 0.0
    for i in range(iSx, iEx):
        fSumTime += m_pCtrlPt[i].fTime

    return fSumTime

def GetSplineControlPointWorldPosition(self, iIdx) -> "RwV3d":
    vPos = [ 0.0, 0.0, 0.0 ]

    if iIdx < 0 or iIdx >= m_sProp.iCtrlNum:
        return vPos

    m_pCtrlPt[iIdx].vPos

    RwV3dTransformPoints(vPos, m_pCtrlPt[iIdx].vPos, 1, m_matTrans)

    return vPos

def GetSplineControlPointRotate(self, iIdx) -> "RwV3d":
    if iIdx > m_sProp.iCtrlNum-1:
        return CNtlPLGlobal.m_vXAxisV3

    iCurve = iIdx*m_sProp.iCurveSubDivision

    mat: "RwMatrix" = None
    RtQuatConvertToMatrix(m_pCurvePt[iCurve].qRot, mat)

    return mat.at

def GetSplineControlPointRotate(self, iIdx, listRot) -> None:
    if iIdx >= m_sProp.iCtrlNum:
        return

    iCurveSubDivision = m_sProp.iCurveSubDivision
    if iIdx == m_sProp.iCtrlNum:
        iCurveSubDivision = 1

    iCurve = iIdx*m_sProp.iCurveSubDivision

    mat: "RwMatrix" = None

    for i in range(0, m_sProp.iCurveSubDivision):
        RtQuatConvertToMatrix(m_pCurvePt[iCurve+i].qRot, mat)
        listRot.push_back(mat.at)

def SetSplineCustomSoundData(self, iCurvePointIdx, pFileName, bLoop) -> None:
    if m_ppCustomData[iCurvePointIdx] == None:
        m_ppCustomData[iCurvePointIdx] = NTL_NEW SSplineCustomData
        m_ppCustomData[iCurvePointIdx].bSoundLoop = False
        m_ppCustomData[iCurvePointIdx].chSoundFile[0] = 0

    m_ppCustomData[iCurvePointIdx].bSoundLoop = bLoop
    strcpy_s(m_ppCustomData[iCurvePointIdx].chSoundFile, SPLINE_CUSTOM_SOUND_FILNE_LEN, pFileName)

def ClearSplineCustomData(self, iCurvePointIdx) -> None:
    if m_ppCustomData[iCurvePointIdx]:
        NTL_DELETE(m_ppCustomData[iCurvePointIdx])
        m_ppCustomData[iCurvePointIdx] = None

def GetValidSplineCustomDataCount(self) -> "RwInt32":
    if m_ppCustomData == None:
        return 0

    iNum = 0
    for i in range(0, m_iTotCurveCnt):
        if m_ppCustomData[i]:
            iNum += 1

    return iNum

#//////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////

def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, pFileName) -> "RwBool":
    return True

def Destroy(self) -> None:
    pDTProp: "CNtlDTProp" = None
    it: "HMapDTProp.iterator" = None
    for it in range(m_hmapDTProp.begin(), m_hmapDTProp.end()):
        pDTProp = (*it).second
        NTL_DELETE(pDTProp)

    m_hmapDTProp.clear()

def Load(self, pFileName) -> "RwBool":
    # file open

    #	NtlFileAttrReadOnlyRelease( (RwChar*)pFileName);

    s: "CNtlSerializer" = None

    if GetNtlResourcePackManager().GetActiveFlags() & NTL_PACK_TYPE_FLAG_PROPERTY:
        pBuffer: "void" = None
        iSize: "int" = None

        GetNtlResourcePackManager().LoadProperty( pFileName, pBuffer, iSize )

        DBO_ASSERTE( pBuffer )

        if None == pBuffer:
            return False

        s.In( pBuffer, iSize )

        NTL_ARRAY_DELETE( pBuffer )
    else:
        fp = None

        if fopen_s(fp, pFileName, "rb") != 0:
            DBO_FAIL( "Open the file is failed" << pFileName )
            return False

        fseek( fp, 0, SEEK_END )
        iSize = ftell( fp )
        fseek( fp, 0, SEEK_SET )

        DBO_ASSERTE( iSize )

        if iSize == 0:
            fclose( fp )
            return False

        pBuffer = NTL_NEW char[iSize+1]
        DBO_ASSERTE( pBuffer )

        fread( pBuffer, iSize, 1, fp )
        pBuffer[iSize] = '\0'

        fclose(fp)

        s.In( pBuffer, iSize )

        NTL_ARRAY_DELETE( pBuffer )

    # date load

    byType: "RwUInt8" = None
    fVer: "RwReal" = None

    while 1:
        if s.IsEmpty():
            return True

        s >> byType

        match byType:
            case DTCONTAINER_SERIALIZE_VER:
                s >> fVer
            break
            case DTCONTAINER_SERIALIZE_PROPKEY:
                s >> g_uiDTPropKey
            break
            case DTCONTAINER_SERIALIZE_PROPDATA:
                pProp = NTL_NEW CNtlDTSpline
                pProp.Load(s)
                m_hmapDTProp[pProp.GetName()] = pProp
            break
            case DTCONTAINER_SERIALIZE_END:
                return True
            break


def Save(self, pFileName) -> "RwBool":
    # buffer save

    iBufferSize = 1024*1024*10
    CNtlSerializer s(iBufferSize, iBufferSize/10)

    s << DTCONTAINER_SERIALIZE_VER
    s << DT_VER

    s << DTCONTAINER_SERIALIZE_PROPKEY
    s << g_uiDTPropKey

    pDTProp: "CNtlDTProp" = None

    it: "HMapDTProp.iterator" = None
    for it in range(m_hmapDTProp.begin(), m_hmapDTProp.end()):
        pDTProp = (*it).second
        s << DTCONTAINER_SERIALIZE_PROPDATA
        pDTProp.Save(s)

    s << DTCONTAINER_SERIALIZE_END

    # file save
    NtlFileAttrReadOnlyRelease(pFileName)

    fp = None

    if fopen_s(fp, pFileName, "wb") != 0:
        return False

    fwrite(s.GetData(), s.GetDataSize(), 1, fp)

    fclose(fp)

    return True

def CreateSplineProp(self, sProp) -> "CNtlDTProp":
    pDTProp = NTL_NEW CNtlDTSpline

    pDTProp.SetData(sProp)
    pDTProp.Build()

    m_hmapDTProp[pDTProp.GetName()] = pDTProp

    return pDTProp

def DeleteProp(self, pProp) -> None:
    it: "HMapDTProp.iterator" = None
    it = m_hmapDTProp.find(pProp.GetName())
    if it == m_hmapDTProp.end():
        return

    NTL_DELETE(pProp)

    m_hmapDTProp.erase(it)

def RenameProp(self, pProp, pNewName) -> None:
    it: "HMapDTProp.iterator" = None
    it = m_hmapDTProp.find(pProp.GetName())
    if it != m_hmapDTProp.end():
        m_hmapDTProp.erase(it)

    pProp.SetName(pNewName)
    m_hmapDTProp[pProp.GetName()] = pProp

def Append(self, container) -> None:
    it: "HMapDTProp.iterator" = None
    mapDTProp = container.Gets()

    pProp: "CNtlDTProp" = None

    for it in range(mapDTProp.begin(), mapDTProp.end()):
        pProp = (*it).second
        m_hmapDTProp[pProp.GetName()] = pProp

    mapDTProp.clear()

def Find(self, pName) -> "CNtlDTProp":
    it = m_hmapDTProp.find(pName)
    if it == m_hmapDTProp.end():
        return None

    return (*it).second

def Gets(self) -> "HMapDTProp":
    return m_hmapDTProp


#//////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////

RwUInt8 CNtlDTRender.m_byDTRenderMark = DT_RENDER_MARK_ALL

def SelectPointBox(pPos, pColor, pWorldMatrix, fOffset) -> None:
    LineVertex = [None] * 24  # was RwIm3DVertex[24]

    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)

    # 박스 라인 1.
    RwIm3DVertexSetPos(LineVertex[0], pPos.x-fOffset, pPos.y+fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[0], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[1], pPos.x+fOffset, pPos.y+fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[1], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[2], pPos.x-fOffset, pPos.y+fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[2], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[3], pPos.x+fOffset, pPos.y+fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[3], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[4], pPos.x-fOffset, pPos.y+fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[4], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[5], pPos.x-fOffset, pPos.y+fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[5], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[6], pPos.x+fOffset, pPos.y+fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[6], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[7], pPos.x+fOffset, pPos.y+fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[7], pColor.red, pColor.green, pColor.blue, pColor.alpha)




    RwIm3DVertexSetPos(LineVertex[8], pPos.x-fOffset, pPos.y-fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[8], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[9], pPos.x+fOffset, pPos.y-fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[9], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[10], pPos.x-fOffset, pPos.y-fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[10], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[11], pPos.x+fOffset, pPos.y-fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[11], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[12], pPos.x-fOffset, pPos.y-fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[12], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[13], pPos.x-fOffset, pPos.y-fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[13], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[14], pPos.x+fOffset, pPos.y-fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[14], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[15], pPos.x+fOffset, pPos.y-fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[15], pColor.red, pColor.green, pColor.blue, pColor.alpha)



    RwIm3DVertexSetPos(LineVertex[16], pPos.x-fOffset, pPos.y+fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[16], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[17], pPos.x-fOffset, pPos.y-fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[17], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[18], pPos.x+fOffset, pPos.y+fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[18], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[19], pPos.x+fOffset, pPos.y-fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[19], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[20], pPos.x-fOffset, pPos.y+fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[20], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[21], pPos.x-fOffset, pPos.y-fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[21], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[22], pPos.x+fOffset, pPos.y+fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[22], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[23], pPos.x+fOffset, pPos.y-fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[23], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    if RwIm3DTransform(LineVertex, 24, pWorldMatrix, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
        RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
        RwIm3DEnd()

def RenderSplineLine(pSrc, pDest, pColor, pWorldMatrix) -> None:
    LineVertex = [None] * 2  # was RwIm3DVertex[2]

    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)

    RwIm3DVertexSetPos(LineVertex[0], pSrc.x, pSrc.y, pSrc.z)
    RwIm3DVertexSetRGBA(LineVertex[0], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[1], pDest.x, pDest.y, pDest.z)
    RwIm3DVertexSetRGBA(LineVertex[1], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    if RwIm3DTransform(LineVertex, 2, pWorldMatrix, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
        RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
        RwIm3DEnd()

def IncludeRenderMarkFlag(self, byMarkFlag) -> None:
    m_byDTRenderMark |= byMarkFlag

def ExcludeRenderMarkFlag(self, byMarkFlag) -> None:
    m_byDTRenderMark &= ~byMarkFlag

def GetRenderMarkFlags(self) -> "RwUInt8":
    return m_byDTRenderMark


def SplineRender(self, pDTSpline, pWorldMatrix, nSx, nEx, fBoxSize) -> None:
    LineColor = [ 255, 0, 255, 255 ]
    NormalColor = [ 200, 200, 0, 255 ]
    SelectColor = [ 0, 255, 0, 255 ]
    CtrlLineColor = [ 0, 200, 255, 255 ]

    # =======================================================================================
    # Draw Curve Point Line
    # =======================================================================================

    iTotCurveCnt = pDTSpline.GetTotCurveCount()
    pProp = pDTSpline.GetSplineProp()
    pCtrlPt = pDTSpline.GetSplineControlPoint()
    pCurvePt = pDTSpline.GetSplineCurvePoint()

    matWorld: "RwMatrix" = None
    RwV3d vDest, vAt

    for i in range(0, iTotCurveCnt):
        if m_byDTRenderMark & DT_RENDER_MARK_CURVE_POINT:
            if i < iTotCurveCnt-1:
                RenderSplineLine(pCurvePt[i].vPos, pCurvePt[i+1].vPos, LineColor, pWorldMatrix)

        if m_byDTRenderMark & DT_RENDER_MARK_CURVE_ROTATE:
            RtQuatConvertToMatrix(pCurvePt[i].qRot, matWorld)
            RwV3dScale(vAt, matWorld.at, 0.3)
            RwV3dAdd(vDest, pCurvePt[i].vPos, vAt)

            RenderSplineLine(pCurvePt[i].vPos, vDest, NormalColor, pWorldMatrix)

    # =======================================================================================
    # Draw Control Point Line
    # =======================================================================================

    color: "RwRGBA" = None
    for i in range(0, pProp.iCtrlNum - 1):
        if i >= nSx and i < nEx:
            color = SelectColor
        else:
            color = CtrlLineColor

        if m_byDTRenderMark & DT_RENDER_MARK_CONTROL_POINT:
            RenderSplineLine(pCtrlPt[i].vPos, pCtrlPt[i+1].vPos, color, pWorldMatrix)

    # =======================================================================================
    # Draw Select Control Point
    # =======================================================================================

    if nSx >= 0 and nEx >= 0:
        for i in range(nSx, nEx):
            SelectPointBox(pCtrlPt[i].vPos, SelectColor, pWorldMatrix, fBoxSize)


def DTPropRender(self, pDTProp, pWorldMatrix, fBoxSize, nSx=-1*/, nEx=-1*/) -> None:
    mat: "RwMatrix" = None
    RwMatrixSetIdentity(mat)

    pMat = pDTProp.GetTransMatrix()
    RwMatrixMultiply(mat, pMat, pWorldMatrix)

    SplineRender(CNtlDTSpline( pDTProp ), mat, nSx, nEx, fBoxSize)


def DTPropFocusPointRender(self, pDTProp, pWorldMatrix, nIdx, fBoxSize) -> None:
    pDTSpline = CNtlDTSpline( pDTProp )

    pProp = pDTSpline.GetSplineProp()
    if nIdx < 0 or nIdx >= pProp.iCtrlNum:
        return

    pCtrlPt = pDTSpline.GetSplineControlPoint()

    mat: "RwMatrix" = None
    RwMatrixSetIdentity(mat)

    pMat = pDTProp.GetTransMatrix()
    RwMatrixMultiply(mat, pMat, pWorldMatrix)

    FocusColor = [ 255, 255, 0, 255 ]
    SelectPointBox(pCtrlPt[nIdx].vPos, FocusColor, mat, fBoxSize)


def DTPropValidCustomDataRender(self, pDTProp, pWorldMatrix, fBoxSize) -> None:
    pDTSpline = CNtlDTSpline( pDTProp )
    iTotCount = pDTSpline.GetTotCurveCount()
    pCurvePt = pDTSpline.GetSplineCurvePoint()

    mat: "RwMatrix" = None
    RwMatrixSetIdentity(mat)

    pMat = pDTProp.GetTransMatrix()
    RwMatrixMultiply(mat, pMat, pWorldMatrix)

    CustomColor = [ 255, 50, 30, 255 ]

    for i in range(0, iTotCount):
        pCustomData = pDTSpline.GetSplineCustomData(i)
        if pCustomData == None:
            continue

        SelectPointBox(pCurvePt[i].vPos, CustomColor, mat, fBoxSize)
