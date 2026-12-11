# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/interface/iXMLInputStream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/interface/iXMLInputStream.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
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

# #ifndef I_XML_INPUT_STREAM_INCLUDED  (preprocessor? i barely know her)
I_XML_INPUT_STREAM_INCLUDED = True

class iXMLInputStream:
    # public:  (we are all consenting adults here)
    def __del__(self):
        pass

    @abstractmethod
    def openElement(self, element) -> "char *const": ...
    @abstractmethod
    def closeElement(self) -> None: ...
    @abstractmethod
    def peekNextElement(self) -> "char": ...
    @abstractmethod
    def openNextElement(self) -> "char *const": ...
    @abstractmethod
    def skipNextElement(self) -> None: ...
    @abstractmethod
    def good(self) -> "bool": ...
    @abstractmethod
    def atEnd(self) -> "bool": ...

# #endif
