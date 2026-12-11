# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoCondition_AreaEnter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoCondition_AreaEnter.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TQS_ALGO_DBOG_CONDITION_AREAENTER_H__  (preprocessor? i barely know her)
__TQS_ALGO_DBOG_CONDITION_AREAENTER_H__ = True

from TqsAlgoCondition_Base import *  # noqa: F403 (it is fine)

class CTqsAlgoCondition_AreaEnter(CTqsAlgoCondition_Base):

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

    self.m_dwTimeLimit: "DWORD" = None

    self.m_bTmqFail: "bool" = None


# #endif
