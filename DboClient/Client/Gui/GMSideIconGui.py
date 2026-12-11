# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GMSideIconGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/GMSideIconGui.cpp` (161 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GMSideIconGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# dbo
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
# CGMSideIconGui
#////////////////////////////////////////////////////////////////////////

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideIconBase(pName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CGMSideIconGui::Create" )

    if not CNtlPLGui.Create("gui\\Observer.rsr", "gui\\GMSideIcon.srf", "gui\\GMSideIcon.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pIconButton = (gui.CButton*)GetComponent("btnIcon")
    if m_pIconButton:
        m_slotIconButton = m_pIconButton.SigClicked().Connect(self, CGMSideIconGui.OnIconButtonClicked)
    else:
        DBO_WARNING_MESSAGE("CGMSideIconGui::Create m_pIconButton == NULL")
        NTL_RETURN(False)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CGMSideIconGui::Destroy")

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def OnSideViewClosed(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnIconButtonClicked(self, pComponent) -> None:
    # 열고 닫기
    if GetDialogManager().GetDialog(DIALOG_GM_QUICKSLOT):
        GetDialogManager().CloseGMDialog()
        CDboEventGenerator.ObserverMenu(OBSERVER_END_OBSERVER)

        GetDialogManager().OpenDialog(DIALOG_QUICKSLOT)
        GetDialogManager().OpenDialog(DIALOG_BAGSLOT)
        GetDialogManager().OpenDialog(DIALOG_EXP)
    else:
        GetDialogManager().CloseDialog(DIALOG_QUICKSLOT)
        GetDialogManager().CloseDialog(DIALOG_BAGSLOT)
        GetDialogManager().CloseDialog(DIALOG_EXP)

        CDboEventGenerator.ObserverMenu(OBSERVER_START_OBSERVER)
        GetDialogManager().OpenGMDialog()
        GetDialogManager().LocationDialogs(GetDboGlobal().GetScreenWidth(), GetDboGlobal().GetScreenHeight())

#////////////////////////////////////////////////////////////////////////
# CGMSideViewGui
#////////////////////////////////////////////////////////////////////////

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideViewBase(pName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CGMSideViewGui::Create" )

    if not CNtlPLGui.Create("", "", "gui\\GMSideView.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    rect: "CRectangle" = None

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CGMSideViewGui::Destroy")

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def OnPressESC(self) -> "VOID":
    pass  # TODO(snake): port the rest of this



def OnSideViewOpen(self, pData) -> None:
    Show(True)

def OnSideViewClose(self) -> "VOID":
    pass  # TODO(snake): port the rest of this


def OnSideViewLocate(self, rectSideIcon) -> "VOID":
    pass  # TODO(snake): port the rest of this
