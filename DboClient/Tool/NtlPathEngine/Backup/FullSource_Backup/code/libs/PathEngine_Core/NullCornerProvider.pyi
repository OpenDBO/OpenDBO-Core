# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/NullCornerProvider.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/NullCornerProvider.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2007
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef NULL_CORNER_PROVIDER_INCLUDED  (preprocessor? i barely know her)
NULL_CORNER_PROVIDER_INCLUDED = True

from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)

class cNullCornerProvider:
    # public:  (we are all consenting adults here)

    # interface to support the state space

    self.tSigned32: "static" = None
    def size(self):
        return 0
    def cornerFace(self, index) -> "tFace":
        invalid()
        return tMesh.endFace()
    self.tPoint: "static" = None
    def cornerPoint(self, index):
        invalid()
        return tPoint(0,0,0)
    self.tPoint: "static" = None
    def axisBefore(self, index):
        invalid()
        return tPoint(0,0,0)
    self.tPoint: "static" = None
    def axisAfter(self, index):
        invalid()
        return tPoint(0,0,0)

# #endif
