# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/QueryLoggingWrapper/Logger.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/QueryLoggingWrapper/Logger.cpp` (348 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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
from Logger import *  # noqa: F403 (it is fine)
from WrapperManagement import *  # noqa: F403 (it is fine)
from platform_common.ToAndFromByteBuffer import *  # noqa: F403 (it is fine)
from platform_common.Timer import *  # noqa: F403 (it is fine)
from platform_common.LoadSaveBinary import *  # noqa: F403 (it is fine)
from common.VectorBuildingOutputStream import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.STL.sstream import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

gLogger: "cLogger" = None

void
def writeBuffer(self):
    if _file:
        entrySize = SizeL(_buffer)
        assertD(entrySize < 0xffff)
        UnsignedToByteBuffer(tUnsigned32(entrySize), 2, _buffer.front())
        written = fwrite(_buffer.front(), 1, _buffer.size(), _file)
        if written != _buffer.size():
            Error("Warning", "Query Logging Wrapper: fwrite failed, switching to pass-through mode.")
            fclose(_file)  # already an error, so no point really in checking return value
            _file = 0
        else:
            error = fflush(_file)
            if error:
                Error("Warning", "Query Logging Wrapper: fflush() returned non-zero.")
    _buffer.resize(0)
void
def signedToBuffer(self, value, tokenSize):
    sizeBefore = SizeL(_buffer)
    _buffer.resize(sizeBefore + tokenSize)
    SignedToByteBuffer(value, tokenSize, _buffer[sizeBefore])
void
def unsignedToBuffer(self, value, tokenSize):
    sizeBefore = SizeL(_buffer)
    _buffer.resize(sizeBefore + tokenSize)
    UnsignedToByteBuffer(value, tokenSize, _buffer[sizeBefore])
void
def boolToBuffer(self, value):
    sizeBefore = SizeL(_buffer)
    _buffer.resize(sizeBefore + 1)
    SignedToByteBuffer(value, 1, _buffer[sizeBefore])
void
def pointerToBuffer(self, voidPointer):
    assertC(len(voidPointer) == 4)
    asUL = voidPointer
    assertD((asUL & 1) == 0)
    unsignedToBuffer(asUL, 4)

void
def initialise(self):
    _file = fopen("queryLog.bin", "wb")
    if not _file:
        Error("Warning", "Query Logging Wrapper: Could not open 'queryLog.bin' for writing, switching to pass-through mode.")
    _queryCount = 0
    _fileIndex_DataBuffer = 1
    _fileIndex_SourceContent = 1
void
def shutdown(self):
    if _file:
        error = fclose(_file)
        if error:
            Error("Warning", "Query Logging Wrapper: Error closing 'queryLog.bin'.")

tUnsigned32
def methodEntry(self, interfaceIndex, methodIndex, interfacePointer):
    _mutex.lock()
    assertD(_buffer.empty())
    assertD(interfaceIndex < 128)
    _buffer.resize(2)  # reserve space for entry size
    signedToBuffer(interfaceIndex, 1)
    signedToBuffer(methodIndex, 1)
    unsignedToBuffer(_queryCount, 4)
    pointerToBuffer(interfacePointer)
    assertC(TIMESTAMP_BYTE_SIZE == 6)
    sizeBefore = SizeL(_buffer)
    _buffer.resize(_buffer.size() + TIMESTAMP_BYTE_SIZE)
    GetTimeStamp(_buffer[sizeBefore])
    return _queryCount
void
def methodEntry_Completed(self):
    writeBuffer()
    _queryCount += 1
    _mutex.unlock()
void
def methodExit(self, interfaceIndex, methodIndex, queryCount, interfacePointer):
    _mutex.lock()
    assertD(_buffer.empty())
    assertD(interfaceIndex < 128)
    _buffer.resize(2)  # reserve space for entry size
    signedToBuffer(-1 - interfaceIndex, 1)
    signedToBuffer(methodIndex, 1)
    unsignedToBuffer(queryCount, 4)
    pointerToBuffer(interfacePointer)
    assertC(TIMESTAMP_BYTE_SIZE == 6)
    sizeBefore = SizeL(_buffer)
    _buffer.resize(_buffer.size() + TIMESTAMP_BYTE_SIZE)
    GetTimeStamp(_buffer[sizeBefore])
void
def methodExit_Completed(self):
    writeBuffer()
    _mutex.unlock()

void
def log(self, value):
    valueAsLong = value ? 1 : 0
    signedToBuffer(valueAsLong, 1)
void
def log(self, value):
    signedToBuffer(value, 4)
void
def log(self, value):
    unsignedToBuffer(value, 4)
void
def log(self, value):
    sizeBefore = SizeL(_buffer)
    _buffer.resize(sizeBefore + FLOAT_BYTE_SIZE)
    FloatToByteBuffer(value, _buffer[sizeBefore])
