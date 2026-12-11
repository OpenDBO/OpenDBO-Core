# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsNodeCondition_CCBD_check_limit_time.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WpsNodeCondition_CCBD_check_limit_time.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_CONDITION_CCBD_CHECK_TIME_LIMIT__  (preprocessor? i barely know her)
__SERVER_WPSNODE_CONDITION_CCBD_CHECK_TIME_LIMIT__ = True


from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)


class CWpsNodeCondition_CCBD_check_limit_time(CControlScriptNodeCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO":
        return None

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    # public:  (we are all consenting adults here)





# #endif
