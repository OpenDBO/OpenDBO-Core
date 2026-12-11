# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Geometry/interface/SIOffset_PointLike.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Geometry/interface/SIOffset_PointLike.h` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef SIOFFSET_POINTLIKE_HAS_BEEN_INCLUDED  (preprocessor? i barely know her)
SIOFFSET_POINTLIKE_HAS_BEEN_INCLUDED = True

from libs.Geometry.interface.iPointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.StandardIotas import *  # noqa: F403 (it is fine)

# template <class tPointLike>  (duck typing has entered the chat)
class cSIOffset_PointLike(iPointLike):
    self._p: "tPointLike" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass  # TODO(snake): port the rest of this
    # NOTE: a reference of p is taken so p must remain valid over the lifetime of constructed object
    def __init__(self, p):
        def _p(self, p):
            pass  # TODO(snake): port the rest of this

    def sideOfLine(self, line) -> "eSide":
        side = _p.sideOfLine(line)
        if side == SIDE_CENTRE:
            side = SideOfLine_SI(line)
        return side
    def isEquivalentTo(self, p) -> "bool":
        return False

# template <class tPointLike>  (duck typing has entered the chat)
class cReverseSIOffset_PointLike(iPointLike):
    self._p: "tPointLike" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass  # TODO(snake): port the rest of this
    # NOTE: a reference of p is taken so p must remain valid over the lifetime of constructed object
    def __init__(self, p):
        def _p(self, p):
            pass  # TODO(snake): port the rest of this

    def sideOfLine(self, line) -> "eSide":
        side = _p.sideOfLine(line)
        if side == SIDE_CENTRE:
            side = OtherSide(SideOfLine_SI(line))
        return side
    def isEquivalentTo(self, p) -> "bool":
        return False

# #endif
