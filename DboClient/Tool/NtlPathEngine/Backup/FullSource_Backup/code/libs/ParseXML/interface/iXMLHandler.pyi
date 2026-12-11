# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/interface/iXMLHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/interface/iXMLHandler.h` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

# #ifndef XMLHANDLER_INCLUDED  (preprocessor? i barely know her)
XMLHANDLER_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)

class iXMLHandler:
    self._ignore: "bool" = None
    self._ignoreBelow: "tSigned32" = None
    self._currentLine: "tSigned32" = None

    # protected:  (we are all consenting adults here)

    self._parent: "iXMLHandler" = None
    self._depth: "tSigned32" = None

    def getDepth(self) -> "tSigned32":
        return _depth

    # public:  (we are all consenting adults here)

    def __init__(self):
        _parent = 0
        _depth = 0
        _ignore = False
        _currentLine = -1
    def __del__(self):
        pass  # TODO(snake): port the rest of this

    def setCurrentLine(self, value) -> None:
        _currentLine = value
    def getCurrentLine(self) -> "tSigned32":
        return _currentLine

    def init(self, attr) -> None:
        pass  # TODO(snake): port the rest of this
    def element(self, el, attr) -> "iXMLHandler":
        return 0
    def elementCompleted(self, iXMLHandler) -> None:
        pass  # TODO(snake): port the rest of this
    #    virtual void text(const char* string, int length)
    #    {
    #    }
    def completed(self) -> None:
        pass  # TODO(snake): port the rest of this

    def start(self, el, attr) -> "iXMLHandler":
        child: "iXMLHandler" = None
        if _ignore:
            _depth += 1
            return self
        child = element(el, attr)
        if child == 0:
            _ignore = True
            _ignoreBelow = _depth
            _depth += 1
            return self
        if child == self:
            _depth += 1
            return self
        child._parent = self
        return child
    def end(self) -> "iXMLHandler":
        parent: "iXMLHandler" = None
        if _ignore:
            assertR(_depth)
            _depth -= 1
            if _depth == _ignoreBelow:
                _ignore = False
            return self
        if _depth:
            _depth -= 1
            parent = self
        else:
            completed()
            parent = _parent
        parent.elementCompleted(self)
        return parent

# #endif
