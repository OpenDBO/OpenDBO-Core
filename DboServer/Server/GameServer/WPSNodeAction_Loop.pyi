# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_Loop.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_Loop.h` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPSNODE_ACTION_LOOP__  (preprocessor? i barely know her)
__SERVER_WPSNODE_ACTION_LOOP__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CWPSNodeAction_Loop(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...



# #endif
