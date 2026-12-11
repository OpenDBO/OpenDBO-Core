# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/CombinedStaticCircuits.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/CombinedStaticCircuits.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

# #ifndef COMBINED_STATIC_CIRCUITS_INCLUDED  (preprocessor? i barely know her)
COMBINED_STATIC_CIRCUITS_INCLUDED = True

from ElementInFaceLookup_Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut_Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh_Header import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

# template <class T> class cMeshWithTrackedTransform  (duck typing has entered the chat)
cCircuitElement = object  # forward declaration (python: "what is a forward declaration")
cQueryContext = object  # forward declaration (python: "what is a forward declaration")
iXMLInputStream = object  # forward declaration (python: "what is a forward declaration")
iXMLOutputStream = object  # forward declaration (python: "what is a forward declaration")
cLocalisedConvexShapeSet = object  # forward declaration (python: "what is a forward declaration")

class cCombinedStaticCircuits:
    self._circuits: "cHandle<tMeshCircuits>" = None
    self._circuitsElementCount: "tSigned32" = None
    #    std::vector<std::vector<cElementInFaceEntry> >* _circuitsLookup;

    self._circuitCombinationPartitioned: "cMeshWithTrackedTransform<tMesh>" = None

    list _cornerLookupByIndex
    list > _cornerLookup

    def constructorCommon(self, qc) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self, qc, edgeExpansion, staticExpansions, keepPartitioned, justGeneratePartitioned): ...

    def __init__(self, is, qc): ...

    def __del__(self): ...

    def save(self, os) -> None: ...

    def elementCount(self) -> "tSigned32": ...

    #    const std::vector<std::vector<cElementInFaceEntry> >& refLookup() const;
    # currently used for testing purposes only
    def buildAndTakeCircuitsLookup(self, qc) -> "list >": ...

    def numberOfCornerElements(self) -> "tSigned32": ...
    def refCornerElement(self, index) -> "cCircuitElement": ...
    def refCornerLookup(self) -> "list >":
        return _cornerLookup
    def refCircuitCombinationPartitioned(self) -> "cMeshWithTrackedTransform<tMesh>":
        assertD(_circuitCombinationPartitioned)
        return *_circuitCombinationPartitioned
    # circuit handles cannot be safely used by multiple threads
    def getCircuits_NotThreadSafe(self) -> "cHandle<tMeshCircuits>":
        return _circuits


# #endif
