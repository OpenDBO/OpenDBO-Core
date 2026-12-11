# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsNodeAction_DWC_leave.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WpsNodeAction_DWC_leave.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_DWC_LEAVE__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_DWC_LEAVE__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CWpsNodeAction_DWC_leave(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def CheckParameter(self) -> "bool":
        return True



# #endif
