# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ConnectNewCuts.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ConnectNewCuts.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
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

# #ifndef CONNECT_NEW_CUTS_INCLUDED  (preprocessor? i barely know her)
CONNECT_NEW_CUTS_INCLUDED = True

from libs.Mesh2D.interface.tMesh_Iterators import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut_Header import *  # noqa: F403 (it is fine)

cElementInFaceEntry = object  # forward declaration (python: "what is a forward declaration")
cCutRegistry = object  # forward declaration (python: "what is a forward declaration")
cLocalisedConvexShape = object  # forward declaration (python: "what is a forward declaration")
cFlagVector = object  # forward declaration (python: "what is a forward declaration")

def SortOutSelfCrossings(cuts) -> None: ...

def ConnectExternalEdgeExpansion(registry, toAdd) -> None: ...
#void ConnectBaseCircuitExpansion(cCutRegistry& registry, tMeshCutSequence& toAdd, cFlagVector& faceFlagsBuffer);
def ConnectBaseObstacleExpansion(registry, toAdd, lcs, faceFlagsBuffer) -> None: ...

# for debugging
def CheckNoSelfIntersections(registry) -> None: ...
def CheckNoSelfIntersections(facesInMesh, edgesInMesh, cuts) -> None: ...


# #endif
