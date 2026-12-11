# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/SPSNodeFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/SPSNodeFactory.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_SPS_NODEFACTORY__  (preprocessor? i barely know her)
__SERVER_SPS_NODEFACTORY__ = True


from ControlScriptNodeFactory import *  # noqa: F403 (it is fine)

class CSPSNodeFactory(CControlScriptNodeFactory):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def CreateControlNodeAction(self, lpszNodeName) -> "CControlScriptNodeAction": ...
    def CreateControlNodeCondition(self, lpszNodeName) -> "CControlScriptNodeCondition": ...



# #endif
