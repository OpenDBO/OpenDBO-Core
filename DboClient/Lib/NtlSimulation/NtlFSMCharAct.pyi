# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMCharAct.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMCharAct.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFSMCharAct.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 2. 9
# Abstract		: character fsm class
#
# Desc         :
#

# #ifndef __NTL_FSM_CHARACT_H__  (preprocessor? i barely know her)
__NTL_FSM_CHARACT_H__ = True

from NtlFSMBase import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)

class CNtlFSMCharAct(CNtlFSMBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Transition(self, pActor, pOldState, uiNewStateId) -> "CNtlFSMStateBase": ...  #/< State를 변환한다

# #endif
