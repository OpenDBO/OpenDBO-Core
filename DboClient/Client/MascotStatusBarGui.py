# -*- coding: utf-8 -*-
"""
DboClient/Client/MascotStatusBarGui.py

Python module, lovingly hand-ported from `DboClient/Client/MascotStatusBarGui.cpp` (161 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from MascotStatusBarGui import *  # noqa: F403 (it is fine)

# Core
from NtlDebug import *  # noqa: F403 (it is fine)


# Presetation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

# Simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)

# Dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)

from ItemTable import *  # noqa: F403 (it is fine)

SUR_CHAR_LEFT_OFFSET = 13
SUR_CHAR_TOP_OFFSET = 17

CMascotStatusBarGui* CMascotStatusBarGui.m_pInstance = None

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    Init()

def __del__(self):
    Destroy()

def Init(self) -> "VOID":
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CMascotStatusBarGui::Create")

    if not CNtlPLGui.Create("gui\\MascotEx.rsr", "gui\\MascotStatusBar.srf", "gui\\MascotStatusBarEx.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgPetStatus")

    m_sttNickName = (gui.CStaticBox*)GetComponent("Stb_MascotName")
    m_sttSP = (gui.CStaticBox*)GetComponent("Stb_Vp")
    m_pgbSP = (gui.CProgressBar*)GetComponent("Pgb_Vp")

    m_slotMove = m_pThis.SigMove().Connect(self, CMascotStatusBarGui.OnMove)
    m_slotPaint = m_pThis.SigPaint().Connect(self, CMascotStatusBarGui.OnPaint)

    LinkMsg(g_EventMascotUpdate)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    UnLinkMsg(g_EventMascotUpdate)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventMascotUpdate:
        pData = SDboEventMascotUpdate(msg.pData)
        if pData.byIndex == GetNtlSLGlobal().GetAvatarMascotInfo().bySummonIndex:
            SetMascotID(pData.byIndex)


def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)
    return 1

def DeleteInstance(self) -> None:
    NTL_DELETE(m_pInstance)

def SetMascotID(self, index) -> None:
    pData = GetNtlSLGlobal().GetAvatarMascotInfo().Find(index)
    if pData == None:
        return

    m_pgbSP.SetRange(0, max(pData.dwMaxVP, 1))
    m_pgbSP.SetPos(pData.dwCurVP)
    m_pgbSP.SetToolTip(GetDisplayStringManager().GetString("DST_MASCOTEX_VP_REGEN"))  # VP regenerates 1 point every 10 seconds
    m_sttNickName.SetText(Logic_GetMascotName(pData.tblidx))
    m_sttSP.Format(L"%u / %u", pData.dwCurVP, pData.dwMaxVP)

    # mascots without an item row use the icon named after their model
    pcIconName = Logic_GetMascotIconName(pData.tblidx)
    if pcIconName == None or m_strIconName == pcIconName:
        return

    if m_surMascot.GetTexture():
        Logic_DeleteTexture(m_surMascot.GetTexture())
        m_surMascot.UnsetTexture()

    m_surMascot.SetTexture(Logic_CreateTexture(pcIconName, TEXTYPE_ICON))
    m_strIconName = pcIconName

def GetInstance(self) -> "CMascotStatusBarGui":
    if not m_pInstance:
        m_pInstance = NTL_NEW CMascotStatusBarGui("Mascot Status Bar")
        if not m_pInstance.Create():
            NTL_DELETE(m_pInstance)
            return None

    return m_pInstance

def OnMove(self, iOldX, iOldY) -> "VOID":
    rect = m_pThis.GetScreenRect()

    # Portrait
    m_surMascot.SetRectWH(rect.left + SUR_CHAR_LEFT_OFFSET, rect.top + SUR_CHAR_TOP_OFFSET, 38, 38)


def OnPaint(self, arg1) -> "VOID":
    # Pet Illust
    m_surMascot.Render()
