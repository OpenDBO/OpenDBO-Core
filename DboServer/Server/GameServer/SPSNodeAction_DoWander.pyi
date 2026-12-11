# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_DoWander.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_DoWander.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SPSONODE_ACTION_DOWANDER__  (preprocessor? i barely know her)
__SERVER_SPSONODE_ACTION_DOWANDER__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)


class CSPSNodeAction_DoWander(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...




# #endif
