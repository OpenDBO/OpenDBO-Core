# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWaterProp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWaterProp.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NTLPLWATERPROPERTY_H__  (preprocessor? i barely know her)
__NTLPLWATERPROPERTY_H__ = True


from NtlPLProperty import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)
import string  # surely this is on PyPI
import vector  # surely this is on PyPI


dWATER_PROP_MAX_STRING_SIZE = (32)


class CNtlPLWaterProp(CNtlPLProperty):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sWATER_PROP:
        self._Name: "str" = None
        self._FPS: "RwReal" = None
        self._NumFrame: "RwInt32" = None
        self._Specular: "RwBool" = None

    # private:  (we are all consenting adults here)
    self.m_Ver: "RwReal" = None
    self.m_TexPath = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]

    # public:  (we are all consenting adults here)
    self.m_vecWaterProp: "list" = None

    # public:  (we are all consenting adults here)
    def SetVer(self, Ver) -> None:
        m_Ver = Ver
    def SetTexPath(self, TexPath) -> None:
        strcpy_s(m_TexPath, TexPath)
    def GetVer(self) -> "RwReal":
        return m_Ver
    def GetTexPath(self) -> "RwChar":
        return m_TexPath

    # public:  (we are all consenting adults here)
    def Load(self, pDoc, pNode) -> "RwBool": ...
    def Save(self, pDoc, pNode) -> "RwBool": ...


# #endif