void
def log(self, string):
    len = strlen(string)
    assertD(len <= 0xffff)
    unsignedToBuffer(tUnsigned32(len), 2)
    sizeBefore = SizeL(_buffer)
    _buffer.resize(sizeBefore + len)
    strcpy(_buffer[sizeBefore], string)

void
def log(self, attributes):
    if attributes:
        while *attributes:
            assertD(attributes[1])
            nameLen = strlen(attributes[0])
            assertD(nameLen > 0)
            assertD(nameLen <= 0xffff)
            unsignedToBuffer(tUnsigned32(nameLen), 2)
                sizeBefore = SizeL(_buffer)
                _buffer.resize(sizeBefore + nameLen)
                strcpy(_buffer[sizeBefore], attributes[0])
            valueLen = strlen(attributes[1])
            assertD(valueLen <= 0xffff)
            unsignedToBuffer(tUnsigned32(valueLen), 2)
                sizeBefore = SizeL(_buffer)
                _buffer.resize(sizeBefore + valueLen)
                strcpy(_buffer[sizeBefore], attributes[1])
            attributes += 2
    endMarker = 0
    unsignedToBuffer(endMarker, 2)

void
def log(self, point):
    signedToBuffer(point[0], 4)
    signedToBuffer(point[1], 4)
    signedToBuffer(point[2], 4)

void
def log(self, point):
    log(point[0])
    log(point[1])
    log(point[2])

void
def log(self, position):
    signedToBuffer(position.cell, 4)
    signedToBuffer(position.x, 4)
    signedToBuffer(position.y, 4)
void
def log(self, range):
    signedToBuffer(range.minX, 4)
    signedToBuffer(range.minY, 4)
    signedToBuffer(range.maxX, 4)
    signedToBuffer(range.maxY, 4)

void
def log(self, voidPointer):
    pointerToBuffer(voidPointer)
void
def logCollidingLine(self, coords):
    i: "tSigned32" = None
    for i in range(0, 4):
        signedToBuffer(coords[i], 4)
void
def logCollisionShape(self, numberOfPoints, coordinateData):
    signedToBuffer(numberOfPoints, 4)
    i: "tSigned32" = None
    for i in range(0, numberOfPoints * 2):
        signedToBuffer(coordinateData[i], 4)
void
def logDataBuffer(self, dataBuffer, bufferSize):
    oss: "std.stringstream" = None
    oss << "loggedDataBuffer" << _fileIndex_DataBuffer << ".bin"
    success = SaveBinary(oss.str().c_str(), dataBuffer, bufferSize)
    unsignedToBuffer(_fileIndex_DataBuffer, 2)
    _fileIndex_DataBuffer += 1
void
def logPathBuffers(self, positionsBuffer, connectionIndicesBuffer, pathLength):
    signedToBuffer(pathLength, 4)
    i: "tSigned32" = None
    for i in range(0, pathLength):
        signedToBuffer(positionsBuffer[i].cell, 4)
        signedToBuffer(positionsBuffer[i].x, 4)
        signedToBuffer(positionsBuffer[i].y, 4)
    connectionIndicesBufferNonZero = (connectionIndicesBuffer != 0)
    boolToBuffer(connectionIndicesBufferNonZero)
    if connectionIndicesBufferNonZero:
        while True:  # was: for(i = 0; i + 1 < pathLength; ++i)  TODO(snake): figure out what this loop does
            signedToBuffer(connectionIndicesBuffer[i], 4)
void
def logSourceContent(self, geometryObjectPointers, numberOfGeometryObjects):
    pathEngine = ExtractWrappedSingleton()
    os: "cVectorBuildingOutputStream" = None
    pathEngine.saveContentData(geometryObjectPointers, numberOfGeometryObjects, "tok", os)
    oss: "std.stringstream" = None
    oss << "loggedSourceContent" << _fileIndex_SourceContent << ".bin"
    success = SaveBinary(oss.str().c_str(), os._buffer)
    unsignedToBuffer(_fileIndex_SourceContent, 2)
    _fileIndex_SourceContent += 1
void
def logAgentVector(self, resultsBuffer, numberOverlapped):
    signedToBuffer(numberOverlapped, 4)
    i: "tSigned32" = None
    for i in range(0, numberOverlapped):
        pointerToBuffer(void(resultsBuffer[i]))
void
def logContentChunkInstanceVector(self, instancePointers, numberOfInstances):
    signedToBuffer(numberOfInstances, 4)
    i: "tSigned32" = None
    for i in range(0, numberOfInstances):
        nonConstPointer = iContentChunkInstance(instancePointers[i])
        pointerToBuffer(void(nonConstPointer))
void
def logLongVector(self, resultsBuffer, numberOverlapped):
    signedToBuffer(numberOverlapped, 4)
    i: "tSigned32" = None
    for i in range(0, numberOverlapped):
        signedToBuffer(resultsBuffer[i], 4)
