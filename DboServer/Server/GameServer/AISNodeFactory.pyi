# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AISNodeFactory.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AIS_NODEFACTORY__  (preprocessor? i barely know her)
__SERVER_AIS_NODEFACTORY__ = True


from ControlScriptNodeFactory import *  # noqa: F403 (it is fine)

class CAISNodeFactory(CControlScriptNodeFactory):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def CreateControlNodeAction(self, lpszNodeName) -> "CControlScriptNodeAction": ...
    def CreateControlNodeCondition(self, lpszNodeName) -> "CControlScriptNodeCondition": ...



# #endif
