# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlScriptNodeParam_String.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ControlScriptNodeParam_String.cpp` (14 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ControlScriptNodeParam_String import *  # noqa: F403 (it is fine)


def __init__(self, lpszName, lpszValue):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeParam(lpszName)
    m_strValue.operator=(lpszValue)

def __del__(self):
    pass  # TODO(snake): port the rest of this
