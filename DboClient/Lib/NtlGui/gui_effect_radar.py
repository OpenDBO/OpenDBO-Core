# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_effect_radar.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_effect_radar.cpp` (544 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_effect_radar import *  # noqa: F403 (it is fine)
from gui_renderer import *  # noqa: F403 (it is fine)

RADAREFFECT_UPDATETIME = 0

START_GUI

def __init__(self, arg1):
    memset( m_triOriginal, 0, len( TriSnapShot ) * 8 )
    memset( m_triSnapShot, 0, len( TriSnapShot ) * 8 )

    m_pTexture = None

    m_fUpdateElapsedTime = 0
    m_fEffectTime = 0
    m_nState = 0

    m_nWidth = 0
    m_nHeight = 0
    m_fUVWidth = 0.0
    m_fUVHeight = 0.0

    m_bShow = False
    m_bClockDirFill = False
    m_bRotDirClock = True
    m_bClipping = False

    m_fpCalcProc[0] = CRadarEffect.CalcProc0
    m_fpCalcProc[1] = CRadarEffect.CalcProc1
    m_fpCalcProc[2] = CRadarEffect.CalcProc2
    m_fpCalcProc[3] = CRadarEffect.CalcProc3
    m_fpCalcProc[4] = CRadarEffect.CalcProc4
    m_fpCalcProc[5] = CRadarEffect.CalcProc5
    m_fpCalcProc[6] = CRadarEffect.CalcProc6
    m_fpCalcProc[7] = CRadarEffect.CalcProc7

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def SetPosition(self, nPosX, nPosY) -> "VOID":
    if m_bShow:
        nDiffX = nPosX - m_triOriginal[7].ptPos[0].x
        nDiffY = nPosY - m_triOriginal[7].ptPos[2].y

        for i in range(0, 8):
            for j in range(0, 3):
                m_triSnapShot[i].ptPos[j].x += nDiffX
                m_triSnapShot[i].ptPos[j].y += nDiffY
    else:
        m_triSnapShot[0].ptPos[0].y = m_triSnapShot[0].ptPos[2].y = m_triSnapShot[1].ptPos[0].y =
        m_triSnapShot[6].ptPos[2].y = m_triSnapShot[7].ptPos[0].y = m_triSnapShot[7].ptPos[2].y = nPosY

        m_triSnapShot[2].ptPos[2].y = m_triSnapShot[3].ptPos[0].y = m_triSnapShot[3].ptPos[2].y =
        m_triSnapShot[4].ptPos[0].y = m_triSnapShot[4].ptPos[2].y = m_triSnapShot[5].ptPos[0].y = nPosY + m_nHeight

        m_triSnapShot[4].ptPos[2].x = m_triSnapShot[5].ptPos[0].x = m_triSnapShot[5].ptPos[2].x =
        m_triSnapShot[6].ptPos[0].x = m_triSnapShot[6].ptPos[2].x = m_triSnapShot[7].ptPos[0].x = nPosX

        m_triSnapShot[0].ptPos[2].x = m_triSnapShot[1].ptPos[0].x = m_triSnapShot[1].ptPos[2].x =
        m_triSnapShot[2].ptPos[0].x = m_triSnapShot[2].ptPos[2].x = m_triSnapShot[3].ptPos[0].x = nPosX + m_nWidth

        m_triSnapShot[0].ptPos[1].x = m_triSnapShot[1].ptPos[1].x = m_triSnapShot[2].ptPos[1].x =
        m_triSnapShot[3].ptPos[1].x = m_triSnapShot[4].ptPos[1].x = m_triSnapShot[5].ptPos[1].x =
        m_triSnapShot[6].ptPos[1].x = m_triSnapShot[7].ptPos[1].x = m_triSnapShot[0].ptPos[0].x =
        m_triSnapShot[7].ptPos[2].x = m_triSnapShot[3].ptPos[2].x = m_triSnapShot[4].ptPos[0].x = nPosX + m_nWidth / 2

        m_triSnapShot[0].ptPos[1].y = m_triSnapShot[1].ptPos[1].y = m_triSnapShot[2].ptPos[1].y =
        m_triSnapShot[3].ptPos[1].y = m_triSnapShot[4].ptPos[1].y = m_triSnapShot[5].ptPos[1].y =
        m_triSnapShot[6].ptPos[1].y = m_triSnapShot[7].ptPos[1].y = m_triSnapShot[1].ptPos[2].y =
        m_triSnapShot[2].ptPos[0].y = m_triSnapShot[5].ptPos[2].y = m_triSnapShot[6].ptPos[0].y = nPosY + m_nHeight / 2

    m_triOriginal[0].ptPos[0].y = m_triOriginal[0].ptPos[2].y = m_triOriginal[1].ptPos[0].y =
    m_triOriginal[6].ptPos[2].y = m_triOriginal[7].ptPos[0].y = m_triOriginal[7].ptPos[2].y = nPosY

    m_triOriginal[2].ptPos[2].y = m_triOriginal[3].ptPos[0].y = m_triOriginal[3].ptPos[2].y =
    m_triOriginal[4].ptPos[0].y = m_triOriginal[4].ptPos[2].y = m_triOriginal[5].ptPos[0].y = nPosY + m_nHeight

    m_triOriginal[4].ptPos[2].x = m_triOriginal[5].ptPos[0].x = m_triOriginal[5].ptPos[2].x =
    m_triOriginal[6].ptPos[0].x = m_triOriginal[6].ptPos[2].x = m_triOriginal[7].ptPos[0].x = nPosX

    m_triOriginal[0].ptPos[2].x = m_triOriginal[1].ptPos[0].x = m_triOriginal[1].ptPos[2].x =
    m_triOriginal[2].ptPos[0].x = m_triOriginal[2].ptPos[2].x = m_triOriginal[3].ptPos[0].x = nPosX + m_nWidth

    m_triOriginal[0].ptPos[1].x = m_triOriginal[1].ptPos[1].x = m_triOriginal[2].ptPos[1].x =
    m_triOriginal[3].ptPos[1].x = m_triOriginal[4].ptPos[1].x = m_triOriginal[5].ptPos[1].x =
    m_triOriginal[6].ptPos[1].x = m_triOriginal[7].ptPos[1].x = m_triOriginal[0].ptPos[0].x =
    m_triOriginal[7].ptPos[2].x = m_triOriginal[3].ptPos[2].x = m_triOriginal[4].ptPos[0].x = nPosX + m_nWidth / 2

    m_triOriginal[0].ptPos[1].y = m_triOriginal[1].ptPos[1].y = m_triOriginal[2].ptPos[1].y =
    m_triOriginal[3].ptPos[1].y = m_triOriginal[4].ptPos[1].y = m_triOriginal[5].ptPos[1].y =
    m_triOriginal[6].ptPos[1].y = m_triOriginal[7].ptPos[1].y = m_triOriginal[1].ptPos[2].y =
    m_triOriginal[2].ptPos[0].y = m_triOriginal[5].ptPos[2].y = m_triOriginal[6].ptPos[0].y = nPosY + m_nHeight / 2

