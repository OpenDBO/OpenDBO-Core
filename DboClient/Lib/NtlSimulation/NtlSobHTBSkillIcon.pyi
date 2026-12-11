# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobHTBSkillIcon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobHTBSkillIcon.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobHTBSkillIcon.h
# Author		: Peessi
# Copyright		: (주)NTL
# Date			: 2006. 8. 1
# Abstract		: Simulation HTBskill icon object
#
# Desc          : SkillIcon에서 분리
#

# #ifndef __NTL_SOB_HTBSKILL_ICON_H__  (preprocessor? i barely know her)
__NTL_SOB_HTBSKILL_ICON_H__ = True

from NtlSobIcon import *  # noqa: F403 (it is fine)

CNtlSobHTBSkill = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobHTBSkillIcon(CNtlSobIcon):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def HandleEvents(self, pMsg) -> None: ...

    def IsDragAndDropPossible(self) -> "RwBool": ...
    def IsUsePossible(self) -> "RwBool": ...

    def Use(self, hTargetSerialId, uiRPBonusType=0xFF, hTarget=INVALID_SERIAL_ID, pStatus=False) -> "RwBool": ...

    def SetIconState(self, byIconState, fCoolTIme=0.0) -> None: ...

# #endif
