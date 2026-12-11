# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlFSMBase.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlFSMBase.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlFSMBase.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 2. 9
# Abstract		: Finite state machine class
#
# Desc         :
#

# #ifndef __NTL_FSMBASE_H__  (preprocessor? i barely know her)
__NTL_FSMBASE_H__ = True

from NtlSLDef import *  # noqa: F403 (it is fine)

CNtlFSMStateBase = object  # forward declaration (python: "what is a forward declaration")
CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup NtlSimulation
# DBO에서 FSM을 구동시키는 class이다.
# state의 container 기능과 transition 기능을 한다.
#
class CNtlFSMBase:
    # protected:  (we are all consenting adults here)

    MapState = dict  #/< Key : State ID, Val : State Pointer
    self.m_mapState: "MapState" = None  #/< State Container

    def Find(self, uiStateId) -> "CNtlFSMStateBase": ...
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    def Create(self) -> "RwBool": ...  #/< 이 클래스가 생성된 후 바로 호출하는 함수
    def Destroy(self) -> None: ...  #/< 이 클래스가 소멸되기 전에 호출되는 함수

    def Register(self, pState) -> "RwBool": ...  #/< State Container에 State를 Add한다.
    def CreateState(self, pActor, uiNewStateId) -> "CNtlFSMStateBase": ...  #/< 최초의 State를 생성하는 함수
    def Transition(self, pActor, pOldState, uiNewStateId) -> "CNtlFSMStateBase": ...  #/< State를 변환한다

# #endif
