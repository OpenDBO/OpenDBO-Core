# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/CharacterAttPC.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/CharacterAttPC.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_CHARATTRIBUTE_PC_H__  (preprocessor? i barely know her)
__INC_DBOG_CHARATTRIBUTE_PC_H__ = True


from CharacterAtt import *  # noqa: F403 (it is fine)

CPlayer = object  # forward declaration (python: "what is a forward declaration")

class CCharacterAttPC(CCharacterAtt):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pPlayer) -> "bool": ...


    def CalculateAtt(self) -> None: ...


    # public:  (we are all consenting adults here)

    def GetWalkSpeed(self) -> "float": ...

    # public:  (we are all consenting adults here)

    def CalculateStr(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateCon(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateFoc(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateDex(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateSol(self, fValue, byApplyType, bIsPlus) -> None: ...
    def CalculateEng(self, fValue, byApplyType, bIsPlus) -> None: ...

    def CalculateBattleAttribute(self, fValue, byApplyType, bIsPlus) -> None: ...

    def GetTotalWeight(self) -> "DWORD":
        return m_dwTotalWeight
    def GetOverweightLevel(self) -> "BYTE":
        return m_byOverweightLevel


    # private:  (we are all consenting adults here)

    def CalcSecondWeaponOffence(self) -> None: ...
    def ApplyOverweightEffects(self) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_pPlayerRef: "CPlayer" = None

    self.m_dwTotalWeight: "DWORD" = None
    self.m_byOverweightLevel: "BYTE" = None


# #endif
