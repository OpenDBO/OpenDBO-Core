# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/FileMem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/FileMem.h` (26 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


class CFileMem:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    self.m_pFileMem: "BYTE" = None
    self.m_MemSize: "RwInt32" = None
    self.m_pFile: "FILE" = None

    # public:  (we are all consenting adults here)
    def Load(self, _pFilePath, _pFileMode) -> "RwBool": ...
    def Save(self) -> "RwBool": ...
    def Free(self) -> "VOID": ...
    def GetDat(self) -> "BYTE": ...
    def SetDat(self, _MemPos, _MemSize, pDat) -> "RwBool": ...
    def GetSize(self) -> "RwInt32":
        return m_MemSize

    # reallocate if needed
    def Update(self, _FileSize) -> "RwBool": ...
