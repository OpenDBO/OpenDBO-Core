# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWorldProp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWorldProp.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NTLPLWORLDPROPERTY_H__  (preprocessor? i barely know her)
__NTLPLWORLDPROPERTY_H__ = True

from NtlPLProperty import *  # noqa: F403 (it is fine)

class CNtlPLWorldProp(CNtlPLProperty):
    # public:  (we are all consenting adults here)
    def __init__(self):
        Init()
    def __del__(self):
        pass

    # protected:  (we are all consenting adults here)
    self.m_strBspFileName: "str" = None
    self.m_strResourceFilePath: "str" = None

    # public:  (we are all consenting adults here)
    def SetBspFileName(self, pName) -> None:
        m_strBspFileName = pName
    def SetResourceFilePath(self, pName) -> None:
        m_strResourceFilePath = pName

    def GetBspFileName(self) -> "RwChar":
        return m_strBspFileName.c_str()
    def GetResourceFilePath(self) -> "RwChar":
        return m_strResourceFilePath.c_str()

    # public:  (we are all consenting adults here)

    def Load(self, pDoc, pNode) -> "RwBool": ...
    def Save(self, pDoc, pNode) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    def Init(self) -> None: ...

# #endif
