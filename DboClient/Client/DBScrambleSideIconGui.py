# -*- coding: utf-8 -*-
"""
DboClient/Client/DBScrambleSideIconGui.py

Python module, lovingly hand-ported from `DboClient/Client/DBScrambleSideIconGui.cpp` (144 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DBScrambleSideIconGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobPlayerAttr import *  # noqa: F403 (it is fine)
from NtlWorldConcept import *  # noqa: F403 (it is fine)

# dbo
from DboEvent import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)


class Anonymous:  # namespace (namespaces are just classes if you squint)
    def IsAvatarInDBScramble() -> "bool":
        pAvatar = GetNtlSLGlobal().GetSobAvatar()
        if not pAvatar:
            return False

        return CNtlSobPlayerAttr(pAvatar.GetSobAttr()).GetIsInDBSBattle()


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CSideIconBase(pName)
    def m_pBtnIcon(arg0) -> ",":
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not CNtlPLGui.Create("gui\\Game.rsr", "gui\\DBSSideIcon.srf", "gui\\DBSSideIcon.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")

    m_pBtnIcon = (gui.CButton*)GetComponent("btnDBSSideIcon")
    if m_pBtnIcon == None:
        NTL_RETURN(False)

    m_slotClicked = m_pBtnIcon.SigClicked().Connect(self, CDBScrambleSideIconGui.OnIconButtonClicked)

    UpdateToolTip()

    LinkMsg(g_EventDBScramble)

    # the scramble may have started before the gui was created
    Show(True)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    UnLinkMsg(g_EventDBScramble)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def HandleEvents(self, msg) -> "VOID":
    if msg.Id != g_EventDBScramble:
        return

    pEvent = SDboEventDBScramble(msg.pData)

    match pEvent.byEventType:
        case DBSCRAMBLE_EVENT_SEASON_START:
            UpdateToolTip()
            Show(True)
        break
        case DBSCRAMBLE_EVENT_SEASON_END:
            GetDialogManager().CloseDialog(DIALOG_DBSCRAMBLE_CONFIRM)
            Show(False)
        break
        case DBSCRAMBLE_EVENT_JOIN:
            if IsAvatarInDBScramble():
                GetDialogManager().CloseDialog(DIALOG_DBSCRAMBLE_CONFIRM)

            UpdateToolTip()
        break

        case _:
            break

def UpdateToolTip(self) -> None:
    m_pBtnIcon.SetToolTip(GetDisplayStringManager().GetString(IsAvatarInDBScramble() ? "DST_DRAGONBALL_SCRAMBLE_I_AM_PLAYER" : "DST_DRAGONBALL_SCRAMBLE_I_AM_NOT_PLAYER"))

def OnIconButtonClicked(self, pComponent) -> "VOID":
    # tw: not while a mascot skill is in use
    if not GetNtlWorldConcept().IsEnableAction(E_ACTION_DRAGONBALL_SCRAMBLE_JOIN):
        return

    if IsAvatarInDBScramble():
        GetAlarmManager().AlarmMessage("DST_DRAGONBALL_SCRAMBLE_ALREADY_JOIN")
        return

    GetDialogManager().SwitchDialog(DIALOG_DBSCRAMBLE_CONFIRM)

def OnSideViewClosed(self) -> "VOID":
    pass  # TODO(snake): port the rest of this

def Show(self, bShow) -> None:
    __super.Show(bShow and GetDboGlobal().GetDBScrambleInfo().bSeason)
