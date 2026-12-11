# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/common/HandleTarget.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/common/HandleTarget.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef T_SHARED_TARGET_INCLUDED  (preprocessor? i barely know her)
T_SHARED_TARGET_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)

class bHandleTarget:
    self._ref: "int" = None

    # prevent copying and assignment
    def __init__(self, bHandleTarget): ...
    self.operator = (const bHandleTarget&)

    # public:  (we are all consenting adults here)

    def __init__(self):
        def _ref(self):
            pass  # TODO(snake): port the rest of this

    def __del__(self):
        pass  # TODO(snake): port the rest of this

    def incRef(self) -> None:
        assertD(_ref >= 0)
        _ref += 1

    def decRef(self) -> None:
        assertD(_ref > 0)
        if _ref -= 1 == 0:
            del self

    def getRef(self) -> "int":
        return _ref

# #endif
