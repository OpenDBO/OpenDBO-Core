# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/TokenisedXMLOutputStream.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/TokenisedXMLOutputStream.cpp` (529 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.TokenisedXMLOutputStream import *  # noqa: F403 (it is fine)
from platform_common.FloatPersistence import *  # noqa: F403 (it is fine)
from platform_common.ToAndFromByteBuffer import *  # noqa: F403 (it is fine)
from common.interface.iOutputStream_Operators import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.CLib.stdlib import *  # noqa: F403 (it is fine)
from common.STL.sstream import *  # noqa: F403 (it is fine)

# ========= stuff relating to the set of types supported

#1 - C string.
#2 - 32 bit signed integer.
#3 - 16 bit signed integer.
#4 - 8 bit signed integer.
#5 - 32 bit unsigned integer.
#6 - 16 bit unsigned integer.
#7 - 8 bit unsigned integer.

tSigned32: "static" = None
def SizeOfType(type):
    sizes = [0, 5, 4, 2, 1, 4, 2, 1]
    return sizes[type]

char: "static" = None
def SmallestTypeFor(value):
    result = 2
    if value <= 0x7fff and value >= -0x8000:
        result = 3
        if value <= 0x7f and value >= -0x80:
            result = 4
    return result
char: "static" = None
def SmallestTypeFor(value):
    result = 5
    if value <= 0xffff:
        result = 6
        if value <= 0xff:
            result = 7
    return result

char: "static" = None
def SmallestSignedTypeFor(value):
    ptr: "char" = None
    result = strtol(value, ptr, 10)
    if *ptr != 0:
        return 0
    oss: "std.ostringstream" = None
    oss << result
    if strcmp(value, oss.str().c_str()):
        return 0
    #    if(result > 0x7fffffffL || result < -0x7fffffffL - 1)
    #    {
    #        return 0;
    #    }
    return SmallestTypeFor(result)
char: "static" = None
def SmallestUnsignedTypeFor(value):
    ptr: "char" = None
    result = strtoul(value, ptr, 10)
    if *ptr != 0:
        return 0
    oss: "std.ostringstream" = None
    oss << result
    if strcmp(value, oss.str().c_str()):
        return 0
    #    if(result > 0xffffffffL)
    #    {
    #        return 0;
    #    }
    return SmallestTypeFor(result)

char: "static" = None
def SmallestTypeFor(value):
    smallest = 1
    candidate: "char" = None
    candidate = SmallestSignedTypeFor(value)
    if candidate and SizeOfType(candidate) < SizeOfType(smallest):
        smallest = candidate
    candidate = SmallestUnsignedTypeFor(value)
    if candidate and SizeOfType(candidate) < SizeOfType(smallest):
        smallest = candidate
    return smallest

char: "static" = None
def MostExpressiveType_GT(type1, type2):
    match type1:
        case _:
            invalid()
        case 1:
            return 1
        case 2:
            if type2 == 3 or type2 == 4 or type2 == 6 or type2 == 7:
                return type1
            return 1
        case 3:
            if type2 == 4 or type2 == 7:
                return type1
            #            if(type2 == 5 || type2 == 8)
            if type2 == 5:
                return type2
            return 1
        case 4:
            #            if(type2 == 5 || type2 == 6 || type2 == 8)
            if type2 == 5 or type2 == 6:
                return type2
            return 1
        case 5:
            if type2 == 6 or type2 == 7:
                return type1
            return 1
        case 6:
            assertD(type2 == 7)
            return type1
            #            if(type2 == 7)
            #            {
            #                return type1;
            #            }
            #            if(type2 == 8)
            #            {
            #                return type2;
            #            }
            #            return 1;
        #    case 7:
        #        {
        #            assertD(type2 == 8);
        #            return type2;
        #        }
char: "static" = None
def MostExpressiveType(type1, type2):
    if type1 > type2:
        return MostExpressiveType_GT(type2, type1)
    return MostExpressiveType_GT(type1, type2)

tSigned32: "static" = None
def As32BitSigned(value):
    ptr: "char" = None
    result = strtol(value, ptr, 10)
    assertD(*ptr == 0)
    return result
tUnsigned32: "static" = None
def As32BitUnsigned(value):
    ptr: "char" = None
    result = strtoul(value, ptr, 10)
    assertD(*ptr == 0)
    return result

void: "static" = None
def OutputAsType(value, type, os):
    if type == 1:
        os << value
        os << char(0)
        return
    buffer = [None] * 4  # was char[4]
    size = SizeOfType(type)
    if type >= 2 and type <= 4:
        l = As32BitSigned(value)
        SignedToByteBuffer(l, size, buffer)
    else:
        assertD(type >= 5 and type <= 7)
        ul = As32BitUnsigned(value)
        UnsignedToByteBuffer(ul, size, buffer)
    os.put(buffer, size)

void: "static" = None
def OutputAsType(value, type, os):
    asBytes = [None] * 4  # was char[4]
    match type:
        case _:
            invalid()
        case 1:
            # convert to string
            oss: "std.ostringstream" = None
            oss << value
            os << oss.str().c_str()
            os << char(0)
        break
        case 2:
            SignedToByteBuffer(value, 4, asBytes)
        os.put(asBytes, 4)
        break
        case 3:
            SignedToByteBuffer(value, 2, asBytes)
        os.put(asBytes, 2)
        break
        case 4:
            SignedToByteBuffer(value, 1, asBytes)
        os.put(asBytes, 1)
        break
        case 5:
            UnsignedToByteBuffer(tUnsigned32(value), 4, asBytes)
        os.put(asBytes, 4)
        break
        case 6:
            UnsignedToByteBuffer(tUnsigned32(value), 2, asBytes)
        os.put(asBytes, 2)
        break
        #    case 8:
        #        FloatToByteBuffer(static_cast<float>(value), asBytes);
        #        os.put(asBytes, 4);
        #        break;

