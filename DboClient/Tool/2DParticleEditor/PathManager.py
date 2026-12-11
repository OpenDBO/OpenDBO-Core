# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/PathManager.py

Python module, lovingly hand-ported from `DboClient/Tool/2DParticleEditor/PathManager.cpp` (328 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Precompile
from stdafx import *  # noqa: F403 (it is fine)
from PathManager import *  # noqa: F403 (it is fine)

from position import *  # noqa: F403 (it is fine)

from pathpoint import *  # noqa: F403 (it is fine)

from 2DParticleApp import *  # noqa: F403 (it is fine)

dSAVE_BUFFER_SIZE = 4096
dPATH_MANAGER_TOOLTIP_WIDTH = 100
dPATH_MANAGER_TOOLTIP_HEIGHT = 50
dPATH_MANAGER_TOOLTIP_FONTSIZE = 90
dPATH_MANAGER_TOOLTIP_OFFSET_X = 20
dPATH_MANAGER_TOOLTIP_OFFSET_Y = 20

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pPath(NULL)
    def m_pCtrlPoint(arg0) -> ",":
        def m_pActiveValueItem(arg0) -> ",":
            def m_pStbToolTip(arg0) -> ",":
                def m_nCount() -> ",":
                    .ZeroMemory( m_sPathInfo, len( gui.SPathInfo ) )
                    m_pLinePath = None

def __del__(self):
    Destroy()

def Create(self, nCount) -> None:
    m_pPath = CPathPoint[nCount]
    m_pCtrlPoint = gui.SCtrlPoint[nCount]
    m_nCount = nCount

    for i in range(0, m_nCount):
        m_pPath[i].Create( 0, 0 )
        m_pCtrlPoint[i].fTime = 0.0
        m_pCtrlPoint[i].vPos.x = 0.0
        m_pCtrlPoint[i].vPos.y = 0.0
        m_pPath[i].SetNumber( i )

    CRectangle rect(0, 0, dPATH_MANAGER_TOOLTIP_WIDTH, dPATH_MANAGER_TOOLTIP_HEIGHT)

    m_pStbToolTip = gui.CStaticBox( rect, g_pGuiMgr, None )
    m_pStbToolTip.CreateFontStd( DETAIL_FONT, dPATH_MANAGER_TOOLTIP_FONTSIZE, DEFAULT_FONT_ATTR )
    m_pStbToolTip.SetEffectMode(TE_SHADOW)
    m_pStbToolTip.SetEffectColor(DEFAULT_SHADOW_EFFECT_VALUE)
    m_pStbToolTip.Enable( False )
    m_pStbToolTip.Show( False )

    # Background color
    surface: "gui.CSurface" = None
    surface.m_Original.rtRect.SetRectWH( 0, 0, dPATH_MANAGER_TOOLTIP_WIDTH, dPATH_MANAGER_TOOLTIP_HEIGHT )
    surface.m_Original.uRed = 255
    surface.m_Original.uGreen = 255
    surface.m_Original.uBlue = 255
    surface.m_Original.uAlpha = 255
    surface.m_Original.uBlend = 0
    surface.m_Original.UVs[0] = 0.0
    surface.m_Original.UVs[1] = 0.0
    surface.m_Original.UVs[2] = 1.0
    surface.m_Original.UVs[3] = 1.0

    surface.m_SnapShot.rtRect.SetRectWH( 0, 0, dPATH_MANAGER_TOOLTIP_WIDTH, dPATH_MANAGER_TOOLTIP_HEIGHT )
    surface.m_SnapShot.uRed = 0
    surface.m_SnapShot.uGreen = 0
    surface.m_SnapShot.uBlue = 0
    surface.m_SnapShot.uAlpha = 50
    surface.m_SnapShot.uBlend = 0
    surface.m_SnapShot.UVs[0] = 0.0
    surface.m_SnapShot.UVs[1] = 0.0
    surface.m_SnapShot.UVs[2] = 1.0
    surface.m_SnapShot.UVs[3] = 1.0

    m_pStbToolTip.AddSurface( surface )

    # 라인패스를 생성
    m_pLinePath = gui.CGuiLine()

def Destroy(self) -> None:
    if m_pPath:
        del m_pPath
        m_pPath = None

    if m_pCtrlPoint:
        del m_pCtrlPoint
        m_pCtrlPoint = None

    if m_pStbToolTip:
        del m_pStbToolTip
        m_pStbToolTip = None

    if m_pLinePath:
        del m_pLinePath
        m_pLinePath = None

def SetControlPoint(self, pCtrlPoint, nCount) -> None:
    Destroy()
    Create( nCount )

    memcpy( m_pCtrlPoint, pCtrlPoint, len( gui.SCtrlPoint ) * m_nCount )

    for i in range(0, m_nCount):
        m_pPath[i].SetPosition( CPos( m_pCtrlPoint[i].vPos.x + GetParticleApp().GetPBOffsetX(), m_pCtrlPoint[i].vPos.y + GetParticleApp().GetPBOffsetY() ))
        m_pPath[i].SetTime( m_pCtrlPoint[i].fTime )
        m_pPath[i].SetNumber( i )

def SetActivePathItem(self, pValueItem) -> None:
    m_pActiveValueItem = pValueItem

    BuildActivePathItem()

def DeActivePathItem(self) -> None:
    m_pActiveValueItem = None

    if m_pPath:
        del m_pPath
        m_pPath = None

    if m_pLinePath:
        m_pLinePath.Destroy()

def BuildActivePathItem(self) -> None:
    if not m_pActiveValueItem:
        return

    m_pActiveValueItem.GetValue( "path_type", m_sPathInfo.nType )
    m_pActiveValueItem.GetValue( "path_time", m_sPathInfo.fTime )
    m_pActiveValueItem.GetValue( "path_ctrlnum", m_sPathInfo.nCtrlNum )
    m_pActiveValueItem.GetValue( "path_curvesubnum", m_sPathInfo.nCurveSubNum )
    # 버퍼
    pCtrlPoint = gui.SCtrlPoint[m_sPathInfo.nCtrlNum]

    m_pActiveValueItem.GetValue( "path_ctrlpoint", pCtrlPoint, m_sPathInfo.nCtrlNum )

    SetControlPoint( pCtrlPoint, m_sPathInfo.nCtrlNum )

    del pCtrlPoint

    CreateActivePathLine()

def UpdateCurrentPathData(self) -> None:
    if m_pPath == None:
        return

    # Destroy
    if m_pCtrlPoint:
        del m_pCtrlPoint
        m_pCtrlPoint = None

    # Create
    m_pCtrlPoint = gui.SCtrlPoint[m_nCount]

    for i in range(0, m_nCount):
        m_pCtrlPoint[i].vPos.x = m_pPath[i].GetPosition().x - GetParticleApp().GetPBOffsetX()
        m_pCtrlPoint[i].vPos.y = m_pPath[i].GetPosition().y - GetParticleApp().GetPBOffsetY()
        m_pCtrlPoint[i].fTime = m_pPath[i].GetTime()

    # Path Line을 Update한다.
    CreateActivePathLine()

def SaveCurrentPathData(self) -> None:
    # Data가 없다.
    if m_pPath == None:
        return

    acBuffer = [None] * dSAVE_BUFFER_SIZE  # was CHAR[dSAVE_BUFFER_SIZE]

    strData: "CString" = None

    for i in range(0, m_nCount):
        sprintf_s( acBuffer, dSAVE_BUFFER_SIZE, "(%d,%d,%0.3f)", m_pPath[i].GetPosition().x - GetParticleApp().GetPBOffsetX(), m_pPath[i].GetPosition().y - GetParticleApp().GetPBOffsetY(), m_pPath[i].GetTime() )

        strData += acBuffer

        if i != m_nCount-1:
            strData += ","

    m_pActiveValueItem.AddValue( "path_ctrlpoint", strData.GetBuffer() )

def ShowToolTip(self, nPosX, nPosY, tcToolTip, bShow=True */) -> None:
    if m_pStbToolTip == None:
        return

    if bShow:
        m_pStbToolTip.SetPosition( nPosX+dPATH_MANAGER_TOOLTIP_OFFSET_X, nPosY+dPATH_MANAGER_TOOLTIP_OFFSET_Y )
        m_pStbToolTip.SetText( tcToolTip )
        m_pStbToolTip.Show( True )
    else:
        m_pStbToolTip.Show( False )

def SetTotalTime(self, fTime) -> None:
    for i in range(0, m_nCount):
        fCurrentTime = (i/ float(m_nCount-1) ) * fTime

        m_pPath[i].SetTime( fCurrentTime )

#
# \brief Offset이 바뀌면 실제 데이터는 변경하지 않고 Rendering 되는 아이템들 속성만 변경한다.
def RefreshOffsetData(self) -> None:
    if m_pPath == None:
        return

    # Control point
    for i in range(0, m_nCount):
        nNewX = m_pCtrlPoint[i].vPos.x + GetParticleApp().GetPBOffsetX()
        nNewY = m_pCtrlPoint[i].vPos.y + GetParticleApp().GetPBOffsetY()

        m_pPath[i].SetPosition( CPos( nNewX, nNewY ))
        m_pPath[i].SetTime( m_pCtrlPoint[i].fTime )
        m_pPath[i].SetNumber( i )

    # Curve Point
    nCount = m_GuiPath.GetCurveCount()
    if nCount > 0:
        pCurve = m_GuiPath.GetCurvePoint()

        for i in range(0, nCount):
            nNewCurveX = pCurve[i].vPos.x + GetParticleApp().GetPBOffsetX()
            nNewCurveY = pCurve[i].vPos.y + GetParticleApp().GetPBOffsetY()
            m_pLinePath.SetLineAt( i, nNewCurveX, nNewCurveY )

def GetCount(self) -> "int":
    return m_nCount

#
# \brief 현재의 Active Item에 맞춘 Path의 Line을 세팅한다.
def CreateActivePathLine(self) -> None:
    m_GuiPath.SetPath( m_sPathInfo, m_pCtrlPoint )

    nCount = m_GuiPath.GetCurveCount()
    if nCount > 0:
        pCurve = m_GuiPath.GetCurvePoint()

        pRenderItem = gui.SLineItem[nCount]

        for i in range(0, nCount):
            pRenderItem[i].x = pCurve[i].vPos.x + GetParticleApp().GetPBOffsetX()
            pRenderItem[i].y = pCurve[i].vPos.y + GetParticleApp().GetPBOffsetY()

        m_pLinePath.SetLine( pRenderItem, nCount )

        del pRenderItem


def DestroyActivePathLine(self) -> None:
    if m_pLinePath:
        m_pLinePath.Destroy()

def Render(self) -> None:
    if m_pLinePath:
        m_pLinePath.Render()
