# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlStateFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ControlStateFactory.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CONTROLSTATE_FACTORY__  (preprocessor? i barely know her)
__SERVER_CONTROLSTATE_FACTORY__ = True


from ControlStateEx import *  # noqa: F403 (it is fine)

class CControlStateFactory:

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)

    def CreateScriptControlState(self, controlStateID) -> "CControlState":
        return None

    def CreateNodeControlState(self, controlStateID, controlstate) -> "CControlState":
        return None

    def CanCreateControlState(self, controlStateID) -> "bool":
        return False

    def CanCreateControlStateLoopCountCheck(self, dwScriptNodeIndex, rdwLoopCount) -> "bool":
        return True



# #endif
