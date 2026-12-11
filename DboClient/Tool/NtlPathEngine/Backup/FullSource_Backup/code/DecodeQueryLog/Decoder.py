# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/DecodeQueryLog/Decoder.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/DecodeQueryLog/Decoder.cpp` (547 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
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
from Decoder import *  # noqa: F403 (it is fine)
from platform_common.ToAndFromByteBuffer import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.interface.iXMLOutputStream import *  # noqa: F403 (it is fine)
from common.FormatTimeStamp import *  # noqa: F403 (it is fine)
from common.STL.sstream import *  # noqa: F403 (it is fine)

tSigned32
def decodeSigned(self, tokenSize):
    if _overran:
        return 0
    if tUnsigned32(tokenSize) > _remainingSize:
        _overran = True
        return 0
    result = SignedFromByteBuffer(_bufferPosition, tokenSize)
    _bufferPosition += tokenSize
    _remainingSize -= tokenSize
    return result
tUnsigned32
def decodeUnsigned(self, tokenSize):
    if _overran:
        return 0
    if tUnsigned32(tokenSize) > _remainingSize:
        _overran = True
        return 0
    result = UnsignedFromByteBuffer(_bufferPosition, tokenSize)
    _bufferPosition += tokenSize
    _remainingSize -= tokenSize
    return result
bool
def decodeBool(self):
    result = decodeSigned(1)
    return result != 0
float
def decodeFloat(self):
    if _overran:
        return 0
    if FLOAT_BYTE_SIZE > _remainingSize:
        _overran = True
        return 0
    result = FloatFromByteBuffer(_bufferPosition)
    _bufferPosition += FLOAT_BYTE_SIZE
    _remainingSize -= FLOAT_BYTE_SIZE
    return result
str
def decodeString(self):
    len = decodeUnsigned(2)
    if _overran or len > _remainingSize:
        _overran = True
        return ""
    str result(_bufferPosition, len)
    _bufferPosition += len
    _remainingSize -= len
    return result

void
def decodeTimeStamp(self):
    if _overran:
        return
    if 6 > _remainingSize:
        _overran = True
        return
    formatted = FormatTimeStamp(_bufferPosition)
    _bufferPosition += 6
    _remainingSize -= 6
    _os.addAttribute("timeStamp", formatted.c_str())


void
def decodeMethodInfo(self, interfaceIndex, methodIndex, methodEntry):
    interfaceIndex = decodeSigned(1)
    methodEntry = True
    if interfaceIndex < 0:
        interfaceIndex = -1 - interfaceIndex
        methodEntry = False
    methodIndex = decodeSigned(1)

    _methodEntry = methodEntry
    if _methodEntry:
        _os.openElement("methodEntry")
    else:
        _os.openElement("methodExit")

    queryIndex = decodeUnsigned(4)
    if _overran:
        return
    _os.addAttribute("queryIndex", queryIndex)

    thisPointer = decodeUnsigned(4)
    if _overran:
        return
        oss: "std.ostringstream" = None
        oss.setf(std.ios_base.hex, std.ios_base.basefield)
        oss << "0x" << thisPointer
        _os.addAttribute("thisPointer", oss.str().c_str())

    decodeTimeStamp()

def __init__(self, buffer, bufferLength, os, interfaceIndex, methodIndex, methodEntry, recordSize):
    _bufferPosition(buffer),
_remainingSize(bufferLength),
_overran(False),
_os(os)
    if _remainingSize <= 2:
        _overran = True
        return
    recordSize = decodeUnsigned(2)
    if _overran:
        return
    assertR(recordSize > 2)
    if _remainingSize < recordSize - 2:
        _overran = True
        return
    _remainingSize = recordSize - 2
    decodeMethodInfo(interfaceIndex, methodIndex, methodEntry)

bool
def overran(self):
    return _overran
bool
def empty(self):
    return _remainingSize == 0

void
def writeInterfaceName(self, name):
    _os.addAttribute("interface", name)
void
def writeMethodName(self, name):
    _os.addAttribute("method", name)

void
def decode_bool(self, name):
    valueAsLong = decodeSigned(1)
    _os.openElement("bool")
    _os.addAttribute("name", name)
    if valueAsLong:
        _os.addAttribute("value", "true")
    else:
        _os.addAttribute("value", "false")
    _os.closeElement("bool")
