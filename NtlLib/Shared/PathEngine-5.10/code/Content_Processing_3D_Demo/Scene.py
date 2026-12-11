# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/Content_Processing_3D_Demo/Scene.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/Content_Processing_3D_Demo/Scene.cpp` (321 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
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
from Scene import *  # noqa: F403 (it is fine)
from MeshObject import *  # noqa: F403 (it is fine)
from SolidObject import *  # noqa: F403 (it is fine)
from libs.TestBed_Interface.interface.SetZBias import *  # noqa: F403 (it is fine)
from libs.TestBed_Interface.interface.ZoomExtents import *  # noqa: F403 (it is fine)
from libs.TestBed_Interface.interface.Singletons_TestBed import *  # noqa: F403 (it is fine)
from libs.TestBed_Interface.interface.ProgressBar import *  # noqa: F403 (it is fine)
from libs.Content_Processing_3D.interface.BuildMeshFrom3DContent import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint3 import *  # noqa: F403 (it is fine)
from common.interface.iXMLOutputStream import *  # noqa: F403 (it is fine)
from common.STL_Helpers import *  # noqa: F403 (it is fine)
from i_testbed import *  # noqa: F403 (it is fine)

void
def decomposeCurrentlySelected(self, isMeshObject, vectorIndex):
    assertD(_currentlySelected != -1)
    vectorIndex = _currentlySelected
    isMeshObject = True
    if vectorIndex >= SizeL(_meshObjects):
        vectorIndex -= SizeL(_meshObjects)
        assertD(vectorIndex < SizeL(_solidObjects))
        isMeshObject = False

bSceneObject&
def currentlySelectedSceneObject(self):
    isMeshObject: "bool" = None
    vectorIndex: "tSigned32" = None
    decomposeCurrentlySelected(isMeshObject, vectorIndex)
    if isMeshObject:
        return *_meshObjects[vectorIndex]
    return *_solidObjects[vectorIndex]

void
def zoomExtentsSelected(self):
    isMeshObject: "bool" = None
    vectorIndex: "tSigned32" = None
    decomposeCurrentlySelected(isMeshObject, vectorIndex)
    points: "list" = None
    if isMeshObject:
        _meshObjects[vectorIndex].addAllPoints(points)
    else:
        _solidObjects[vectorIndex].addAllPoints(points)
    ZoomExtents(points)

def __init__(self):
    _currentlySelected = -1
def __del__(self):
    i: "tSigned32" = None
    for i in range(0, SizeL(_meshObjects)):
        del _meshObjects[i]
    for i in range(0, SizeL(_solidObjects)):
        del _solidObjects[i]

bool
def empty(self):
    return _meshObjects.empty() and _solidObjects.empty()

void
def initSelection(self):
    assertR(not empty())
    _currentlySelected = 0

void
def updateWithEditing(self):
    assertD(_currentlySelected != -1)
    testBed = nSingletons.testBedI()
        currentSceneObject = currentlySelectedSceneObject()
        tSigned32 dx, dy
        testBed.getMouseScreenDelta(dx, dy)
        if testBed.getKeyState("_LSHIFT") and testBed.getKeyState("_LMOUSE") and testBed.getKeyState("_MMOUSE"):
            currentSceneObject.addRotation(float(dx) * 0.01)
        else:
            if testBed.getKeyState("_LSHIFT") and testBed.getKeyState("_LMOUSE"):
                currentSceneObject.addTranslation(dx * 40, dy * 40, 0, 100000)
        else:
            if testBed.getKeyState("_LSHIFT") and testBed.getKeyState("_MMOUSE"):
                currentSceneObject.addTranslation(0, 0, dy * 40, 100000)
        else:
            if testBed.getKeyState("_RSHIFT") and testBed.getKeyState("_LMOUSE"):
                currentSceneObject.addScale(float(dy) * 0.01, 0.1, 10.)

