# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_SendTsEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_SendTsEvent.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TQS_ALGO_DBOG_ACTION_SEND_TS_EVENT_H__  (preprocessor? i barely know her)
__TQS_ALGO_DBOG_ACTION_SEND_TS_EVENT_H__ = True

from TqsAlgoAction_Base import *  # noqa: F403 (it is fine)


class CTqsAlgoAction_SendTsEvent(CTqsAlgoAction_Base):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_eSendType: "eTS_EVENT_SEND_TYPE" = None

    self.m_byTriggerType: "BYTE" = None

    self.m_teid: "DWORD" = None

    self.m_vOrigin: "CNtlVector" = None

    self.m_fEffectRadius: "float" = None


# #endif
