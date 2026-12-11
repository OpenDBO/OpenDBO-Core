# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/ParseXML/TokenisedXMLInputStream.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/ParseXML/TokenisedXMLInputStream.cpp` (671 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.TokenisedXMLInputStream import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)

void: "static" = None
def ParseError(description):
    attributes: "cAttributesBuilder" = None
    attributes.add("errorcode","13")
    s = "Error parsing tokenised XML, "
    s += description
    Error("NonFatal", s.c_str(), attributes.get())

bool
def skipString(self, wasEmpty):
    startPosition = _bufferPosition
    while _bufferPosition < _bufferSize and _buffer[_bufferPosition] != 0:
        _bufferPosition += 1
    if _bufferPosition == _bufferSize:
        return False
    _bufferPosition += 1
    wasEmpty = (_buffer[startPosition] == 0)
    return True

bool
def readToken(self, tokenSize, result):
    if _bufferPosition == _bufferSize:
        return False
    if tokenSize == 1:
        result = _buffer[_bufferPosition += 1]
    else:
        assertD(tokenSize == 2)
        if _bufferPosition + 1 == _bufferSize:
            return False
        result = *(_buffer + _bufferPosition + 1)
        result <<= 8
        result += *(const unsigned char*)(_buffer + _bufferPosition)
        _bufferPosition += 2
    return True

bool
def peekToken(self, tokenSize, result):
    if _bufferPosition == _bufferSize:
        return False
    if tokenSize == 1:
        result = _buffer[_bufferPosition]
    else:
        assertD(tokenSize == 2)
        if _bufferPosition + 1 == _bufferSize:
            return False
        result = *(const signed char*)(_buffer + _bufferPosition + 1)
        result <<= 8
        result += *(const unsigned char*)(_buffer + _bufferPosition)
    return True

bool
def readValue(self, result):
    if _bufferSize < 4:
        return False
    if _bufferSize - 4 < _bufferPosition:
        return False
    result = *(const signed char*)(_buffer + _bufferPosition + 3)
    result <<= 8
    result += *(const unsigned char*)(_buffer + _bufferPosition + 2)
    result <<= 8
    result += *(const unsigned char*)(_buffer + _bufferPosition + 1)
    result <<= 8
    result += *(const unsigned char*)(_buffer + _bufferPosition)
    _bufferPosition += len(result)
    return True

bool
def readValue(self, result):
    if _bufferSize < 2:
        return False
    if _bufferSize - 2 < _bufferPosition:
        return False
    result = *(const signed char*)(_buffer + _bufferPosition + 1)
    result <<= 8
    result += *(const unsigned char*)(_buffer + _bufferPosition)
    _bufferPosition += len(result)
    return True

bool
def readValue(self, result):
    if _bufferSize < 1:
        return False
    if _bufferSize - 1 < _bufferPosition:
        return False
    result = *(const signed char*)(_buffer + _bufferPosition)
    _bufferPosition += len(result)
    return True

bool
def readValue(self, result):
    if _bufferSize < 4:
        return False
    if _bufferSize - 4 < _bufferPosition:
        return False
    result = *(const unsigned char*)(_buffer + _bufferPosition + 3)
    result <<= 8
    result += *(const unsigned char*)(_buffer + _bufferPosition + 2)
    result <<= 8
    result += *(const unsigned char*)(_buffer + _bufferPosition + 1)
    result <<= 8
    result += *(const unsigned char*)(_buffer + _bufferPosition)
    _bufferPosition += len(result)
    return True

bool
def readValue(self, result):
    if _bufferSize < 2:
        return False
    if _bufferSize - 2 < _bufferPosition:
        return False
    result = *(const unsigned char*)(_buffer + _bufferPosition + 1)
    result <<= 8
    result += *(const unsigned char*)(_buffer + _bufferPosition)
    _bufferPosition += len(result)
    return True

bool
def readValue(self, result):
    if _bufferSize < 1:
        return False
    if _bufferSize - 1 < _bufferPosition:
        return False
    result = *(const unsigned char*)(_buffer + _bufferPosition)
    _bufferPosition += len(result)
    return True



