# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlEffectSplinePath.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlEffectSplinePath.cpp` (179 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlEffectSplinePath.cpp
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************
from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ..ntleffectsplinepath import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

def __init__(self, strName):
    SetName(strName)

    memset(m_Info, 0, len(INFO))

    m_pControlPoint = None
    m_pCurveData = None
    m_nTotalCurveCount = 0

def __del__(self):
    Destroy()


#------------------------------------------------------------------
#	FuncName	: Destroy
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Destroy(self) -> None:
    NTL_ARRAY_DELETE(m_pControlPoint)
    NTL_ARRAY_DELETE(m_pCurveData)

#------------------------------------------------------------------
#	FuncName	: SetInfo
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetInfo(self, Info) -> "RwBool":
    Destroy()

    memcpy(m_Info, Info, len(INFO))

    m_pControlPoint = NTL_NEW SNTL_SPLINE_CONTROL_POINT[m_Info.nControlCount]
    if not m_pControlPoint:
        return False
    memset(m_pControlPoint, 0, len(SNTL_SPLINE_CONTROL_POINT) * m_Info.nControlCount)

    m_nTotalCurveCount = (m_Info.nControlCount - 4) * m_Info.nCurveSubDivision + 1
    m_pCurveData = NTL_NEW SNTL_SPLINE_CURVE_POINT[m_nTotalCurveCount]
    if not m_pCurveData:
        return False
    memset(m_pCurveData, 0, len(SNTL_SPLINE_CURVE_POINT) * m_nTotalCurveCount)

    return True

def FrameAnimation(self, fAniFrame, matWorld, bLoop, bUseRotate, fScale=1.0 */) -> None:
    if bLoop:
        fAniFrame = fmod(fAniFrame, m_pCurveData[m_nTotalCurveCount - 1].fTime)

    RwMatrixSetIdentity(matWorld)

    if bUseRotate:
        quat: "RtQuat" = None

        # 최대 키값을 넘으면 마지막 값을 넣어준다.
        if fAniFrame > m_pCurveData[m_nTotalCurveCount - 1].fTime:
            quat = m_pCurveData[m_nTotalCurveCount - 1].quat
        else:
            i1 = 0, i2 = 0

            for iKey in range(0, m_nTotalCurveCount):
                if m_pCurveData[iKey].fTime > fAniFrame:
                    i1 = (iKey > 0) ? iKey - 1 : 0
                    i2 = iKey
                    break

            if m_pCurveData[i1].fTime == m_pCurveData[i2].fTime:
                quat = m_pCurveData[i1].quat
            else:
                fLerpValue = (fAniFrame - m_pCurveData[i1].fTime) / (m_pCurveData[i2].fTime - m_pCurveData[i1].fTime)
                D3DXQuaternionSlerp((D3DXQUATERNION*)&quat, (D3DXQUATERNION*)&m_pCurveData[i1].quat, (D3DXQUATERNION*)&m_pCurveData[i2].quat, fLerpValue)
            RtQuatConvertToMatrix(quat, matWorld)

    v3Position: "RwV3d" = None
    if fAniFrame >= m_pCurveData[m_nTotalCurveCount - 1].fTime:
        v3Position = m_pCurveData[m_nTotalCurveCount - 1].pos
    else:
        i1 = 0, i2 = 0

        for iKey in range(0, m_nTotalCurveCount):
            if m_pCurveData[iKey].fTime > fAniFrame:
                i1 = (iKey > 0) ? iKey - 1 : 0
                i2 = iKey
                break

        if m_pCurveData[i1].fTime == m_pCurveData[i2].fTime:
            v3Position = m_pCurveData[i1].pos
        else:
            fLerpValue = (fAniFrame - m_pCurveData[i1].fTime) / (m_pCurveData[i2].fTime - m_pCurveData[i1].fTime)

            v3Position.x = m_pCurveData[i1].pos.x + fLerpValue * (m_pCurveData[i2].pos.x - m_pCurveData[i1].pos.x)
            v3Position.y = m_pCurveData[i1].pos.y + fLerpValue * (m_pCurveData[i2].pos.y - m_pCurveData[i1].pos.y)
            v3Position.z = m_pCurveData[i1].pos.z + fLerpValue * (m_pCurveData[i2].pos.z - m_pCurveData[i1].pos.z)

    v3Position *= fScale

    RwMatrixTranslate(matWorld, v3Position, rwCOMBINEPOSTCONCAT)


#------------------------------------------------------------------
#	FuncName	: Load
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Load(self, pFile) -> "RwBool":
    fread(m_Info, len(CNtlEffectSplinePath.INFO), 1, pFile)

    SetInfo(m_Info)

    fread(m_pControlPoint, len(SNTL_SPLINE_CONTROL_POINT), m_Info.nControlCount, pFile)

    fread(m_pCurveData, len(SNTL_SPLINE_CURVE_POINT), m_nTotalCurveCount, pFile)

    return True
