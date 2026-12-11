# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TutorialSideIconGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/TutorialSideIconGui.cpp` (134 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from TutorialSideIconGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# sound
from GUISoundDefine import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# dbo
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# CTutorialSideIconGui
#////////////////////////////////////////////////////////////////////////

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideIconBase(pName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CTutorialSideIconGui::Create" )

    if not CNtlPLGui.Create("gui\\Tutorial.rsr", "gui\\TutorialSideIcon.srf", "gui\\TutorialSideIcon.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pIconButton = (gui.CButton*)GetComponent("btnIcon")
    m_slotIconButton = m_pIconButton.SigClicked().Connect(self, CTutorialSideIconGui.OnIconButtonClicked)

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CTutorialSideIconGui::Destroy")

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def OnSideViewClosed(self) -> None:
    pass  # TODO(snake): port the rest of this

def OnIconButtonClicked(self, pComponent) -> None:
    # 튜토리얼을 종료하시겠습니까?
    #CDboEventGenerator::MsgBoxShow(GetDisplayStringManager()->GetString("DST_TUTORIAL_ASK_END"), MBW_TUTORIAL_ASK_END, MBTF_OK | MBTF_CANCEL);
    GetAlarmManager().AlarmMessage( "DST_TUTORIAL_ASK_END" )

#////////////////////////////////////////////////////////////////////////
# CTutorialSideViewGui
#////////////////////////////////////////////////////////////////////////

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideViewBase(pName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CTutorialSideViewGui::Create" )

    if not CNtlPLGui.Create("", "", "gui\\TutorialSideView.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    rect: "CRectangle" = None

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    Show(False)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CTutorialSideViewGui::Destroy")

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
