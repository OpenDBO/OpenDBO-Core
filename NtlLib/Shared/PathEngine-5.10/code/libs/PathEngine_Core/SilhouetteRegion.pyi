# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/SilhouetteRegion.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/SilhouetteRegion.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef SILHOUETTE_REGION_INCLUDED  (preprocessor? i barely know her)
SILHOUETTE_REGION_INCLUDED = True

from SilhouetteZone import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh_Header import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.utility import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)

cCircuitElement = object  # forward declaration (python: "what is a forward declaration")
cMeshCut = object  # forward declaration (python: "what is a forward declaration")
cElementInFaceEntry = object  # forward declaration (python: "what is a forward declaration")
cCornerInFaceEntry = object  # forward declaration (python: "what is a forward declaration")
cFlagVector = object  # forward declaration (python: "what is a forward declaration")
cInternalPosition = object  # forward declaration (python: "what is a forward declaration")

class nSilhouetteRegion:  # namespace (namespaces are just classes if you squint)

    tTarget = std.pair<eSilhouetteZone, const cCircuitElement>
    tTargetList = list
    tIndexedTarget = std.pair<eSilhouetteZone, tSigned32>
    tIndexedTargetList = list

    void
    build(const list >& lookup, cFlagVector& elementReferencedFlags, const list >& cornerLookup, const cCircuitElement& corner, eSilhouetteZone zone, cFlagVector& facesReferenced, cMeshCut& result )

    void
    build_Unanchored(const list >& lookup, cFlagVector& elementReferencedFlags, const list >& cornerLookup, const cInternalPosition& corner, const tPoint& axisBefore, const tPoint& axisAfter, eSilhouetteZone zone, cFlagVector& facesReferenced, cMeshCut& result )

    void
    build_360(const list >& lookup, cFlagVector& elementReferencedFlags, const list >& cornerLookup, const cInternalPosition& centre, cFlagVector& facesReferenced, cMeshCut& result )


# #endif
