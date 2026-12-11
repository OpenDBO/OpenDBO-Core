# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeCondition_Compare.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeCondition_Compare.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_CONDITION_COMPARE__  (preprocessor? i barely know her)
__SERVER_WPSNODE_CONDITION_COMPARE__ = True


from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)


class CWPSNodeCondition_Compare(CControlScriptNodeCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO":
        return None

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def CheckParameter(self) -> "bool": ...

    # public:  (we are all consenting adults here)

    self.m_strExpress: "str" = None

    self.m_sLeft: "sSSD_FORMULA_ENTITY" = None

    self.m_eOperator: "eSSD_VARIABLE_COMPARE_TYPE" = None

    self.m_sRight: "sSSD_FORMULA_ENTITY" = None



# #endif
