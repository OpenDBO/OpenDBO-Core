# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BuffManagerPc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BuffManagerPc.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DBOG_BUFFMANAGER_PC_H__  (preprocessor? i barely know her)
__DBOG_BUFFMANAGER_PC_H__ = True


from BuffManager import *  # noqa: F403 (it is fine)

CPlayer = object  # forward declaration (python: "what is a forward declaration")
QueryBuffer = object  # forward declaration (python: "what is a forward declaration")

class CBuffManagerPc(CBuffManager):
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pOwnerRef) -> "bool": ...

    # public:  (we are all consenting adults here)

    def RegisterLoadBuff(self, rBuffInfo, byBuffGroup) -> "bool": ...

    def RegisterSubBuff(self, pBuffInfo, effectCode, hCaster, byBuffGroup, rwResultCode, abyEffectType) -> "bool": ...

    def RegisterBuff(self, rdwKeepTime, effectCode, paBuffParameter, hCaster, buffType, pSkillTbldat, prBuffIndex=None) -> "bool": ...

    def _SaveBuffCooldowns(self) -> None: ...

    # public:  (we are all consenting adults here)

    def CheckSubBuffs(self, byWorldRuleType) -> None: ...

    def RemoveBlessBuffsFromCaster(self, hCaster) -> None: ...


    # private:  (we are all consenting adults here)

    self.m_pPlayerRef: "CPlayer" = None


# #endif
