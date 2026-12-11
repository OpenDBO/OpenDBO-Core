# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/StringSeparator.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/StringSeparator.h` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_STRING_SEPERATOR__  (preprocessor? i barely know her)
__SERVER_STRING_SEPERATOR__ = True


import vector  # surely this is on PyPI
import list  # surely this is on PyPI
from ControlScriptGlobal import *  # noqa: F403 (it is fine)

class CStringSeparator:

    # public:  (we are all consenting adults here)

    eDEFINE = sSSD_MESSAGE.eDEFINE CStringSeparator.

    SEPARATOR_VEC = list
    SEPARATOR_IT = SEPARATOR_VEC.iterator
    SEPARATOR_VAL = SEPARATOR_VEC.value_type

    TOKEN_LIST = list
    TOKEN_IT = TOKEN_LIST.iterator
    TOKEN_VAL = TOKEN_LIST.value_type

    class eFLOAT_STATE(IntEnum):
        FLOAT_STATE_OPEN = auto()
        FLOAT_STATE_LEFT = auto()
        FLOAT_STATE_POINT = auto()
        FLOAT_STATE_RIGHT = auto()
        INVALID_FLOAT_STATE = 0xFF

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def ClearToken(self) -> None: ...

    def AddSeparator(self, strSeparator) -> "bool": ...

    def AddRemover(self, strSeparator) -> "bool": ...

    def Separate(self, strBuffer) -> "bool": ...

    def IsFloat(self, rNumber) -> "bool": ...

    def IsInteger(self, rNumber) -> "bool": ...

    def IsUnsignedInteger(self, rNumber) -> "bool": ...


    def Begin(self) -> "TOKEN_IT":
        return m_listToken.begin()
    def End(self) -> "TOKEN_IT":
        return m_listToken.end()

    def GetCount(self) -> "DWORD":
        return m_listToken.size()



    # protected:  (we are all consenting adults here)

    self.m_vecSeparator: "SEPARATOR_VEC" = None

    self.m_vecRemover: "SEPARATOR_VEC" = None

    self.m_listToken: "TOKEN_LIST" = None




# #endif
