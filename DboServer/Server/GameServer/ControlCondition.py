# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlCondition.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ControlCondition.cpp` (16 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ControlCondition import *  # noqa: F403 (it is fine)



def __init__(self, controlStateID, lpszControlStateName):
    super().__init__()  # was a C++ initializer list: CControlStateComposite(controlStateID, lpszControlStateName)
    if lpszControlStateName:
        print("CControlCondition %s \n", lpszControlStateName)

def __del__(self):
    pass  # TODO(snake): port the rest of this
