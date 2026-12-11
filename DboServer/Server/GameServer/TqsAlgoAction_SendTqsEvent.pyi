# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TqsAlgoAction_SendTqsEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TqsAlgoAction_SendTqsEvent.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __TQS_ALGO_DBOG_ACTION_SEND_TQS_EVENT_H__  (preprocessor? i barely know her)
__TQS_ALGO_DBOG_ACTION_SEND_TQS_EVENT_H__ = True

from TqsAlgoAction_Base import *  # noqa: F403 (it is fine)

from NtlObject.h_.._enum_eOBJTYPE__forward_declared_enum_without_underlying_type_is_an_MSVC_extension_ import *  # noqa: F403 (it is fine)

class CTqsAlgoAction_SendTqsEvent(CTqsAlgoAction_Base):

    # public:  (we are all consenting adults here)

    def __init__(self, pObject): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def AttachControlScriptNode(self, pControlScriptNode) -> "bool": ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...

    # private:  (we are all consenting adults here)

    self.m_eObjType: "eOBJTYPE" = None

    self.m_targetTblidx: "TBLIDX" = None

    self.m_eventID: "DWORD" = None


# #endif
