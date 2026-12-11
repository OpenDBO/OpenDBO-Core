# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/common/interface/iXMLInputStream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/common/interface/iXMLInputStream.h` (29 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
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
