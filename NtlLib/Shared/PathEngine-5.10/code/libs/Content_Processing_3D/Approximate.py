# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/Approximate.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/Approximate.cpp` (843 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from Approximate import *  # noqa: F403 (it is fine)
from tMesh_Dynamic import *  # noqa: F403 (it is fine)
from BSPVertices import *  # noqa: F403 (it is fine)
from ProcessVerticalFaces import *  # noqa: F403 (it is fine)
from DynamicPoint2 import *  # noqa: F403 (it is fine)
from Plane.h_.._required_just_for_identifying_vertical_faces import *  # noqa: F403 (it is fine)
from ValidateFaceDynamic import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from common.TemplateMesh.Helper import *  # noqa: F403 (it is fine)
##include "common/TemplateMesh/ValidateMeshConnections.h"

tMesh = tMesh_Dynamic
tFace = tFace_Dynamic
tEdge = tEdge_Dynamic
tVertex = tVertex_Dynamic

class eComponent(IntEnum):
    COMPONENT_X = auto()
    COMPONENT_Y = auto()

static const cDynamicFraction&
def RefComponent(vertices, e, component):
    if component == COMPONENT_X:
        return e.vertex().dynamicPoint(vertices).x()
    return e.vertex().dynamicPoint(vertices).y()

static const cDynamicFraction&
def RefOtherComponent(vertices, e, component):
    if component == COMPONENT_Y:
        return e.vertex().dynamicPoint(vertices).x()
    return e.vertex().dynamicPoint(vertices).y()

# #ifdef ASSERTIONS_ON  (preprocessor? i barely know her)
bool: "static" = None
def MeshHasNoSharedEdgePairs(mesh):
    i: "tSigned32" = None
    for i in range(0, mesh.edgeSize()):
        e = mesh.edgeAt(i)
        if e.entryIsDead():
            continue
        if e.twin().valid() and e.next().twin().valid() and e.twin().face() == e.next().twin().face():
            return False
    return True
bool: "static" = None
def MeshHasComponentAlignedDownwardFace(vertices, mesh, component):
    i: "tSigned32" = None
    for i in range(0, mesh.faceSize()):
        f = mesh.faceAt(i)
        if f.entryIsDead():
            continue
        e = tMesh.beginEdge(f)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            v0 = RefComponent(vertices, e, component)
            v1 = RefComponent(vertices, e.next(), component)
            if v0 != v1:
                continue
            # component aligned
            v0Other = RefOtherComponent(vertices, e, component)
            v1Other = RefOtherComponent(vertices, e.next(), component)
            otherCompare = v0Other.compare(v1Other)
            if otherCompare == 0:
                # not downward
                continue
            downwardCompare = otherCompare
            if component == COMPONENT_X:
                downwardCompare *= -1
            v2 = RefComponent(vertices, e.prev(), component)
            if v0.compare(v2) == downwardCompare:
                return True
        while e.toNextInFace():
            pass  # TODO(snake): port the rest of this
        return False
# #endif

void: "static" = None
def CollapseVerticalFace(vertices, mesh, f):
    tEdge e1, e2
    GetVerticalFaceConnections(f, e1, e2)
    e1 = e1.twin()
    e2 = e2.twin()
    mesh.eraseFace(f)
    mesh.connectEdges(e1, e2)

bool: "static" = None
def VertsMatchHorizontally(vertices, v1, v2):
    p1 = v1.dynamicPoint(vertices)
    p2 = v2.dynamicPoint(vertices)
    return p1.x() == p2.x() and p1.y() == p2.y()

