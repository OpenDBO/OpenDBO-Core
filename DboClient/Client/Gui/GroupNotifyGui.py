# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GroupNotifyGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/GroupNotifyGui.cpp` (193 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GroupNotifyGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

#/ Sound
from GuiSoundDefine import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# dbo
from DialogManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from Dboglobal import *  # noqa: F403 (it is fine)
from ChatDefine import *  # noqa: F403 (it is fine)

dTIME_FADE_IN = 0.01
dTIME_IDLE = 5.
dTIME_FADE_OUT = 2.

dALPHA_MIN = 0
dALPHA_MAX = 255


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_fElapsedTime(0.)
,m_pStateUpdate(None)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION( "CGroupNotifyGui::Create" )

    if not CNtlPLGui.Create("", "", "gui\\GroupNotify.frm"):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    rect: "CRectangle" = None

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pThis.SetPriority(dDIALOGPRIORITY_NOTIFY)

    # 메세지
    rect.SetRectWH(0, 0, m_pThis.GetWidth(), m_pThis.GetHeight())
    m_pMessageStatic = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER )
    m_pMessageStatic.CreateFontStd(DEFAULT_FONT, 140, DEFAULT_FONT_ATTR)
    m_pMessageStatic.SetEffectMode(TE_OUTLINE)
    m_pMessageStatic.SetEffectColor(DEFAULT_OUTLINE_EFFECT_VALUE)
    m_pMessageStatic.Enable(False)

    PositionAlign(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())

    LinkMsg(g_EventResize)
    LinkMsg(g_EventGroupNotify)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CGroupNotifyGui::Destroy")

    GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck( self )

    UnLinkMsg(g_EventResize)
    UnLinkMsg(g_EventGroupNotify)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if IsShow() == False:
        return

    m_fElapsedTime += fElapsed
    (self.*m_pStateUpdate)()
def Update_FadeIn(self) -> "VOID":
    fDelta = m_fElapsedTime/dTIME_FADE_IN

    if m_fElapsedTime >= dTIME_FADE_IN:
        fDelta = 1.
        m_pStateUpdate = CGroupNotifyGui.Update_Idle

    fCurAlpha = CNtlMath.Interpolation(dALPHA_MIN, dALPHA_MAX, fDelta)
    m_pMessageStatic.SetAlpha(fCurAlpha)

    if fDelta == 1.:
        m_fElapsedTime = 0.

def Update_Idle(self) -> "VOID":
    if m_fElapsedTime >= dTIME_IDLE:
        m_fElapsedTime = 0.
        m_pStateUpdate = CGroupNotifyGui.Update_FadeOut

def Update_FadeOut(self) -> "VOID":
    fDelta = m_fElapsedTime/dTIME_FADE_OUT

    if m_fElapsedTime >= dTIME_FADE_OUT:
        fDelta = 1.
        m_pStateUpdate = None
        GetNtlGuiManager().RemoveUpdateFuncWithoutRefCheck( self )
        Show(False)
        return

    fCurAlpha = CNtlMath.Interpolation(dALPHA_MAX, dALPHA_MIN, fDelta)
    m_pMessageStatic.SetAlpha(fCurAlpha)

def PositionAlign(self, iScreenWidth, iScreenHeight) -> "VOID":
    fY = iScreenHeight * GetDboGlobal().GetDBOUIConfig().GetNotifyConfig().fGroupNotiry_YPosRate
    m_pThis.SetPosition( (iScreenWidth - m_pThis.GetWidth())/2, fY )

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CGroupNotifyGui::HandleEvents")

    if msg.Id == g_EventResize:
        pEvent = SNtlPLEventResize( msg.pData )
        PositionAlign(pEvent.iWidht, pEvent.iHeight)
    elif msg.Id == g_EventGroupNotify:
        pEvent = SDboEventGroupNotify( msg.pData )

        match pEvent.byType:
            case GROUP_NOTIFY_PARTY:
                m_pMessageStatic.SetAlpha(dALPHA_MIN)
                m_pMessageStatic.SetTextColor( NTL_PARTY_NAME_COLOR )
                m_pMessageStatic.SetText(pEvent.pwcText)

                Logic_PlayGUISound( GSD_SYSTEM_PARTY_NOTIFY )
                break
            case GROUP_NOTIFY_GUILD:
                m_pMessageStatic.SetAlpha(dALPHA_MIN)
                m_pMessageStatic.SetTextColor( CHATGUI_COLOR_GUILD )
                m_pMessageStatic.SetText(pEvent.pwcText)

                Logic_PlayGUISound( GSD_SYSTEM_PARTY_NOTIFY )
                break
            case _:
                DBO_FAIL("Invalid group notify type : " << pEvent.byType)
                NTL_RETURNVOID()

        m_fElapsedTime = 0.

        m_pStateUpdate = CGroupNotifyGui.Update_FadeIn
        GetNtlGuiManager().AddUpdateFunc( self )

        Show(True)

    NTL_RETURNVOID()
