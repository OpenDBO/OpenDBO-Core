# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/RepresentedRegionOverlaps.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/RepresentedRegionOverlaps.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef REPRESENTED_REGION_OVERLAPS_INCLUDED  (preprocessor? i barely know her)
REPRESENTED_REGION_OVERLAPS_INCLUDED = True

from libs.ParseXML.interface.iXMLHandler import *  # noqa: F403 (it is fine)
from common.Containers.CollapsedVectorVector import *  # noqa: F403 (it is fine)

iXMLOutputStream = object  # forward declaration (python: "what is a forward declaration")

class cRepresentedRegionOverlaps:
    # friend class cRepresentedRegionOverlapsLoader  (python has no friends)
    self._overlaps: "cCollapsedVectorVector<tSigned32>" = None

    def __init__(self):
        pass  # TODO(snake): port the rest of this

    # public:  (we are all consenting adults here)

    def __init__(self, subsetsLookup, subsetIndex): ...

    def save(self, os) -> None: ...

    def lookupOverlappedFace(self, sourceFaceIndex, targetRegion) -> "tSigned32":
        assertD(sourceFaceIndex >= 0 and sourceFaceIndex < _overlaps.size())
        const tSigned32 *const subVector = _overlaps[sourceFaceIndex]
        while True:  # was: for(tSigned32 i = 0; i != _overlaps.subVectorSize(sourceFaceIndex); i += 2)  TODO(snake): figure out what this loop does
            if subVector[i] == targetRegion:
                return subVector[i + 1]
        invalid()
        return -1

class cRepresentedRegionOverlapsLoader(iXMLHandler):
    self._result: "cRepresentedRegionOverlaps" = None
    self._loadedSize: "tSigned32" = None
    self._currentFace: "tSigned32" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def takeResult(self) -> "cRepresentedRegionOverlaps": ...

    # interface for iXMLHandler

    def init(self, attr) -> None: ...
    def element(self, el, attributes) -> "iXMLHandler": ...

# #endif