void: "static" = None
def CollapseOneSideOfZeroLengthEdge(vertices, mesh, e):
    connect1 = e.next().twin()
    connect2 = e.prev().twin()
    mesh.eraseFace(e.face())
    #    while(connect1.valid() && connect2.valid() && connect1.prev().twin() == connect2.next())
    #    {
    #      // faces for connect1 and connect 2 must also be collapsed,
    #      // to avoid creating faces with shared edge pairs
    #        connect1 = connect1.next().twin();
    #        connect2 = connect2.prev().twin();
    #        mesh.eraseFace(connect1.twin().face());
    #        mesh.eraseFace(connect2.twin().face());
    #    }
    while connect1.valid() and connect2.valid() and connect1.prev().twin().valid() and connect1.prev().twin() == connect2.next():
        # faces for connect1 and connect 2 must also be collapsed,
        # to avoid creating faces with shared edge pairs
        f1 = connect1.face()
        f2 = connect2.face()
        connect1 = connect1.next().twin()
        connect2 = connect2.prev().twin()
        mesh.eraseFace(f1)
        mesh.eraseFace(f2)
    if connect1.valid() and connect2.valid():
        assertD(VertsMatchHorizontally(vertices, connect1.vertex(), connect2.next().vertex()))
        assertD(VertsMatchHorizontally(vertices, connect1.next().vertex(), connect2.vertex()))
        mesh.connectEdges(connect1, connect2)

void: "static" = None
def CollapseZeroLengthEdge(vertices, mesh, e):
    eTwin = e.twin()
    if not eTwin.valid():
        prevExternal = tMesh.lastEdge(e.vertex()).prev()
        if prevExternal.vertex() == e.next().vertex():
            # case where a hole in the mesh is reduced to an edge pair
            # this hole will now be collapsed completely
            eTwin = prevExternal
    if eTwin.valid():
        CollapseOneSideOfZeroLengthEdge(vertices, mesh, eTwin)
    assertD(not e.entryIsDead())
    if e.entryIsDead():
        return
    CollapseOneSideOfZeroLengthEdge(vertices, mesh, e)

void: "static" = None
def CollapseZeroLengthEdges(vertices, mesh, component):
    i: "tSigned32" = None
    for i in range(0, mesh.edgeSize()):
        e = mesh.edgeAt(i)
        if e.entryIsDead():
            continue
        if VertsMatchHorizontally(vertices, e.vertex(), e.next().vertex()):
            CollapseZeroLengthEdge(vertices, mesh, e)
            assertD(e.entryIsDead())
            assertD(not MeshHasComponentAlignedDownwardFace(vertices, mesh, component))  #..

#static void
#CollapseSharedEdgePairFaces(
#        tMesh& mesh
#        )
#{
#    bool reloop;
#    do
#    {
#        reloop = false;
#        tSigned32 i;
#        for(i = 0; i != mesh.edgeSize(); ++i)
#        {
#            tEdge e = mesh.edgeAt(i);
#            if(e.entryIsDead())
#            {
#                continue;
#            }
#            if(e.twin().valid() && e.next().twin().valid() && e.twin().face() == e.next().twin().face())
#            {
#                tEdge connect = e.prev();
#                tEdge target = e.twin().prev();
#                mesh.eraseFace(e.twin().face());
#                mesh.eraseFace(e.face());
#                if(connect.valid() && target.valid())
#                {
#                    assertD(!connect.entryIsDead());
#                    assertD(!target.entryIsDead());
#                    mesh.connectEdges(connect, target);
#                    reloop = true;
#                }
#            }
#        }
#    }
#    while(reloop);
#    assertD(MeshHasNoSharedEdgePairs(mesh));//...
#}

void: "static" = None
def CheckSplitTypeAndGetLongestEdge(vertices, splitBy, f, canBeSplit, longestE, direction_Increasing):
    e = tMesh.beginEdge(f)
    v1 = RefComponent(vertices, e, splitBy)
    e += 1
    v2 = RefComponent(vertices, e, splitBy)
    comparison1_2 = v1.compare(v2)
    if comparison1_2 == 0:
        # face can only be split if there are 3 distinct values of the component
        canBeSplit = False
        return
    e += 1
    v3 = RefComponent(vertices, e, splitBy)
    comparison2_3 = v2.compare(v3)
    if comparison2_3 == 0:
        # face can only be split if there are 3 distinct values of the component
        canBeSplit = False
        return
    if comparison2_3 == comparison1_2:
        canBeSplit = True
        longestE = tMesh.beginEdge(f).prev()
        direction_Increasing = (comparison1_2 == -1)
        return
    comparison1_3 = v1.compare(v3)
    if comparison1_3 == 0:
        # face can only be split if there are 3 distinct values of the component
        canBeSplit = False
        return
    if comparison1_3 == comparison1_2:
        canBeSplit = True
        longestE = tMesh.beginEdge(f)
        direction_Increasing = (comparison1_2 == 1)
        return
    canBeSplit = True
    longestE = tMesh.beginEdge(f).next()
    direction_Increasing = (comparison2_3 == 1)

