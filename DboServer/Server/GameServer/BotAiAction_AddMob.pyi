# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction_AddMob.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction_AddMob.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_ADDMOB_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_ADDMOB_H__ = True

from BotAiAction import *  # noqa: F403 (it is fine)
from AISNodeAction_AddMob import *  # noqa: F403 (it is fine)

class CBotAiAction_AddMob(CBotAiAction):

    # public:  (we are all consenting adults here)

    def __init__(self, pBot): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...
    def CopyTo(self, pTo) -> None: ...

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_sMobData: "sMOB_DATA" = None
    self.m_mobTblidx: "TBLIDX" = None
    self.m_vLoc: "CNtlVector" = None
    self.m_vDir: "CNtlVector" = None
    self.m_byPartyNumber: "PARTYID" = None
    self.m_eAddMobType: "CAISNodeAction_AddMob.eADDMOBTYPE" = None


# #endif