void
def handleKeyPress(self, keyPressed):
    match keyPressed[1]:
        case '_':
            if strcmp("PAGEUP", keyPressed + 2) == 0:
                _currentlySelected += 1
                if _currentlySelected == SizeL(_meshObjects) + SizeL(_solidObjects):
                    _currentlySelected = 0
            elif strcmp("PAGEDOWN", keyPressed + 2) == 0:
                _currentlySelected -= 1
                if _currentlySelected < 0:
                    _currentlySelected = SizeL(_meshObjects) + SizeL(_solidObjects) - 1
            elif strcmp("HOME", keyPressed + 2) == 0:
                zoomExtentsSelected()
            elif strcmp("END", keyPressed + 2) == 0:
                zoomExtentsAll()
            break

void
def render(self, highlightSelected):
    testBed = nSingletons.testBedI()
    isMeshObject: "bool" = None
    vectorIndex: "tSigned32" = None
    decomposeCurrentlySelected(isMeshObject, vectorIndex)
    i: "tSigned32" = None
    SetZBias(0.0)
    testBed.setColourRGB(0.0,0.0,0.85)
    for i in range(0, SizeL(_meshObjects)):
        if not highlightSelected or not isMeshObject or i != vectorIndex:
            _meshObjects[i].renderFaces()
    for i in range(0, SizeL(_solidObjects)):
        if not highlightSelected or isMeshObject or i != vectorIndex:
            _solidObjects[i].renderFaces()
    if highlightSelected:
        testBed.setColourRGB(0.25,0.25,1.)
        if isMeshObject:
            _meshObjects[vectorIndex].renderFaces()
        else:
            _solidObjects[vectorIndex].renderFaces()

    SetZBias(-0.5)
    testBed.setColour("blue")
    for i in range(0, SizeL(_meshObjects)):
        if not highlightSelected or not isMeshObject or i != vectorIndex:
            _meshObjects[i].renderEdges()
    for i in range(0, SizeL(_solidObjects)):
        if not highlightSelected or isMeshObject or i != vectorIndex:
            _solidObjects[i].renderEdges()
    if highlightSelected:
        testBed.setColour("white")
        if isMeshObject:
            _meshObjects[vectorIndex].renderEdges()
        else:
            _solidObjects[vectorIndex].renderEdges()

void
def save(self, os):
    i: "tSigned32" = None
    os.openElement("placement3D")
    os.openElement("meshObjects")
    for i in range(0, SizeL(_meshObjects)):
        os.openElement("meshObject")
        _meshObjects[i].addAttributes(os)
        os.closeElement("meshObject")
    os.closeElement("meshObjects")
    os.openElement("solidObjects")
    for i in range(0, SizeL(_solidObjects)):
        os.openElement("solidObject")
        _solidObjects[i].addAttributes(os)
        os.closeElement("solidObject")
    os.closeElement("solidObjects")
    os.closeElement("placement3D")

void
def zoomExtentsAll(self):
    points: "list" = None
    i: "tSigned32" = None
    for i in range(0, SizeL(_meshObjects)):
        _meshObjects[i].addAllPoints(points)
    for i in range(0, SizeL(_solidObjects)):
        _solidObjects[i].addAllPoints(points)
    if not points.empty():
        ZoomExtents(points)

iMesh*
def buildGround(self, extrudeHeight, maxStepHeight, maxSlope):
    list meshInstances
    solidObjects: "cSolidObjects" = None
    i: "tSigned32" = None
    for i in range(0, SizeL(_meshObjects)):
        meshInstances.push_back(_meshObjects[i].getCachedInstance())
    for i in range(0, SizeL(_solidObjects)):
        _solidObjects[i].addTransformedOperands(solidObjects)
    progressCallBack: "cGIPProgressCallBack" = None
    return BuildMeshFrom3DContent( VectorBuffer(meshInstances), SizeL(meshInstances), solidObjects, extrudeHeight, maxStepHeight, maxSlope, 0, progressCallBack )

# interface for iXMLHandler

iXMLHandler*
def element(self, el, attr):
    if strcmp(el, "meshObject") == 0:
        _meshObjects.push_back(cMeshObject(attr))
        return 0
    if strcmp(el, "solidObject") == 0:
        _solidObjects.push_back(cSolidObject(attr))
        return 0
    return self