static
void
def CollapseIfSharedEdgePair(mesh, e1):
    e2 = e1.next()
    if not e1.twin().valid() or not e2.twin().valid():
        return
    if e1.twin().face() != e2.twin().face():
        return
    connect = e1.prev().twin()
    target = e1.twin().next().twin()
    mesh.eraseFace(e1.twin().face())
    mesh.eraseFace(e1.face())
    if connect.valid() and target.valid():
        mesh.connectEdges(connect, target)

bool: "static" = None
def CollapseBehindFaceIfLongerAndDownward(vertices, mesh, splitBy, behindEdge, direction_Increasing): ...

bool: "static" = None
def CollapseFaceIfDownward_CanBeSplit(vertices, mesh, splitBy, longestE, direction_Increasing):
    # calculate split ratio

    cDynamicFraction splitRatio(RefComponent(vertices, longestE.prev(), splitBy))
    splitRatio -= RefComponent(vertices, longestE, splitBy)
        cDynamicFraction divisor(RefComponent(vertices, longestE.next(), splitBy))
        divisor -= RefComponent(vertices, longestE, splitBy)
        splitRatio /= divisor

    # get interpolated value for other component

    cDynamicFraction interpolatedOther(RefOtherComponent(vertices, longestE.next(), splitBy))
    interpolatedOther -= RefOtherComponent(vertices, longestE, splitBy)
    interpolatedOther *= splitRatio
    interpolatedOther += RefOtherComponent(vertices, longestE, splitBy)

    # determine whether the face is upward facing, zero area, or downward facing

    comparison = interpolatedOther.compare(RefOtherComponent(vertices, longestE.prev(), splitBy))

    requiredComparison: "int" = None
    if splitBy == COMPONENT_Y:
        if direction_Increasing:
            requiredComparison = 1
        else:
            requiredComparison = -1
    else:
        if direction_Increasing:
            requiredComparison = -1
        else:
            requiredComparison = 1

    if comparison == requiredComparison:
        # face is upward facing
        return False

    # face is downward facing, or zero area but with no zero length edges

    if not longestE.twin().valid():
        mesh.eraseFace(longestE.face())
        return False  # no changes potentially needing to be propagated
    if not longestE.next().twin().valid() and not longestE.prev().twin().valid():
        mesh.eraseFace(longestE.face())
        return False  # no changes potentially needing to be propagated

    # if face behind longestE is also downward, and is 'longer'
    # then this needs to be collapsed first,
    # to prevent infinite recursive collapses

    mayNeedPropagating = CollapseBehindFaceIfLongerAndDownward(vertices, mesh, splitBy, longestE.twin(), direction_Increasing)

    assertD(not longestE.entryIsDead())

    if not longestE.twin().valid():
        # face behind was erased by CollapseBehindFaceIfLongerAndDownward()
        mesh.eraseFace(longestE.face())
        return mayNeedPropagating

    #... zero length edges are now cleaned up with a second edge collapse pass
    #... note that code below does not check for creation of shared edge pairs
    #    if(longestE.prev().vertex()->dynamicPoint(vertices).x() == longestE.twin().prev().vertex()->dynamicPoint(vertices).x()
    #     && longestE.prev().vertex()->dynamicPoint(vertices).y() == longestE.twin().prev().vertex()->dynamicPoint(vertices).y())
    #    {
    #      // case where single collapse would result in a zero length edge
    #      // collapse both faces directly, in this case
    #
    #        assertD(longestE.next().twin().face() != longestE.twin().face());
    #        assertD(longestE.prev().twin().face() != longestE.twin().face());
    #        tEdge connect1 = longestE.next().twin();
    #        tEdge target1 = longestE.twin().prev().twin();
    #        tEdge connect2 = longestE.prev().twin();
    #        tEdge target2 = longestE.twin().next().twin();
    #        mesh.eraseFace(longestE.twin().face());
    #        mesh.eraseFace(longestE.face());
    #        if(connect1.valid() && target1.valid())
    #        {
    #            assertD(!connect1.entryIsDead());
    #            assertD(!target1.entryIsDead());
    #            mesh.connectEdges(connect1, target1);
    #        }
    #        if(connect2.valid() && target2.valid())
    #        {
    #            assertD(!connect2.entryIsDead());
    #            assertD(!target2.entryIsDead());
    #            mesh.connectEdges(connect2, target2);
    #        }
    #        return mayNeedPropagating;
    #    }

    # effectively collapse this face, by flipping the longest edge
    # but interpolate Z on the other side of longestE, to avoid disturbing geometry on other side of collapse

    interpolatedZ = longestE.twin()._approximateZ
    interpolatedZ -= longestE.twin().next()._approximateZ
    interpolatedZ = (cDynamicFraction(interpolatedZ) * splitRatio).asLong()
    interpolatedZ += longestE.twin().next()._approximateZ

    mesh.flipEdge(longestE)
    longestE.twin().prev()._approximateZ = longestE.twin()._approximateZ
    longestE._approximateZ = longestE.twin().next()._approximateZ
    longestE.twin()._approximateZ = interpolatedZ
    longestE.next()._approximateZ = interpolatedZ

    CollapseIfSharedEdgePair(mesh, longestE.next())
    if not longestE.entryIsDead():
        CollapseIfSharedEdgePair(mesh, longestE.twin().next())

    # faces either side of the flipped edge may need to be reprocessed
    return True

