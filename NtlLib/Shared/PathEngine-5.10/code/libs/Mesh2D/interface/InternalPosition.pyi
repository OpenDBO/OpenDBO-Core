# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/interface/InternalPosition.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/interface/InternalPosition.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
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

# #ifndef INTERNAL_POSITION_INCLUDED  (preprocessor? i barely know her)
INTERNAL_POSITION_INCLUDED = True

from libs.Mesh2D.interface.tMesh_Iterators import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)

class cInternalPosition:
    # public:  (we are all consenting adults here)

    def __init__(self):
        pass  # TODO(snake): port the rest of this
    def __init__(self, f, p):
        def f(self, p):
            pass  # TODO(snake): port the rest of this
    #    cInternalPosition(tFace f); // used to construct as invalid

    def valid(self) -> "bool": ...
    def setInvalid(self) -> None: ...

    self.operator = =(const cInternalPosition& rhs) const
        return f == rhs.f and p == rhs.p
    bool operator!=(const cInternalPosition& rhs) const
        return f != rhs.f or p != rhs.p

    def cell(self) -> "tSigned32": ...

    self.f: "tFace" = None
    self.p: "tPoint" = None

# #endif
