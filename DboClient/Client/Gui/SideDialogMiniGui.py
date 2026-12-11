# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SideDialogMiniGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/SideDialogMiniGui.cpp` (83 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from SideDialogMiniGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from SideDialogManager import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_uiSideDialogType(SDIALOG_UNKNOWN)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CSideDialogMiniGui::Create" )

    if not CNtlPLGui.Create("", "gui\\SideDialogMini.srf", "gui\\SideDialogMini.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pThis.SetPriority(dDIALOGPRIORITY_SIDE_DIALOG)

    m_pNormalizeButton = (gui.CButton*)GetComponent( "btnNormalize" )
    m_slotNormalizeButton = m_pNormalizeButton.SigClicked().Connect(self, CSideDialogMiniGui.OnClicked_NormalizeButton)

    m_pDialogName = (gui.CStaticBox*)GetComponent( "stbDialogName" )

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CSideDialogMiniGui::Destroy")

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Active(self, uiSideDialogType, pwcDialogName) -> "VOID":
    m_uiSideDialogType = uiSideDialogType
    m_pDialogName.SetText(pwcDialogName)

    Show(True)

def Inactive(self) -> "VOID":
    m_uiSideDialogType = SDIALOG_UNKNOWN
    m_pDialogName.Clear()

    Show(False)

def GetSideDialogType(self) -> "RwUInt32":
    return m_uiSideDialogType

def OnClicked_NormalizeButton(self, pComponent) -> "VOID":
    NTL_ASSERT(m_uiSideDialogType != SDIALOG_UNKNOWN, "unknown Side Dialog type")

    if GetSideDialogManager().OpenDialog(m_uiSideDialogType):
        Show(False)
