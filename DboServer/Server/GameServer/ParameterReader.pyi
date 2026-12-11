# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ParameterReader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ParameterReader.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_PARAMETER_READER__  (preprocessor? i barely know her)
__SERVER_PARAMETER_READER__ = True


from StringSeparator import *  # noqa: F403 (it is fine)

class CParameterReader(CStringSeparator):
    class eREAD_STATE(IntEnum):
        READ_STATE_START = auto()
        READ_STATE_WORD = auto()
        READ_STATE_STRING_START = auto()
        READ_STATE_STRING_END = auto()
        READ_STATE_SPACE = auto()
        READ_STATE_END = auto()

    # public:  (we are all consenting adults here)

    @dataclass  # was a struct
    class sNUMBER:
        def __init__(self, _bSuccess, _fNumber):
            bSuccess = _bSuccess
            fNumber = _fNumber

        self.bSuccess: "bool" = None
        self.fNumber: "float" = None


    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def GetString(self, nLoc) -> "str": ...

    def GetNumber(self, nLoc) -> "sNUMBER": ...

    def GetCount(self) -> "int":
        return m_listParameter.size()


    # protected:  (we are all consenting adults here)

    def Analyze(self, itToken) -> "bool": ...

    # public:  (we are all consenting adults here)

    def Analyze(self, strBuffer) -> "bool": ...


    # private:  (we are all consenting adults here)

    self.m_eReadState: "eREAD_STATE" = None

    self.m_listParameter: "list" = None

    self.m_strString: "str" = None



# #endif
