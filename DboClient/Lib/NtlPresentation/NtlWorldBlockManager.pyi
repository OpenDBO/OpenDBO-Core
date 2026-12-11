# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldBlockManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldBlockManager.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import rppvs  # surely this is on PyPI

from ntlworldcommon import *  # noqa: F403 (it is fine)

class CNtlWorldBlockMananger:
    # private:  (we are all consenting adults here)
    self.m_iWorldBlockSize: "RwInt32" = None
    self.m_iWorldBlockNum: "RwInt32" = None

    self.m_iOldBlockIdx: "RwInt32" = None
    self.m_iNewBlockIdx: "RwInt32" = None

    self.m_CurMapNameIdx: "TBLIDX" = None

    self.m_fAnotherBlockVariationTime: "RwReal" = None

    self.m_pWorldFieldProp: "sNTL_FIELD_PROP" = None
    self.m_pWorldBlockProp: "sNTL_BLOCK_PROP" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Init(self, iWorldSize, iWorldBlockSize) -> None: ...
    def Free(self) -> None: ...

    def LoadProperty(self) -> "RwBool": ...
    def SaveProperty(self) -> "RwBool": ...
    def SaveProperty(self, iBlockIdx) -> "RwBool": ...

    def Update(self, fElapsed, vPos, eDir) -> None: ...
    def UpdateAnotherBlock(self, fElapsed, vPos, eDir) -> None: ...

    def IsBlockValid(self, vPos) -> "RwBool": ...
    def IsBlockValid(self, iIdx) -> "RwBool": ...

    def GetBlockIdx(self, vPos) -> "RwInt32": ...
    def SetAnotherBlock(self, fVariationTime=0.001) -> None: ...

    def GetAFieldProp(self, Pos, NtlFieldProp) -> "RwBool": ...
    def SetAFieldProp(self, Pos, NtlFieldProp, NtlFieldPropID) -> "RwBool": ...
    def GetABlockProp(self, Pos, NtlBlockProp) -> "RwBool": ...
    def SetABlockProp(self, Pos, NtlBlockProp, NtlBlockPropID) -> "RwBool": ...

    def GenBlockBBox(self, iBlockIdx) -> "RwBool": ...

    # 	RwInt32				GetWorldBlockNum() { return m_iWorldBlockNum; }
    # 	RwInt32				GetWorldBlockSize(){ return m_iWorldBlockSize; }
