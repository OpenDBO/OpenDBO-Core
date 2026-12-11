# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlSimpleDOM.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlSimpleDOM.cpp` (210 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from Precomp_NtlPathEngine import *  # noqa: F403 (it is fine)
from NtlSimpleDOM import *  # noqa: F403 (it is fine)

# #pragma warning(disable : 4786)

##include <stdlib.h>

from NtlPathEngineLog import *  # noqa: F403 (it is fine)

def clear(self) -> None:
    _name = ""
    _attributes.clear()
    _children.clear()

def hasAttribute(self, attribute) -> "bool":
    return _attributes.find(attribute) != _attributes.end()

def getAttribute(self, attribute) -> "str":
    i = _attributes.find(attribute)
    if i == _attributes.end():
        return ""
    return i.second

def attributeAsLong(self, attribute) -> "long":
    value = getAttribute(attribute)
    #assertD(!value.empty());
    ptr: "char" = None
    result = strtol(value.c_str(), ptr, 10)
    # assertD(*ptr == 0);
    return result
def attributeAsLongWithDefault(self, attribute, defaultValue) -> "long":
    if not hasAttribute(attribute):
        return defaultValue
    value = getAttribute(attribute)
    # assertD(!value.empty());
    ptr: "char" = None
    result = strtol(value.c_str(), ptr, 10)
    # assertD(*ptr == 0);
    return result
float
def attributeAsFloat(self, attribute):
    value = getAttribute(attribute)
    # assertD(!value.empty());
    ptr: "char" = None
    result = float(strtod(value.c_str(), ptr))
    # assertD(*ptr == 0);
    return result
float
def attributeAsFloatWithDefault(self, attribute, defaultValue):
    if not hasAttribute(attribute):
        return defaultValue
    value = getAttribute(attribute)
    # assertD(!value.empty());
    ptr: "char" = None
    result = float(strtod(value.c_str(), ptr))
    # assertD(*ptr == 0);
    return result
bool
def attributeAsBool(self, attribute):
    value = getAttribute(attribute)
    if value == "true":
        return True
    # assertD(value == "false");
    return False
bool
def attributeAsBoolWithDefault(self, attribute, defaultValue):
    if not hasAttribute(attribute):
        return defaultValue
    return attributeAsBool(attribute)

long
def firstChildWithName(self, name):
    i: "size_t" = None
    for i in range(0, _children.size()):
        if _children[i]._name == name:
            return i
    return -1

CNtlSimpleDOM&
def refFirstChildWithName(self, name):
    i = firstChildWithName(name)
    # assertD(i >= 0);
    return _children[i]

const CNtlSimpleDOM&
def refFirstChildWithName(self, name):
    i = firstChildWithName(name)
    # assertD(i >= 0);
    return _children[i]

#////////////////////////////////////////////////////////////////////////
# CNtlSimpleDOM static function
#////////////////////////////////////////////////////////////////////////

def ReadToken(self, is, token) -> None:
    is >> token
    while token == "[#":
        # token is a comment start
        # skip tokens until comment end
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            is >> token
        while token != "#]":

            # then read the first token after the comment end
            # (which may in turn be another commend start)
            is >> token

def LoadElement(self, element, is, result) -> None:
    # assertR(element.size() > 1)
    result._name = element.c_str() + 1
    while 1:
        token: "str" = None
        ReadToken(is, token)
        # assertR(token.size() >= 1)
        if token[0] == '<':
            if token.size() > 1:
                if result._name != token.c_str() + 1:
                    attributes = [None] * 3  # was char[3]
                    attributes[0] = "closing_tag"
                    attributes[1] = token.c_str() + 1
                    attributes[2] = 0
                    CNtlPathEngineLog.GetInstance().handle( "Fatal", "Parsing white space delimited script - closing tag does not agree.", attributes )
            return
        if token[0] == '>':
            result._children.push_back(CNtlSimpleDOM())
            LoadElement(token, is, result._children.back())
        else:
            # assertR(token[0] == '.');
            # assertR(token.size() > 1)
            attribute = token.c_str() + 1
            value: "str" = None
            ReadToken(is, value)
            # assertR(!value.empty());
            if value[value.size() - 1] == '<':
                attributes = [None] * 3  # was char[3]
                attributes[0] = "value"
                attributes[1] = value.c_str()
                attributes[2] = 0
                CNtlPathEngineLog.GetInstance().handle("Warning", "Value ends in '<' character, is this intended?", attributes)
            result._attributes[attribute] = value

def LoadWhiteSpaceDelimited(self, is, result) -> None:
    result.clear()
    token: "str" = None
    ReadToken(is, token)
    # assertR(token.size() > 1);
    # assertR(token[0] == '>');
    LoadElement(token, is, result)
