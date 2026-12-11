# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_effect_flicker.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_effect_flicker.cpp` (176 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_effect_flicker import *  # noqa: F403 (it is fine)

from gui_renderer import *  # noqa: F403 (it is fine)
from GuiUtil import *  # noqa: F403 (it is fine)

START_GUI

#//////////////////////////////////////////////////////////////////////////////////////////
# Constructor & Destructor

def __init__(self, arg1):
    Init()

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


#//////////////////////////////////////////////////////////////////////////////////////////
# Attribute

def SetSurface(self, surface) -> "VOID":
    m_surSurface = surface
    m_nVaryWidth = surface.m_Original.rtRect.GetWidth() / 2
    m_nVaryHeight = surface.m_Original.rtRect.GetHeight() / 2

def SetCenterPos(self, nPosX, nPosY) -> "VOID":
    m_nInitPosX = nPosX
    m_nInitPosY = nPosY

    m_surSurface.m_SnapShot.rtRect.left = m_nInitPosX - m_nVaryWidth
    m_surSurface.m_SnapShot.rtRect.top = m_nInitPosY - m_nVaryHeight
    m_surSurface.m_SnapShot.rtRect.right = m_nInitPosX + m_nVaryWidth
    m_surSurface.m_SnapShot.rtRect.bottom = m_nInitPosY + m_nVaryHeight

#//////////////////////////////////////////////////////////////////////////////////////////
# Operation

def Update(self, fElapsedTime) -> "VOID":
    if not m_bRun:
        return

    # Lifetime Check
    m_fCurrentTime += fElapsedTime

    if m_fLifeTime != 0.0:
        if m_fCurrentTime >= m_fLifeTime:
            if m_bRepeat:
                Reset()
            else:
                EndProc()
                return

    # Pulsetime Check
    m_fCurrentPulseTime += fElapsedTime

    if m_fCurrentPulseTime >= m_fPulseTime:
        m_bBeginState = not m_bBeginState
        m_fCurrentPulseTime -= m_fPulseTime

    # Apply
    if m_dwTypeFlag & TYPE_ALPHA:
        ApplyAlpha()

    if m_dwTypeFlag & TYPE_COLOR:
        ApplyColor()

    if m_dwTypeFlag & TYPE_SIZE:
        ApplySize()

def Render(self, arg1) -> "VOID":
    if m_bRun:
        g_GuiRenderer.RenderQueue( m_surSurface.m_SnapShot, m_surSurface.m_pTexture, m_bRenderTop )

#//////////////////////////////////////////////////////////////////////////////////////////
# Implementation

def Init(self, arg1) -> "VOID":
    m_fLifeTime = m_fPulseTime = m_fCurrentTime = m_fCurrentPulseTime = 0.0

    m_ucBeginAlpha = m_ucEndAlpha = 0
    m_uiBeginColor = m_uiEndColor = 0
    m_nBeginWidth = m_nEndWidth = m_nBeginHeight = m_nEndHeight = 0

    m_nInitPosX = m_nInitPosY = m_nVaryWidth = m_nVaryHeight = 0

    m_dwTypeFlag = 0

    m_bRun = False
    m_bRepeat = False
    m_bBeginState = True

    m_bRenderTop = False

def ApplyAlpha(self, arg1) -> "VOID":
    ucAlpha: "BYTE" = None

    if m_bBeginState:
        ucAlpha = ( GetResultLineInterpolation( m_fCurrentPulseTime, m_fPulseTime, m_ucBeginAlpha, m_ucEndAlpha ) + 0.5 )
    else:
        ucAlpha = ( GetResultLineInterpolation( m_fCurrentPulseTime, m_fPulseTime, m_ucEndAlpha, m_ucBeginAlpha ) + 0.5 )

    m_surSurface.m_SnapShot.uAlpha = ucAlpha

def ApplyColor(self, arg1) -> "VOID":
    BYTE ucRed, ucGreen, ucBlue

    if m_bBeginState:
        ucRed = ( GetResultLineInterpolation( m_fCurrentPulseTime, m_fPulseTime, ( GetRValue( m_uiBeginColor ) ), ( GetRValue( m_uiEndColor ) ) ) + 0.5)
        ucGreen = ( GetResultLineInterpolation( m_fCurrentPulseTime, m_fPulseTime, ( GetGValue( m_uiBeginColor ) ), ( GetGValue( m_uiEndColor ) ) ) + 0.5)
        ucBlue = ( GetResultLineInterpolation( m_fCurrentPulseTime, m_fPulseTime, ( GetBValue( m_uiBeginColor ) ), ( GetBValue( m_uiEndColor ) ) ) + 0.5)
    else:
        ucRed = ( GetResultLineInterpolation( m_fCurrentPulseTime, m_fPulseTime, ( GetRValue( m_uiEndColor ) ), ( GetRValue( m_uiBeginColor ) ) ) + 0.5 )
        ucGreen = ( GetResultLineInterpolation( m_fCurrentPulseTime, m_fPulseTime, ( GetGValue( m_uiEndColor ) ), ( GetGValue( m_uiBeginColor ) ) ) + 0.5 )
        ucBlue = ( GetResultLineInterpolation( m_fCurrentPulseTime, m_fPulseTime, ( GetBValue( m_uiEndColor ) ), ( GetBValue( m_uiBeginColor ) ) ) + 0.5 )

    m_surSurface.m_SnapShot.uRed = ucRed
    m_surSurface.m_SnapShot.uGreen = ucGreen
    m_surSurface.m_SnapShot.uBlend = ucBlue

def ApplySize(self, arg1) -> "VOID":
    INT nWidth, nHeight

    if m_bBeginState:
        nWidth = ( GetResultLineInterpolation( m_fCurrentPulseTime, m_fPulseTime, m_nBeginWidth, m_nEndWidth ) + 0.5 )
        nHeight = ( GetResultLineInterpolation( m_fCurrentPulseTime, m_fPulseTime, m_nBeginHeight, m_nEndHeight ) + 0.5 )
    else:
        nWidth = ( GetResultLineInterpolation( m_fCurrentPulseTime, m_fPulseTime, m_nEndWidth, m_nBeginWidth ) + 0.5 )
        nHeight = ( GetResultLineInterpolation( m_fCurrentPulseTime, m_fPulseTime, m_nEndHeight, m_nBeginHeight ) + 0.5 )

    m_nVaryWidth = nWidth / 2
    m_nVaryHeight = nHeight / 2

    m_surSurface.m_SnapShot.rtRect.left = m_nInitPosX - m_nVaryWidth
    m_surSurface.m_SnapShot.rtRect.top = m_nInitPosY - m_nVaryHeight
    m_surSurface.m_SnapShot.rtRect.right = m_nInitPosX + m_nVaryWidth
    m_surSurface.m_SnapShot.rtRect.bottom = m_nInitPosY + m_nVaryHeight

END_GUI
