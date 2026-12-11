# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_Default.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_Default.cpp` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeAction_Default import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(WPS_NODE_ACTION_DEFAULT, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this
