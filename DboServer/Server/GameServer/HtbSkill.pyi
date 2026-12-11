# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/HtbSkill.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/HtbSkill.h` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __PC_HTB_SKILL__  (preprocessor? i barely know her)
__PC_HTB_SKILL__ = True

from HTBSetTable import *  # noqa: F403 (it is fine)

CPlayer = object  # forward declaration (python: "what is a forward declaration")

class CHtbSkill:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pHtbDataRef, pOwnerRef, skillIndex, dwTimeRemaining) -> "bool": ...

    def Destroy(self) -> None: ...

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def TickProcess(self, dwTickDiff) -> None: ...

    def OnLearnHtbSkill(self) -> None: ...

    # public:  (we are all consenting adults here)

    def GetHtbID(self) -> "TBLIDX":
        return m_pHtbDataRef.tblidx
    def GetCoolTimeRemaining(self) -> "DWORD":
        return m_dwTimeRemaining
    def SetCoolTimeRemaining(self, dwTime) -> None:
        m_dwTimeRemaining = dwTime
    def GetTbldat(self) -> "sHTB_SET_TBLDAT":
        return m_pHtbDataRef

    def SetSkillIndex(self, byIndex) -> None:
        m_byHtbSlot = byIndex
    def GetSkillIndex(self) -> "BYTE":
        return m_byHtbSlot

    # public:  (we are all consenting adults here)

    def CopyToInfo(self, pHtbInfo) -> "int": ...
    def CopyToData(self, pHtbData) -> "int": ...

    # public:  (we are all consenting adults here)

    def SetCurrentStep(self, byStep) -> None:
        m_byStep = byStep
    def GetCurrentStep(self) -> "BYTE":
        return m_byStep

    def SetHitCount(self, byCount) -> None:
        m_byHitCount = byCount
    def GetHitCount(self) -> "BYTE":
        return m_byHitCount

    def SetTarget(self, hTarget) -> None:
        m_hTarget = hTarget
    def GetTarget(self) -> "HOBJECT":
        return m_hTarget

    def SetAttackFailed(self, bFlag) -> None:
        m_bAtkFailed = bFlag
    def GetAttackFailed(self) -> "bool":
        return m_bAtkFailed

    # private:  (we are all consenting adults here)

    self.m_byHtbSlot: "BYTE" = None

    self.m_dwTimeRemaining: "DWORD" = None

    self.m_pHtbDataRef: "sHTB_SET_TBLDAT" = None

    self.m_pPlayerRef: "CPlayer" = None

    # private:  (we are all consenting adults here)

    self.m_hTarget: "HOBJECT" = None

    self.m_byStep: "BYTE" = None

    self.m_byHitCount: "BYTE" = None

    self.m_bAtkFailed: "bool" = None



# #endif