def SetSurface(self, surface) -> "VOID":
    m_nWidth = surface.m_Original.rtRect.GetWidth()
    m_nHeight= surface.m_Original.rtRect.GetHeight()
    m_fUVWidth = surface.m_Original.UVs[2] - surface.m_Original.UVs[0]
    m_fUVHeight = surface.m_Original.UVs[3] - surface.m_Original.UVs[1]

    # Position
    m_triOriginal[0].ptPos[0].y = m_triOriginal[0].ptPos[2].y = m_triOriginal[1].ptPos[0].y =
    m_triOriginal[6].ptPos[2].y = m_triOriginal[7].ptPos[0].y = m_triOriginal[7].ptPos[2].y = surface.m_Original.rtRect.top

    m_triOriginal[2].ptPos[2].y = m_triOriginal[3].ptPos[0].y = m_triOriginal[3].ptPos[2].y =
    m_triOriginal[4].ptPos[0].y = m_triOriginal[4].ptPos[2].y = m_triOriginal[5].ptPos[0].y = surface.m_Original.rtRect.bottom

    m_triOriginal[4].ptPos[2].x = m_triOriginal[5].ptPos[0].x = m_triOriginal[5].ptPos[2].x =
    m_triOriginal[6].ptPos[0].x = m_triOriginal[6].ptPos[2].x = m_triOriginal[7].ptPos[0].x = surface.m_Original.rtRect.left

    m_triOriginal[0].ptPos[2].x = m_triOriginal[1].ptPos[0].x = m_triOriginal[1].ptPos[2].x =
    m_triOriginal[2].ptPos[0].x = m_triOriginal[2].ptPos[2].x = m_triOriginal[3].ptPos[0].x = surface.m_Original.rtRect.right

    m_triOriginal[0].ptPos[1].x = m_triOriginal[1].ptPos[1].x = m_triOriginal[2].ptPos[1].x =
    m_triOriginal[3].ptPos[1].x = m_triOriginal[4].ptPos[1].x = m_triOriginal[5].ptPos[1].x =
    m_triOriginal[6].ptPos[1].x = m_triOriginal[7].ptPos[1].x = m_triOriginal[0].ptPos[0].x =
    m_triOriginal[7].ptPos[2].x = m_triOriginal[3].ptPos[2].x = m_triOriginal[4].ptPos[0].x = surface.m_Original.rtRect.left + m_nWidth / 2

    m_triOriginal[0].ptPos[1].y = m_triOriginal[1].ptPos[1].y = m_triOriginal[2].ptPos[1].y =
    m_triOriginal[3].ptPos[1].y = m_triOriginal[4].ptPos[1].y = m_triOriginal[5].ptPos[1].y =
    m_triOriginal[6].ptPos[1].y = m_triOriginal[7].ptPos[1].y = m_triOriginal[1].ptPos[2].y =
    m_triOriginal[2].ptPos[0].y = m_triOriginal[5].ptPos[2].y = m_triOriginal[6].ptPos[0].y = surface.m_Original.rtRect.top + m_nHeight / 2

    # UVs
    m_triOriginal[0].UVs[1] = m_triOriginal[0].UVs[5] = m_triOriginal[1].UVs[1] =
    m_triOriginal[6].UVs[5] = m_triOriginal[7].UVs[1] = m_triOriginal[7].UVs[5] = surface.m_Original.UVs[1]

    m_triOriginal[2].UVs[5] = m_triOriginal[3].UVs[1] = m_triOriginal[3].UVs[5] =
    m_triOriginal[4].UVs[1] = m_triOriginal[4].UVs[5] = m_triOriginal[5].UVs[1] = surface.m_Original.UVs[3]

    m_triOriginal[4].UVs[4] = m_triOriginal[5].UVs[0] = m_triOriginal[5].UVs[4] =
    m_triOriginal[6].UVs[0] = m_triOriginal[6].UVs[4] = m_triOriginal[7].UVs[0] = surface.m_Original.UVs[0]

    m_triOriginal[0].UVs[4] = m_triOriginal[1].UVs[0] = m_triOriginal[1].UVs[4] =
    m_triOriginal[2].UVs[0] = m_triOriginal[2].UVs[4] = m_triOriginal[3].UVs[0] = surface.m_Original.UVs[2]

    m_triOriginal[0].UVs[2] = m_triOriginal[1].UVs[2] = m_triOriginal[2].UVs[2] =
    m_triOriginal[3].UVs[2] = m_triOriginal[4].UVs[2] = m_triOriginal[5].UVs[2] =
    m_triOriginal[6].UVs[2] = m_triOriginal[7].UVs[2] = m_triOriginal[0].UVs[0] =
    m_triOriginal[7].UVs[4] = m_triOriginal[3].UVs[4] = m_triOriginal[4].UVs[0] = surface.m_Original.UVs[0] + m_fUVWidth / 2

    m_triOriginal[0].UVs[3] = m_triOriginal[1].UVs[3] = m_triOriginal[2].UVs[3] =
    m_triOriginal[3].UVs[3] = m_triOriginal[4].UVs[3] = m_triOriginal[5].UVs[3] =
    m_triOriginal[6].UVs[3] = m_triOriginal[7].UVs[3] = m_triOriginal[1].UVs[5] =
    m_triOriginal[2].UVs[1] = m_triOriginal[5].UVs[5] = m_triOriginal[6].UVs[1] = surface.m_Original.UVs[1] + m_fUVHeight / 2

    # Etc
    for i in range(0, NUM_TRIANGLE):
        m_triOriginal[i].uRed = surface.m_Original.uRed
        m_triOriginal[i].uGreen = surface.m_Original.uGreen
        m_triOriginal[i].uBlue = surface.m_Original.uBlue
        m_triOriginal[i].uAlpha = surface.m_Original.uAlpha
        m_triOriginal[i].uBlend = surface.m_Original.uBlend

    m_pTexture = surface.m_pTexture