bool
def skipValue(self, size):
    if _bufferSize < size:
        return False
    if _bufferSize - size < _bufferPosition:
        return False
    _bufferPosition += size
    return True

bool
def skipAttributes(self):
    while 1:
        attribute: "tUnsigned32" = None
        if not readToken(_attributeSize, attribute):
            ParseError("reached buffer end while reading attribute token.")
            return False
        if attribute == 0:
            break
        attribute -= 1

        if attribute >= _attributes.size():
            ParseError("attribute token out of range.")
            return False

        if _attributeTypes[attribute] == 1:
            wasEmpty: "bool" = None
            if not skipString(wasEmpty):
                ParseError("reached buffer end while reading attribute value.")
                return False
        else:
            readOK: "bool" = None
            match _attributeTypes[attribute]:
                case _:
                    invalid()
                case 2:
                    readOK = skipValue(4)
                break
                case 3:
                    readOK = skipValue(2)
                break
                case 4:
                    readOK = skipValue(1)
                break
            if not readOK:
                ParseError("reached buffer end while reading attribute value.")
                return False
    return True

bool
def skipToCloseElement(self):
    while 1:
        elementIndex: "tUnsigned32" = None
        if not readToken(_elementSize, elementIndex):
            ParseError("reached buffer end while reading element token.")
            return False

        if elementIndex == 0:
            return True

        # start element
        elementIndex -= 1
        if elementIndex >= _elements.size():
            ParseError("element token out of range.")
            return False

        if not skipAttributes():
            return False

        # skip any contained elements

        if not skipToCloseElement():
            return False

def __init__(self, buffer, bufferSize):
    _buffer(buffer),
_bufferSize(bufferSize)
    _bad = False
    wasEmpty: "bool" = None

    # prescan elements and attributes so vectors can be presized

    _bufferPosition = 0
    tSigned32 elementsSize, attributesSize
        elementsSize = -1
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            elementsSize += 1
            if not skipString(wasEmpty):
                ParseError("reached buffer end while reading element strings.")
                _bad = True
                return
        while not wasEmpty:
            attributesSize = 0
        while 1:
            if _bufferPosition == _bufferSize:
                ParseError("reached buffer end while reading attribute type.")
                _bad = True
                return
            attributeType = _buffer[_bufferPosition += 1]
            if attributeType == 0:
                break
            if attributeType < 0 or attributeType > 7:
                ParseError("unsupported attribute type.")
                _bad = True
                return
            attributesSize += 1
            if not skipString(wasEmpty):
                ParseError("reached buffer end while reading attribute string.")
                _bad = True
                return
            if wasEmpty:
                ParseError("attribute string is empty.")
                _bad = True
                return

    _elements.resize(elementsSize)
    _attributes.resize(attributesSize)
    _attributeTypes.resize(attributesSize)

    _bufferPosition = 0

    i: "tSigned32" = None
    for i in range(0, elementsSize):
        _elements[i] = _buffer + _bufferPosition
        skipString(wasEmpty)
    _bufferPosition += 1

    for i in range(0, attributesSize):
        _attributeTypes[i] = _buffer[_bufferPosition += 1]
        _attributes[i] = _buffer + _bufferPosition
        skipString(wasEmpty)
    _bufferPosition += 1

    _elementSize = 1
    if _elements.size() >= 255:
        _elementSize += 1
    assertD(_elements.size() < 65535)

    _attributeSize = 1
    if _attributes.size() >= 255:
        _attributeSize += 1
    assertD(_attributes.size() < 65535)

    _nestedLevel = 0

const char *const*
def openElement(self, elementString):
    if _bad:
        return 0

    nextElementString: "char" = None
    while 1:
        nextElementString = peekNextElement()
        if not nextElementString:
            Error("NonFatal", "cTokenisedXMLInputStream::openElement() - element not found.")
            _bad = True
            return 0
        if strcmp(nextElementString, elementString):
            skipNextElement()
        else:
            return openNextElement()

