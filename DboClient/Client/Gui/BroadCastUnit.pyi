# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/BroadCastUnit.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/BroadCastUnit.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: BroadCastUnit.h
# Author		: Haesung Cho
# Copyright		: (주)NTL
# Date			: 2008. 10. 27
# Abstract		:
#
# Desc			: 게임 TS message, Server emergency, Mini narration을 담당하는 GUI의 Unit

# #ifndef __BROAD_CAST_UNIT_H__  (preprocessor? i barely know her)
__BROAD_CAST_UNIT_H__ = True

from NtlSLEvent import *  # noqa: F403 (it is fine)
from DboTSCoreDefine import *  # noqa: F403 (it is fine)

class CBroadCastUnit:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, byMsgType, vecMsgData): ...
    def __init__(self, unit): ...
    def __del__(self): ...

    def SetData(self, byMsgType, vecMsgData) -> "VOID": ...

    self.m_byMsgType: "RwUInt8" = None
    self.m_vecMsgDataList: "vecdef_BroadMsgDataList" = None

# #endif//__BROAD_CAST_UNIT_H__
