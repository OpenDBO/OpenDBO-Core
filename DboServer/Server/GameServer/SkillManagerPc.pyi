# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SkillManagerPc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SkillManagerPc.h` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __PC_SKILL_MANAGER__  (preprocessor? i barely know her)
__PC_SKILL_MANAGER__ = True

from SkillManager import *  # noqa: F403 (it is fine)
from SkillPc import *  # noqa: F403 (it is fine)

CPlayer = object  # forward declaration (python: "what is a forward declaration")
QueryBuffer = object  # forward declaration (python: "what is a forward declaration")


class CSkillManagerPc(CSkillManager):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pOwnerRef, dwMaxNumberOfSkill) -> "bool": ...

    def Destroy(self) -> None: ...


    # protected:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    def LearnSkill(self, skillTblidx, rwResultCode, bRequireSP=True) -> None: ...

    def UpdateRpSetting(self, skillIndex, byRpBonusType, bIsRpBonusAuto) -> None: ...

    def UpgradeSkill(self, skillIndex) -> None: ...

    def StartSkillCoolDown(self, skillIndex) -> None: ...

    def HasSkillLearned(self, skillTblidx) -> "bool": ...
    def HasBasicSkillLearned(self, skillTblidx) -> "bool": ...

    def HasRequiredSkillLearned(self, pNewSkillTbldat) -> "bool": ...

    def HasSkillsInCoolDown(self) -> "bool": ...

    def InitSkills(self) -> None: ...

    def CanResetSkill(self, pResetSkill) -> "bool": ...

    # public:  (we are all consenting adults here)

    def CopyToInfo(self, pSkillInfo) -> "int": ...
    def CopyToData(self, pSkillData) -> "int": ...

    def CopyPassiveAttributesTo(self, pCharAtt) -> None: ...

    def _SaveSkillData(self) -> None: ...

    def IsCastingFinished(self) -> "bool":
        return m_bCastingFinished
    def SetCastingFinished(self, bFlag) -> None:
        m_bCastingFinished = bFlag


    # public:  (we are all consenting adults here)

    def FinishCasting(self) -> None: ...

    def CancelCasting(self) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_pPlayerRef: "CPlayer" = None

    self.m_bCastingFinished: "bool" = None



# #endif
