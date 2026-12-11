# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/interface/ShapePathfindPreprocess.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/interface/ShapePathfindPreprocess.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Performance: yes.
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

from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from platform_common.ThreadSafeHandleTarget import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cCollisionPreprocess = object  # forward declaration (python: "what is a forward declaration")
cPathfindPreprocess = object  # forward declaration (python: "what is a forward declaration")
cShapeCollisionPreprocess = object  # forward declaration (python: "what is a forward declaration")

class cShapePathfindPreprocess(bThreadSafeHandleTarget):
    self._preprocessedPosition: "cInternalPosition" = None
    self._smallConvexOverlapped: "list" = None

    # public:  (we are all consenting adults here)

    def isValidFor(self, baseShapePosition) -> "bool": ...

    def initOrReinit(self, baseShapePosition, pp, scp) -> None: ...

    def refSmallConvexOverlapped(self) -> "list":
        return _smallConvexOverlapped
