# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SkillManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SkillManager.h` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __CHAR_SKILL_MANAGER_BASE__  (preprocessor? i barely know her)
__CHAR_SKILL_MANAGER_BASE__ = True

from Skill import *  # noqa: F403 (it is fine)
from NtlLinkArray import *  # noqa: F403 (it is fine)

CCharacterObject = object  # forward declaration (python: "what is a forward declaration")
sAVATAR_ATTRIBUTE = object  # forward declaration (python: "what is a forward declaration")
QueryBuffer = object  # forward declaration (python: "what is a forward declaration")

class CSkillManager:

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pOwnerRef, dwMaxNumberOfSkill) -> "bool": ...

    def Destroy(self) -> None: ...

    def TickProcess(self, dwTickDiff) -> None: ...

    # public:  (we are all consenting adults here)

    def AddSkill(self, pSkill) -> "bool": ...

    def RemoveSkill(self, tblidx) -> "bool": ...

    def RemoveSkillAll(self) -> "bool": ...

    def FindSkill(self, tblidx) -> "CSkill": ...

    def GetSkillWithSkillIndex(self, byIndex) -> "CSkill": ...

    def FindSkillWithSystemEffect(self, systemEffect, rListSkill) -> "bool": ...

    def FindSkillWithSystemEffectCode(self, effectCode) -> "CSkill": ...

    def GetNumberOfSkill(self) -> "DWORD":
        return m_skillList.GetSize()

    def GetMaxNumberOfSkill(self) -> "DWORD":
        return m_dwMaxNumberOfSkill

    def GetOwner(self) -> "CCharacterObject":
        return m_pOwnerRef

    def AcquireSkillIndex(self, skillTblidxToGet) -> "BYTE": ...

    def ReleaseSkillIndex(self, skillIndex) -> None: ...

    # public:  (we are all consenting adults here)

    def GetCurSkillTblidx(self) -> "TBLIDX":
        return m_curSkillTblidx

    def SetCurSkillTblidx(self, curSkillTblidx) -> None:
        m_curSkillTblidx = curSkillTblidx

    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    def RemoveSkill_Internal(self, iterList) -> "bool": ...

    # public:  (we are all consenting adults here)

    @abstractmethod
    def FinishCasting(self) -> None: ...

    def CancelCasting(self) -> None: ...

    # protected:  (we are all consenting adults here)

    CNtlLinkArray_Static<CSkill *> m_skillList

    self.m_dwMaxNumberOfSkill: "DWORD" = None

    self.m_ppSkill: "CSkill" = None

    self.m_paTblidxInTransaction: "TBLIDX" = None

    self.m_pOwnerRef: "CCharacterObject" = None

    #Skill Usage
    self.m_curSkillTblidx: "TBLIDX" = None



# #endif
