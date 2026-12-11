# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_ChangeObjectState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_ChangeObjectState.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_CHANGEOBJECTSTATE__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_CHANGEOBJECTSTATE__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CWPSNodeAction_ChangeObjectState(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    def GetParameterMap(self) -> "sPARAMETER_INFO": ...

    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...

    # private:  (we are all consenting adults here)

    def Init(self) -> None: ...

    # public:  (we are all consenting adults here)

    self.m_objectTblidx: "TBLIDX" = None

    self.m_mainState: "BYTE" = None

    self.m_subStateSet: "BYTE" = None

    self.m_subStateUnset: "BYTE" = None



# #endif
