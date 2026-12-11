# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/ParseXML.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/ParseXML.cpp` (392 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2003
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.ParseXML import *  # noqa: F403 (it is fine)
from interface.iXMLHandler import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.Profiler import *  # noqa: F403 (it is fine)
from libs.Expat.interface.Expat import *  # noqa: F403 (it is fine)
from platform_common.ToAndFromByteBuffer import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.AttributesBuilder import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.sstream import *  # noqa: F403 (it is fine)
from common.CLib.string import *  # noqa: F403 (it is fine)

def StartCallBack(data, el, attr) -> None:
    p = data
    handler = (XML_GetUserData(p))
    handler.setCurrentLine(XML_GetCurrentLineNumber(p))
    after = handler.start(el, const(attr))
    XML_SetUserData(p,after)
def EndCallBack(data, el) -> None:
    p = data
    handler = (XML_GetUserData(p))
    handler.setCurrentLine(XML_GetCurrentLineNumber(p))
    after = handler.end()
    XML_SetUserData(p,after)

def ParseXML(buffer, bufferSize, handler) -> "bool":
    parsed: "bool" = None

    p = XML_ParserCreate(None)
    assertR(p)

    XML_SetElementHandler(p, StartCallBack, EndCallBack)
    XML_SetUserData(p, handler)
    XML_UseParserAsHandlerArg(p)

    parsed=XML_Parse(p, buffer, bufferSize, True)!=0

    if not parsed:
        attributes: "cAttributesBuilder" = None
        attributes.add("errorcode","8")
        attributes.add("line",XML_GetCurrentLineNumber(p))
        attributes.add("expat_error", XML_ErrorString(XML_GetErrorCode(p)))
        Error("NonFatal", "Error parsing XML.", attributes.get())
        return False

    XML_ParserFree(p)

    handler.completed()

    return True

def ParseError(description) -> None:
    attributes: "cAttributesBuilder" = None
    attributes.add("errorcode","13")
    s = "Error parsing tokenised XML, "
    s += description
    Error("NonFatal",s.c_str(),attributes.get())

#..... refactor - arrange this as stream input

def ReadString(buffer, bufferSize, bufferPosition, result) -> "bool":
    start_position = bufferPosition
    while bufferPosition < bufferSize and buffer[bufferPosition]!=0:
        bufferPosition += 1
    if bufferPosition == bufferSize:
        return False
    bufferPosition += 1
    result = str(buffer+start_position)
    return True
def SkipString(buffer, bufferSize, bufferPosition, wasEmpty) -> "bool":
    start_position = bufferPosition
    while bufferPosition < bufferSize and buffer[bufferPosition]!=0:
        bufferPosition += 1
    if bufferPosition == bufferSize:
        return False
    bufferPosition += 1
    wasEmpty = (buffer[start_position] == 0)
    return True

bool: "static" = None
def ReadSigned(buffer, bufferSize, bufferPosition, tokenSize, result):
    if bufferSize - bufferPosition < tUnsigned32(tokenSize):
        return False
    result = SignedFromByteBuffer(buffer + bufferPosition, tokenSize)
    bufferPosition += tokenSize
    return True
bool: "static" = None
def ReadUnsigned(buffer, bufferSize, bufferPosition, tokenSize, result):
    if bufferSize - bufferPosition < tUnsigned32(tokenSize):
        return False
    result = UnsignedFromByteBuffer(buffer + bufferPosition, tokenSize)
    bufferPosition += tokenSize
    return True

