# -*- coding: utf-8 -*-
"""
DboClient/Tool/SimplePatcher/Patcher.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/SimplePatcher/Patcher.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: Patcher.h
# Author		:
# Copyright	: (주)NTL
# Date			:
# Abstract		:
#
# Desc         :
#


# pragma once: Python only imports a module once, so this is now a feature


from patchwin import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CPatcher
#
#////////////////////////////////////////////////////////////////////////


class CPatcher:
    # public:  (we are all consenting adults here)
    self.s_bCancelPatch: "bool" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def DoPatch(self, strDestPatchPath, strCurFullPatchFileName) -> "bool": ...

    def CallBack(self, Id, lpParm) -> "LPVOID CALLBACK": ...
