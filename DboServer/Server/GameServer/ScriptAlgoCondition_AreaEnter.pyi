# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ScriptAlgoCondition_AreaEnter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ScriptAlgoCondition_AreaEnter.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SCRIPT_ALGO_DBOG_CONDITION_AREAENTER_H__  (preprocessor? i barely know her)
__SCRIPT_ALGO_DBOG_CONDITION_AREAENTER_H__ = True

from ScriptAlgoCondition import *  # noqa: F403 (it is fine)

class CWpsAlgoCondition_AreaEnter(CWpsAlgoCondition):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_vStart: "CNtlVector" = None

    self.m_vEnd: "CNtlVector" = None

    self.m_vOrigin: "CNtlVector" = None

    self.m_fRadius: "float" = None

    self.m_bAllMember: "bool" = None


# #endif
