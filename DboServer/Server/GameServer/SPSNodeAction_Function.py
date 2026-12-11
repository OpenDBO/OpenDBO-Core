# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeAction_Function.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeAction_Function.cpp` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from SPSNodeAction_Function import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(SPS_NODE_ACTION_FUNCTION, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this
