# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeAction_WpsFail.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeAction_WpsFail.cpp` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WPSNodeAction_WpsFail import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(WPS_NODE_ACTION_WPS_FAIL, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this
