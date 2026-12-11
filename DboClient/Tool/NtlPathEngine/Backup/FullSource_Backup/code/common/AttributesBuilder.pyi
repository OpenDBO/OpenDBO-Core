# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/AttributesBuilder.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/AttributesBuilder.h` (141 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef ATTRIBUTES_BUILDER_INCLUDED  (preprocessor? i barely know her)
ATTRIBUTES_BUILDER_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.STL.string import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)
from common.STL.sstream import *  # noqa: F403 (it is fine)
from common.StringFormatting import *  # noqa: F403 (it is fine)

class cAttributesBuilder:
    mutable list _attributes
    self._buffer: "list" = None
    self._bufferPos: "tSigned32" = None
    self._strings: "list" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        def _buffer(self):
            _bufferPos = 0

    def empty(self) -> "bool":
        return _attributes.empty()

    # the strings are not copied
    def addPointers(self, v) -> None:
        i = 0
        while i < SizeL(v):
            assertD(i + 1 < SizeL(v))
            _attributes.push_back(v[i].c_str())
            _attributes.push_back(v[i + 1].c_str())
            i += 2

    def clear(self) -> None:
        _attributes.clear()
        _strings.clear()
        _bufferPos = 0
    def add(self, name, value) -> None:
        _attributes.push_back(name)
        _attributes.push_back(value)
    def addCopies(self, name, value) -> None:
        _strings.push_back(name)
        _attributes.push_back(_strings.back().c_str())
        _strings.push_back(value)
        _attributes.push_back(_strings.back().c_str())
    def add(self, attributes) -> None:
        while attributes and *attributes:
            add(attributes[0], attributes[1])
            attributes += 2
    def addCopies(self, attributes) -> None:
        while attributes and *attributes:
            addCopies(attributes[0], attributes[1])
            attributes += 2
    def add_CopyString(self, name, value) -> None:
        _attributes.push_back(name)
        _strings.push_back(value)
        _attributes.push_back(_strings.back().c_str())
    # template <class T>  (duck typing has entered the chat)
    def add(self, name, value) -> None:
        _attributes.push_back(name)
        oss: "std.ostringstream" = None
        oss << value
        _strings.push_back(oss.str())
        _attributes.push_back(_strings.back().c_str())

    def add(self, name, value) -> None:
        _attributes.push_back(name)
        if _bufferPos + nStringFormatting.bufferSize_Long() >= SizeL(_buffer):
            oss: "std.ostringstream" = None
            oss << value
            _strings.push_back(oss.str())
            _attributes.push_back(_strings.back().c_str())
        else:
            formatted = nStringFormatting.format_Long(value, _buffer[_bufferPos])
            _bufferPos += nStringFormatting.bufferSize_Long()
            _attributes.push_back(formatted)

    def finalise(self) -> None:
        _attributes.push_back(0)
    def get(self) -> "char *const":
        if _attributes.size() == 0:
            return 0
        if _attributes.back() != 0:
            _attributes.push_back(0)
        return &_attributes.front()

# #endif
