# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ControlCondition.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ControlCondition.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_CONTROL_CONDITION__  (preprocessor? i barely know her)
__SERVER_CONTROL_CONDITION__ = True


from ControlStateComposite import *  # noqa: F403 (it is fine)


class CControlCondition(CControlStateComposite):

    # public:  (we are all consenting adults here)

    def __init__(self, controlStateID, lpszControlStateName): ...
    def __del__(self): ...






# #endif
