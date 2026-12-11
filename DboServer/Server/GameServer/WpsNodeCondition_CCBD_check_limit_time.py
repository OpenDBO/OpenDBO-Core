# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsNodeCondition_CCBD_check_limit_time.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WpsNodeCondition_CCBD_check_limit_time.cpp` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WpsNodeCondition_CCBD_check_limit_time import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeCondition(WPS_NODE_CONDITION_CCBD_CHECK_LIMIT_TIME, lpszName)


def __del__(self):
    pass  # TODO(snake): port the rest of this



def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()


    print("CWpsNodeAction_CCBD_check_limit_time: [%s] not exist \n", name)
    return False
