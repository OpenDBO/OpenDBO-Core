# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeFactory.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPS_NODEFACTORY__  (preprocessor? i barely know her)
__SERVER_WPS_NODEFACTORY__ = True


from ControlScriptNodeFactory import *  # noqa: F403 (it is fine)


class CWPSNodeFactory(CControlScriptNodeFactory):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    # public:  (we are all consenting adults here)

    def CreateControlNodeAction(self, lpszNodeName) -> "CControlScriptNodeAction": ...
    def CreateControlNodeCondition(self, lpszNodeName) -> "CControlScriptNodeCondition": ...



# #endif
