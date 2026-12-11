# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlScriptNodeParam_String.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ControlScriptNodeParam_String.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CONTROLSCRIPT_NODEPARAM_STRING__  (preprocessor? i barely know her)
__SERVER_CONTROLSCRIPT_NODEPARAM_STRING__ = True


from ControlScriptNodeParam import *  # noqa: F403 (it is fine)


class CControlScriptNodeParam_String(CControlScriptNodeParam):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName, lpszValue): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def GetParamType(self) -> "CControlScriptNode.ePARAM_TYPE":
        return CControlScriptNode.PARAM_STRING

    def GetValue(self) -> "char const":
        return m_strValue.c_str()



    # private:  (we are all consenting adults here)

    self.m_strValue: "CNtlString" = None



# #endif
