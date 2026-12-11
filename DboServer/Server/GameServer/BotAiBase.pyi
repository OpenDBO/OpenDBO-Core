# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiBase.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiBase.h` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTBASE_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTBASE_H__ = True


from ComplexState import *  # noqa: F403 (it is fine)
from Npc import *  # noqa: F403 (it is fine)


class CBotAiBase(CComplexState):

    # public:  (we are all consenting adults here)
    def __init__(self, pBot, controlID, lpszControlName): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    #	virtual void		AttachBotAiData(sBOTAI_DATA_BASE* __formal);

    # public:  (we are all consenting adults here)

    def AddSubControlQueue(self, pAiBase, bFront) -> "bool": ...

    def GetBot(self) -> "CNpc":
        return m_pBotNpc


    # private:  (we are all consenting adults here)

    self.m_pBotNpc: "CNpc" = None






# #endif