def StartProc(self, fEffectTime, bDirClock=True */, bFill=False */) -> "BOOL":
    if m_nWidth <= 0 or m_nHeight <= 0:
        return False

    m_bShow = True
    m_nState = 0
    m_fUpdateElapsedTime = 0.0
    m_fEffectTime = fEffectTime
    SetAttribute( bDirClock, bFill )

    for i in range(0, NUM_TRIANGLE):
        m_triSnapShot[i] = m_triOriginal[i]

    return True

def EndProc(self) -> None:
    m_bShow = False

def Update(self, fCurrentTime) -> "VOID":
    if not m_bShow:
        return

    if fCurrentTime - m_fUpdateElapsedTime < RADAREFFECT_UPDATETIME:
        return

    if fCurrentTime >= m_fEffectTime:
        return

    fTempTime = m_bRotDirClock ? fCurrentTime : ( m_fEffectTime - fCurrentTime )
    tValue = fTempTime / m_fEffectTime
    fRadian = ( tValue * 360.0 ) * ( 3.141592654 / 180.0 )

    D3DXVECTOR3 vecInitial( 0, 2, 0 )
    vecResult: "D3DXVECTOR4" = None
    matRot: "D3DXMATRIXA16" = None

    D3DXMatrixRotationZ( matRot, -fRadian )
    D3DXVec3Transform( vecResult, vecInitial, matRot )

    nState = ( tValue * 8 )
    bFirst = False

    if nState != bFirst:
        bFirst = True
        m_nState = nState

    (self.*m_fpCalcProc[m_nState])( vecResult.y / vecResult.x, bFirst )

    m_fUpdateElapsedTime = fCurrentTime

