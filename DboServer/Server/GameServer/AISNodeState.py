# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeState.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/AISNodeState.cpp` (14 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from AISNodeState import *  # noqa: F403 (it is fine)



def __init__(self, nStateId, lpszStateName):
    super().__init__()  # was a C++ initializer list: m_nStateId(nStateId), CControlScriptNodeAction(AIS_NODE_STATE, lpszStateName)

def __del__(self):
    pass  # TODO(snake): port the rest of this
