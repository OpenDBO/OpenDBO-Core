# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport/ValidationHandler.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport/ValidationHandler.cpp` (319 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from Max import *  # noqa: F403 (it is fine)

# #undef assert
from platform_common.Header import *  # noqa: F403 (it is fine)
from ValidationHandler import *  # noqa: F403 (it is fine)
from MeshesForSelectionSet import *  # noqa: F403 (it is fine)
from ExecuteMaxScript import *  # noqa: F403 (it is fine)
from libs.Exporter_Common.interface.CombinedFaceVertexMeshes import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)
from common.STL.sstream import *  # noqa: F403 (it is fine)

void: "static" = None
def SelectFace(ip, nodeName, faceIndex):
    s: "std.ostringstream" = None
    s << "setFaceSelection $'"
    s << nodeName
    s << "' #{"
    s << faceIndex + 1
    s << "}"
    list command(s.str().size()+1)
    i: "size_t" = None
    for i in range(0, s.str().size()):
        command[i] = s.str()[i]
    command[i] = 0
    ExecuteMaxScript(ip, command.front())

void: "static" = None
def SelectFaces(ip, nodeName, faces):
    s: "std.ostringstream" = None
    s << "setFaceSelection $'"
    s << nodeName
    s << "' #("; tSigned32 i; for(i = 0; i < faces.size(); i += 1)
    list command(s.str().size()+1)
    for i in range(0, s.str().size()):
        command[i] = s.str()[i]
    command[i] = 0
    ExecuteMaxScript(ip, command.front())

void: "static" = None
def SelectVertices(ip, nodeName, vertices):
    s: "std.ostringstream" = None
    s << "setVertSelection $'"
    s << nodeName
    s << "' #("; tSigned32 i; for(i = 0; i < vertices.size(); i += 1)
    list command(s.str().size()+1)
    for i in range(0, s.str().size()):
        command[i] = s.str()[i]
    command[i] = 0
    ExecuteMaxScript(ip, command.front())

void
def logString(self, toLog):
    if not _logFile:
        return
    written = fwrite(toLog.c_str(), 1, toLog.length(), _logFile)
    if written != toLog.length():
        Error("Warning", "PathEngine 3DS Max exporter error handler: fwrite failed when writing to log file. Will not attempt to write further errors to this log file.")
        fclose(_logFile)  # already an error, so no point really in checking return value
        _logFile = 0
    else:
        error = fflush(_logFile)
        if error:
            Error("Warning", "PathEngine 3DS Max exporter error handler: fflush returned non-zero.")

void
def logErrorIfLogEnabled(self, title, description):
    if not _logToFileEnabled:
        return
    if not _attemptedToOpenLogFile:
        _attemptedToOpenLogFile = True
        _logFile = fopen(_logFileName.c_str(), "wb")
        if not _logFile:
            Error("Warning", "PathEngine 3DS Max exporter error handler: Failed to open error log file. Errors will not be logged.")
    logString(title)
    logString("\n")
    logString(description)
    logString("\n")

def __del__(self):
    assertD(_contextDescription == 0)
    assertD(not _logToFileEnabled)

void
def enableLogToFile(self, logFileName):
    assertD(not _logToFileEnabled)
    _logToFileEnabled = True
    _logFileName = logFileName
    _attemptedToOpenLogFile = False
    _logFile = 0
void
def disableLogToFile(self):
    assertD(_logToFileEnabled)
    _logToFileEnabled = False
    if _logFile:
        error = fclose(_logFile)
        if error:
            Error("Warning", "PathEngine 3DS Max exporter error handler: Error closing error log file.")

iErrorHandler.eAction
def handle(self, errorType, errorString, attributes):
    s: "std.ostringstream" = None
    s << "An error was reported by PathEngine:\n"
    s << errorString
    if _contextDescription:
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

        if _meshes:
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
                if _contextCombinedMeshes:
                    assertR(partIndex == 0)
                    i: "tSigned32" = None
                    for i in range(0, SizeL(faceIndicesInPart)):
                        _contextCombinedMeshes.getOriginalMeshAndIndexForFace(faceIndicesInPart[i], partIndex, faceIndicesInPart[i])
                    for i in range(0, SizeL(vertexIndicesInPart)):
                        _contextCombinedMeshes.getOriginalMeshAndIndexForVertex(vertexIndicesInPart[i], partIndex, vertexIndicesInPart[i])

                nodeName = _meshes.name(partIndex)
                if _meshes.wasConverted(partIndex):
                    if not _wasConvertedErrorEmittedForThisContext:
                        s << "\n\nThese error attributes enable the error to be localised to specific geometry on object: '" << nodeName << "',"
                        s << " but this object is not a TriObject (and was converted automatically at start of export)."
                        s << "  In order to get feedback about the locality of this error convert this object manually to an editable mesh and then re-export."
                        _wasConvertedErrorEmittedForThisContext = True
                else:
                    if not faceIndicesInPart.empty() and not _facesSelectedForThisContext:
                        if faceIndicesInPart.size() > 1:
                            s << "\n\nFaces in " << nodeName << " will be selected to correspond to these attributes."
                        else:
                            s << "\n\nFace " << faceIndicesInPart[0] + 1 << " in " << nodeName << " will be selected to correspond to these attributes."

                        SelectFaces(_ip, nodeName, faceIndicesInPart)
                        _facesSelectedForThisContext = True
                    if not vertexIndicesInPart.empty() and not _vertsSelectedForThisContext:
                        s << "\n\nVertices in " << nodeName << " will be selected to correspond to these attributes."
                        SelectVertices(_ip, nodeName, vertexIndicesInPart)
                        _vertsSelectedForThisContext = True

    messageBoxTitle: "std.ostringstream" = None
    messageBoxTitle << "PathEngine error, type " << errorType

    if not _skipFurtherErrorsInThisContext:
        if _contextDescription:
            s << "\n\nSelect 'Yes' to continue to display message boxes for errors during this operation"
            s << "\nor 'No' to skip errors for the remainder of the operation."
            choice = MessageBox(0, s.str().c_str(), messageBoxTitle.str().c_str(), MB_YESNO)
            if choice == IDNO:
                _skipFurtherErrorsInThisContext = True
        else:
            # outside an error 'context'
            MessageBox(0, s.str().c_str(), messageBoxTitle.str().c_str(), MB_OK)

    logErrorIfLogEnabled(messageBoxTitle.str(), s.str())

    return CONTINUE
