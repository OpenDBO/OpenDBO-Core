# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/CharacterAttBot.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/CharacterAttBot.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_CHARATTRIBUTE_BOT_H__  (preprocessor? i barely know her)
__INC_DBOG_CHARATTRIBUTE_BOT_H__ = True


from CharacterAtt import *  # noqa: F403 (it is fine)

CNpc = object  # forward declaration (python: "what is a forward declaration")

class CCharacterAttBot(CCharacterAtt):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pBot) -> "bool": ...

    def CalculateAtt(self) -> None: ...


    # public:  (we are all consenting adults here)

    def GetWalkSpeed(self) -> "float": ...


    # private:  (we are all consenting adults here)

    self.m_pBotRef: "CNpc" = None


# #endif
