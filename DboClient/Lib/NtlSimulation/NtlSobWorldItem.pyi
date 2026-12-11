# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobWorldItem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobWorldItem.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobWorldItem.h
# Author		: Peessi
# Copyright		: ( 주 )NTL
# Date			: 2006. 7. 11
# Abstract		: Simulation World Item object
#
# Desc         :
#

# #ifndef __NTL_SOB_WORLD_ITEM_H__  (preprocessor? i barely know her)
__NTL_SOB_WORLD_ITEM_H__ = True

from NtlSobActor import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

CNtlDistTimeSequence = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobWorldItem(CNtlSobActor):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    class STATE(IntEnum):
        WI_NONE = auto()
        WI_CREATE = auto()
        WI_ACTDROP = auto()
        WI_ACTEND = auto()
        WI_NOCREATE = auto()

    # protected:  (we are all consenting adults here)

    def CreateEventHandler(self, pMsg) -> "VOID": ...
    def DestroyEventHandler(self, pMsg) -> "VOID": ...

    def CreateDropEffect(self, arg1) -> "VOID": ...
    def CreateDropVisualEffect(self, arg1) -> "VOID": ...

    def SwitchState(self, eState) -> "VOID": ...
    def State_CreateUpdate(self, arg1) -> "VOID": ...
    def State_NoCreateUpdate(self) -> None: ...
    def State_ActDropUpdate(self, arg1) -> "VOID": ...

    # public:  (we are all consenting adults here)

    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def CreateFSM(self) -> "CNtlFSMLayer": ...

    def CreateSobInfluence(self) -> "CNtlSobInfluence": ...

    def Update(self, fElapsed) -> "VOID": ...

    def HandleEvents(self, pMsg) -> "VOID": ...

    def IsEnableLoot(self, arg1) -> "RwBool": ...

    def SetLootSend(self, bSend) -> "VOID": ...
    def IsLootSend(self) -> "RwBool": ...


    # protected:  (we are all consenting adults here)

    self.m_fTime: "RwReal" = None
    self.m_fDestTime: "RwReal" = None
    self.m_fDestAngle: "RwReal" = None
    self.m_vDestPos: "RwV3d" = None
    self.m_bVisualEff: "RwBool" = None
    self.m_pSeq: "CNtlDistTimeSequence" = None
    self.m_eState: "RwInt32" = None
    self.m_bLootSend: "RwBool" = None
    self.hSerialIdDropItem: "SERIAL_HANDLE" = None

    def VOID(self, StateUpdate): ...

# #endif
