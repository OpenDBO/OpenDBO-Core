# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/interface/LocalisedShapesLifetimeManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/interface/LocalisedShapesLifetimeManager.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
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

# #ifndef LOCALISED_SHAPES_LIFETIME_MANAGER_INCLUDED  (preprocessor? i barely know her)
LOCALISED_SHAPES_LIFETIME_MANAGER_INCLUDED = True

from libs.PathEngine_Core.interface.ShapeCollisionPreprocess import *  # noqa: F403 (it is fine)
from platform_common.ThreadSafeHandleTarget import *  # noqa: F403 (it is fine)
from common.Handle import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

class cLocalisedShapesLifetimeManager(bThreadSafeHandleTarget):
    list > _heldPreprocess
    list _ownedShapes
    list > _referencedSets

    # prevent copying and assignment
    def __init__(self, cLocalisedShapesLifetimeManager): ...
    self.operator = (const cLocalisedShapesLifetimeManager&)

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass  # TODO(snake): port the rest of this
    def __del__(self): ...

    def hold(self, scp) -> None: ...
    def hold(self, shape) -> None: ...
    def hold(self, set) -> None: ...

# #endif
