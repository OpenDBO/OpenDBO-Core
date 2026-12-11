# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMLookAtManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMLookAtManager.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFSMLookAtManager.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 2. 9
# Abstract		: fsm look at manager class
#
# Desc         :
#

# #ifndef __NTL_FSM_LOOKATMANAGER_H__  (preprocessor? i barely know her)
__NTL_FSM_LOOKATMANAGER_H__ = True

CNtlFSMCharAct = object  # forward declaration (python: "what is a forward declaration")
CNtlFSMVehicleAct = object  # forward declaration (python: "what is a forward declaration")

class CNtlFSMLookAtManager:
    # private:  (we are all consenting adults here)

    self.m_pInstance: "CNtlFSMLookAtManager" = None

    self.m_pFSMCharAct: "CNtlFSMCharAct" = None
    self.m_pFSMVehicleAct: "CNtlFSMVehicleAct" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CNtlFSMLookAtManager": ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def GetFSMCharAct(self) -> "CNtlFSMCharAct": ...
    def GetFSMVehicleAct(self) -> "CNtlFSMVehicleAct": ...

def GetNtlFSMLookAtManager() -> "CNtlFSMLookAtManager":
    return CNtlFSMLookAtManager.GetInstance()

def GetFSMCharAct(self) -> "CNtlFSMCharAct":
    return m_pFSMCharAct

def GetFSMVehicleAct(self) -> "CNtlFSMVehicleAct":
    return m_pFSMVehicleAct


# #endif
