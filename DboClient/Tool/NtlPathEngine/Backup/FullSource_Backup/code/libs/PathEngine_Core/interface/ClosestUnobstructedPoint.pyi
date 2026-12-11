# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/ClosestUnobstructedPoint.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/ClosestUnobstructedPoint.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

# #ifndef CLOSEST_UNOBSTRUCTED_POINT_INCLUDED  (preprocessor? i barely know her)
CLOSEST_UNOBSTRUCTED_POINT_INCLUDED = True

from libs.Geometry.interface.tIntersection_Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

#class cElementInFaceEntry;
cLocalisedConvexShapeSet = object  # forward declaration (python: "what is a forward declaration")
cCompoundContextCollisionPreprocess = object  # forward declaration (python: "what is a forward declaration")
cFlagVector = object  # forward declaration (python: "what is a forward declaration")
# template <class T> class iMeshTranslator  (duck typing has entered the chat)
cMeshCut = object  # forward declaration (python: "what is a forward declaration")
cQueryContext = object  # forward declaration (python: "what is a forward declaration")
cEdgeExpansion = object  # forward declaration (python: "what is a forward declaration")

class nClosestUnobstructedPoint:  # namespace (namespaces are just classes if you squint)

    cInternalPosition
    find(cQueryContext& qc, const cInternalPosition& centre, tSigned32 radius, const cEdgeExpansion& edgeExpansion, const cLocalisedConvexShapeSet& staticExpansions, const cCompoundContextCollisionPreprocess* dynamicExpansions )

    cInternalPosition
    find_Reference(cQueryContext& qc, const cInternalPosition& centre, tSigned32 radius, const cEdgeExpansion& edgeExpansion, const cLocalisedConvexShapeSet& staticExpansions, const cCompoundContextCollisionPreprocess* dynamicExpansions )

    def checkResultAgainstReference(centre, reference, result) -> None: ...


# #endif
