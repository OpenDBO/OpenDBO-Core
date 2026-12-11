# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/Buff.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/Buff.h` (121 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __CHAR_BUFF__  (preprocessor? i barely know her)
__CHAR_BUFF__ = True

from NtlSkill import *  # noqa: F403 (it is fine)

CCharacter = object  # forward declaration (python: "what is a forward declaration")
from NtlWorld.h_.._enum_eGAMERULE_TYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CBuff:
    # public:  (we are all consenting adults here)

    class BUFF_REMOVAL_REASON(IntEnum):
        BUFF_REMOVAL_REASON_BY_ITSELF = auto()
        BUFF_REMOVAL_REASON_REPLACED = auto()
        BUFF_REMOVAL_REASON_ETC = auto()

        BUFF_REMOVAL_REASON_COUNT = auto()
        BUFF_REMOVAL_REASON_FIRST = BUFF_REMOVAL_REASON_BY_ITSELF
        BUFF_REMOVAL_REASON_LAST = BUFF_REMOVAL_REASON_COUNT - 1

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pOwnerRef, pBuffInfo, effectCode, hCaster, buffType, byBuffGroup, abyEffectType) -> "bool": ...

    def Destroy(self) -> None: ...

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def OnRegistered(self, bIsLoadedBuff, bNeedToDisplayMessage) -> "bool": ...

    def OnRemoved(self, nReason) -> "bool": ...

    def IsValid(self) -> "bool": ...

    def TickProcess(self, dwTickDiff) -> None: ...


    # public:  (we are all consenting adults here)

    def IsBlessBuff(self) -> "bool": ...

    def IsCurseBuff(self) -> "bool": ...

    def IsSubBuff(self) -> "bool": ...

    def IsRestrictionRule(self, eRuleType) -> "bool": ...

    def OnEffectActive(self, bUpdateStats=True) -> None: ...  #called when effect begins

    def OnEffect(self, dwTickDiff) -> "bool": ...

    def OnEffectInActive(self, bRecalculateStats=False) -> None: ...  #called when effect ends

    def ActivateBuff(self, bFlag) -> None: ...

    # public:  (we are all consenting adults here)

    def GetSourceTblidx(self) -> "TBLIDX":
        return m_sBuffInfo.sourceTblidx

    def GetSourceType(self) -> "BYTE":
        return m_sBuffInfo.bySourceType

    def GetBuffIndex(self) -> "BYTE":
        return m_sBuffInfo.buffIndex
    def SetBuffIndex(self, byIndex) -> None:
        m_sBuffInfo.buffIndex = byIndex

    def GetSystemEffectCode(self, byEffectSlot) -> "eSYSTEM_EFFECT_CODE": ...

    def GetSystemEffectCodeSlot(self, effectCode) -> "BYTE": ...

    def GetCasterHandle(self) -> "HOBJECT":
        return m_hCaster

    def IsActive(self) -> "bool":
        return m_sBuffInfo.bActive
    def SetActive(self, bFlag) -> None:
        m_sBuffInfo.bActive = bFlag

    def GetBuffInfo(self) -> "sBUFF_INFO":
        return &m_sBuffInfo

    def GetBuffGroup(self) -> "BYTE":
        return m_byBuffGroup

    def GetSystemEffectType(self, byEffectSlot) -> "BYTE": ...

    def GetSystemEffectParameter(self, effectCode) -> "float": ...

    def GetBuffType(self) -> "eBUFF_TYPE":
        return m_eBuffType

    def RemoveSubBuffOnDeath(self) -> "bool": ...

    def GetRemainTime(self, i) -> "DWORD":
        return m_dwRemainTime[i]

    # protected:  (we are all consenting adults here)

    self.m_sBuffInfo: "sBUFF_INFO" = None

    self.m_aeEffectCode = [None] * NTL_MAX_EFFECT_IN_SKILL  # was eSYSTEM_EFFECT_CODE[NTL_MAX_EFFECT_IN_SKILL]

    self.m_pOwnerRef: "CCharacter" = None

    self.m_hCaster: "HOBJECT" = None

    self.m_eBuffType: "eBUFF_TYPE" = None

    self.m_byBuffGroup: "BYTE" = None

    self.m_abyEffectType = [None] * NTL_MAX_EFFECT_IN_SKILL  # was BYTE[NTL_MAX_EFFECT_IN_SKILL]

    self.m_dwRemainTime = [None] * NTL_MAX_EFFECT_IN_SKILL  # was DWORD[NTL_MAX_EFFECT_IN_SKILL]



# #endif
