# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSMemIO.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSMemIO.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_TS_MEM_IO_H_  (preprocessor? i barely know her)
_NTL_TS_MEM_IO_H_ = True


class CNtlTSMemInput:
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pBuf: "char" = None
    self.m_nBufSize: "int" = None

    self.m_nCurPos: "int" = None


    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self, pBuf, nBufSize): ...
    def __del__(self): ...


    # Operations
    # public:  (we are all consenting adults here)
    def Read(self, pData, nSize) -> "bool": ...


# #endif
