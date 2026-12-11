# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_If.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_If.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_IF__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_IF__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CWPSNodeAction_If(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_bOperationAND: "bool" = None

    self.m_bReverse: "bool" = None



# #endif
