# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ConditionState_CantBeTargetted.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ConditionState_CantBeTargetted.cpp` (13 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ConditionState_CantBeTargetted import *  # noqa: F403 (it is fine)

def __init__(self, pParent):
    super().__init__()  # was a C++ initializer list: CConditionState(CHARCOND_CANT_BE_TARGETTED, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this
