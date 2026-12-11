# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/ParseXML/ParseToSimpleDOM.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/ParseXML/ParseToSimpleDOM.cpp` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.ParseXML import *  # noqa: F403 (it is fine)
from interface.SimpleDOM import *  # noqa: F403 (it is fine)
from interface.iXMLHandler import *  # noqa: F403 (it is fine)

class cSimpleDOMBuilder(iXMLHandler):
    list _stack
    self._waitingForRoot: "bool" = None

    # public:  (we are all consenting adults here)

    def __init__(self, result):
        _stack.push_back(result)
        _waitingForRoot = True

    # iXMLHandler

    def element(self, el, attributes) -> "iXMLHandler":
        assertD(not _stack.empty())
        if _waitingForRoot:
            _waitingForRoot = False
        else:
            parent = *_stack.back()
            _stack.push_back(cSimpleDOM)
            parent.appendChild(_stack.back())
        _stack.back().setName(el)
        if attributes:
            while *attributes:
                _stack.back().setAttribute(attributes[0], attributes[1])
                attributes += 2
        return self
    def elementCompleted(self, iXMLHandler) -> None:
        assertD(not _stack.empty())
        _stack.pop_back()
    def completed(self) -> None:
        assertD(_stack.empty())

def ParseToSimpleDOM(format, buffer, bufferSize, result) -> "bool":
    cSimpleDOMBuilder builder(result)
    return ParseXML(format, buffer, bufferSize, builder)
