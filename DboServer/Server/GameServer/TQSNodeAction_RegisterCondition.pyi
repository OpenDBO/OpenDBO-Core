# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeAction_RegisterCondition.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeAction_RegisterCondition.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSONODE_ACTION_REGISTERCONDITION__  (preprocessor? i barely know her)
__SERVER_TQSONODE_ACTION_REGISTERCONDITION__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CTQSNodeAction_RegisterCondition(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)

    def __init__(self, lpszName): ...
    def __del__(self): ...




# #endif
