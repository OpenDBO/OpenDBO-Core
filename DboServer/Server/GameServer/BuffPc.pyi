# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BuffPc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BuffPc.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __CHAR_BUFF_PC__  (preprocessor? i barely know her)
__CHAR_BUFF_PC__ = True

from Buff import *  # noqa: F403 (it is fine)

CPlayer = object  # forward declaration (python: "what is a forward declaration")

class CBuffPc(CBuff):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pOwnerRef, pBuffInfo, effectCode, hCaster, buffType, byBuffGroup, abyEffectType) -> "bool": ...

    #	void						Destroy();

    # protected:  (we are all consenting adults here)

    #	void						Init();

    # public:  (we are all consenting adults here)

    def OnRegistered(self, bIsLoadedBuff, bNeedToDisplayMessage) -> "bool": ...

    def OnRemoved(self, nReason) -> "bool": ...

    # private:  (we are all consenting adults here)

    self.m_pPlayerRef: "CPlayer" = None




# #endif
