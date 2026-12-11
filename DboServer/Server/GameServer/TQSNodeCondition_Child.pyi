# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeCondition_Child.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeCondition_Child.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSONODE_CONDITION_CHILD__  (preprocessor? i barely know her)
__SERVER_TQSONODE_CONDITION_CHILD__ = True


from ControlScriptNodeCondition import *  # noqa: F403 (it is fine)


class CTQSNodeCondition_Child(CControlScriptNodeCondition):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...




# #endif
