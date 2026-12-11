# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeAction_SetCharCondition.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AISNodeAction_SetCharCondition.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AISONODE_ACTION_SETCHARCONDITION__  (preprocessor? i barely know her)
__SERVER_AISONODE_ACTION_SETCHARCONDITION__ = True


from SPSNodeAction_SetCharCondition import *  # noqa: F403 (it is fine)

class CAISNodeAction_SetCharCondition(CSPSNodeAction_SetCharCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...





# #endif
