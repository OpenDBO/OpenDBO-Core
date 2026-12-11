# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptTMQ.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptTMQ.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# share
from NtlTimeQuest import *  # noqa: F403 (it is fine)

# simulation
from NtlWorldConceptController import *  # noqa: F403 (it is fine)

#
# \ingroup NtlSimulation
# \brief Time machine quest 시의 제어 클래스
# \date 2007-07-20
# \author avooo
class CNtlWorldConceptTMQ(CNtlWorldConceptController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def IsEnableAction(self, eAction) -> "RwBool": ...
    def ChangeState(self, iState) -> None: ...

    def BeforeLoadingDirect(self) -> None: ...
    def AfterLoadingDirect(self) -> None: ...

    def IsBeforeLoadingDirect(self) -> "RwBool": ...
    def IsAfterLoadingDirect(self) -> "RwBool": ...


    def SetTMQState(self, eState) -> None: ...  # 서버로 부터 상태가 내려온다
    def SetTMQState_from_Cleint(self, byState) -> None: ...  # 클라이언트 자체적으로 상태를 변경한다

    def NotifyTMQStateUpdate(self) -> None: ...
    def GetTMQState(self) -> "RwUInt8": ...


    # protected:  (we are all consenting adults here)
    self.m_byTMQState: "RwUInt8" = None

def GetTMQState(self) -> "RwUInt8":
    return m_byTMQState
