# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlPathEngine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlPathEngine.h` (84 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlPathEngine.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2009. 03. 10
# Abstract		: Pathengine wrapping project ( for client )
#
# Desc:
#
# This project is created for the client extension of the current PathEngine.
# It is a static library project. It is used in conjunction with the TestPathEngine project on the Tool side.
#
# Note1: When all work is stabilized, this project should be integrated with NtlNavi project
# Note2: When integration with NtlNavi is finished, delete TestPathEngine project from Tool side
# Note3: As a result of client's Pathengine R & D, SKIP (2009.04)
#
# Worklist
# (↓) 1차 : Library interface 생성
# (↓) 2차 : PathEngine data create module 생성  ( Federation tile 생성 )
# (↓) 3차 : PathEngine data seamless loading module 생성
# (★) Fourth: Interlocking with Client and Library
# () 5th: stabilization work

# #ifndef _NTL_PATHENGINE_H_  (preprocessor? i barely know her)
_NTL_PATHENGINE_H_ = True

# pragma once: Python only imports a module once, so this is now a feature

import windows  # surely this is on PyPI

iPathEngine = object  # forward declaration (python: "what is a forward declaration")
iErrorHandler = object  # forward declaration (python: "what is a forward declaration")
CNtlPathEngineLog = object  # forward declaration (python: "what is a forward declaration")

from NtlPathSeamlessManager import *  # noqa: F403 (it is fine)

class CNtlPathEngine:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # typedef iPathEngine* (__stdcall* tGetInterfaceFunction)( iErrorHandler* )

    # SingleTon
    def GetInstance(self) -> "CNtlPathEngine": ...

    def Create(self, pPathEngineDllName, bSeamless=True) -> "bool": ...
    def Update(self, fElapsed) -> None: ...
    def Destroy(self) -> None: ...

    def GetPathEngine(self) -> "iPathEngine": ...

    # Seamless
    def SeamlessAddAgentSize(self, nSize) -> None: ...

    def SeamlessChangeWorld(self, nWorldIndex) -> None: ...
    def SeamlessUpdatePosition(self, nPositionX, nPositionY, nPositionZ) -> None: ...

    def SeamlessPathFinding(self, nAgentSize, nSrcPositionX, nSrcPositionY, nSrcPositionZ, nDestPositionX, nDestPositionY, nDestPositionZ, vec) -> None: ...


    # protected:  (we are all consenting adults here)
    self.m_hInstance: "HINSTANCE" = None
    self.m_pPathEngine: "iPathEngine" = None

    self.m_seamManager: "CNtlPathSeamlessManager" = None
    self.m_bSeamless: "BOOL" = None

    # Currently Position
    self.m_nPositionX: "int" = None
    self.m_nPositionY: "int" = None
    self.m_nPositionZ: "int" = None

def GetNtlPathEngine() -> "CNtlPathEngine":
    return CNtlPathEngine.GetInstance()

# #endif
