# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ExpansionFrame_SI.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ExpansionFrame_SI.cpp` (492 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from ExpansionFrame_SI import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.Mesh import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.CircuitElement import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.ConvexPoly import *  # noqa: F403 (it is fine)

bool
def sectionIsRadial(self, section):
    return _spokes[section].start() == _spokes[section + 1].start()

tSigned32: "static" = None
def WorkOutNumberOfSections(convexExternalFace, expandBy):
    result = 0
    e = tMesh.beginEdge(convexExternalFace)
    expand = expandBy.startExpand(GetEdgeAxis(e))
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        assertD(not ExternalVertexIsConcave(e))
        result += 1  # parallel section
        nextExpand = expandBy.startExpand(GetEdgeAxis(e.next()))
        while expand != nextExpand:
            result += 1  # radial section
            expand = expandBy.nextVertex(expand)
    while e.toNextInFace():
        return result
def __init__(self, convexExternalFace, expandBy):
    _sections(WorkOutNumberOfSections(convexExternalFace, expandBy)),
_spokes(_sections + 1),
_baseSequence(_sections)
    # build spokes

    section = 0
    e = tMesh.beginEdge(convexExternalFace)

    # used after loop for final spoke
    expand = expandBy.startExpand(GetEdgeAxis(e))
    p = GetVertexPoint(e)

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        # start of parallel section
        _spokes[section += 1] = tLine(p, p - expandBy.vertex(expand))
        p = GetVertexPoint(e.next())
        nextExpand = expandBy.startExpand(GetEdgeAxis(e.next()))
        while expand != nextExpand:
            # start of radial section
            _spokes[section += 1] = tLine(p, p - expandBy.vertex(expand))
            expand = expandBy.nextVertex(expand)
    while e.toNextInFace():

        assertD(section == _sections)
    _spokes[section] = tLine(p, p - expandBy.vertex(expand))
    assertD(_spokes.back() == _spokes.front())

    # build base sequence

    first = tMesh.beginEdge(convexExternalFace)
    last = first.prev()

    section = 0
    e = first

    # step e2 back to spoke at start of first parallel section
    e2 = e.twin().next()
    while SideOfEdge_SI(e2, _spokes[section].end()) == SIDE_LEFT:
        e2 = e2.twin().next()
    e2 = e2.prev()

    _startType = STARTS_INSIDE
    _endType = STARTS_INSIDE
    _startTypeInfo = e2
    _endTypeInfo = e2

    while 1:
        assertD(e2.next().vertex() == e.vertex())

        # edges at start of parallel section
        while e.twin() != e2:
            _baseSequence[section].push_back(e2)
            e2 = e2.twin().prev()

        # edges before end of parallel section and for the radial sections
        e2 -= 1
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            while SideOfEdge_SI(e2, _spokes[section + 1].end()) == SIDE_LEFT:
                _baseSequence[section].push_back(e2)
                e2 = e2.twin().prev()
            section += 1
        while section < _sections and sectionIsRadial(section):

            if e == last:
                assertD(section == _sections)
                return
        e += 1

tSigned32: "static" = None
def WorkOutNumberOfSections(first, last, expandBy):
    assertD(first.face() == last.face())
    assertD(ExternalVertexIsConcave(first))
    assertD(ExternalVertexIsConcave(last.next()))
    result = 0
    while first != last:
        assertD(not ExternalVertexIsConcave(first.next()))
        # parallel section + radial sections around corner
        spinCount = SpinCountAroundVertex(first.next())
        result += 1 + expandBy.getEdgesForCorner_DontConnectInline(GetEdgeAxis(first), GetEdgeAxis(first.next()), spinCount)
        first += 1
    result += 1  # final parallel section
    result += 1  # a single radial section at end to ensure overlap with next external edge expansion
    return result
def __init__(self, first, last, expandBy):
    _sections(WorkOutNumberOfSections(first, last, expandBy)),