bool: "static" = None
def CollapseBehindFaceIfLongerAndDownward(vertices, mesh, splitBy, behindE, direction_Increasing):
    assertD(CountEdgesAround(behindE) == 3)
    vStart = RefComponent(vertices, behindE, splitBy)
    vEnd = RefComponent(vertices, behindE.next(), splitBy)
    vOpposite = RefComponent(vertices, behindE.prev(), splitBy)
    comparisonStart_End = direction_Increasing ? -1 : 1
    assertD(comparisonStart_End == vStart.compare(vEnd))
    comparisonStart_Opposite = vStart.compare(vOpposite)
    comparisonEnd_Opposite: "int" = None
    if comparisonStart_Opposite == 0:
        # doesnt extend past either end
        return False
    longestE: "tEdge" = None
    if comparisonStart_Opposite == comparisonStart_End:
        # doesn't extend past start, but could extend past end
        comparisonEnd_Opposite = vEnd.compare(vOpposite)
        if comparisonEnd_Opposite != comparisonStart_End:
            # does not extend past start or end
            return False
        longestE = behindE.prev()
    else:
        longestE = behindE.next()
    # #ifdef ASSERTIONS_ON
    if True:  # scoped block (python does not have those, so here is an if)
        cDynamicFraction lengthBefore, lengthThis
        lengthBefore = vStart - vEnd
        if comparisonStart_Opposite == comparisonStart_End:
            lengthThis = vStart - vOpposite
        else:
            lengthThis = vOpposite - vEnd
        if not direction_Increasing:
            lengthBefore.negate()
            lengthThis.negate()
        assertD(not lengthBefore.isZero() and not lengthBefore.isNegative())
        assertD(not lengthThis.isZero() and not lengthThis.isNegative())
        assertD(lengthThis > lengthBefore)
    # #endif
    return CollapseFaceIfDownward_CanBeSplit(vertices, mesh, splitBy, longestE, direction_Increasing)

