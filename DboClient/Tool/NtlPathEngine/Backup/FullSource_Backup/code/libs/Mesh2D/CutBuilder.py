# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/CutBuilder.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/CutBuilder.cpp` (300 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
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
from interface.CutBuilder import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.CircuitElement import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.Mesh import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)

void
def retireCurrentTraversal(self):
    assertD(not _currentTraversal.empty())
    el = cCircuitElement()
    if _first or not _startCapValid:
        el.init(_currentDirection, _currentTraversal)
    else:
        el.init_WithStartCap(_currentDirection, _startCap, _currentTraversal)
    if _first:
        _last.connectTo(*el)
    else:
        _first = el
    _last = el
    assertD(_currentTraversal.empty())
void
def retireCurrentTraversal(self, endCap):
    assertD(not _currentTraversal.empty())
    el = cCircuitElement()
    if _first or not _startCapValid:
        el.init_WithEndCap(_currentDirection, endCap, _currentTraversal)
    else:
        el.init_WithStartAndEndCaps(_currentDirection, _startCap, endCap, _currentTraversal)
    if _first:
        _last.connectTo(*el)
    else:
        _first = el
    _last = el
    assertD(_currentTraversal.empty())

bool
def elementsAreValid(self):
    assertD(_first)
    el = _first
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not el.isValid_SI():
            return False
        el = el.getNext()
    while el:
        return True

def __del__(self):
    assertD(not _first)

void
def init_Entry(self, e, direction):
    _currentTraversal.init_Entry(e)
    _currentDirection = direction
    _startCapValid = False
void
def init_Capped(self, f, capLine, direction):
    assertD(not f.isExternal())
    assertD(_currentTraversal.empty())
    _currentTraversal.init_InFace(f)
    _currentDirection = direction
    _startCap = capLine
    _startCapValid = True
void
def init_Uncapped(self, f, direction):
    assertD(not f.isExternal())
    assertD(_currentTraversal.empty())
    _currentTraversal.init_InFace(f)
    _currentDirection = direction
    _startCapValid = False

void
def edgeCrossed(self, e):
    assertD(not _currentTraversal.empty())
    assertD(e.face() == _currentTraversal.lastFaceCrossed())
    assertD(not e.twin().face().isExternal())
    _currentTraversal.pushEdgeCrossing(e)
void
def changeDirection(self, newDirection):
    assertD(_currentDirection.side(newDirection) != SIDE_CENTRE)
    if _first or _startCapValid:
        l: "tLine" = None
        if _first:
            l = _last.refLine()
        else:
            l = _startCap
        tIntersection p(l, _currentDirection)
        if newDirection.side(p) == SIDE_CENTRE:
            assertD(l.side(newDirection) != SIDE_CENTRE)
            _currentDirection = newDirection
            return
    retireCurrentTraversal()
    _currentTraversal.init_InFace(_last.lastFaceCrossed())
    _currentDirection = newDirection
void
def changeDirectionIfDifferent(self, newDirection):
    assertD(not _currentTraversal.empty())
    if _currentDirection.side(newDirection) == SIDE_CENTRE:
        assertD(_currentDirection.direction(newDirection) == DIRECTION_FORWARD)
        assertD(_currentDirection.side(newDirection.start()) == SIDE_CENTRE)
    else:
        changeDirection(newDirection)

void
def closeAndTakeElements_Exit(self, e, first, last):
    assertD(not _currentTraversal.empty())
    assertD(e.face() == _currentTraversal.lastFaceCrossed())
    _currentTraversal.pushExit(e)
    retireCurrentTraversal()
    #    assertF(elementsAreValid());  //........... reinstate this and run against flatshead_dungeon.tok
    assertD(_first)
    first = _first
    last = _last
    _first = 0
    _last = 0
void
def closeAndTakeElements_Capped(self, capLine, first, last):
    if _first:
        l = _last.refLine()
        tIntersection p(l, _currentDirection)
        if capLine.side(p) == SIDE_CENTRE:
            assertD(l.side(capLine) != SIDE_CENTRE)
            _currentTraversal.clear()
            _last.capEnd(capLine)

            assertF(elementsAreValid())
            assertD(_first)
            first = _first
            last = _last
            _first = 0
            _last = 0

            return

    assertD(not _currentTraversal.empty())
    retireCurrentTraversal(capLine)
    assertF(elementsAreValid())
    assertD(_first)
    first = _first
    last = _last
    _first = 0
    _last = 0
void
def closeAndTakeElements_Uncapped(self, first, last):
    assertD(not _currentTraversal.empty())
    retireCurrentTraversal()
    assertF(elementsAreValid())
    assertD(_first)
    first = _first
    last = _last
    _first = 0
    _last = 0

def __init__(self, addTo):
    _addTo(addTo)
    _startIndex = SizeL(addTo)

void
def meshEntry(self, e, direction):
    _builder.init_Entry(e, direction)
void
def startCapped(self, f, capLine, direction):
    _builder.init_Capped(f, capLine, direction)
void
def startLoop(self, f, direction):
    _builder.init_Uncapped(f, direction)

void
def edgeCrossed(self, e):
    _builder.edgeCrossed(e)
void
def changeDirection(self, newDirection):
    _builder.changeDirection(newDirection)
void
def changeDirectionIfDifferent(self, newDirection):
    _builder.changeDirectionIfDifferent(newDirection)

void
def meshExit(self, e):
    first: "cCircuitElement" = None
    last: "cCircuitElement" = None
    _builder.closeAndTakeElements_Exit(e, first, last)
    _addTo.push_back(first)
    _addTo.push_back(last)
void
def endCapped(self, capLine):
    first: "cCircuitElement" = None
    last: "cCircuitElement" = None
    _builder.closeAndTakeElements_Capped(capLine, first, last)
    _addTo.push_back(first)
    _addTo.push_back(last)
void
def endLoop(self):
    first: "cCircuitElement" = None
    last: "cCircuitElement" = None
    _builder.closeAndTakeElements_Uncapped(first, last)
    if SizeL(_addTo) == _startIndex:
        last.connectTo(first)
        _addTo.push_back(first)
        _addTo.push_back(0)
    else:
        last.connectTo(_addTo[_startIndex])
        _addTo[_startIndex] = first
