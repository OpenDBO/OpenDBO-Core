# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeAction_Say.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AISNodeAction_Say.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AISONODE_ACTION_SAY__  (preprocessor? i barely know her)
__SERVER_AISONODE_ACTION_SAY__ = True


from SPSNodeAction_Say import *  # noqa: F403 (it is fine)

class CAISNodeAction_Say(CSPSNodeAction_Say):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszName): ...
    def __del__(self): ...





# #endif
