# -*- coding: utf-8 -*-
"""
DboClient/Tool/ERSM/ERSMCore.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ERSM/ERSMCore.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

def NCDeclareSGT(arg0): ...

#
# \ingroup ERSManager
# \brief ERSManager의 메인 처리를 하는 Core 클래스
# \date 2007-01-26
# \author agebreak
class ERSMCore:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Init(self) -> "bool": ...  #/< 초기화 작업을 수행한다.
    def Destroy(self) -> None: ...  #/< 마무리 작업을 수행한다.
    def Run(self) -> "bool": ...  #/< 스레드를 생성하여, 작업을 수행한다.

    # protected:  (we are all consenting adults here)
    def WorkThread(self, pParam) -> "DWORD WINAPI": ...  #/< 실제 작업을 수행하는 스레드
    def GetModulePath(self) -> "str": ...  #/< 현재 서비스 프로그램 파일의 경로를 가져온다.

    # public:  (we are all consenting adults here)
    self.m_bEndFlag: "bool" = None  #/< 스레드를 끝내기 위한 플래그
    self.m_prevRunTime: "CTime" = None
