# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/PathPoint.py

Python module, lovingly hand-ported from `DboClient/Tool/2DParticleEditor/PathPoint.cpp` (268 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Precompile
from stdafx import *  # noqa: F403 (it is fine)
from PathPoint import *  # noqa: F403 (it is fine)

# Core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)

# Editor
from 2DParticleGlobal import *  # noqa: F403 (it is fine)

from 2DParticleApp import *  # noqa: F403 (it is fine)
from PathManager import *  # noqa: F403 (it is fine)


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pPanPoint( NULL )
    def m_pStbNum(arg0) -> ",":
        def m_fTime(f) -> ",":
            memset( m_Pos, 0, len( CPos ) )
            memset( m_atcToolTip, 0, len( TCHAR ) * dPATH_POINT_TOOLTIP_SIZE )
            m_nIndex = 0

def __init__(self, nX, nY):
    super().__init__()  # was a C++ initializer list: m_pPanPoint( NULL )
    def m_pStbNum(arg0) -> ",":
        def m_fTime(f) -> ",":
            m_Pos.x = nX
            m_Pos.y = nY
            memset( m_atcToolTip, 0, len( TCHAR ) * dPATH_POINT_TOOLTIP_SIZE )
            SetPosition( m_Pos )
            m_nIndex = 0

def __init__(self, pos):
    super().__init__()  # was a C++ initializer list: m_pPanPoint( NULL )
    def m_pStbNum(arg0) -> ",":
        m_Pos = pos
        memset( m_atcToolTip, 0, len( TCHAR ) * dPATH_POINT_TOOLTIP_SIZE )
        SetPosition( m_Pos )
        m_nIndex = 0

def __del__(self):
    Destroy()

def SetPosition(self, pos) -> None:
    m_Pos = pos

    nNewX = m_Pos.x - ( m_pPanPoint.GetWidth()/2 )
    nNewY = m_Pos.y - ( m_pPanPoint.GetHeight()/2 )

    if m_pPanPoint:
        m_pPanPoint.SetPosition( nNewX, nNewY )

    nNewX = m_Pos.x - ( m_pStbNum.GetWidth()/2 )
    nNewY = m_Pos.y - ( m_pStbNum.GetHeight()/2 )

    if m_pStbNum:
        m_pStbNum.SetPosition( nNewX, nNewY )

    if m_byState == STATE_FOCUS or m_byState == STATE_DOWN:
        UpdateToolTip()

def SetNumber(self, nNumber) -> None:
    m_nIndex = nNumber

    if m_pStbNum:
        m_pStbNum.SetText( m_nIndex )

def ClearNumber(self) -> None:
    if m_pStbNum:
        m_pStbNum.Clear()

def Create(self, nX, nY) -> None:
    Destroy()

    m_Pos.x = nX
    m_Pos.y = nY

    rect: "CRectangle" = None
    rect.SetRectWH( nX, nY, dPATH_POINT_WIDTH, dPATH_POINT_HEIGHT )
    m_pPanPoint = gui.CPanel( rect, g_pGuiMgr, None )

    rect.SetRectWH( nX, nY, dPATH_POINT_STB_WIDTH, dPATH_POINT_STB_HEIGHT )
    m_pStbNum = gui.CStaticBox( rect, g_pGuiMgr, None )
    m_pStbNum.CreateFontStd( DETAIL_FONT, dPATH_POINT_FONT_SIZE, DEFAULT_FONT_ATTR)
    m_pStbNum.SetTextStyle( COMP_TEXT_VERTICAL_CENTER | COMP_TEXT_CENTER )
    m_pStbNum.SetEffectMode(TE_SHADOW)
    m_pStbNum.SetEffectColor(DEFAULT_SHADOW_EFFECT_VALUE)
    m_pStbNum.Enable( False )

    surface: "gui.CSurface" = None
    .ZeroMemory( surface, len( gui.CSurface ) )

    surface.m_Original.rtRect.SetRectWH( 0, 0, dPATH_POINT_WIDTH, dPATH_POINT_HEIGHT )
    surface.m_Original.uRed = 255
    surface.m_Original.uGreen = 255
    surface.m_Original.uBlue = 255
    surface.m_Original.uAlpha = 255
    surface.m_Original.UVs[0] = 0.0
    surface.m_Original.UVs[1] = 0.0
    surface.m_Original.UVs[2] = 1.0
    surface.m_Original.UVs[3] = 1.0
    surface.m_Original.uBlend = 0

    surface.m_SnapShot.rtRect.SetRectWH( 0, 0, dPATH_POINT_WIDTH, dPATH_POINT_HEIGHT )
    surface.m_SnapShot.uRed = 255
    surface.m_SnapShot.uGreen = 0
    surface.m_SnapShot.uBlue = 0
    surface.m_SnapShot.uAlpha = 128
    surface.m_SnapShot.UVs[0] = 0.0
    surface.m_SnapShot.UVs[1] = 0.0
    surface.m_SnapShot.UVs[2] = 1.0
    surface.m_SnapShot.UVs[3] = 1.0
    surface.m_SnapShot.uBlend = 0

    m_pPanPoint.AddSurface( surface )

    m_slotMouseEnter = m_pPanPoint.SigMouseEnter().Connect( self, CPathPoint.OnMouseEnter )
    m_slotMouseLeave = m_pPanPoint.SigMouseLeave().Connect( self, CPathPoint.OnMouseLeave )
    m_slotMouseMove = m_pPanPoint.SigMouseMove().Connect( self, CPathPoint.OnMouseMove )
    m_slotMouseUp = m_pPanPoint.SigMouseUp().Connect( self, CPathPoint.OnMouseUp )
    m_slotMouseDown = m_pPanPoint.SigMouseDown().Connect( self, CPathPoint.OnMouseDown )

    m_pPanPoint.Show( True )
    m_pStbNum.Show( True )

def Destroy(self) -> None:
    if m_pPanPoint:
        del m_pPanPoint
        m_pPanPoint = None

    if m_pStbNum:
        del m_pStbNum
        m_pStbNum = None

def SetColor(self, uRed, uGreen, uBlue) -> None:
    m_pPanPoint.SetColor( uRed, uGreen, uBlue )

def SetAlpha(self, uAlpha) -> None:
    m_pPanPoint.SetAlpha( uAlpha )

def OnMouseEnter(self, pComponent) -> None:
    if pComponent == m_pPanPoint:
        if m_byState != STATE_DOWN:
            SetState( STATE_FOCUS )

def OnMouseMove(self, nFlags, nX, nY) -> None:
    if m_byState == STATE_DOWN:
        rect = m_pPanPoint.GetScreenRect()

        SetPosition( CPos( rect.left + nX, rect.top + nY ) )

def OnMouseUp(self, key) -> None:
    if m_byState == STATE_DOWN:
        if key.m_nID == UD_LEFT_BUTTON:
            CPathManager.GetInstance().UpdateCurrentPathData()
            CPathManager.GetInstance().SaveCurrentPathData()

            SetState( STATE_FOCUS )
            m_pPanPoint.ReleaseMouse()

def OnMouseDown(self, key) -> None:
    if m_byState == STATE_FOCUS:
        if key.m_nID == UD_LEFT_BUTTON:
            SetState( STATE_DOWN )
            m_pPanPoint.CaptureMouse()

def OnMouseLeave(self, pComponent) -> None:
    if pComponent == m_pPanPoint:
        if m_byState != STATE_DOWN:
            SetState( STATE_NORMAL )

def SetState(self, byState) -> None:
    m_byState = byState

    match byState:
        case STATE_NORMAL:
            SetColor( 255, 0, 0 )
        UpdateToolTip( False )
        break
        case STATE_FOCUS:
            SetColor( 255, 128, 128 )
        UpdateToolTip()
        break
        case STATE_DOWN:
            SetColor( 255, 255, 255 )
        break

def GetPosition(self) -> "CPos":
    return m_Pos

def SetTime(self, fTime) -> None:
    m_fTime = fTime

def GetTime(self) -> "float":
    return m_fTime

def UpdateToolTip(self, bShow=True */) -> None:
    _stprintf_s( m_atcToolTip, dPATH_POINT_TOOLTIP_SIZE, _T("I:%d\\nX:%d Y:%d\\nT:%0.3f"), m_nIndex, m_Pos.x - GetParticleApp().GetPBOffsetX(), m_Pos.y - GetParticleApp().GetPBOffsetY(), m_fTime )

    CPathManager.GetInstance().ShowToolTip( m_Pos.x, m_Pos.y, m_atcToolTip, bShow )
