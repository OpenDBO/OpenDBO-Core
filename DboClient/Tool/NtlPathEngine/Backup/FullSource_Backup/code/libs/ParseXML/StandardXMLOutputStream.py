# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/StandardXMLOutputStream.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/StandardXMLOutputStream.cpp` (88 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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
from interface.StandardXMLOutputStream import *  # noqa: F403 (it is fine)
from platform_common.FloatPersistence import *  # noqa: F403 (it is fine)
from common.interface.iOutputStream_Operators import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.STL.sstream import *  # noqa: F403 (it is fine)

void
def openElement(self, element):
    if _hasNoChildren:
        # first child of parent
        # close parent element first
        _os << ">\n"
    i: "tSigned32" = None
    for i in range(0, _indent):
        _os << "\t"
    _os << "<"
    _os << element
    _hasNoChildren = True
    _indent += 1

void
def addAttribute(self, attribute, value):
    assertD(_indent)
    assertD(_hasNoChildren)
    _os << " "
    _os << attribute
    _os << "=\""
    _os << value
    _os << "\""

void
def addAttribute(self, attribute, value):
    oss: "std.ostringstream" = None
    oss << value
    addAttribute(attribute, oss.str().c_str())
void
def addAttribute(self, attribute, value):
    oss: "std.ostringstream" = None
    oss << value
    addAttribute(attribute, oss.str().c_str())

void
def closeElement(self, element):
    assertD(_indent > 0)
    _indent -= 1
    if _hasNoChildren:
        # close parent element inline
        _os << "/>\n"
    else:
        i: "tSigned32" = None
        for i in range(0, _indent):
            _os << "\t"
        _os << "</"
        _os << element
        _os << ">\n"
    _hasNoChildren = False
