# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/MeshPair/Mesh3DCorners.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/MeshPair/Mesh3DCorners.cpp` (170 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.Mesh3DCorners import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.Mesh import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_Common import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from libs.MeshPair.interface.TranslationToOverlapped import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.CornerProvider import *  # noqa: F403 (it is fine)
from common.TemplateMesh.MeshElement import *  # noqa: F403 (it is fine)


# template <class tEdgePredicate> void  (duck typing has entered the chat)
def AddCorners(mesh3D, translation, predicate, addTo):
    v = mesh3D.beginVertex()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        assertD(not tMesh_3D.lastEdge(v).valid())  # mesh must be fully connected
        e1 = tMesh_3D.firstEdge(v)
        if VertexIsExternal(e1):
            continue
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if not predicate(e1):
                continue
            axis1 = GetEdgeAxis(e1)
            e2 = e1.prev()
            #            while(!predicate.faceAbortsCorner(e2.face()) && !predicate(e2) && axis1.side(GetEdgeAxis(e2)) == SIDE_LEFT)
            while not predicate(e2) and axis1.side(GetEdgeAxis(e2)) == SIDE_LEFT:
                e2 = e2.twin().prev()
            #            if(predicate.faceAbortsCorner(e2.face()))
            #            {
            #                continue;
            #            }
            if not predicate(e2):
                # concave corner
                continue
            if axis1.side(GetEdgeAxis(e2)) != SIDE_LEFT:
                continue
            # convex corner
            cMeshElement<tMesh_3D> el3D(v)
            p = GetVertexPoint(v)
            f3D = TranslateToOwned_SI<tMesh_3D>(el3D, p)
            f = translation.translate(f3D, p)
            addTo.push_back(f, p, GetEdgeAxis(e2), GetEdgeAxis(e1))
        while e1.toNextAroundVertex():
            pass  # TODO(snake): port the rest of this
        while (v += 1).valid():
            pass  # TODO(snake): port the rest of this

        #class cHardCornersPredicate
        #{
        #    const std::vector<tSigned32>& _surfaceTypes;
        #    const std::vector<float>& _costs;
        #
        #public:
        #
        #    cHardCornersPredicate(
        #            const std::vector<tSigned32>& surfaceTypes,
        #            const std::vector<float>& costs) :
        #     _surfaceTypes(surfaceTypes),
        #     _costs(costs)
        #    {
        #    }
        #
        #    bool operator()(tEdge_3D e)
        #    {
        #        return _costs[_surfaceTypes[e.face().index()]] == -1.f
        #         && _costs[_surfaceTypes[e.twin().face().index()]] != -1.f;
        #    }
        #    bool faceAbortsCorner(tFace_3D f)
        #    {
        #        return false;
        #    }
        #};
        #
        #void
        #AddMesh3DHardCorners(
        #        tMesh_3D& mesh3D,
        #        const cTranslationToOverlapped& translation,
        #        const std::vector<tSigned32>& surfaceTypes,
        #        const std::vector<float>& costs,
        #        cCornerProvider& addTo)
        #{
        #    cHardCornersPredicate predicate(surfaceTypes, costs);
        #    AddCorners(mesh3D, translation, predicate, addTo);
        #}

        class cSoftCornersPredicate:
            self._surfaceTypes: "list" = None
            self._costs: "list" = None
            self._costDirections: "list" = None

            # public:  (we are all consenting adults here)

            def __init__(self, surfaceTypes, costs, costDirections):
                _surfaceTypes(surfaceTypes),
            _costs(costs),
            def _costDirections(self, costDirections):
                pass  # TODO(snake): port the rest of this

            def __operator___(self, e) -> "bool":
                t = _surfaceTypes[e.face().index()]
                tTwin = _surfaceTypes[e.twin().face().index()]
                if _costs[t] == -1. and _costs[tTwin] != -1.:
                    return True
                if _costs[t] != -1. and _costs[tTwin] != -1. and _costs[t] > _costs[tTwin]:
                    return True
                #... optimise - look at working out a more specific test for direction boundaries
                if _costs[t] != 0. and _costDirections[t] != _costDirections[tTwin]:
                    return True
                return False
            #    bool faceAbortsCorner(tFace_3D f)
            #    {
            #        return _costs[_surfaceTypes[f.index()]] == -1.f;
            #    }

void
def AddMesh3DSoftCorners(mesh3D, translation, surfaceTypes, costs, costDirections, addTo):
    cSoftCornersPredicate predicate(surfaceTypes, costs, costDirections)
    AddCorners(mesh3D, translation, predicate, addTo)