bool: "static" = None
def CollapseFaceIfDownward(vertices, mesh, splitBy, f):
    assertD(CountEdgesInFace(mesh, f) == 3)
    canBeSplit: "bool" = None
    longestE: "tEdge" = None
    direction_Increasing: "bool" = None
    CheckSplitTypeAndGetLongestEdge(vertices, splitBy, f, canBeSplit, longestE, direction_Increasing)
    if not canBeSplit:
        # faces without 3 distinct values of the component cannot be downward facing
        return False
    return CollapseFaceIfDownward_CanBeSplit(vertices, mesh, splitBy, longestE, direction_Increasing)

void: "static" = None
def CollapseDownwardFaces(vertices, mesh, splitBy):
    reloop: "bool" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        reloop = False
        mesh.consolidateFaces()
        i: "tSigned32" = None
        for i in range(0, mesh.faceSize()):
            f = mesh.faceAt(i)
            if f.entryIsDead():
                continue
            if CollapseFaceIfDownward(vertices, mesh, splitBy, f):
                reloop = True
    while reloop:
        pass  # TODO(snake): port the rest of this

    void
def ApproximateZsAndCollapseVerticalFaces(vertices, mesh, splitters):
    vertices.approximateZ()

    # fill in approximate Z in edges

    if True:  # scoped block (python does not have those, so here is an if)
        e = mesh.beginEdge()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            e._approximateZ = e.vertex().dynamicPoint(vertices).z().asLong()
        while e.toNextInMesh():
            pass  # TODO(snake): port the rest of this

        # collapse vertical faces

    if True:  # scoped block (python does not have those, so here is an if)
        mesh.consolidateFaces()
        startingFaces = mesh.faces()
        i: "tSigned32" = None
        for i in range(0, startingFaces):
            f = mesh.faceAt(i)
            if not IsVertical(f, splitters) or f.wasDiscarded():
                continue
            CollapseVerticalFace(vertices, mesh, f)

void
def ApproximateHorizontalComponents(vertices, mesh):
    assertD(not MeshHasComponentAlignedDownwardFace(vertices, mesh, COMPONENT_X))  #..
    assertD(not MeshHasComponentAlignedDownwardFace(vertices, mesh, COMPONENT_Y))  #..
    # #ifdef ASSERTIONS_ON
    if True:  # scoped block (python does not have those, so here is an if)
        f = mesh.beginFace()
        while f.valid():
            assertD(ValidateFaceDynamic_Ground(vertices, f))
            assertD(CountEdgesInFace(mesh, f) == 3)
            f += 1
    # #endif

    # approximate X and collapse

    vertices.approximateX()
    CollapseZeroLengthEdges(vertices, mesh, COMPONENT_Y)
    assertD(not MeshHasComponentAlignedDownwardFace(vertices, mesh, COMPONENT_Y))  #..
    assertD(MeshHasNoSharedEdgePairs(mesh))  #...
    CollapseDownwardFaces(vertices, mesh, COMPONENT_Y)
    assertD(not MeshHasComponentAlignedDownwardFace(vertices, mesh, COMPONENT_Y))  #..
    assertD(MeshHasNoSharedEdgePairs(mesh))  #...
    CollapseZeroLengthEdges(vertices, mesh, COMPONENT_Y)
    assertD(MeshHasNoSharedEdgePairs(mesh))  #...

    # #ifdef ASSERTIONS_ON
    if True:  # scoped block (python does not have those, so here is an if)
        f = mesh.beginFace()
        while f.valid():
            assertD(ValidateFaceDynamic_Ground(vertices, f))
            assertD(CountEdgesInFace(mesh, f) == 3)
            f += 1
    # #endif

    # approximate Y and collapse

    assertD(not MeshHasComponentAlignedDownwardFace(vertices, mesh, COMPONENT_X))  #..
    vertices.approximateY()
    CollapseZeroLengthEdges(vertices, mesh, COMPONENT_X)
    assertD(not MeshHasComponentAlignedDownwardFace(vertices, mesh, COMPONENT_X))  #..
    assertD(MeshHasNoSharedEdgePairs(mesh))  #...
    CollapseDownwardFaces(vertices, mesh, COMPONENT_X)
    assertD(not MeshHasComponentAlignedDownwardFace(vertices, mesh, COMPONENT_X))  #..
    assertD(MeshHasNoSharedEdgePairs(mesh))  #...
    CollapseZeroLengthEdges(vertices, mesh, COMPONENT_X)
    assertD(MeshHasNoSharedEdgePairs(mesh))  #...

    # #ifdef ASSERTIONS_ON
    if True:  # scoped block (python does not have those, so here is an if)
        f = mesh.beginFace()
        while f.valid():
            assertD(ValidateFaceDynamic_Ground(vertices, f))
            assertD(CountEdgesInFace(mesh, f) == 3)
            f += 1
    # #endif

