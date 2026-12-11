# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/SourceDataLookup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/SourceDataLookup.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
TODO: rewrite in Rust (phase 2).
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

# #ifndef CONTENT_PROCESSING_3D__SOURCE_DATA_LOOKUP_INCLUDED  (preprocessor? i barely know her)
CONTENT_PROCESSING_3D__SOURCE_DATA_LOOKUP_INCLUDED = True

from iFacesCanBeCombinedCallback import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

iFaceVertexMesh = object  # forward declaration (python: "what is a forward declaration")
iSolidObjects = object  # forward declaration (python: "what is a forward declaration")

class cSourceDataLookup(iFacesCanBeCombinedCallback):
    const iFaceVertexMesh *const * _meshObjectPointers
    self._solidObjects: "iSolidObjects" = None
    self._meshAndFaceLookup: "list" = None

    # public:  (we are all consenting adults here)

    # interface object pointers must remain valid for the lifetime of this object
    # meshAndFaceLookup will be swapped in
    def __init__(self, meshObjectPointers, solidObjects, meshAndFaceLookup): ...

    def faceAttribute(self, operandIndex, attribute) -> "tSigned32": ...
    def faceAttributesMatch(self, operandIndex1, operandIndex2) -> "bool": ...

    # interface for iFacesCanBeCombinedCallback

    def __operator___(self, f1, f2) -> "bool": ...

# #endif
