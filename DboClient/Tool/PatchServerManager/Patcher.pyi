# -*- coding: utf-8 -*-
"""
DboClient/Tool/PatchServerManager/Patcher.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/PatchServerManager/Patcher.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
If this is slow, have you tried running it on a faster computer?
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
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def DoPatch(self, strFullPatchFileName, strDestPatchPath) -> "bool": ...

    # protected:  (we are all consenting adults here)
    def CallBack(self, Id, lpParm) -> "LPVOID CALLBACK": ...
