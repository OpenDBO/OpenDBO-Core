# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobQuestItemIcon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobQuestItemIcon.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobQuestItemIcon.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 11. 08
# Abstract		: Simulation quest item icon object
#
# Desc         :
#

# #ifndef __NTL_SOB_QUESTITEM_ICON_H__  (preprocessor? i barely know her)
__NTL_SOB_QUESTITEM_ICON_H__ = True

from NtlSobIcon import *  # noqa: F403 (it is fine)

CNtlSobQuestItem = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobQuestItemIcon(CNtlSobIcon):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def HandleEvents(self, pMsg) -> None: ...

    def IsDragAndDropPossible(self) -> "RwBool": ...
    def IsUsePossible(self) -> "RwBool": ...

    def Use(self, hTargetSerialId, param1=0xFF, param2=INVALID_SERIAL_ID, pStatus=False) -> "RwBool": ...

# #endif
