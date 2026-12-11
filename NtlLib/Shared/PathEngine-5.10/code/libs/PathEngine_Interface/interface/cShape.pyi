# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Interface/interface/cShape.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Interface/interface/cShape.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef C_SHAPE_INCLUDED  (preprocessor? i barely know her)
C_SHAPE_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.ConvexPoly import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from common.Containers.ReplacementList import *  # noqa: F403 (it is fine)
from platform_common.ThreadSafeHandleTarget import *  # noqa: F403 (it is fine)

iAPIObjectWrapper = object  # forward declaration (python: "what is a forward declaration")

class cShape(iShape, bThreadSafeHandleTarget):
    self._shape: "cConvexPoly" = None
    cList_NoSize<cShape*>.iterator _heldNode
    self._preprocessIndex: "tSigned32" = None

    # public:  (we are all consenting adults here)

    self._wrapper: "iAPIObjectWrapper" = None

    def __init__(self, cs, heldNode): ...
    def __del__(self): ...

    # iShape

    def destroy(self) -> None: ...
    def size(self) -> "tSigned32": ...
    def vertex(self, index, x, y) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        .operator delete(p)

    #====================

    def declareWillBePreprocessed(self) -> None: ...
    def getPreprocessIndex(self) -> "tSigned32":
        return _preprocessIndex

    def refCS(self) -> "cConvexPoly":
        return _shape

def FromI(ptr) -> "cShape":
    return cShape(ptr)

# #endif
