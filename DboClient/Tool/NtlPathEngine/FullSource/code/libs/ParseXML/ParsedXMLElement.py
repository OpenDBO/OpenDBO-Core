# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/ParseXML/ParsedXMLElement.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/ParseXML/ParsedXMLElement.cpp` (103 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.ParsedXMLElement import *  # noqa: F403 (it is fine)
from common.AttributesBuilder import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.CLib.stdlib import *  # noqa: F403 (it is fine)

def __init__(self, el, attr):
    m_element=el
    while attr[0]:
        assertD(attr[1])
        m_attributes.push_back(str())
        m_attributes.back()=attr[0]
        m_attributes.push_back(str())
        m_attributes.back()=attr[1]
        attr+=2

const char*
def getValueForAttribute(self, attribute):
    i = 0
    while i + 2 <= SizeL(m_attributes):
        if strcmp(attribute,m_attributes[i+0].c_str())==0:
            return m_attributes[i+1].c_str()
        i+=2
    return 0

def getLong(self, str) -> "tSigned32":
    value = getValueForAttribute(str)
    assertR(value)
    return strtol(value,0,10)

def getSubElement(self, name) -> "cParsedXMLElement":
    list.const_iterator i
    for i in range(m_contained_elements.begin(), m_contained_elements.end()):
        if strcmp((*i).getName(),name)==0:
            return *i
    return 0







void
def reParse_Init(self, handler):
    builder: "cAttributesBuilder" = None
    builder.addPointers(m_attributes)
    handler.init(builder.get())

    list.const_iterator i
    for i in range(m_contained_elements.begin(), m_contained_elements.end()):
        (*i).reParse(handler)

    handler.completed()

void
def reParse(self, startHandler):
    builder: "cAttributesBuilder" = None
    builder.addPointers(m_attributes)
    handler = startHandler.start(m_element.c_str(), builder.get())

    list.const_iterator i
    for i in range(m_contained_elements.begin(), m_contained_elements.end()):
        (*i).reParse(handler)

    handler = handler.end()
    assertD(handler == startHandler)
