# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlScriptNodeParam_Number.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ControlScriptNodeParam_Number.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CONTROLSCRIPT_NODEPARAM_NUMBER__  (preprocessor? i barely know her)
__SERVER_CONTROLSCRIPT_NODEPARAM_NUMBER__ = True


from ControlScriptNodeParam import *  # noqa: F403 (it is fine)


class CControlScriptNodeParam_Number(CControlScriptNodeParam):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName, number): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def GetParamType(self) -> "CControlScriptNode.ePARAM_TYPE":
        return CControlScriptNode.PARAM_NUMBER

    def GetValue(self) -> "long double":
        return m_value



    # private:  (we are all consenting adults here)

    long double m_value



# #endif
