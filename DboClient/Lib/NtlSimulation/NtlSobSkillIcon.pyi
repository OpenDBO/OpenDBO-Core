# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobSkillIcon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobSkillIcon.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobSkillIcon.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 4. 24
# Abstract		: Simulation skill icon object
#
# Desc         :
#

# #ifndef __NTL_SOB_SKILL_ICON_H__  (preprocessor? i barely know her)
__NTL_SOB_SKILL_ICON_H__ = True

from NtlSobIcon import *  # noqa: F403 (it is fine)

CNtlSobSkill = object  # forward declaration (python: "what is a forward declaration")
sSKILL_TBLDAT = object  # forward declaration (python: "what is a forward declaration")


class CNtlSobSkillIcon(CNtlSobIcon):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    self.m_bUseReq: "RwBool" = None
    self.m_fUseResTimeOut: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def HandleEvents(self, pMsg) -> None: ...

    def IsDragAndDropPossible(self) -> "RwBool": ...
    def IsUsePossible(self) -> "RwBool": ...

    def Use(self, hTargetSerialId, uiRPBonusType=0xFF, hTarget=INVALID_SERIAL_ID, pStatus=False) -> "RwBool": ...

    def AppointTargetCheck(self, pSkillTbldat, hTargetSerialId, rhTargetSerialId) -> "BYTE": ...

    def SetSkillIconState(self, byIconState, byRpBonusType, bSpecialCoolTimeCheck=False, fCoolTime=0.0) -> None: ...

    # protected:  (we are all consenting adults here)

    def ApplyTargetCheck(self, pData, hTargetSerial) -> "RwBool": ...

    # private:  (we are all consenting adults here)

    def StartSkillSelectMode(self) -> None: ...


# #endif
