# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeAction_PointMove.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AISNodeAction_PointMove.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AISONODE_ACTION_POINTMOVE__  (preprocessor? i barely know her)
__SERVER_AISONODE_ACTION_POINTMOVE__ = True


from SPSNodeAction_PointMove import *  # noqa: F403 (it is fine)

class CAISNodeAction_PointMove(CSPSNodeAction_PointMove):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...





# #endif