def Render(self, arg1) -> "VOID":
    if m_bShow:
        pClippingRect = None

        if m_bClipping:
            pClippingRect = m_rtClipping

        if m_bClockDirFill:
            for i in range(0, m_nState + 1):
                #if( m_bClipping )
                #{
                #	if( !m_rtClipping.PtInRect( m_triSnapShot[i].ptPos[1] ) )
                #		continue;
                #}
                g_GuiRenderer.RenderBuffer( m_triSnapShot[i], m_pTexture, pClippingRect )
        else:
            while True:  # was: for(INT i = NUM_TRIANGLE - 1 ; i >= m_nState ; --i)  TODO(snake): figure out what this loop does
                #if( m_bClipping )
                #{
                #	if( !m_rtClipping.PtInRect( m_triSnapShot[i].ptPos[1] ) )
                #		continue;
                #}

                g_GuiRenderer.RenderBuffer( m_triSnapShot[i], m_pTexture, pClippingRect )

def SetClippingMode(self, bClipping) -> "VOID":
    m_bClipping = bClipping

def SetClippingRect(self, rtRect) -> "VOID":
    m_rtClipping = rtRect

def CalcProc0(self, fGradient, bFirst) -> "VOID":
    fIntersectX = 1 / fGradient

    nRelX = ( GetRelativeValue( fIntersectX, m_nWidth ) )
    fRelU = GetRelativeValue( fIntersectX, m_fUVWidth )

    if m_bClockDirFill:
        m_triSnapShot[0].ptPos[2].x = m_triOriginal[7].ptPos[0].x + nRelX
        m_triSnapShot[0].UVs[4] = m_triOriginal[7].UVs[0] + fRelU
    else:
        if bFirst:
            m_triSnapShot[1].ptPos[0].y = m_triOriginal[1].ptPos[0].y
            m_triSnapShot[1].UVs[1] = m_triOriginal[1].UVs[1]

        m_triSnapShot[0].ptPos[0].x = m_triOriginal[7].ptPos[0].x + nRelX
        m_triSnapShot[0].UVs[0] = m_triOriginal[7].UVs[0] + fRelU

