# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlScriptNodeFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ControlScriptNodeFactory.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CONTROLSCRIPT_NODEFACTORY__  (preprocessor? i barely know her)
__SERVER_CONTROLSCRIPT_NODEFACTORY__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)
from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)


class CControlScriptNodeFactory:

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    @abstractmethod
    def CreateControlNodeAction(self, lpszNodeName) -> "CControlScriptNodeAction": ...
    @abstractmethod
    def CreateControlNodeCondition(self, lpszNodeName) -> "CControlScriptNodeCondition": ...




# #endif
