# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_DirectPlay.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_DirectPlay.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SPSONODE_ACTION_DIRECTPLAY__  (preprocessor? i barely know her)
__SERVER_SPSONODE_ACTION_DIRECTPLAY__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CSPSNodeAction_DirectPlay(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO":
        return None

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    def AddParam(self, pNode) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_directionTblidx: "TBLIDX" = None

    self.m_dwPlayTime: "DWORD" = None

    self.m_eEventType: "eSPS_EVENT_TYPE" = None

    self.m_eventID: "DWORD" = None



# #endif