def CalcProc1(self, fGradient, bFirst) -> "VOID":
    fInterSectY = -fGradient

    nRelY = ( GetRelativeValue( fInterSectY, m_nHeight ) )
    fRelV = GetRelativeValue( fInterSectY, m_fUVHeight)

    if m_bClockDirFill:
        if bFirst:
            m_triSnapShot[0].ptPos[2].x = m_triOriginal[0].ptPos[2].x
            m_triSnapShot[0].UVs[4] = m_triOriginal[0].UVs[4]

        m_triSnapShot[1].ptPos[2].y = m_triOriginal[7].ptPos[0].y + nRelY
        m_triSnapShot[1].UVs[5] = m_triOriginal[7].UVs[1] + fRelV
    else:
        if bFirst:
            m_triSnapShot[2].ptPos[0].y = m_triOriginal[2].ptPos[0].y
            m_triSnapShot[2].UVs[1] = m_triOriginal[2].UVs[1]

        m_triSnapShot[1].ptPos[0].y = m_triOriginal[7].ptPos[0].y + nRelY
        m_triSnapShot[1].UVs[1] = m_triOriginal[7].UVs[1] + fRelV

def CalcProc2(self, fGradient, bFirst) -> "VOID":
    fInterSectY = -fGradient

    nRelY = ( GetRelativeValue( fInterSectY, m_nHeight ) )
    fRelV = GetRelativeValue( fInterSectY, m_fUVHeight )

    if m_bClockDirFill:
        if bFirst:
            m_triSnapShot[1].ptPos[2].y = m_triOriginal[1].ptPos[2].y
            m_triSnapShot[1].UVs[5] = m_triOriginal[1].UVs[5]

        m_triSnapShot[2].ptPos[2].y = m_triOriginal[7].ptPos[0].y + nRelY
        m_triSnapShot[2].UVs[5] = m_triOriginal[7].UVs[1] + fRelV
    else:
        if bFirst:
            m_triSnapShot[3].ptPos[0].x = m_triOriginal[3].ptPos[0].x
            m_triSnapShot[3].UVs[0] = m_triOriginal[3].UVs[0]

        m_triSnapShot[2].ptPos[0].y = m_triOriginal[7].ptPos[0].y + nRelY
        m_triSnapShot[2].UVs[1] = m_triOriginal[7].UVs[1] + fRelV

def CalcProc3(self, fGradient, bFirst) -> "VOID":
    fInterSectX = -1 / fGradient

    nRelX = ( GetRelativeValue( fInterSectX, m_nWidth ) )
    fRelU = GetRelativeValue( fInterSectX, m_fUVWidth )

    if m_bClockDirFill:
        if bFirst:
            m_triSnapShot[2].ptPos[2].y = m_triOriginal[2].ptPos[2].y
            m_triSnapShot[2].UVs[5] = m_triOriginal[2].UVs[5]

        m_triSnapShot[3].ptPos[2].x = m_triOriginal[7].ptPos[0].x + nRelX
        m_triSnapShot[3].UVs[4] = m_triOriginal[7].UVs[0] + fRelU
    else:
        if bFirst:
            m_triSnapShot[4].ptPos[0].x = m_triOriginal[4].ptPos[0].x
            m_triSnapShot[4].UVs[0] = m_triOriginal[4].UVs[0]

        m_triSnapShot[3].ptPos[0].x = m_triOriginal[7].ptPos[0].x + nRelX
        m_triSnapShot[3].UVs[0] = m_triOriginal[7].UVs[0] + fRelU

def CalcProc4(self, fGradient, bFirst) -> "VOID":
    fInterSectX = -1 / fGradient

    nRelX = ( GetRelativeValue( fInterSectX, m_nWidth ) )
    fRelU = GetRelativeValue( fInterSectX, m_fUVWidth )

    if m_bClockDirFill:
        if bFirst:
            m_triSnapShot[3].ptPos[2].x = m_triOriginal[3].ptPos[2].x
            m_triSnapShot[3].UVs[4] = m_triOriginal[3].UVs[4]

        m_triSnapShot[4].ptPos[2].x = m_triOriginal[7].ptPos[0].x + nRelX
        m_triSnapShot[4].UVs[4] = m_triOriginal[7].UVs[0] + fRelU
    else:
        if bFirst:
            m_triSnapShot[5].ptPos[0].y = m_triOriginal[5].ptPos[0].y
            m_triSnapShot[5].UVs[1] = m_triOriginal[5].UVs[1]

        m_triSnapShot[4].ptPos[0].x = m_triOriginal[7].ptPos[0].x + nRelX
        m_triSnapShot[4].UVs[0] = m_triOriginal[7].UVs[0] + fRelU

