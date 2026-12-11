# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsNodeAction_CCBD_exec_pattern.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WpsNodeAction_CCBD_exec_pattern.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_CCBD_EXEC_PATTERN__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_CCBD_EXEC_PATTERN__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CWpsNodeAction_CCBD_exec_pattern(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...

    def CheckParameter(self) -> "bool": ...


    # public:  (we are all consenting adults here)

    def AddParam(self, pNode) -> "bool": ...


    # public:  (we are all consenting adults here)

    self.m_strPatternList: "str" = None

    self.m_vecPatterns: "list" = None



# #endif
