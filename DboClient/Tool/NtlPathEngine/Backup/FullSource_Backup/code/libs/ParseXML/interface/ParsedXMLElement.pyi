# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/interface/ParsedXMLElement.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/interface/ParsedXMLElement.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef PARSEDXMLELEMENT_INCLUDED  (preprocessor? i barely know her)
PARSEDXMLELEMENT_INCLUDED = True

from common.STL.string import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.iXMLHandler import *  # noqa: F403 (it is fine)

#... sort out better accessors
#... contained elements should be in a vector
#... giving out the contained elements pointers is nasty
#... (eg can modify elements owned by a const object)

#....... dump this and use something like cSimpleDOM ;-)

class cParsedXMLElement(iXMLHandler):
    self.m_element: "str" = None
    self.m_attributes: "list" = None
    list m_contained_elements
    # public:  (we are all consenting adults here)

    def __init__(self, el, attr): ...
    def __del__(self):
        while not m_contained_elements.empty():
            del m_contained_elements.front()
            m_contained_elements.pop_front()
    def element(self, el, attr) -> "iXMLHandler":
        m_contained_elements.push_back(cParsedXMLElement(el,attr))
        return m_contained_elements.back()

    def getName(self) -> "char":
        return m_element.c_str()
    def getValueForAttribute(self, attribute) -> "char": ...
    def getLong(self, str) -> "tSigned32": ...
    def refAttributes(self) -> "list":
        return m_attributes

    def getSubElement(self, element) -> "cParsedXMLElement": ...

    def refContainedElements(self) -> "list":
        return m_contained_elements

    def reParse_Init(self, handler) -> None: ...
    def reParse(self, startHandler) -> None: ...

# #endif
