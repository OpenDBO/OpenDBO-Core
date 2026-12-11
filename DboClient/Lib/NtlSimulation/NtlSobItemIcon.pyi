# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobItemIcon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobItemIcon.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobItemIcon.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 3. 07
# Abstract		: Simulation item icon object
#
# Desc         :
#

# #ifndef __NTL_SOB_ITEM_ICON_H__  (preprocessor? i barely know her)
__NTL_SOB_ITEM_ICON_H__ = True

from NtlSobIcon import *  # noqa: F403 (it is fine)

CNtlSobItem = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobItemIcon(CNtlSobIcon):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...

    def IsDragAndDropPossible(self) -> "RwBool": ...
    def IsUsePossible(self) -> "RwBool": ...
    def IsStackable(self) -> "RwBool": ...

    def Use(self, hTargetSerialId, param1=0xFF, param2=INVALID_SERIAL_ID, pStatus=False) -> "RwBool": ...

    def SetIconState(self, byIconState, fCoolTIme=0.0) -> None: ...
    def SetIconState(self, byIconState, fMaxCoolTime, fCoolTime) -> None: ...

# #endif
