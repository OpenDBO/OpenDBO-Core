# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/RangeCheck.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/RangeCheck.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __INC_DBOG_UTIL_RANGECHECK_H__  (preprocessor? i barely know her)
__INC_DBOG_UTIL_RANGECHECK_H__ = True


CCharacter = object  # forward declaration (python: "what is a forward declaration")
import vector  # surely this is on PyPI
import map  # surely this is on PyPI

class CRangeCheck:
    @dataclass  # was a struct
    class sRANGECHECK_DATA:
        def __init__(self):
            pChar = None
            fRangeDiff = 0.0
        def __init__(self, _pChar, _fRangeDiff):
            pChar = _pChar
            fRangeDiff = _fRangeDiff

        self.pChar: "CCharacter" = None
        self.fRangeDiff: "float" = None

    RANGECHECK_MAP = std.multimap<float, sRANGECHECK_DATA>
    RANGECHECK_VALUE = RANGECHECK_MAP.value_type


    # public:  (we are all consenting adults here)

    class eRANGECHECK_TYPE(IntEnum):
        eSINGLENESS = 0x0
        eSEVERAL = 0x1

    # public:  (we are all consenting adults here)
    def __init__(self, pChar, eRangeCheckType): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AddBot(self, pChar) -> None: ...
    def ResultSinglenessBot(self) -> "CCharacter": ...
    def ResultSeveralBot(self, rBotList, nContainerSize) -> None: ...
    def IsEmptySeveral(self) -> "bool": ...

    # private:  (we are all consenting adults here)

    def AddSinglenessBot(self, pChar) -> None: ...
    def AddSeveralBot(self, pChar) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_pParent: "CCharacter" = None
    self.m_eRangeCheckType: "eRANGECHECK_TYPE" = None
    self.m_sRangeCheckData_Singleness: "sRANGECHECK_DATA" = None
    self.m_mapRangeCheck: "RANGECHECK_MAP" = None


# #endif
