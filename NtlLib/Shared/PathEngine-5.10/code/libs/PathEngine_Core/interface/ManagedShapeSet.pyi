# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/interface/ManagedShapeSet.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/interface/ManagedShapeSet.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef MANAGED_OBSTACLE_SET_INCLUDED  (preprocessor? i barely know her)
MANAGED_OBSTACLE_SET_INCLUDED = True

from libs.PathEngine_Core.interface.LocalisedConvexShapeSet import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.ShapeCollisionPreprocess import *  # noqa: F403 (it is fine)
from platform_common.ThreadSafeHandleTarget import *  # noqa: F403 (it is fine)
from common.Handle import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

class cManagedShapeSet(bThreadSafeHandleTarget):
    self._shapeSet: "cLocalisedConvexShapeSet" = None
    list > _heldPreprocess
    list _ownedShapes
    list > _referencedShapeSets

    # public:  (we are all consenting adults here)

    def __init__(self, facesInMesh):
        def _shapeSet(self, facesInMesh):
            pass  # TODO(snake): port the rest of this
    def __del__(self): ...

    def clear(self) -> None: ...

    def push_back(self, scp) -> None: ...
    def push_back(self, shape) -> None: ...
    def push_back(self, set) -> None: ...

    def setCompleted(self) -> None: ...

    def refShapeSet(self) -> "cLocalisedConvexShapeSet": ...

# #endif