void: "static" = None
def OutputAsType(value, type, os):
    asBytes = [None] * 4  # was char[4]
    match type:
        case _:
            invalid()
        case 1:
            # convert to string
            oss: "std.ostringstream" = None
            oss << value
            os << oss.str().c_str()
            os << char(0)
        break
        case 2:
            SignedToByteBuffer(tSigned32(value), 4, asBytes)
        os.put(asBytes, 4)
        break
        case 3:
            SignedToByteBuffer(tSigned32(value), 2, asBytes)
        os.put(asBytes, 2)
        break
        case 5:
            UnsignedToByteBuffer(value, 4, asBytes)
        os.put(asBytes, 4)
        break
        case 6:
            UnsignedToByteBuffer(value, 2, asBytes)
        os.put(asBytes, 2)
        break
        case 7:
            UnsignedToByteBuffer(value, 1, asBytes)
        os.put(asBytes, 1)
        break
        #    case 8:
        #        FloatToByteBuffer(static_cast<float>(value), asBytes);
        #        os.put(asBytes, 4);
        #        break;

#static void
#OutputAsType(float value, char type, iOutputStream& os)
#{
#    char asBytes[4];
#    switch(type)
#    {
#    default:
#        invalid();
#    case 1:
#        {
#        // convert to string
#            std::string persistent = FloatToPersistent(value);
#            os << persistent.c_str();
#            os << char(0);
#        }
#        break;
#    case 3:
#        SignedToByteBuffer(static_cast<tSigned32>(value), 2, asBytes);
#        os.put(asBytes, 2);
#        break;
#    case 4:
#        SignedToByteBuffer(static_cast<tSigned32>(value), 1, asBytes);
#        os.put(asBytes, 1);
#        break;
#    case 6:
#        UnsignedToByteBuffer(static_cast<tUnsigned32>(value), 2, asBytes);
#        os.put(asBytes, 2);
#        break;
#    case 7:
#        UnsignedToByteBuffer(static_cast<tUnsigned32>(value), 1, asBytes);
#        os.put(asBytes, 1);
#        break;
#    case 8:
#        FloatToByteBuffer(static_cast<float>(value), asBytes);
#        os.put(asBytes, 4);
#        break;
#    }
#}

# ========= end of stuff relating to the set of types supported

void
def AddOrUpdateAttributeAndType(self, attribute, type):
    i: "tSigned32" = None
    for i in range(0, SizeL(_attributes)):
        if strcmp(attribute, _attributes[i].c_str()) == 0:
            break
    if i == SizeL(_attributes):
        # not encountered yet, simply add with the specified type
        _attributes.push_back(str(attribute))
        _types.push_back(type)
        return
    if type == _types[i]:
        return
    _types[i] = MostExpressiveType(type, _types[i])

void
def openElement(self, element):
    _indent += 1
    i: "tSigned32" = None
    for i in range(0, SizeL(_elements)):
        if strcmp(element, _elements[i].c_str()) == 0:
            return
    _elements.push_back(str(element))
void
def addAttribute(self, attribute, value):
    type = SmallestTypeFor(value)
    AddOrUpdateAttributeAndType(attribute, type)
void
def addAttribute(self, attribute, value):
    type = SmallestTypeFor(value)
    AddOrUpdateAttributeAndType(attribute, type)
void
def addAttribute(self, attribute, value):
    type = SmallestTypeFor(value)
    AddOrUpdateAttributeAndType(attribute, type)
#void
#cElementAndAttributeEnumerator::addAttribute(const char* attribute, float value)
#{
#    //.... could check here whether value could be represented by an integer type
#    AddOrUpdateAttributeAndType(attribute, 8);
#}

void
def writeTo(self, os):
    i: "size_t" = None
    for i in range(0, _elements.size()):
        os << _elements[i].c_str()
        os << char(0)
    os << char(0)
    for i in range(0, _attributes.size()):
        os << _types[i]
        os << _attributes[i].c_str()
        os << char(0)
    os << char(0)

char: "static" = None
def GetIndexFor(lookup, value):
    i: "size_t" = None
    for i in range(0, lookup.size()):
        assertD(i < 126)
        if strcmp(value, lookup[i].c_str()) == 0:
            return char(i + 1)
    invalid()
    return 1

void
def openElement(self, element):
    if not _attributeListClosed:
        _os << char(0)
    index = GetIndexFor(_enumerator._elements, element)
    _os << index
    _attributeListClosed = False
void
def addAttribute(self, attribute, value):
    assertD(not _attributeListClosed)
    index = GetIndexFor(_enumerator._attributes, attribute)
    _os << index
    OutputAsType(value, _enumerator._types[index - 1], _os)
void
def addAttribute(self, attribute, value):
    assertD(not _attributeListClosed)
    index = GetIndexFor(_enumerator._attributes, attribute)
    _os << index
    OutputAsType(value, _enumerator._types[index - 1], _os)
void
def addAttribute(self, attribute, value):
    assertD(not _attributeListClosed)
    index = GetIndexFor(_enumerator._attributes, attribute)
    _os << index
    OutputAsType(value, _enumerator._types[index - 1], _os)
#void
#cTokenisedXMLOutputStream::addAttribute(const char* attribute, float value)
#{
#    assertD(!_attributeListClosed);
#    char index = GetIndexFor(_enumerator._attributes, attribute);
#    _os << index;
#    OutputAsType(value, _enumerator._types[index - 1], _os);
#}

void
def closeElement(self, element):
    if not _attributeListClosed:
        _os << char(0)
    _os << char(0)
    _attributeListClosed = True
