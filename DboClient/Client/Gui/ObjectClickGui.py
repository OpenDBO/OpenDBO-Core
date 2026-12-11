# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ObjectClickGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/ObjectClickGui.cpp` (199 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from ObjectClickGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLPlayerName import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSobCharProxy import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobCharProxyDecoration import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from GuiFunctor import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_fLastTime(0.)
,m_fRemainTime(0.)
,m_bVisible(False)
,m_bActive(False)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CObjectClickGui::Create" )

    if not CNtlPLGui.Create("", "gui\\ObjectClick.srf", "gui\\ObjectClick.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_TimeEffect.SetSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "ObjectClick.srf", "srfBackCircle" ) )

    # 바늘 그림
    m_srfNeedle.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ObjectClick.srf", "srfNeedle"))

    # 반사광
    m_srfReflectedLight.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("ObjectClick.srf", "srfReflectedLight"))

    # sig
    m_slotPaint = m_pThis.SigPaint().Connect( self, CObjectClickGui.OnPaint )

    Show(False)

    LinkMsg(g_EventOperateObjectTimeBar)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CObjectClickGui::Destroy")

    GetNtlGuiManager().RemoveUpdateFunc( self )
    GetSoundManager().Stop(m_hSound)

    UnLinkMsg(g_EventOperateObjectTimeBar)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if IsShow() == False:
        return

    if not m_bActive:
        return

    m_fLastTime -= fElapsed

    if m_fLastTime < 0.:
        m_fLastTime = 0.

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    pAvatarProxy = CNtlSobCharProxy(pAvatar.GetSobProxy())
    pCharDecorationProxy = pAvatarProxy.GetDecorationProxy()
    pPLPlayerName = pCharDecorationProxy.GetPLPlayerName()
    v3Pos = pPLPlayerName.GetPosition()
    v3GuiPos = pAvatar.GetPosition()
    Pos2d: "CPos" = None

    v3GuiPos.y = v3Pos.y

    m_TimeEffect.Update(m_fRemainTime - m_fLastTime)
    m_srfNeedle.SetZRot(360 * m_fLastTime / m_fRemainTime)

    if GetGuiFuntor().Calc3DPosTo2D(v3GuiPos, 0., None, Pos2d):
        iXPos = Pos2d.x - m_TimeEffect.GetWidth()/2
        iYPos = Pos2d.y - m_TimeEffect.GetHeight()

        m_pThis.SetPosition(iXPos, iYPos)
        rtScreen = m_pThis.GetScreenRect()

        m_TimeEffect.SetPosition(rtScreen.left + 9, rtScreen.top + 18)
        m_srfNeedle.SetCenterPosition(iXPos + 27, iYPos + 36)
        m_srfReflectedLight.SetPosition(rtScreen.left, rtScreen.top)

        m_bVisible = True
    else:
        m_bVisible = False

def OnPaint(self) -> "VOID":
    if m_bVisible == False:
        return

    m_TimeEffect.Render()
    m_srfNeedle.Render()
    m_srfReflectedLight.Render()

def SwitchDialog(self, bOpen) -> "RwInt32":
    if bOpen:
        Show(True)

        tSoundParam: "sNtlSoundPlayParameta" = None
        tSoundParam.iChannelGroup = CHANNEL_GROUP_UI_SOUND
        tSoundParam.pcFileName = GSD_GENERAL_CLOCK_SECOND
        tSoundParam.bLoop = True

        GetSoundManager().Play(tSoundParam)

        m_hSound = tSoundParam.hHandle
    else:
        Show(False)
        GetSoundManager().Stop(m_hSound)

    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CObjectClickGui::HandleEvents")

    if msg.Id == g_EventOperateObjectTimeBar:
        pEvent = SNtlEventOperateObjectTimeBar(msg.pData)

        if pEvent.bShow:
            # 밀리세컨드 단위가 들어온다
            m_fLastTime = pEvent.uiPlayTime/1000.
            m_fRemainTime = pEvent.uiPlayTime/1000.

            m_TimeEffect.StartProc(m_fRemainTime, True, True)
            m_TimeEffect.Update(0.0)

            m_bActive = True

            GetDialogManager().OpenDialog(DIALOG_OBJECT_CLICK)
            GetNtlGuiManager().RemoveUpdateFunc( self )
            GetNtlGuiManager().AddUpdateFunc( self )
        else:
            m_bActive = False

            GetDialogManager().CloseDialog(DIALOG_OBJECT_CLICK)
            GetNtlGuiManager().RemoveUpdateFunc( self )

    NTL_RETURNVOID()