bool
def ParseTokenisedXML(buffer, bufferSize, handler):
    PROFILER_SCOPE("ParseTokenisedXML actually parsing")
    wasEmpty: "bool" = None

    # prescan elements and attributes so vectors can be presized

    bufferPosition = 0
    tSigned32 elementsSize, attributesSize
        elementsSize = -1
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            elementsSize += 1
            if not SkipString(buffer, bufferSize, bufferPosition, wasEmpty):
                ParseError("reached buffer end while reading element strings.")
                return False
        while not wasEmpty:
            attributesSize = 0
        while 1:
            if bufferPosition == bufferSize:
                ParseError("reached buffer end while reading attribute type.")
                return False
            attributeType = buffer[bufferPosition += 1]
            if attributeType == 0:
                break
            if attributeType < 0 or attributeType > 7:
                ParseError("unsupported attribute type.")
                return False
            attributesSize += 1
            if not SkipString(buffer, bufferSize, bufferPosition, wasEmpty):
                ParseError("reached buffer end while reading attribute string.")
                return False
            if wasEmpty:
                ParseError("attribute string is empty.")
                return False

    list elements(elementsSize)
    list attributes(attributesSize)
    list attributeTypes(attributesSize)

    bufferPosition = 0

    i: "tSigned32" = None
    for i in range(0, elementsSize):
        elements[i] = buffer + bufferPosition
        SkipString(buffer, bufferSize, bufferPosition, wasEmpty)
    bufferPosition += 1

    for i in range(0, attributesSize):
        attributeTypes[i] = buffer[bufferPosition += 1]
        attributes[i] = buffer + bufferPosition
        SkipString(buffer, bufferSize, bufferPosition, wasEmpty)
    bufferPosition += 1

    element_size = 1
    if elements.size()>=255:
        element_size += 1
    assertD(elements.size()<65535)

    attribute_size = 1
    if attributes.size()>=255:
        attribute_size += 1
    assertD(attributes.size()<65535)

    nestedLevel = 0
    currentHandler = &handler

    ab: "cAttributesBuilder" = None

    while bufferPosition < bufferSize:
        element: "tUnsigned32" = None
        if not ReadUnsigned(buffer, bufferSize, bufferPosition, element_size, element):
            ParseError("reached buffer end while reading element token.")
            return False

        if element == 0:
            # end element
            if nestedLevel == 0:
                ParseError("too many end elements.")
                return False
            currentHandler = currentHandler.end()
            nestedLevel -= 1
            continue

        # start element
        element -= 1
        if element >= elements.size():
            ParseError("element token out of range.")
            return False

        # get attributes
        ab.clear()
        while 1:
            attribute: "tUnsigned32" = None
            if not ReadUnsigned(buffer, bufferSize, bufferPosition, attribute_size, attribute):
                ParseError("reached buffer end while reading attribute token.")
                return False
            if attribute == 0:
                break
            attribute -= 1

            if attribute >= attributes.size():
                ParseError("attribute token out of range.")
                return False

            if attributeTypes[attribute]==1:
                ab.add(attributes[attribute], buffer + bufferPosition)
                if not SkipString(buffer, bufferSize, bufferPosition, wasEmpty):
                    ParseError("reached buffer end while reading attribute value.")
                    return False
            else:
                longValue: "tSigned32" = None
                unsignedLongValue: "tUnsigned32" = None
                #                float floatValue;
                read_ok: "bool" = None
                match attributeTypes[attribute]:
                    case _:
                        invalid()
                    case 2:
                        read_ok = ReadSigned(buffer, bufferSize, bufferPosition, 4, longValue)
                    break
                    case 3:
                        read_ok = ReadSigned(buffer, bufferSize, bufferPosition, 2, longValue)
                    break
                    case 4:
                        read_ok = ReadSigned(buffer, bufferSize, bufferPosition, 1, longValue)
                    break
                    case 5:
                        read_ok = ReadUnsigned(buffer, bufferSize, bufferPosition, 4, unsignedLongValue)
                    break
                    case 6:
                        read_ok = ReadUnsigned(buffer, bufferSize, bufferPosition, 2, unsignedLongValue)
                    break
                    case 7:
                        read_ok = ReadUnsigned(buffer, bufferSize, bufferPosition, 1, unsignedLongValue)
                    break
                    #                case 8:
                    #                    read_ok = ReadFloat(buffer, bufferSize, bufferPosition, floatValue);
                    #                    break;
                if not read_ok:
                    ParseError("reached buffer end while reading attribute value.")
                    return False
                match attributeTypes[attribute]:
                    case _:
                        case 2:
                            case 3:
                                case 4:
                                    PROFILER_SCOPE("ParseTokenisedXML integer attribute add")
                                    ab.add(attributes[attribute], longValue)
                    break
                    case 5:
                        case 6:
                            case 7:
                                PROFILER_SCOPE("ParseTokenisedXML integer attribute add")
                                ab.add(attributes[attribute], unsignedLongValue)
                    break
                    #                case 8:
                    #                    ab.add(attributes[attribute], floatValue);
                    #                    break;

        PROFILER_CHANGES("ParseTokenisedXML calling to handler->start()")
        currentHandler = currentHandler.start(elements[element], ab.get())
        PROFILER_CHANGES("ParseTokenisedXML actually parsing")
        nestedLevel += 1

    if nestedLevel != 0:
        ParseError("reached buffer end without closing all opened elements.")
        return False

    PROFILER_CHANGES("ParseTokenisedXML calling to handler->completed()")
    handler.completed()
    return True

bool
def ParseXML(format, buffer, bufferSize, handler):
    if strcmp(format, "xml") == 0:
        return ParseXML(buffer, bufferSize, handler)
    else:
        assertD(strcmp(format, "tok") == 0)
        return ParseTokenisedXML(buffer, bufferSize, handler)
