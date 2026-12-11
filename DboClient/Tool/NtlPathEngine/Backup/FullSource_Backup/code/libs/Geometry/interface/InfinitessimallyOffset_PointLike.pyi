# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/InfinitessimallyOffset_PointLike.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/InfinitessimallyOffset_PointLike.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef INFINITESSIMALLY_OFFSET_POINTLIKE_HAS_BEEN_INCLUDED  (preprocessor? i barely know her)
INFINITESSIMALLY_OFFSET_POINTLIKE_HAS_BEEN_INCLUDED = True

from libs.Geometry.interface.iPointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)

# template <class tPointLike>  (duck typing has entered the chat)
class cInfinitessimallyOffset_PointLike(iPointLike):
    self._p: "tPointLike" = None
    self._offset: "tPoint" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass  # TODO(snake): port the rest of this
    def __init__(self, p, offset):
        _p(p),
    def _offset(self, offset):
        pass  # TODO(snake): port the rest of this

    def sideOfLine(self, line) -> "eSide":
        side = _p.sideOfLine(line)
        if side == SIDE_CENTRE:
            side = line.axis().side(_offset)
        return side
    def isEquivalentTo(self, p) -> "bool":
        return False

# #endif
