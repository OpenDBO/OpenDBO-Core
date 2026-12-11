# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLSceneChangerGui.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLSceneChangerGui.cpp` (257 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLSceneChangerGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# gui
from gui_renderer import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    dDEFAULT_ALPHA = 0
    dDEFAULT_RED = 0
    dDEFAULT_GREEN = 0
    dDEFAULT_BLUE = 0


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_byTransitionMode(CINEMATIC_INVALID)
,m_eFadeInOut(EFADE_NONE)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CNtlPLSceneChangerGui::Create" )

    m_pThis = NTL_NEW gui.CDialog(CRectangle(0, 0, 0, 0), GetNtlGuiManager().GetGuiManager(), GetNtlGuiManager().GetSurfaceManager())

    Show(False)

    # default
    SetColor(dDEFAULT_RED, dDEFAULT_GREEN, dDEFAULT_BLUE)
    SetAlpha(dDEFAULT_ALPHA)

    GetNtlGuiManager().AddUpdateFunc( self )

    # sig
    m_slotPaint = m_pThis.SigPaint().Connect( self, CNtlPLSceneChangerGui.OnPaint )

    LinkMsg(g_EventCinematicFadeIn)
    LinkMsg(g_EventCinematicFadeOut)
    LinkMsg(g_EventResize)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CNtlPLSceneChangerGui::Destroy")

    UnLinkMsg(g_EventCinematicFadeIn)
    UnLinkMsg(g_EventCinematicFadeOut)
    UnLinkMsg(g_EventResize)

    GetNtlGuiManager().RemoveUpdateFunc( self )
    NTL_DELETE( m_pThis )

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if IsShow() == False:
        return


    m_InterData.fCurTime += fElapsed

    if m_InterData.fCurTime >= m_InterData.fUpdateTime:
        m_InterData.fCurTime = m_InterData.fUpdateTime

        if m_eFadeInOut == EFADE_IN:
            SwitchDialog(False)

    fRate = m_InterData.fCurTime / m_InterData.fUpdateTime

    SetColor( -((m_InterData.byStartRed - m_InterData.byEndRed) * fRate) + m_InterData.byStartRed, -((m_InterData.byStartGreen - m_InterData.byEndGreen) * fRate) + m_InterData.byStartGreen, -((m_InterData.byStartBlue - m_InterData.byEndBlue) * fRate) + m_InterData.byStartBlue)

    SetAlpha(-((m_InterData.byStartAlpha - m_InterData.byEndAlpha) * fRate) + m_InterData.byStartAlpha)

def SetColor(self, byRed, byGreen, byBlue) -> "VOID":
    m_srfSurface.m_SnapShot.uRed = byRed
    m_srfSurface.m_SnapShot.uGreen = byGreen
    m_srfSurface.m_SnapShot.uBlue = byBlue

def SetAlpha(self, byAlpha) -> "VOID":
    m_srfSurface.m_SnapShot.uAlpha = byAlpha

def OnPaint(self) -> "VOID":
    match m_byTransitionMode:
        case CINEMATIC_FADEINOUT_SCREEN_PANEL:
            OnPaintScreenPanel()
            break
        case CINEMATIC_FADEINOUT_SHUTDOWN_TV:
            OnPaintShutDownTV()
            break

