# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_TimeCountdown.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_TimeCountdown.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_TIMECOUNTDOWN__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_TIMECOUNTDOWN__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CWPSNodeAction_TimeCountdown(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    # public:  (we are all consenting adults here)

    self.m_bCountdown: "bool" = None



# #endif