void
def decode_tSigned32(self, name):
    _os.openElement("tSigned32")
    _os.addAttribute("name", name)
    value = decodeSigned(4)
    _os.addAttribute("value", value)
    _os.closeElement("tSigned32")
void
def decode_tUnsigned32(self, name):
    _os.openElement("tUnsigned32")
    _os.addAttribute("name", name)
    value = decodeSigned(4)
    _os.addAttribute("value", value)
    _os.closeElement("tUnsigned32")
void
def decode_float(self, name):
    _os.openElement("float")
    _os.addAttribute("name", name)
    value = decodeFloat()
    os: "std.ostringstream" = None
    os << value
    _os.addAttribute("value", os.str().c_str())
    _os.closeElement("float")
void
def decode_const_char_star(self, name):
    _os.openElement("string")
    _os.addAttribute("name", name)
    value = decodeString()
    _os.addAttribute("value", value.c_str())
    _os.closeElement("string")
void
def decode_const_char__starconst_star(self, name):
    _os.openElement("attributes")
    _os.addAttribute("name", name)
    while 1:
        attribute = decodeString()
        if attribute.empty():
            break
        value = decodeString()
        attributeWithPrefix = "_" + attribute
        _os.addAttribute(attributeWithPrefix.c_str(), value.c_str())
    _os.closeElement("attributes")
void
def decode_const_tSigned32_star(self, name):
    _os.openElement("point3L")
    _os.addAttribute("name", name)
    _os.addAttribute("x", decodeSigned(4))
    _os.addAttribute("y", decodeSigned(4))
    _os.addAttribute("z", decodeSigned(4))
    _os.closeElement("point3L")
void
def decode_const_float_star(self, name):
    _os.openElement("point3F")
    _os.addAttribute("name", name)
        value = decodeFloat()
        os: "std.ostringstream" = None
        os << value
        _os.addAttribute("x", os.str().c_str())
        value = decodeFloat()
        os: "std.ostringstream" = None
        os << value
        _os.addAttribute("y", os.str().c_str())
        value = decodeFloat()
        os: "std.ostringstream" = None
        os << value
        _os.addAttribute("z", os.str().c_str())
    _os.closeElement("point3F")
void
def decode_void_star(self, name):
    _os.openElement("voidPointer")
    _os.addAttribute("name", name)
    _os.addAttribute("value", decodeUnsigned(4))
    _os.closeElement("voidPointer")
void
def decode_cPosition(self, name):
    _os.openElement("cPosition")
    _os.addAttribute("name", name)
    _os.addAttribute("cell", decodeSigned(4))
    _os.addAttribute("x", decodeSigned(4))
    _os.addAttribute("y", decodeSigned(4))
    _os.closeElement("cPosition")
void
def decode_cHorizontalRange(self, name):
    _os.openElement("cHorizontalRange")
    _os.addAttribute("name", name)
    _os.addAttribute("minX", decodeSigned(4))
    _os.addAttribute("minY", decodeSigned(4))
    _os.addAttribute("maxX", decodeSigned(4))
    _os.addAttribute("maxY", decodeSigned(4))
    _os.closeElement("cHorizontalRange")

void
def decodeAPIObject(self, name):
    _os.openElement("APIObject")
    _os.addAttribute("name", name)
        oss: "std.ostringstream" = None
        oss.setf(std.ios_base.hex, std.ios_base.basefield)
        oss << "0x" << decodeUnsigned(4)
        _os.addAttribute("pointer", oss.str().c_str())
    _os.closeElement("APIObject")
void
def decodeCallBack(self, name):
    _os.openElement("CallBack")
    _os.addAttribute("name", name)
        oss: "std.ostringstream" = None
        oss.setf(std.ios_base.hex, std.ios_base.basefield)
        oss << "0x" << decodeUnsigned(4)
        _os.addAttribute("pointer", oss.str().c_str())
    _os.closeElement("CallBack")
