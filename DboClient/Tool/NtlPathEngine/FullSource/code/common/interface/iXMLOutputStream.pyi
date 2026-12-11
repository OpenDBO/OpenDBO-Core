# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/common/interface/iXMLOutputStream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/common/interface/iXMLOutputStream.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

# #ifndef I_XMLOUTPUTSTREAM_HAS_BEEN_INCLUDED  (preprocessor? i barely know her)
I_XMLOUTPUTSTREAM_HAS_BEEN_INCLUDED = True
class iXMLOutputStream:
    # public:  (we are all consenting adults here)
    def __del__(self):
        pass

    @abstractmethod
    def openElement(self, element) -> None: ...
    @abstractmethod
    def addAttribute(self, attribute, value) -> None: ...
    @abstractmethod
    def addAttribute(self, attribute, value) -> None: ...
    @abstractmethod
    def addAttribute(self, attribute, value) -> None: ...
    @abstractmethod
    def closeElement(self, element) -> None: ...

    def addAttributes(self, attributes) -> None:
        if not attributes:
            return
        while *attributes:
            addAttribute(attributes[0], attributes[1])
            attributes += 2
# #endif