#void
#SplitVerticalDiscontinuity(
#        tMesh& mesh,
#        tEdge e
#        )
#{
#  // follow discontinuity through vertex
#
#    tEdge eBefore = e.prev();
#    while(eBefore.twin().valid() && eBefore.twin()->_approximateZ == e->_approximateZ)
#    {
#        eBefore = eBefore.twin().next();
#        assertD(eBefore != e.twin());
#    }
#    tEdge eTwin = e.twin();
#    tEdge eBeforeTwin = eBefore.twin();
#    bool atEdge = !eBeforeTwin.valid();
#
#  // break edges
#
#    mesh.breakEdge(e);
#    if(!atEdge)
#    {
#        mesh.breakEdge(eBefore);
#    }
#
#  // create faces
#
#    tFace f, fBefore;
#
#    tMesh::tEdgeData edges[3];
#    tMesh::tVertexData verts[3];
#
#    edges[0] = *e.next();
#    edges[1] = *e;
#    edges[2] = *eTwin.next();
#    verts[0] = *e.next().vertex();
#    verts[1] = *e.vertex();
#    verts[2] = *e.vertex();
#    f = mesh.addFace(tMesh::tFaceData(), 3, edges, verts);
#    f->initAsUnassigned(-1, -1);
#
#    if(!atEdge)
#    {
#        edges[0] = *e;
#        edges[1] = *eBefore;
#        edges[2] = *eBeforeTwin;
#        verts[0] = *e.vertex();
#        verts[1] = *eBefore.vertex();
#        verts[2] = *e.vertex();
#        fBefore = mesh.addFace(tMesh::tFaceData(), 3, edges, verts);
#        fBefore->initAsUnassigned(-1, -1);
#    }
#
#  // connect
#
#    mesh.connectEdges(e, tMesh::beginEdge(f));
#    mesh.connectEdges(eTwin, tMesh::beginEdge(f).prev());
#    if(!atEdge)
#    {
#        mesh.connectEdges(eBefore, tMesh::beginEdge(fBefore));
#        mesh.connectEdges(eBeforeTwin, tMesh::beginEdge(fBefore).next());
#        mesh.connectEdges(tMesh::beginEdge(f).next(), tMesh::beginEdge(fBefore).prev());
#    }
#}
#
#void
#SplitVerticalDiscontinuities(
#        tMesh_Dynamic& mesh
#        )
#{
#    mesh.consolidateFaces();
#    tSigned32 facesAtStart = mesh.faces();
#    tSigned32 i;
#    for(i = 0; i != facesAtStart; ++i)
#    {
#        tFace f = mesh.faceAt(i);
#        tEdge e = tMesh::beginEdge(f);
#        do
#        {
#            if(e.twin().valid() && e->_approximateZ != e.twin().next()->_approximateZ)
#            {
#                SplitVerticalDiscontinuity(mesh, e);
#            }
#        }
#        while(e.toNextInFace());
#    }
##ifdef ASSERTIONS_ON
#    {
#        tVertex v = mesh.beginVertex();
#        do
#        {
#            tEdge e = tMesh::firstEdge(v);
#            tSigned32 z = e->_approximateZ;
#            while(e.toNextAroundVertex())
#            {
#                assertD(e->_approximateZ == z);
#            }
#        }
#        while((++v).valid());
#    }
##endif
#}
