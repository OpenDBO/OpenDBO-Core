# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/HelpWindowGuiByEvent.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/HelpWindowGuiByEvent.cpp` (208 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from HelpWindowGuiByEvent import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    # tw: the flight practice scrolls and their tutorial flash
    @dataclass  # was a struct
    class sFLIGHT_SCROLL_FLASH:
        self.itemTblidx: "TBLIDX" = None
        self.pcFlashFile: "char" = None

    const sFLIGHT_SCROLL_FLASH s_aFlightScrollFlash[] =

    def FindFlightScrollFlash(itemTblidx) -> "char":
        for i in range(0, len(s_aFlightScrollFlash) / len(s_aFlightScrollFlash[0])):
            if s_aFlightScrollFlash[i].itemTblidx == itemTblidx:
                return s_aFlightScrollFlash[i].pcFlashFile

        return None


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_pFlash(None)
,m_byBuffIndex(0xff)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CHelpWindowGuiByEvent::Create")

    if not CNtlPLGui.Create("", "", "gui\\HelpWindowByEvent.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pFlash = (gui.CFlash*)GetComponent("flashHelpWindow")
    if m_pFlash:
        m_slotMovieEnd = m_pFlash.SigMovieEnd().Connect(self, CHelpWindowGuiByEvent.OnMovieEnd)

        m_pFlash.Show(False)
        m_pFlash.SetResizeType(gui.CFlash.EXACTFIT)
        m_pFlash.AutoRewind(False)
        m_pFlash.PlayMovie(False)

    Show(False)

    LinkMsg(g_EventSobBuffAdd)
    LinkMsg(g_EventSobBuffDrop)

    GetNtlGuiManager().AddUpdateFunc(self)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CHelpWindowGuiByEvent::Destroy")

    CloseFlash()

    UnLinkMsg(g_EventSobBuffAdd)
    UnLinkMsg(g_EventSobBuffDrop)

    GetNtlGuiManager().RemoveUpdateFunc(self)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> "VOID":
    if not m_pFlash or not m_pFlash.IsPlayMovie():
        return

    LocateComponent()
    m_pFlash.Update(fElapsed)

def LoadFlash(self, pcFileName) -> "RwBool":
    if not m_pFlash or not pcFileName:
        return False

    # tw: a flash already playing is not restarted
    if m_pFlash.IsPlayMovie():
        return True

    if not m_pFlash.Load(pcFileName):
        DBO_FAIL("CHelpWindowGuiByEvent::LoadFlash, not exist file : " << pcFileName)
        return False

    LocateComponent()

    m_pFlash.SetFrameCallback(True)
    m_pFlash.Show(True)
    m_pFlash.PlayMovie(True)

    Show(True)

    return True

def LocateComponent(self) -> "VOID":
    # tw: the dialog is centred on the screen with the size of the flash
    rtFlash = m_pFlash.GetFrameResolution()
    iWidth = rtFlash.GetWidth()
    iHeight = rtFlash.GetHeight()

    m_pThis.SetPosition((GetDboGlobal().GetScreenWidth() - iWidth) / 2, (GetDboGlobal().GetScreenHeight() - iHeight) / 2)
    m_pFlash.SetSize(iWidth, iHeight)

def CloseFlash(self) -> "VOID":
    if m_pFlash:
        m_pFlash.Show(False)
        m_pFlash.Unload()

    m_byBuffIndex = 0xff

    Show(False)

def OnMovieEnd(self, pComponent) -> "VOID":
    CloseFlash()

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CHelpWindowGuiByEvent::HandleEvents")

    pAvatar = GetNtlSLGlobal().GetSobAvatar()
    if not pAvatar:
        NTL_RETURNVOID()

    if msg.Id == g_EventSobBuffAdd:
        pBuffAdd = SNtlEventSobBuffAdd(msg.pData)

        if pBuffAdd.hSerialId != pAvatar.GetSerialID() or pBuffAdd.byBuffType != DBO_OBJECT_SOURCE_ITEM:
            NTL_RETURNVOID()

        pcFlashFile = FindFlightScrollFlash(pBuffAdd.uiTblId)
        if pcFlashFile and LoadFlash(pcFlashFile):
            m_byBuffIndex = pBuffAdd.byBuffIndex
    elif msg.Id == g_EventSobBuffDrop:
        pBuffDrop = SNtlEventSobBuffDrop(msg.pData)

        if pBuffDrop.hSerialId != pAvatar.GetSerialID() or pBuffDrop.byBuffType != DBO_OBJECT_SOURCE_ITEM:
            NTL_RETURNVOID()

        if m_byBuffIndex != 0xff and pBuffDrop.byBuffIndex == m_byBuffIndex:
            CloseFlash()

    NTL_RETURNVOID()
