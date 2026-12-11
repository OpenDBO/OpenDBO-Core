# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/interface/TokenisedXMLOutputStream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/interface/TokenisedXMLOutputStream.h` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef TOKENISEDXMLOUTPUTSTREAM_HAS_BEEN_INCLUDED  (preprocessor? i barely know her)
TOKENISEDXMLOUTPUTSTREAM_HAS_BEEN_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.interface.iXMLOutputStream import *  # noqa: F403 (it is fine)
from common.STL.string import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

iOutputStream = object  # forward declaration (python: "what is a forward declaration")

class cElementAndAttributeEnumerator(iXMLOutputStream):
    # friend class cTokenisedXMLOutputStream  (python has no friends)

    self._elements: "list" = None
    self._attributes: "list" = None
    self._types: "list" = None
    self._indent: "tSigned32" = None

    def AddOrUpdateAttributeAndType(self, attribute, type) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self):
        _indent = 0
    def __del__(self):
        assertD(_indent == 0)

    def writeTo(self, os) -> None: ...

    def openElement(self, element) -> None: ...
    def addAttribute(self, attribute, value) -> None: ...
    def addAttribute(self, attribute, value) -> None: ...
    def addAttribute(self, attribute, value) -> None: ...
    def closeElement(self, element) -> None:
        assertD(_indent > 0)
        _indent -= 1

class cTokenisedXMLOutputStream(iXMLOutputStream):
    self._enumerator: "cElementAndAttributeEnumerator" = None
    self._os: "iOutputStream" = None
    self._attributeListClosed: "bool" = None
    # public:  (we are all consenting adults here)

    def __init__(self, enumerator, os):
        _enumerator(enumerator),
    def _os(self, os):
        _attributeListClosed = True

    def openElement(self, element) -> None: ...
    def addAttribute(self, attribute, value) -> None: ...
    def addAttribute(self, attribute, value) -> None: ...
    def addAttribute(self, attribute, value) -> None: ...
    def closeElement(self, element) -> None: ...

# #endif
