# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_ExecAtOnce.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_ExecAtOnce.cpp` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeAction_ExecAtOnce import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(WPS_NODE_ACTION_EXEC_AT_ONCE, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this
