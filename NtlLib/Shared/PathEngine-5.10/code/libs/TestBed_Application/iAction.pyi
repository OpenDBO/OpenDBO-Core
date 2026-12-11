# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Application/iAction.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Application/iAction.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

class cActionContext:
    # public:  (we are all consenting adults here)

    self._blendingOn: "bool" = None
    self._renderBlended: "bool" = None

    def __init__(self):
        _blendingOn = False
        _renderBlended = False

class iAction:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    @abstractmethod
    def perform(self, context) -> None: ...
    def isRenderGeometry(self) -> "bool":
        return False
