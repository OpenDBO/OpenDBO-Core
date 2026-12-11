# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ConditionState.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CONDITION_STATE__  (preprocessor? i barely know her)
__SERVER_CONDITION_STATE__ = True

from StateBase.h_..here___include_NtlCharacter import *  # noqa: F403 (it is fine)

CCharacter = object  # forward declaration (python: "what is a forward declaration")

class CConditionState(CStateBase):

    # public:  (we are all consenting adults here)
    def __init__(self, stateID, pParent): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def GetStateName(self) -> "char":
        return NtlGetConditionStateString(GetStateID())

    def GetReferCount(self) -> "DWORD":
        return m_dwReferCount
    def SetReferCount(self, dwReferCount) -> None:
        m_dwReferCount = dwReferCount

    def IncreaseReferCount(self) -> None:
        m_dwReferCount += 1
    def DecreaseReferCount(self) -> None:
        m_dwReferCount -= 1

    def IsStackable(self) -> "bool":
        return True

    # private:  (we are all consenting adults here)

    self.m_dwReferCount: "DWORD" = None

    # protected:  (we are all consenting adults here)

    self.m_pParent: "CCharacter" = None



# #endif