void
def decodeClassCallBack(self, name):
    _os.openElement("ClassCallBack")
    _os.addAttribute("name", name)
        oss: "std.ostringstream" = None
        oss.setf(std.ios_base.hex, std.ios_base.basefield)
        oss << "0x" << decodeUnsigned(4)
        _os.addAttribute("pointer", oss.str().c_str())
    _os.closeElement("ClassCallBack")
void
def decodeCollidingLine(self):
    _os.openElement("CollidingLine")
    os: "std.ostringstream" = None
    i: "tSigned32" = None
    for i in range(0, 4):
        if i:
            os << ','
        os << decodeSigned(4)
    _os.addAttribute("coords", os.str().c_str())
    _os.closeElement("CollidingLine")
void
def decodeCollisionShape(self):
    _os.openElement("CollisionShape")
    numberOfPoints = decodeSigned(4)
    os: "std.ostringstream" = None
    i: "tSigned32" = None
    for i in range(0, numberOfPoints):
        if i:
            os << ','
        os << decodeSigned(4)
        os << ','
        os << decodeSigned(4)
    _os.addAttribute("coords", os.str().c_str())
    _os.closeElement("CollisionShape")
void
def decodeDataBuffer(self):
    _os.openElement("DataBuffer")
    fileIndex = decodeUnsigned(2)
    if fileIndex:
        _os.addAttribute("fileIndex", fileIndex)
    else:
        _os.addAttribute("fileIndex", "notSaved")
    _os.closeElement("DataBuffer")
void
def decodePathBuffers(self):
    _os.openElement("PathBuffers")
    pathLength = decodeSigned(4)
    _os.addAttribute("pathLength", pathLength)
    _os.openElement("positions")
    i: "tSigned32" = None
    for i in range(0, pathLength):
        _os.openElement("position")
        _os.addAttribute("cell", decodeSigned(4))
        _os.addAttribute("x", decodeSigned(4))
        _os.addAttribute("y", decodeSigned(4))
        _os.closeElement("position")
    _os.closeElement("positions")
    connectionIndicesBufferNonZero = decodeBool()
    if connectionIndicesBufferNonZero:
        _os.openElement("connectionIndices")
        assertD(pathLength > 1)
        while True:  # was: for(i = 0; i + 1 < pathLength; ++i)  TODO(snake): figure out what this loop does
            _os.openElement("connectionIndex")
            _os.addAttribute("value", decodeSigned(4))
            _os.closeElement("connectionIndex")
        _os.closeElement("connectionIndices")
    _os.closeElement("PathBuffers")
void
def decodeSourceContent(self):
    _os.openElement("SourceContent")
    fileIndex = decodeUnsigned(2)
    if fileIndex:
        _os.addAttribute("fileIndex", fileIndex)
    else:
        _os.addAttribute("fileIndex", "notSaved")
    _os.closeElement("SourceContent")
void
def decodeAgentVector(self):
    _os.openElement("AgentVector")
    number = decodeSigned(4)
    i: "tSigned32" = None
    for i in range(0, number):
        _os.openElement("agent")
            oss: "std.ostringstream" = None
            oss.setf(std.ios_base.hex, std.ios_base.basefield)
            oss << "0x" << decodeUnsigned(4)
            _os.addAttribute("pointer", oss.str().c_str())
        _os.closeElement("agent")
    _os.closeElement("AgentVector")
void
def decodeContentChunkInstanceVector(self):
    _os.openElement("ContentChunkInstanceVector")
    number = decodeSigned(4)
    i: "tSigned32" = None
    for i in range(0, number):
        _os.openElement("instance")
            oss: "std.ostringstream" = None
            oss.setf(std.ios_base.hex, std.ios_base.basefield)
            oss << "0x" << decodeUnsigned(4)
            _os.addAttribute("pointer", oss.str().c_str())
        _os.closeElement("instance")
    _os.closeElement("ContentChunkInstanceVector")

void
def decodeLongVector(self):
    _os.openElement("LongVector")
    number = decodeSigned(4)
    i: "tSigned32" = None
    for i in range(0, number):
        _os.openElement("entry")
        _os.addAttribute("value", decodeSigned(4))
        _os.closeElement("entry")
    _os.closeElement("LongVector")

void
def writeRecordEnd(self):
    if _methodEntry:
        _os.closeElement("methodEntry")
    else:
        _os.closeElement("methodExit")
