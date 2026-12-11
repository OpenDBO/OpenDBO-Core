# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlScriptNodeParam_Number.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ControlScriptNodeParam_Number.cpp` (15 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_Number import *  # noqa: F403 (it is fine)


def __init__(self, lpszName, number):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeParam(lpszName)
    m_value = number

def __del__(self):
    pass  # TODO(snake): port the rest of this
