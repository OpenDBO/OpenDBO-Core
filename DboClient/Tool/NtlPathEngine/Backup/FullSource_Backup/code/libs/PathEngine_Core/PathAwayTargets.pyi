# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/PathAwayTargets.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/PathAwayTargets.h` (163 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2007
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from PointsOfVisibilityState import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh_Iterators import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)

cInternalPosition = object  # forward declaration (python: "what is a forward declaration")
cQueryContext = object  # forward declaration (python: "what is a forward declaration")
cLocalisedConvexShapeSet = object  # forward declaration (python: "what is a forward declaration")
cEdgeExpansion = object  # forward declaration (python: "what is a forward declaration")

class cPathAwayTargets:
    tPoint _bottomLeft, _topRight
    self._pointTargets: "list" = None
    self._boundCircuits: "tMeshCircuits" = None
    self._containedExternalFaces: "list" = None

    # public:  (we are all consenting adults here)

    class cInitParams:
        # friend class cPathAwayTargets  (python has no friends)

        self._qc: "cQueryContext" = None
        self._centre: "cInternalPosition" = None
        self._radius: "tSigned32" = None
        self._edgeExpansion: "cEdgeExpansion" = None
        self._expansions: "cLocalisedConvexShapeSet" = None

        # public:  (we are all consenting adults here)

        def __init__(self, qc, centre, radius, edgeExpansion, expansions):
            _qc(qc),
        _centre(centre),
        _radius(radius),
        _edgeExpansion(edgeExpansion),
        def _expansions(self, expansions):
            pass  # TODO(snake): port the rest of this

    def __init__(self, params): ...

    #cPathAwayTargets(
    #        cQueryContext& qc,
    #        const cInternalPosition& centre, tSigned32 radius,
    #        const cEdgeExpansion& edgeExpansion,
    #        const cLocalisedConvexShapeSet& expansions
    #        );

    def pointIsInside(self, p) -> "bool":
        if p.getX()<=_bottomLeft.getX():
            return False
        if p.getX()>=_topRight.getX():
            return False
        if p.getY()<=_bottomLeft.getY():
            return False
        if p.getY()>=_topRight.getY():
            return False
        return True
    def positionIsInside(self, p) -> "bool": ...

    tSigned32
    def getNumberOfTargets(self):
        return SizeL(_pointTargets) + 4
    tPoint
    def getTargetPoint(self, index, parent):
        assertD(pointIsInside(parent))
        if index < SizeL(_pointTargets):
            return _pointTargets[index]
        index -= SizeL(_pointTargets)
        match index:
            case _:
                invalid()
            case 0:
                return tPoint(parent.getX(), _topRight.getY(), WORLD_RANGE + 1)
            case 1:
                return tPoint(_topRight.getX(), parent.getY(), WORLD_RANGE + 1)
            case 2:
                return tPoint(parent.getX(), _bottomLeft.getY(), WORLD_RANGE + 1)
            case 3:
                return tPoint(_bottomLeft.getX(), parent.getY(), WORLD_RANGE + 1)
    tUnsigned32
    def minimumCostToGoal(self, p):
        result = p.getX()-_bottomLeft.getX()
        candidate: "tUnsigned32" = None
        candidate=_topRight.getX()-p.getX()
        if candidate<result:
            result=candidate
        candidate=p.getY()-_bottomLeft.getY()
        if candidate<result:
            result=candidate
        candidate=_topRight.getY()-p.getY()
        if candidate<result:
            result=candidate
        return result

    # following just for new graph setup

    cInternalPosition
    def getTargetPosition(self, index, parent): ...

    bool
    def nonTargetStateIsDisabled(self, state, stateIsCorner, p):
        if (stateIsCorner or state.approachEndPointZone() == EPZ_ARRIVING) and not pointIsInside(p):
            return True
        return False
    bool
    def nonTargetStateIsGoal(self, p):
        return not pointIsInside(p)
    self.bool: "static" = None
    def stateCanPotentiallyConnectToTarget(self, state):
        return True
    self.bool: "static" = None
    def hasDynamicTargets(self):
        return True
