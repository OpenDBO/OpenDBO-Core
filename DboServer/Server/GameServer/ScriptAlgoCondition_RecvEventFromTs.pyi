# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoCondition_RecvEventFromTs.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoCondition_RecvEventFromTs.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_CONDITION_RECVEVENTFROMTS_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_CONDITION_RECVEVENTFROMTS_H__ = True

from ScriptAlgoCondition import *  # noqa: F403 (it is fine)


class CWpsAlgoCondition_RecvEventFromTs(CWpsAlgoCondition):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    def OnObjectMsg(self, pObjMsg) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_byTriggerType: "BYTE" = None

    self.m_teId: "int" = None

    self.m_dwWaitTime: "DWORD" = None

    self.m_bSynchronize: "bool" = None


# #endif
