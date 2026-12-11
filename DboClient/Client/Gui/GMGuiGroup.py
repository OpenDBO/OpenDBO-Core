# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GMGuiGroup.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/GMGuiGroup.cpp` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from GMGuiGroup import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# cleint
from GMQuickSlotGui import *  # noqa: F403 (it is fine)
from QuickSlotGui import *  # noqa: F403 (it is fine)

from DialogManager import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pGMQuickSlot(NULL)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self) -> "RwBool":
    LinkMsg( g_EventObserverMenu )

    return True

def Destroy(self) -> "VOID":
    if m_pGMQuickSlot:
        CNtlPLGuiManager.GetInstance().RemoveGui(m_pGMQuickSlot)
        GetDialogManager().UnRegistDialog(DIALOG_GM_QUICKSLOT)
        m_pGMQuickSlot.Destroy()
        NTL_DELETE(m_pGMQuickSlot)

    UnLinkMsg( g_EventObserverMenu )

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventObserverMenu:
        pEvent = SDboEventObserverMenu( msg.pData )
        if pEvent.byEventType == OBSERVER_START_OBSERVER:
            pQuickSlot = CQuickSlotGui( GetDialogManager().GetDialog(DIALOG_QUICKSLOT) )
            if pQuickSlot:
                pQuickSlot.UnLinkActionMap()

            # GM Quick slot
            m_pGMQuickSlot = NTL_NEW CGMQuickSlotGui("GMQuickSlot")
            if not m_pGMQuickSlot.Create():
                m_pGMQuickSlot.Destroy()
                NTL_DELETE(m_pGMQuickSlot)
                return
            CNtlPLGuiManager.GetInstance().AddGui(m_pGMQuickSlot)
            GetDialogManager().RegistDialog(DIALOG_GM_QUICKSLOT, m_pGMQuickSlot, CGMQuickSlotGui.SwitchDialog)
        elif pEvent.byEventType == OBSERVER_END_OBSERVER:
            if m_pGMQuickSlot:
                CNtlPLGuiManager.GetInstance().RemoveGui(m_pGMQuickSlot)
                GetDialogManager().UnRegistDialog(DIALOG_GM_QUICKSLOT)
                m_pGMQuickSlot.Destroy()
                NTL_DELETE(m_pGMQuickSlot)

            pQuickSlot = CQuickSlotGui( GetDialogManager().GetDialog(DIALOG_QUICKSLOT) )
            if pQuickSlot:
                pQuickSlot.LinkActionMap()
