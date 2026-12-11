# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlDumpTarget.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlDumpTarget.h` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlDumpTarget.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 12. 26
# Abstract		: entity dump target class
#
# Desc         : 이 class는 모든 객체의 class 내용을 dump 하기 위한 target class 이다.
# dump 내용이 console window, file, graphic user interface가 될 수도 있다.


# #ifndef __NTL_DUMPTARGET_H__  (preprocessor? i barely know her)
__NTL_DUMPTARGET_H__ = True

import string  # surely this is on PyPI
import rwcore  # surely this is on PyPI

class CNtlDumpTarget:
    # private:  (we are all consenting adults here)

    self.m_pBuffer: "RwChar" = None
    /** stream buffer */
    self.m_iCurrSize: "RwInt32" = None
    /** current buffer size */
    self.m_iDataSize: "RwInt32" = None
    /** current 유효한 data size */

    self.m_bActive: "RwBool" = None
    /** dump target이 active 되어 있는가 ? */

    # private:  (we are all consenting adults here)

    def CheckBuffer(self, iLen) -> "RwBool": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def __operator__3c_3c__(self, chData) -> "CNtlDumpTarget": ...
    def __operator__3c_3c__(self, byData) -> "CNtlDumpTarget": ...
    def __operator__3c_3c__(self, shData) -> "CNtlDumpTarget": ...
    def __operator__3c_3c__(self, wData) -> "CNtlDumpTarget": ...
    def __operator__3c_3c__(self, iData) -> "CNtlDumpTarget": ...
    def __operator__3c_3c__(self, uiData) -> "CNtlDumpTarget": ...
    def __operator__3c_3c__(self, lData) -> "CNtlDumpTarget": ...
    def __operator__3c_3c__(self, i64Data) -> "CNtlDumpTarget": ...
    def __operator__3c_3c__(self, ui64Data) -> "CNtlDumpTarget": ...
    def __operator__3c_3c__(self, fData) -> "CNtlDumpTarget": ...
    def __operator__3c_3c__(self, dData) -> "CNtlDumpTarget": ...
    def __operator__3c_3c__(self, pData) -> "CNtlDumpTarget": ...
    def __operator__3c_3c__(self, pData) -> "CNtlDumpTarget": ...
    def __operator__3c_3c__(self, str) -> "CNtlDumpTarget": ...
    def Format(self, pData=None*/, *args) -> "CNtlDumpTarget": ...

    def Dump(self) -> None: ...
    def Active(self, bActive) -> None: ...
    def Color(self, byRed, byGreen, byBlue) -> None:
        pass

    def IsActive(self) -> "RwBool": ...
    def GetStream(self) -> "RwChar": ...

def IsActive(self) -> "RwBool":
    return m_bActive

def GetStream(self) -> "RwChar":
    return m_pBuffer

# #endif