def OnPaintShutDownTV(self) -> "VOID":
    rtScreen = GetNtlGuiManager().GetGuiManager().GetScreenRect()
    fRate = m_InterData.fCurTime/m_InterData.fUpdateTime
    fHalfHeight = rtScreen.GetHeight()/2. + 1  # 1 : 소수점 오차로 인한 수치 보정

    if m_eFadeInOut == EFADE_IN:

        iHeight = (fHalfHeight - (fHalfHeight * fRate))

        # 상단 그리기
        m_srfSurface.m_SnapShot.rtRect.SetRectWH(rtScreen.left, rtScreen.top, rtScreen.right, iHeight)
        g_GuiRenderer.RenderQueue(m_srfSurface.m_SnapShot, m_srfSurface.m_pTexture, True, m_srfSurface.m_fAngle)

        # 하단 그리기
        m_srfSurface.m_SnapShot.rtRect.SetRectWH(rtScreen.left, rtScreen.bottom - iHeight, rtScreen.right, iHeight)
        g_GuiRenderer.RenderQueue(m_srfSurface.m_SnapShot, m_srfSurface.m_pTexture, True, m_srfSurface.m_fAngle)
    elif m_eFadeInOut == EFADE_OUT:
        iHeight = (fHalfHeight * fRate)

        # 상단 그리기
        m_srfSurface.m_SnapShot.rtRect.SetRectWH(rtScreen.left, rtScreen.top, rtScreen.right, iHeight)
        g_GuiRenderer.RenderQueue(m_srfSurface.m_SnapShot, m_srfSurface.m_pTexture, True, m_srfSurface.m_fAngle)

        # 하단 그리기
        m_srfSurface.m_SnapShot.rtRect.SetRectWH(rtScreen.left, rtScreen.bottom - iHeight, rtScreen.right, iHeight)
        g_GuiRenderer.RenderQueue(m_srfSurface.m_SnapShot, m_srfSurface.m_pTexture, True, m_srfSurface.m_fAngle)

def OnPaintScreenPanel(self) -> "VOID":
    rtScreen = GetNtlGuiManager().GetGuiManager().GetScreenRect()

    m_srfSurface.m_SnapShot.rtRect.SetRectWH(rtScreen.left, rtScreen.top, rtScreen.right, rtScreen.bottom)
    g_GuiRenderer.RenderQueue(m_srfSurface.m_SnapShot, m_srfSurface.m_pTexture, True, m_srfSurface.m_fAngle)

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        Show(True)
    else:
        # 다이얼로그가 닫힐 때 초기화
        Show(False)
        SetColor(dDEFAULT_RED, dDEFAULT_GREEN, dDEFAULT_BLUE)
        SetAlpha(dDEFAULT_ALPHA)
        m_byTransitionMode = CINEMATIC_INVALID
        m_eFadeInOut = EFADE_NONE

        m_InterData.fUpdateTime = 0.
        m_InterData.fCurTime = 0.
        m_InterData.byStartRed = 0
        m_InterData.byStartGreen = 0
        m_InterData.byStartBlue = 0
        m_InterData.byEndRed = 0
        m_InterData.byEndGreen = 0
        m_InterData.byEndBlue = 0

    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CNtlPLSceneChangerGui::HandleEvents")

    if msg.Id == g_EventCinematicFadeOut:
        pEvent = SNtlEventCinematicFadeInOut( msg.pData )

        m_InterData.fUpdateTime = pEvent.fLifeTime
        m_InterData.fCurTime = 0.
        m_InterData.byStartRed = 0
        m_InterData.byStartGreen = 0
        m_InterData.byStartBlue = 0
        m_InterData.byEndRed = pEvent.byRed
        m_InterData.byEndGreen = pEvent.byGreen
        m_InterData.byEndBlue = pEvent.byBlue
        m_InterData.byEndAlpha = pEvent.byEndAlpha

        m_byTransitionMode = pEvent.byType
        m_eFadeInOut = EFADE_OUT


        # avooo's comment : 차후에 이벤트의 인자로 받을 여지가 있다
        if m_byTransitionMode == CINEMATIC_FADEINOUT_SCREEN_PANEL:
            m_InterData.byStartAlpha = 0
        elif m_byTransitionMode == CINEMATIC_FADEINOUT_SHUTDOWN_TV:
            m_InterData.byStartAlpha = 255


        SwitchDialog(True)
    elif msg.Id == g_EventCinematicFadeIn:
        pEvent = SNtlEventCinematicFadeInOut( msg.pData )

        m_InterData.fUpdateTime = pEvent.fLifeTime
        m_InterData.fCurTime = 0.
        m_InterData.byStartRed = pEvent.byRed
        m_InterData.byStartGreen = pEvent.byGreen
        m_InterData.byStartBlue = pEvent.byBlue
        m_InterData.byStartAlpha = 255
        m_InterData.byEndRed = 0
        m_InterData.byEndGreen = 0
        m_InterData.byEndBlue = 0
        m_InterData.byEndAlpha = pEvent.byEndAlpha

        m_byTransitionMode = pEvent.byType
        m_eFadeInOut = EFADE_IN
    elif msg.Id == g_EventResize:
        OnPaint()

    NTL_RETURNVOID()
