# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/Template_PointLike.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Geometry/interface/Template_PointLike.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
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

# #ifndef TEMPLATE_POINTLIKE_HAS_BEEN_INCLUDED  (preprocessor? i barely know her)
TEMPLATE_POINTLIKE_HAS_BEEN_INCLUDED = True

from libs.Geometry.interface.iPointLike import *  # noqa: F403 (it is fine)

# template <class tPointLike>  (duck typing has entered the chat)
class cTemplate_PointLike(iPointLike):
    self._p: "tPointLike" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass  # TODO(snake): port the rest of this
    # NOTE: a reference of p is taken so p must remain valid over the lifetime of constructed object
    def __init__(self, p):
        def _p(self, p):
            pass  # TODO(snake): port the rest of this

    def sideOfLine(self, line) -> "eSide":
        return _p.sideOfLine(line)
    def isEquivalentTo(self, p) -> "bool":
        return _p.isEquivalentTo(p)

# #endif
