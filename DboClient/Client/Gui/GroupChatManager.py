# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GroupChatManager.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/GroupChatManager.cpp` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GroupChatManager import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presetation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# cleint
from DboLogic import *  # noqa: F403 (it is fine)
from ChatDefine import *  # noqa: F403 (it is fine)

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    NTL_FUNCTION( "CGroupChatManager::Create" )

    m_pThis = NTL_NEW gui.CDialog(CRectangle(0, 0, 0, 0), GetNtlGuiManager().GetGuiManager(), GetNtlGuiManager().GetSurfaceManager())

    LinkMsg(g_EventResize)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CGroupChatManager::Destroy")

    UnLinkMsg(g_EventResize)

    NTL_RETURNVOID()

def AddText(self, byChatType, pwcText) -> "VOID":
    pass  # TODO(snake): port the rest of this


def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)
    return 1

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CGroupChatManager::HandleEvents")

    if msg.Id == g_EventResize:
        Logic_LocateDialog_in_CleintRect(self)

    NTL_RETURNVOID()
