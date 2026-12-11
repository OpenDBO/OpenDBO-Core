# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AISNodeState.h` (27 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AISONODE_STATE__  (preprocessor? i barely know her)
__SERVER_AISONODE_STATE__ = True


from ControlScriptNodeAction import *  # noqa: F403 (it is fine)

class CAISNodeState(CControlScriptNodeAction):

    # public:  (we are all consenting adults here)
    def __init__(self, nStateId=0, lpszStateName=None): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def GetStateID(self) -> "int":
        return m_nStateId

    # private:  (we are all consenting adults here)

    self.m_nStateId: "int" = None



# #endif