_spokes(_sections + 1),
_baseSequence(_sections)
    # build spokes

    section = 0
    e = first

    # used after loop for final spoke or final radial section
    endExpand: "tSigned32" = None
    p: "tPoint" = None

    while e != last:
        startExpand = expandBy.startExpand(GetEdgeAxis(e))
        endExpand = startExpand
        p = GetVertexPoint(e)
        _spokes[section += 1] = tLine(p, p - expandBy.vertex(startExpand))
        p = GetVertexPoint(e.next())
        spinCount = SpinCountAroundVertex(e.next())
        radialSections = expandBy.getEdgesForCorner_DontConnectInline(GetEdgeAxis(e), GetEdgeAxis(e.next()), spinCount)
        while radialSections -= 1:
            _spokes[section += 1] = tLine(p, p - expandBy.vertex(endExpand))
            endExpand = expandBy.nextVertex(endExpand)
        assertD(endExpand == expandBy.startExpand(GetEdgeAxis(e.next())))
        e += 1

    # final parallel section
    startExpand = expandBy.startExpand(GetEdgeAxis(e))
    endExpand = startExpand
    p = GetVertexPoint(e)
    _spokes[section += 1] = tLine(p, p - expandBy.vertex(startExpand))
    p = GetVertexPoint(e.next())

    # single radial section at end to ensure overlap
    _spokes[section += 1] = tLine(p, p - expandBy.vertex(endExpand))
    endExpand = expandBy.nextVertex(endExpand)

    assertD(section == _sections)
    _spokes[section] = tLine(p, p - expandBy.vertex(endExpand))

    # build base sequence

    e2: "tEdge" = None

    e2 = first.twin().next()
    while SideOfLine_SI(sectionStart(0), e2.next().vertex()) == SIDE_RIGHT and not e2.twin().face().isExternal():
        e2 = e2.twin().next()
    if SideOfLine_SI(sectionStart(0), e2.next().vertex()) == SIDE_RIGHT:
        _startType = BLOCKED
        _startTypeInfo = e2
    elif SideOfLine_SI(sectionStart(0)) == SIDE_LEFT:
        e2 = first.twin().next()
        _startType = MESH_ENTRY
        _startTypeInfo = first.twin()
    else:
        e2 = first.prev().twin()
        _startType = MESH_ENTRY
        _startTypeInfo = e2
    e2 -= 1

    section = 0
    e = first

    while e != last:
        # edges at start of parallel section
        assertD(e2.next().vertex() == e.vertex())
        while e.twin() != e2:
            _baseSequence[section].push_back(e2)
            e2 = e2.twin().prev()

        # edges before end of parallel section and for the radial sections
        e2 -= 1
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            while SideOfEdge_SI(e2, _spokes[section + 1].end()) == SIDE_LEFT:
                _baseSequence[section].push_back(e2)
                e2 = e2.twin().prev()
            section += 1
        while sectionIsRadial(section):
            e += 1

    # edges at start of last parallel section
    assertD(e2.next().vertex() == e.vertex())
    while e.twin() != e2:
        _baseSequence[section].push_back(e2)
        e2 = e2.twin().prev()

    sizeAtEndOfLastParallel = SizeL(_baseSequence)

    # end of last parallel section
    e2 -= 1
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        while SideOfLine_SI(sectionEnd(section), e2.vertex()) == SIDE_LEFT:
            if e2.twin().face().isExternal():
                _endType = BLOCKED
                _endTypeInfo = e2
                # frame is shortened to put the blocking edge in the last expand frame
                _sections = section + 1
                return
            _baseSequence[section].push_back(e2)
            e2 = e2.twin().prev()
        section += 1
    while section < _sections:

        section -= 1
    if SideOfLine_SI(sectionEnd(section)) == SIDE_LEFT:
        _endType = MESH_ENTRY
        _endTypeInfo = last.next().twin()
        return

    _baseSequence.resize(sizeAtEndOfLastParallel)
    _endType = MESH_ENTRY
    _endTypeInfo = last.twin()