void
def closeElement(self):
    if _bad:
        return

    if _nestedLevel == 0:
        ParseError("too many end elements.")
        _bad = True
        return
    _nestedLevel -= 1


    while peekNextElement():
        skipNextElement()

    elementIndex: "tUnsigned32" = None
    reachedEnd = not readToken(_elementSize, elementIndex)
    assertD(not reachedEnd)
    assertD(elementIndex == 0)

const char*
def peekNextElement(self):
    if _bad:
        return 0

    elementIndex: "tUnsigned32" = None
    if not peekToken(_elementSize, elementIndex):
        ParseError("reached buffer end while reading element token.")
        _bad = True
        return 0
    if elementIndex == 0:
        # current enclosing element ends
        return 0

    # start element
    elementIndex -= 1
    if elementIndex >= _elements.size():
        ParseError("element token out of range.")
        _bad = True
        return 0

    return _elements[elementIndex]

const char *const*
def openNextElement(self):
    assertD(not _bad)
    _nestedLevel += 1

    elementIndex: "tUnsigned32" = None
    reachedEnd = not readToken(_elementSize, elementIndex)
    assertD(not reachedEnd)
    assertD(elementIndex)
    elementIndex -= 1
    assertD(elementIndex < _elements.size())

    # get attributes
    _ab.clear()
    while 1:
        attribute: "tUnsigned32" = None
        if not readToken(_attributeSize, attribute):
            ParseError("reached buffer end while reading attribute token.")
            _bad = True
            return 0
        if attribute == 0:
            break
        attribute -= 1

        if attribute >= _attributes.size():
            ParseError("attribute token out of range.")
            _bad = True
            return False

        if _attributeTypes[attribute] == 1:
            _ab.add(_attributes[attribute], _buffer + _bufferPosition)
            wasEmpty: "bool" = None
            if not skipString(wasEmpty):
                ParseError("reached buffer end while reading attribute value.")
                _bad = True
                return False
        else:
            longValue: "tSigned32" = None
            unsignedLongValue: "tUnsigned32" = None
            #            float floatValue;
            readOK: "bool" = None
            match _attributeTypes[attribute]:
                case _:
                    invalid()
                case 2:
                    readOK = readValue(longValue)
                break
                case 3:
                    shortValue: "short" = None
                    readOK = readValue(shortValue)
                    longValue = tSigned32(shortValue)
                    break
                case 4:
                    charValue: "char" = None
                    readOK = readValue(charValue)
                    longValue = tSigned32(charValue)
                    break
                case 5:
                    readOK = readValue(unsignedLongValue)
                break
                case 6:
                    shortValue: "short" = None
                    readOK = readValue(shortValue)
                    unsignedLongValue = tUnsigned32(shortValue)
                    break
                case 7:
                    charValue: "char" = None
                    readOK = readValue(charValue)
                    unsignedLongValue = tUnsigned32(charValue)
                    break
                #            case 8:
                #                readOK = readValue(floatValue);
                #                break;
            if not readOK:
                ParseError("reached buffer end while reading attribute value.")
                return False
            match _attributeTypes[attribute]:
                case _:
                    case 2:
                        case 3:
                            case 4:
                                _ab.add(_attributes[attribute], longValue)
                break
                case 5:
                    case 6:
                        case 7:
                            _ab.add(_attributes[attribute], unsignedLongValue)
                break
                #            case 8:
                #                _ab.add(_attributes[attribute], floatValue);
                #                break;
    return _ab.get()

void
def skipNextElement(self):
    assertD(not _bad)
    _nestedLevel += 1

    elementIndex: "tUnsigned32" = None
    reachedEnd = not readToken(_elementSize, elementIndex)
    assertD(not reachedEnd)
    assertD(elementIndex)
    elementIndex -= 1
    assertD(elementIndex < _elements.size())

    if not skipAttributes():
        _bad = True
        return

    # skip any contained elements

    if not skipToCloseElement():
        _bad = True

bool
def good(self):
    return not _bad
bool
def atEnd(self):
    return _bufferSize == _bufferPosition
