# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/interface/TokenisedXMLInputStream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/interface/TokenisedXMLInputStream.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
This file is now 100% Pythonic, according to a guy we asked.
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

# #ifndef TOKENISED_XML_INPUT_STREAM_INCLUDED  (preprocessor? i barely know her)
TOKENISED_XML_INPUT_STREAM_INCLUDED = True

from common.interface.iXMLInputStream import *  # noqa: F403 (it is fine)
from common.AttributesBuilder import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI

class cTokenisedXMLInputStream(iXMLInputStream):
    self._buffer: "char" = None
    self._bufferSize: "tUnsigned32" = None
    self._bufferPosition: "tUnsigned32" = None

    list _elements
    list _attributes
    self._attributeTypes: "list" = None
    self._elementSize: "tSigned32" = None
    self._attributeSize: "tSigned32" = None

    self._nestedLevel: "tSigned32" = None
    self._bad: "bool" = None
    self._ab: "cAttributesBuilder" = None

    def skipString(self, wasEmpty) -> "bool": ...
    def readToken(self, tokenSize, result) -> "bool": ...
    def peekToken(self, tokenSize, result) -> "bool": ...
    def readValue(self, result) -> "bool": ...
    def readValue(self, result) -> "bool": ...
    def readValue(self, result) -> "bool": ...
    def readValue(self, result) -> "bool": ...
    def readValue(self, result) -> "bool": ...
    def readValue(self, result) -> "bool": ...
    def skipValue(self, size) -> "bool": ...

    def skipAttributes(self) -> "bool": ...
    def skipToCloseElement(self) -> "bool": ...

    # public:  (we are all consenting adults here)

    def __init__(self, buffer, bufferSize): ...

    # iXMLInputStream

    def openElement(self, element) -> "char *const": ...
    def closeElement(self) -> None: ...
    def peekNextElement(self) -> "char": ...
    def openNextElement(self) -> "char *const": ...
    def skipNextElement(self) -> None: ...
    def good(self) -> "bool": ...
    def atEnd(self) -> "bool": ...

# #endif
