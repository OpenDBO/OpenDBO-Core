# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/Dib.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Launcher/Dib.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DIB_H__  (preprocessor? i barely know her)
__DIB_H__ = True

class CDib:
    # public:  (we are all consenting adults here)

    self.m_byKeyRed: "BYTE" = None
    self.m_byKeyGreen: "BYTE" = None
    self.m_byKeyBlue: "BYTE" = None

    self.m_nWidth: "int" = None
    self.m_nHeight: "int" = None

    self.m_nSize: "int" = None
    self.m_pData: "int" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Load(self, pFileName) -> "BOOL": ...
    def LoadLLE(self, pFileName) -> "BOOL": ...
    def SaveLLE(self, pFileName) -> "BOOL": ...

    def UnLoad(self) -> None: ...

    def IsLoad(self) -> "BOOL":
        if m_pData:
            return True
        return False


# #endif
