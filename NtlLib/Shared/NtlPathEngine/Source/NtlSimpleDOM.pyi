# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlSimpleDOM.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlSimpleDOM.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: NtlSimpleDOM.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2009. 03. 11
# Abstract		: Pathengine cSimpleDOM
#
# Desc:
#

# #ifndef _NTL_SIMPLE_DOM_  (preprocessor? i barely know her)
_NTL_SIMPLE_DOM_ = True


import string  # surely this is on PyPI
import map  # surely this is on PyPI
import vector  # surely this is on PyPI
import istream  # surely this is on PyPI

class CNtlSimpleDOM:
    # public:  (we are all consenting adults here)

    self._name: "str" = None
    dict _attributes
    self._children: "list" = None

    def clear(self) -> None: ...
    def hasAttribute(self, attribute) -> "bool": ...
    def getAttribute(self, attribute) -> "str": ...

    def attributeAsLong(self, attribute) -> "long": ...
    def attributeAsLongWithDefault(self, attribute, defaultValue) -> "long": ...
    def attributeAsFloat(self, attribute) -> "float": ...
    def attributeAsFloatWithDefault(self, attribute, defaultValue) -> "float": ...
    def attributeAsBool(self, attribute) -> "bool": ...
    def attributeAsBoolWithDefault(self, attribute, defaultValue) -> "bool": ...

    def firstChildWithName(self, name) -> "long": ...
    def refFirstChildWithName(self, name) -> "CNtlSimpleDOM": ...
    def refFirstChildWithName(self, name) -> "CNtlSimpleDOM": ...

    # Utility
    # public:  (we are all consenting adults here)
    def ReadToken(self, is, token) -> None: ...
    def LoadElement(self, element, is, result) -> None: ...
    def LoadWhiteSpaceDelimited(self, is, result) -> None: ...


# #endif
