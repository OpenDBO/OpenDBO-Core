# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WpsNodeCondition_CCBD_check_run_state.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/WpsNodeCondition_CCBD_check_run_state.cpp` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from WpsNodeCondition_CCBD_check_run_state import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)


def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeCondition(WPS_NODE_CONDITION_CCBD_CHECK_RUN_STATE, lpszName)


def __del__(self):
    pass  # TODO(snake): port the rest of this



def AddParam(self, pNode) -> "bool":
    name = pNode.GetName()


    print("CWpsNodeCondition_CCBD_check_run_state: [%s] not exist \n", name)
    return False