def CalcProc5(self, fGradient, bFirst) -> "VOID":
    fInterSectY = fGradient

    nRelY = ( GetRelativeValue( fInterSectY, m_nHeight ) )
    fRelV = GetRelativeValue( fInterSectY, m_fUVHeight )

    if m_bClockDirFill:
        if bFirst:
            m_triSnapShot[4].ptPos[2].x = m_triOriginal[4].ptPos[2].x
            m_triSnapShot[4].UVs[4] = m_triOriginal[4].UVs[4]

        m_triSnapShot[5].ptPos[2].y = m_triOriginal[7].ptPos[0].y + nRelY
        m_triSnapShot[5].UVs[5] = m_triOriginal[7].UVs[1] + fRelV
    else:
        if bFirst:
            m_triSnapShot[6].ptPos[0].y = m_triOriginal[6].ptPos[0].y
            m_triSnapShot[6].UVs[1] = m_triOriginal[6].UVs[1]

        m_triSnapShot[5].ptPos[0].y = m_triOriginal[7].ptPos[0].y + nRelY
        m_triSnapShot[5].UVs[1] = m_triOriginal[7].UVs[1] + fRelV

def CalcProc6(self, fGradient, bFirst) -> "VOID":
    fInterSectY = fGradient

    nRelY = ( GetRelativeValue( fInterSectY, m_nHeight ) )
    fRelV = GetRelativeValue( fInterSectY, m_fUVHeight )

    if m_bClockDirFill:
        if bFirst:
            m_triSnapShot[5].ptPos[2].y = m_triOriginal[5].ptPos[2].y
            m_triSnapShot[5].UVs[5] = m_triOriginal[5].UVs[5]

        m_triSnapShot[6].ptPos[2].y = m_triOriginal[7].ptPos[0].y + nRelY
        m_triSnapShot[6].UVs[5] = m_triOriginal[7].UVs[1] + fRelV
    else:
        if bFirst:
            m_triSnapShot[7].ptPos[0].x = m_triOriginal[7].ptPos[0].x
            m_triSnapShot[7].UVs[0] = m_triOriginal[7].UVs[0]

        m_triSnapShot[6].ptPos[0].y = m_triOriginal[7].ptPos[0].y + nRelY
        m_triSnapShot[6].UVs[1] = m_triOriginal[7].UVs[1] + fRelV

def CalcProc7(self, fGradient, bFirst) -> "VOID":
    fIntersectX = 1 / fGradient

    nRelX = ( GetRelativeValue( fIntersectX, m_nWidth ) )
    fRelU = GetRelativeValue( fIntersectX, m_fUVWidth )

    if m_bClockDirFill:
        if bFirst:
            m_triSnapShot[6].ptPos[2].y = m_triOriginal[6].ptPos[2].y
            m_triSnapShot[6].UVs[5] = m_triOriginal[6].UVs[5]

        m_triSnapShot[7].ptPos[2].x = m_triOriginal[7].ptPos[0].x + nRelX
        m_triSnapShot[7].UVs[4] = m_triOriginal[7].UVs[0] + fRelU
    else:
        m_triSnapShot[7].ptPos[0].x = m_triOriginal[7].ptPos[0].x + nRelX
        m_triSnapShot[7].UVs[0] = m_triOriginal[7].UVs[0] + fRelU

def GetRelativeValue(self, fValue, fComparison) -> "FLOAT":
    fValue = ( fValue + 1.0 ) / 2
    return fValue * fComparison

def SetAttribute(self, bDirClock, bFill) -> "VOID":
    m_bRotDirClock = bDirClock

    if bDirClock:
        if bFill:
            m_bClockDirFill = True
        else:
            m_bClockDirFill = False
    else:
        if bFill:
            m_bClockDirFill = False
        else:
            m_bClockDirFill = True

END_GUI
