# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/PushPathAroundObstacles.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/PushPathAroundObstacles.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2003-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef PUSH_PATH_AROUND_INCLUDED  (preprocessor? i barely know her)
PUSH_PATH_AROUND_INCLUDED = True

from libs.Mesh2D.interface.tMesh_Iterators import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.SideEnum import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.utility import *  # noqa: F403 (it is fine)

#class cElementInFaceEntry;
# template <class T> class iMeshTranslator  (duck typing has entered the chat)
cLocalisedConvexShapeSet = object  # forward declaration (python: "what is a forward declaration")
cInternalPosition = object  # forward declaration (python: "what is a forward declaration")
cEdgeExpansion = object  # forward declaration (python: "what is a forward declaration")

class nPushPathAroundObstacles:  # namespace (namespaces are just classes if you squint)

    def pushPathAroundSmallConvex(edgeExpansion, nonSmallConvexExpansions, translatorToSmallConvex, smallConvexExpansions, dynamicExpansions, path, connectionIndices, pathResult, connectionIndicesResult) -> None: ...


# #endif
