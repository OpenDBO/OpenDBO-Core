# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobQuestItem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobQuestItem.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobQuestItem.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 11. 06
# Abstract		: Simulation quest item object
#
# Desc         :
#

# #ifndef __NTL_SOB_QUESTITEM_H__  (preprocessor? i barely know her)
__NTL_SOB_QUESTITEM_H__ = True

from NtlSob import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

CNtlSobQuestItemIcon = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobQuestItem(CNtlSob):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)

    self.m_uiSlotIdx: "RwInt32" = None
    self.m_pIcon: "CNtlSobQuestItemIcon" = None

    # protected:  (we are all consenting adults here)

    def CreateEventHandler(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)

    # current item
    def SetItemSlotIdx(self, iSlotIdx) -> None: ...
    def GetItemSlotIdx(self) -> "RwInt32": ...

    # item attribute function
    # public:  (we are all consenting adults here)

    def IsDragAndDropPossible(self) -> "RwBool": ...
    def IsUsePossible(self) -> "RwBool": ...
    def GetIcon(self) -> "CNtlSobIcon": ...

    # public:  (we are all consenting adults here)



# #endif
