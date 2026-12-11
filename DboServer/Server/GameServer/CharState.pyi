# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/CharState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/CharState.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_BOT_STATE__  (preprocessor? i barely know her)
__SERVER_BOT_STATE__ = True

from StateBase import *  # noqa: F403 (it is fine)

CCharacter = object  # forward declaration (python: "what is a forward declaration")

class CCharState(CStateBase):

    # public:  (we are all consenting adults here)
    def __init__(self, stateID, pParent): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    def CopyAspectTo(self, pStateDetail) -> "int":
        return None
    def CopyAspectFrom(self, pStateDetail) -> None:
        pass
    def GetStateName(self) -> "char":
        return NtlGetCharStateString(GetStateID())

    # protected:  (we are all consenting adults here)

    self.m_pParent: "CCharacter" = None



# #endif
