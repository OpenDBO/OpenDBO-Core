# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SvrScrFormulaDeclare.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SvrScrFormulaDeclare.h` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SRV_SCR_FORMULA_DECLARE__  (preprocessor? i barely know her)
__SERVER_SRV_SCR_FORMULA_DECLARE__ = True


from ControlScriptGlobal import *  # noqa: F403 (it is fine)
import map  # surely this is on PyPI


CSvrScrFormulaToken = object  # forward declaration (python: "what is a forward declaration")


class CSvrScrFormulaDeclare:
    # public:  (we are all consenting adults here)

    eDEFINE = sSSD_MESSAGE.eDEFINE CSvrScrFormulaDeclare.

    class eDECLARE_STATE_TYPE(IntEnum):
        DECLARE_STATE_START = auto()
        DECLARE_STATE_DECLARE_TYPE = auto()
        DECLARE_STATE_VAR_NAME = auto()
        DECLARE_STATE_EQUAL = auto()
        DECLARE_STATE_PLUS_MINUS = auto()
        DECLARE_STATE_END_ONEUNIT = auto()
        DECLARE_STATE_VECTOR = auto()
        DECLARE_STATE_VECTOR_PARAM = auto()
        DECLARE_STATE_VECTOR_PLUS_MINUS = auto()
        DECLARE_STATE_VECTOR_END = auto()
        DECLARE_STATE_END = auto()
        INVALID_DECLARE_STATE_TYPE = 0xFF

    class eDECLARE_ENTITY_TYPE(IntEnum):
        DECLARE_ENTITY_DECLARE_TYPE = auto()
        DECLARE_ENTITY_VAR_NAME = auto()
        DECLARE_ENTITY_ARITHMETIC = auto()
        DECLARE_ENTITY_INT_FLOAT = auto()
        DECLARE_ENTITY_VECTOR = auto()
        INVALID_DECLARE_ENTITY_TYPE = 0xFF

    @dataclass  # was a struct
    class sDECLARE_ENTITY:
        self.eEntityType: "eDECLARE_ENTITY_TYPE" = None
        self.eDeclareType: "eSSD_VARIABLE_TYPE" = None
        self.sVarName: "sSSD_VARNAME" = None
        self.eArithmeticType: "eSSD_FORMULA_ARITHMETIC_TYPE" = None
        self.sVariable: "sSSD_VARIABLE" = None

    @dataclass  # was a struct
    class sPARAMETER:
        def Init(self, nCount) -> None:
            nMaxCount = nCount
            if vecParameter.size():
                vecParameter.clear()

        self.nMaxCount: "int" = None

        self.vecParameter: "list" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def Create(self) -> "bool": ...

    def Analyze(self, rDeclearList, rToken) -> "bool": ...

    def GetEntity(self, rEntity, rSrc) -> "bool": ...

    def GetMessageA(self) -> "char": ...

    # protected:  (we are all consenting adults here)

    self.m_szMsg = [None] * eDEFINE.MAX_MESSAGE_LENGTH + 1  # was char[eDEFINE::MAX_MESSAGE_LENGTH + 1]

    dict m_mapStr2Var
    dict m_mapStr2Arithmetic



# #endif
