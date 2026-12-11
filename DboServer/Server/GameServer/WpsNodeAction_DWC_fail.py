# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsNodeAction_DWC_fail.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WpsNodeAction_DWC_fail.cpp` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WpsNodeAction_DWC_fail import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(WPS_NODE_ACTION_DWC_FAIL, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this
