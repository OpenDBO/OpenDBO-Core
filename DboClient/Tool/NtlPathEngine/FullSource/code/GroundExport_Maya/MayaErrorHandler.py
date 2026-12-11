# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/GroundExport_Maya/MayaErrorHandler.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/GroundExport_Maya/MayaErrorHandler.cpp` (222 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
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
from MayaErrorHandler import *  # noqa: F403 (it is fine)
import maya.mglobal  # surely this is on PyPI
import maya.mstatus  # surely this is on PyPI
import maya.mobject  # surely this is on PyPI
import maya.mselectionlist  # surely this is on PyPI
import maya.mitmeshpolygon  # surely this is on PyPI
import maya.mitmeshvertex  # surely this is on PyPI
import maya.mselectionmask  # surely this is on PyPI
import maya.mdagpath  # surely this is on PyPI
from libs.Exporter_Common.interface.CombinedFaceVertexMeshes import *  # noqa: F403 (it is fine)
from common.STL.sstream import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)

void: "static" = None
def SelectFaces(path, indices):
    status: "MStatus" = None
    MItMeshPolygon it(path, MObject(), status)
    assertR(status == MStatus.kSuccess)
    while True:  # was: for(; !it.isDone(); it.next())  TODO(snake): figure out what this loop does
        faceIndex = it.index()
        for i in range(0, SizeL(indices)):
            if indices[i] == faceIndex:
                MGlobal.select(path, it.polygon())
                break

void: "static" = None
def SelectVertices(path, indices):
    status: "MStatus" = None
    MItMeshVertex it(path, MObject(), status)
    assertR(status == MStatus.kSuccess)
    while True:  # was: for(; !it.isDone(); it.next())  TODO(snake): figure out what this loop does
        vertexIndex = it.index()
        for i in range(0, SizeL(indices)):
            if indices[i] == vertexIndex:
                MGlobal.select(path, it.vertex())
                break

cMayaErrorHandler&
def refInstance(self):
    instance: "cMayaErrorHandler" = None
    return instance

void
def setContext(self, description, dagPaths, combinedMeshes):
    assertR(_contextDescription.empty())
    assertR(not description.empty())
    _contextDescription = description
    _contextDagPaths = dagPaths
    _contextCombinedMeshes = combinedMeshes
    _objectsSelected = False
void
def clearContext(self):
    assertR(not _contextDescription.empty())
    _contextDescription.clear()
    _contextDagPaths = 0
    _contextCombinedMeshes = 0

iErrorHandler.eAction
def handle(self, errorType, errorString, attributes):
    std.ostringstream messageBoxTitle, s

    messageBoxTitle << "PathEngine error, type: '" << errorType << "'"

    s << "An error was reported by PathEngine:\n"
    s << errorString
    if not _contextDescription.empty():
        s << "\n\n"
        s << "In the context:\n"
        s << _contextDescription
    if attributes and *attributes:
        const char *const* ptr = attributes
        s << "\n\nAttributes:"
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            s << "\n'" << ptr[0] << "' = '" << ptr[1] << "'"
        while *++ptr += 1:
            pass  # TODO(snake): port the rest of this

        if _contextDagPaths and not _objectsSelected:
            partIndex = -1
            faceIndicesInPart: "list" = None
            vertexIndicesInPart: "list" = None

            if GetValueForAttribute(attributes, "meshPart"):
                partIndex = ValueAsLong(attributes, "meshPart")
                faceIndex: "tSigned32" = None
                faceIndex = ValueAsLongWithDefault(attributes, "faceIndex", -1)
                if faceIndex != -1:
                    faceIndicesInPart.push_back(faceIndex)
                faceIndex = ValueAsLongWithDefault(attributes, "faceIndex1", -1)
                if faceIndex != -1:
                    faceIndicesInPart.push_back(faceIndex)
                faceIndex = ValueAsLongWithDefault(attributes, "faceIndex2", -1)
                if faceIndex != -1:
                    faceIndicesInPart.push_back(faceIndex)
                vertexIndex: "tSigned32" = None
                vertexIndex = ValueAsLongWithDefault(attributes, "vertexIndex", -1)
                if vertexIndex != -1:
                    vertexIndicesInPart.push_back(vertexIndex)
                vertexIndex = ValueAsLongWithDefault(attributes, "vertexIndex1", -1)
                if vertexIndex != -1:
                    vertexIndicesInPart.push_back(vertexIndex)
                vertexIndex = ValueAsLongWithDefault(attributes, "vertexIndex2", -1)
                if vertexIndex != -1:
                    vertexIndicesInPart.push_back(vertexIndex)

            if faceIndicesInPart.empty() and vertexIndicesInPart.empty():
                partIndex = -1

            if partIndex != -1:
                assertR(partIndex >= 0 and partIndex < SizeL(*_contextDagPaths))

                if _contextCombinedMeshes:
                    assertR(partIndex == 0)
                    i: "tSigned32" = None
                    for i in range(0, SizeL(faceIndicesInPart)):
                        _contextCombinedMeshes.getOriginalMeshAndIndexForFace(faceIndicesInPart[i], partIndex, faceIndicesInPart[i])
                    for i in range(0, SizeL(vertexIndicesInPart)):
                        _contextCombinedMeshes.getOriginalMeshAndIndexForVertex(vertexIndicesInPart[i], partIndex, vertexIndicesInPart[i])

                status: "MStatus" = None
                status = MGlobal.setSelectionMode(MGlobal.kSelectComponentMode)
                assertR(status == MStatus.kSuccess)
                mask = MGlobal.componentSelectionMask(status)
                assertR(status == MStatus.kSuccess)
                status = MGlobal.setComponentSelectionMask(mask | MSelectionMask.kSelectMeshFaces | MSelectionMask.kSelectMeshVerts)
                assertR(status == MStatus.kSuccess)

                # clear object selection, so that user can just 'frame selection' on the error components
                status = MGlobal.setActiveSelectionList(MSelectionList())
                assertR(status == MStatus.kSuccess)

                # clear the hilite list to make things clearer
                #.. perhaps nicer to hilite the relevant object
                status = MGlobal.setHiliteList(MSelectionList())
                assertR(status == MStatus.kSuccess)

                if not faceIndicesInPart.empty():
                    s << "\n\nFace(s) in the following object will be selected to correspond to these attributes:\n"
                    SelectFaces((*_contextDagPaths)[partIndex], faceIndicesInPart)
                elif not vertexIndicesInPart.empty():
                    s << "\n\nVertices in the following object will be selected to correspond to these attributes:\n"
                    SelectVertices((*_contextDagPaths)[partIndex], vertexIndicesInPart)
                s << (*_contextDagPaths)[partIndex].fullPathName().asChar()

                _objectsSelected = True

    MGlobal.displayError(s.str().c_str())

    MessageBox(0, s.str().c_str(), messageBoxTitle.str().c_str(), MB_OK)
    return CONTINUE