#static tSigned32
#WorkOutNumberOfSections(const cCircuitElement* cutStartElement, const cConvexPoly& expandBy)
#{
#    tSigned32 result = 0;
#    const cCircuitElement* e = cutStartElement;
#    tSigned32 expand = expandBy.startExpand(e->refLine().axis());
#    e = e->getNext();
#    while(e != cutStartElement)
#    {
#        assertD(e->cornerIsConvex());
#        result++; // parallel section
#        tSigned32 nextExpand = expandBy.startExpand(e->refLine().axis());
#        while(expand != nextExpand)
#        {
#            result++; // radial section
#            expand = expandBy.nextVertex(expand);
#        }
#        e = e->getNext();
#    }
#    result++; // final parallel section
#    if(!e->enters())
#    {
#        tSigned32 nextExpand = expandBy.startExpand(e->refLine().axis());
#        while(expand != nextExpand)
#        {
#            result++; // radial section at loop closure
#            expand = expandBy.nextVertex(expand);
#        }
#    }
#    return result;
#}
#cExpansionFrame_SI::cExpansionFrame_SI(const cCircuitElement* cutStartElement, const cConvexPoly& expandBy) :
# _sections(WorkOutNumberOfSections(cutStartElement, expandBy)),
# _spokes(_sections + 1),
# _baseSequence(_sections)
#{
#// build spokes and base sequence simultaneously
#
#    tSigned32 section = 0;
#
#    const cCircuitElement* e = cutStartElement;
#    tSigned32 expand = expandBy.startExpand(e->refLine().axis());
#    tPoint p, endP;
#    if(e->enters())
#    {
#        p = e->refLine().start();
#        assertD(SideOfEdge_SI(e->entryEdge(), p) == SIDE_LEFT);
#        endP = e->getPrev()->refLine().end();
#        assertD(SideOfEdge_SI(e->getPrev()->exitEdge(), endP) == SIDE_LEFT);
#        _startType = BLOCKED;
#        _endType = BLOCKED;
#        _startTypeInfo = e->entryEdge();
#        _endTypeInfo = e->getPrev()->exitEdge();
#    }
#    else
#    {
#        p = e->cornerPoint();
#        endP = p;
#        _startType = STARTS_INSIDE;
#        _endType = STARTS_INSIDE;
#        tFace f = e->faceCrossed(0);
#        _startTypeInfo = tMesh::beginEdge(f);
#        _endTypeInfo = tMesh::beginEdge(f);
#    }
#    e = e->getNext();
#    while(e != cutStartElement)
#    {
#        tSigned32 i;
#        for(i = 0; i != e->getPrev()->edgesCrossed(); ++i)
#        {
#            _baseSequence[section].push_back(e->getPrev()->edgeCrossed(i));
#        }
#        // parallel section start
#        _spokes[section++] = tLine(p, p + expandBy.expandOffset(expand));
#        p = e->cornerPoint();
#        tSigned32 nextExpand = expandBy.startExpand(e->refLine().axis());
#        while(expand != nextExpand)
#        {
#            // radial section start
#            _spokes[section++] = tLine(p, p + expandBy.expandOffset(expand));
#            expand = expandBy.nextVertex(expand);
#        }
#        e = e->getNext();
#    }
#    tSigned32 i;
#    for(i = 0; i != e->getPrev()->edgesCrossed(); ++i)
#    {
#        _baseSequence[section].push_back(e->getPrev()->edgeCrossed(i));
#    }
#    // final parallel section start
#    _spokes[section++] = tLine(p, p + expandBy.expandOffset(expand));
#    p = endP;
#    if(!e->enters())
#    {
#        tSigned32 nextExpand = expandBy.startExpand(e->refLine().axis());
#        while(expand != nextExpand)
#        {
#            // radial section start at loop closure
#            _spokes[section++] = tLine(p, p + expandBy.expandOffset(expand));
#            expand = expandBy.nextVertex(expand);
#        }
#    }
#    assertD(section == _sections);
#    // end of final parallel section, or loop closure
#    _spokes[section] = tLine(p, p + expandBy.expandOffset(expand));
#    assertD(e->enters() || _spokes.back() == _spokes.front());
#}


tLine
def expandLine(self, section, p):
    expandDirection: "tPoint" = None
    if sectionIsRadial(section):
        expandDirection = p - _spokes[section].start()
    else:
        expandDirection = _spokes[section].axis()
    return tLine(p, p + expandDirection)
eSide
def sense(self, section, line):
    if sectionIsRadial(section):
        return line.side(_spokes[section].start())
    return _spokes[section].side(line)
eSide
def sense(self, section, edge):
    if sectionIsRadial(section):
        result = SideOfEdge_SI(edge, _spokes[section].start())
        return result
    return _spokes[section].side(GetEdgeLine(edge))
bool
def isBefore(self, section, lhs, rhs):
    return sense(section, tLine(lhs, rhs)) == SIDE_LEFT

cExpansionFrame_SI.eTraverseResult
def traverse(self, section, e):
    v = e.next().vertex()
    crossesToNext = (SideOfLine_SI(_spokes[section + 1], v) == SIDE_RIGHT)
    crossesOut = (SideOfLine_SI(boundary(section), v) == SIDE_LEFT)
    if crossesToNext:
        if crossesOut:
            if SideOfEdge_SI(e, _spokes[section + 1].end()) == SIDE_RIGHT:
                return EXITS
        return CROSSES_TO_NEXT
    if crossesOut:
        return EXITS
    return ENDS

cExpansionFrame_SI.eTraverseResult
def reverseTraverse(self, section, e):
    v = e.next().vertex()
    crossesToNext = (SideOfLine_SI(_spokes[section], v) == SIDE_LEFT)
    crossesOut = (SideOfLine_SI(boundary(section), v) == SIDE_LEFT)
    if crossesToNext:
        if crossesOut:
            if SideOfEdge_SI(e, _spokes[section].end()) == SIDE_LEFT:
                return EXITS
        return CROSSES_TO_NEXT
    if crossesOut:
        return EXITS
    return ENDS
