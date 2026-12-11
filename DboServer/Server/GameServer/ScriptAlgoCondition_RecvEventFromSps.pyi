# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoCondition_RecvEventFromSps.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoCondition_RecvEventFromSps.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_CONDITION_RECVEVENTFROMSPS_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_CONDITION_RECVEVENTFROMSPS_H__ = True

from ScriptAlgoCondition import *  # noqa: F403 (it is fine)

from NtlObject.h_.._enum_eOBJTYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CWpsAlgoCondition_RecvEventFromSps(CWpsAlgoCondition):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    def OnObjectMsg(self, pObjMsg) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_eObjType: "eOBJTYPE" = None

    self.m_objectTblidx: "TBLIDX" = None

    self.m_eventId: "DWORD" = None


# #endif
