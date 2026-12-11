# -*- coding: utf-8 -*-
"""
DboClient/Client/DynamicFieldSideIconGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/DynamicFieldSideIconGui.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# dbo
from SideIconGui import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)

#
# \ingroup Client
# \brief Dynamic Field (World Boss event) side icon
#
# Shows the progress of the server wide monster kill counter in 3 stages. Once the counter is full the
# field bosses spawn and the icon switches to the "boss" stage. Hovering shows the progress side view and
# clicking it starts the world boss quest matching the avatar level.
class CDynamicFieldSideIconGui(CSideIconBase, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class eSTAGE(IntEnum):
        STAGE_ONE = auto()  # 0 ~ 33%
        STAGE_TWO = auto()  # 33 ~ 66%
        STAGE_THREE = auto()  # 66 ~ 100%
        STAGE_BOSS = auto()  # bosses spawned

        STAGE_COUNT = auto()
        STAGE_INVALID = 0xFF

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def OnIconButtonClicked(self, pComponent) -> "VOID": ...
    def OnSideViewClosed(self) -> "VOID": ...
    def Show(self, bShow) -> None: ...

    #/ Lowest avatar level which can take part in the event (from the side icon quests' level check)
    def GetMinParticipationLevel(self) -> "RwUInt8": ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...
    def OnMouseEnter(self, pComponent) -> None: ...
    def OnMouseLeave(self, pComponent) -> None: ...

    def SetStage(self, eStage) -> None: ...
    def UpdateVisibility(self) -> None: ...

    def CalcStage(self, rCount) -> "eSTAGE": ...

    # protected:  (we are all consenting adults here)
    self.m_apBtnStage = [None] * STAGE_COUNT  # was gui.CButton[STAGE_COUNT]

    self.m_aSlotClicked = [None] * STAGE_COUNT  # was gui.CSlot[STAGE_COUNT]
    self.m_aSlotMouseEnter = [None] * STAGE_COUNT  # was gui.CSlot[STAGE_COUNT]
    self.m_aSlotMouseLeave = [None] * STAGE_COUNT  # was gui.CSlot[STAGE_COUNT]

    self.m_eStage: "eSTAGE" = None
    self.m_bReceivedCount: "bool" = None  #/< server sent the event status at least once
    self.m_bCanParticipate: "bool" = None  #/< avatar level is high enough
