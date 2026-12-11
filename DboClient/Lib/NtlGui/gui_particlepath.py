# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_particlepath.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_particlepath.cpp` (237 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from GuiUtil import *  # noqa: F403 (it is fine)
from gui_particlepath import *  # noqa: F403 (it is fine)
from gui_surfacemanager import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

START_GUI

def __init__(self):
    memset( m_sPathInfo, 0, len( SPathInfo ) )
    m_pCtrlPoint = None
    m_pCurvePoint = None
    m_nCurveCount = 0

def __del__(self):
    Destroy()

def Destroy(self) -> None:
    memset( m_sPathInfo, 0, len( SPathInfo ) )

    NTL_DELETE( m_pCtrlPoint )
    NTL_DELETE( m_pCurvePoint )

    m_nCurveCount = 0

def SetPath(self, sInfo, pCtrlPoint) -> None:
    Destroy()

    memcpy( m_sPathInfo, sInfo, len( SPathInfo ) )

    m_pCtrlPoint = NTL_NEW SCtrlPoint[m_sPathInfo.nCtrlNum]
    memcpy( m_pCtrlPoint, pCtrlPoint, len( SCtrlPoint ) * m_sPathInfo.nCtrlNum )

    # Build Spline ( or Line )
    match m_sPathInfo.nType:
        case PATH_LINE:
            BuildCurveCount()
        BuildLinePoint()
        BuildCurveTime()
        break
        case PATH_CATMULLROM:
            BuildCurveCount()
        BuildCurvePoint()
        BuildCurveTime()
        break

#
# \brief 현재 time에 알맞는 위치를 가지고 온다.
# \param fTime		(float) 현재의 time
# \param v2dPos		(RwV2d&) 위치가 출력될 벡터 포인터
# \param bLoop		(BOOL) 루프 여부
def FrameMove(self, fTime, pV2dPos, bLoop) -> None:
    if bLoop:
        fTime = fmod( fTime, m_pCurvePoint[m_nCurveCount - 1].fTime )

    if fTime >= m_pCurvePoint[m_nCurveCount-1].fTime:
        (*pV2dPos) = m_pCurvePoint[m_nCurveCount-1].vPos
    else:
        int nPrevPos, nNextPos
        for i in range(0, m_nCurveCount):
            if fTime < m_pCurvePoint[i].fTime:
                nPrevPos = ( i > 0 ) ? i - 1 : 0
                nNextPos = i
                break

        if m_pCurvePoint[nPrevPos].fTime == m_pCurvePoint[nNextPos].fTime:
            (*pV2dPos) = m_pCurvePoint[nPrevPos].vPos
        else:
            # 현재 타임이 nPrevPos와 nNextPos 에서 가지는 보간 비율을 계산
            fLerpValue = (fTime - m_pCurvePoint[nPrevPos].fTime) / (m_pCurvePoint[nNextPos].fTime - m_pCurvePoint[nPrevPos].fTime)

            RwV2dLineInterpolation( pV2dPos, m_pCurvePoint[nPrevPos].vPos, m_pCurvePoint[nNextPos].vPos, fLerpValue, 1.0 )

def BuildCurveCount(self) -> None:
    m_nCurveCount = (m_sPathInfo.nCtrlNum-1) * m_sPathInfo.nCurveSubNum + 1

    m_pCurvePoint = NTL_NEW SCurvePoint[m_nCurveCount]
    memset( m_pCurvePoint, 0, len( SCurvePoint ) * m_nCurveCount )

def BuildCurveTime(self) -> None:
    nIdx = 0
    RwInt32 i0, i1

    for i in range(0, m_sPathInfo.nCtrlNum):
        # For each subdivision
        for j in range(0, m_sPathInfo.nCurveSubNum):
            if nIdx >= m_nCurveCount:
                continue

            i0 = i
            i1 = i+1

            fLerp = j / m_sPathInfo.nCurveSubNum

            m_pCurvePoint[nIdx].fTime = GetResultLineInterpolation( fLerp, 1.0, m_pCtrlPoint[i0].fTime, m_pCtrlPoint[i1].fTime )

            nIdx += 1

def BuildLinCount(self) -> None:
    m_nCurveCount = (m_sPathInfo.nCtrlNum-1) * m_sPathInfo.nCurveSubNum + 1

    m_pCurvePoint = NTL_NEW SCurvePoint[m_nCurveCount]
    memset( m_pCurvePoint, 0, len( SCurvePoint ) * m_nCurveCount )

def BuildLinePoint(self) -> None:
    nIdx = 0
    int i0, i1

    for i in range(0, m_sPathInfo.nCtrlNum):
        # For each subdivision
        for j in range(0, m_sPathInfo.nCurveSubNum):
            if nIdx >= m_nCurveCount:
                continue

            fWeightValue = 0.5
            if m_sPathInfo.nCurveSubNum > 0:
                fWeightValue = j / m_sPathInfo.nCurveSubNum

            i0 = i
            i1 = (i+1 >= m_sPathInfo.nCtrlNum) ? m_sPathInfo.nCtrlNum-1 : i+1

            if i0 < 0:
                i0 = 0
            if i1 < 0:
                i1 = 0

            gui.RwV2dLineInterpolation( m_pCurvePoint[nIdx].vPos, m_pCtrlPoint[i0].vPos, m_pCtrlPoint[i1].vPos, fWeightValue, 1.0 )

            nIdx += 1

def BuildCurvePoint(self) -> None:
    nIdx = 0
    int i0, i1, i2, i3

    for i in range(-1, m_sPathInfo.nCtrlNum):
        # For each subdivision
        for j in range(0, m_sPathInfo.nCurveSubNum):
            if nIdx >= m_nCurveCount:
                continue

            fWeightValue = 0.5
            if m_sPathInfo.nCurveSubNum > 0:
                fWeightValue = j / m_sPathInfo.nCurveSubNum

            i0 = i
            i1 = (i+1 >= m_sPathInfo.nCtrlNum) ? m_sPathInfo.nCtrlNum-1 : i+1
            i2 = (i+2 >= m_sPathInfo.nCtrlNum) ? m_sPathInfo.nCtrlNum-1 : i+2
            i3 = (i+3 >= m_sPathInfo.nCtrlNum) ? m_sPathInfo.nCtrlNum-1 : i+3

            if i0 < 0:
                i0 = 0
            if i1 < 0:
                i1 = 0
            if i2 < 0:
                i2 = 0
            if i3 < 0:
                i3 = 0

            D3DXVec3CatmullRom( (D3DXVECTOR3*)&m_pCurvePoint[nIdx].vPos, (D3DXVECTOR3*)&m_pCtrlPoint[i0].vPos, (D3DXVECTOR3*)&m_pCtrlPoint[i1].vPos, (D3DXVECTOR3*)&m_pCtrlPoint[i2].vPos, (D3DXVECTOR3*)&m_pCtrlPoint[i3].vPos, fWeightValue )

            nIdx += 1

def GetCurveCount(self) -> "int":
    return m_nCurveCount

def GetCurvePoint(self) -> "SCurvePoint":
    if m_pCurvePoint:
        return m_pCurvePoint
    else:
        return None



END_GUI
