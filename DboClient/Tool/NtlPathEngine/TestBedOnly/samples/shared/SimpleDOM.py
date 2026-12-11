# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/shared/SimpleDOM.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/shared/SimpleDOM.cpp` (133 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #pragma warning(disable : 4786)

from SimpleDOM import *  # noqa: F403 (it is fine)
from Error import *  # noqa: F403 (it is fine)
import stdlib  # surely this is on PyPI

using str

void
def clear(self):
    _name = ""
    _attributes.clear()
    _children.clear()

bool
def hasAttribute(self, attribute):
    return _attributes.find(attribute) != _attributes.end()

str
def getAttribute(self, attribute):
    dict.const_iterator i = _attributes.find(attribute)
    if i == _attributes.end():
        return ""
    return i.second

long
def attributeAsLong(self, attribute):
    value = getAttribute(attribute)
    assertD(not value.empty())
    ptr: "char" = None
    result = strtol(value.c_str(), ptr, 10)
    assertD(*ptr == 0)
    return result
long
def attributeAsLongWithDefault(self, attribute, defaultValue):
    if not hasAttribute(attribute):
        return defaultValue
    value = getAttribute(attribute)
    assertD(not value.empty())
    ptr: "char" = None
    result = strtol(value.c_str(), ptr, 10)
    assertD(*ptr == 0)
    return result
float
def attributeAsFloat(self, attribute):
    value = getAttribute(attribute)
    assertD(not value.empty())
    ptr: "char" = None
    result = float(strtod(value.c_str(), ptr))
    assertD(*ptr == 0)
    return result
float
def attributeAsFloatWithDefault(self, attribute, defaultValue):
    if not hasAttribute(attribute):
        return defaultValue
    value = getAttribute(attribute)
    assertD(not value.empty())
    ptr: "char" = None
    result = float(strtod(value.c_str(), ptr))
    assertD(*ptr == 0)
    return result
bool
def attributeAsBool(self, attribute):
    value = getAttribute(attribute)
    if value == "true":
        return True
    assertD(value == "false")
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

cSimpleDOM&
def refFirstChildWithName(self, name):
    i = firstChildWithName(name)
    assertD(i >= 0)
    return _children[i]

const cSimpleDOM&
def refFirstChildWithName(self, name):
    i = firstChildWithName(name)
    assertD(i >= 0)
    return _children[i]
