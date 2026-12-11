# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptTrade.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptTrade.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlWorldConceptController import *  # noqa: F403 (it is fine)

#
# \ingroup NtlSimulation
# \brief 개인 Trade시의 제어 클래스 (현재는 아무것도 제어하지 않는다)
# \date 2007-06-14
# \author agebreak
class CNtlWorldConceptTrade(CNtlWorldConceptController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def ChangeState(self, eState) -> None: ...

    def SetOtherPCHandle(self, hHandle) -> "VOID": ...
    def GetOtherPCHandler(self) -> "SERIAL_HANDLE": ...

    # protected:  (we are all consenting adults here)
    self.m_hOtherPC: "SERIAL_HANDLE" = None

def SetOtherPCHandle(self, hHandle) -> "VOID":
    m_hOtherPC = hHandle

def GetOtherPCHandler(self) -> "SERIAL_HANDLE":
    return m_hOtherPC
