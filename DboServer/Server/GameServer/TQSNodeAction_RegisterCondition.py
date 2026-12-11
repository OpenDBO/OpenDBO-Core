# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeAction_RegisterCondition.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeAction_RegisterCondition.cpp` (14 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from TQSNodeAction_RegisterCondition import *  # noqa: F403 (it is fine)



def __init__(self, lpszName):
    super().__init__()  # was a C++ initializer list: CControlScriptNodeAction(TQS_NODE_ACTION_REGISTER_CONDITION, lpszName)

def __del__(self):
    pass  # TODO(snake): port the rest of this
