# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/Content_Processing_3D_Demo/SceneObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/Content_Processing_3D_Demo/SceneObject.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

# #ifndef CONTENT_PROCESSING_3D_DEMO__SCENE_OBJECT_INCLUDED  (preprocessor? i barely know her)
CONTENT_PROCESSING_3D_DEMO__SCENE_OBJECT_INCLUDED = True

from common.STL.string import *  # noqa: F403 (it is fine)

iXMLOutputStream = object  # forward declaration (python: "what is a forward declaration")

class bSceneObject:
    # protected:  (we are all consenting adults here)

    self._name: "str" = None
    self._type: "str" = None
    self._rotation: "float" = None
    self._scale: "float" = None
    tSigned32 _translationX, _translationY, _translationZ

    @abstractmethod
    def invalidateCachedData(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self, attributes): ...

    def addAttributes(self, os) -> None: ...

    def addRotation(self, r) -> None: ...
    def addScale(self, toAdd, minClamp, maxClamp) -> None: ...
    def addTranslation(self, x, y, z, range) -> None: ...

# #endif
