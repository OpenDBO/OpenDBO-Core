# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/interface/ParallelHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/interface/ParallelHandler.h` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

# #ifndef PARALLEL_HANDLER_INCLUDED  (preprocessor? i barely know her)
PARALLEL_HANDLER_INCLUDED = True

from libs.ParseXML.interface.iXMLHandler import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

class cParallelHandler(iXMLHandler):
    list _handlers

    # public:  (we are all consenting adults here)

    # must only be called during setup
    def addHandler(self, handler) -> None:
        _handlers.push_back(handler)

    # iXMLHandler

    def init(self, attr) -> None:
        i: "tSigned32" = None
        for i in range(0, SizeL(_handlers)):
            if _handlers[i]:
                _handlers[i].init(attr)
    def element(self, el, attr) -> "iXMLHandler":
        invalid()
        return 0
    def elementCompleted(self, iXMLHandler) -> None:
        invalid()
    #    void text(const char* string, int length)
    #    {
    #        tSigned32 i;
    #        for(i = 0; i < SizeL(_handlers); ++i)
    #        {
    #            _handlers[i]->text(string, length);
    #        }
    #    }
    def completed(self) -> None:
        invalid()
    def start(self, el, attr) -> "iXMLHandler":
        i: "tSigned32" = None
        for i in range(0, SizeL(_handlers)):
            _handlers[i] = _handlers[i].start(el, attr)
        _depth += 1
        return self
    def end(self) -> "iXMLHandler":
        parent: "iXMLHandler" = None
        if _depth:
            i: "tSigned32" = None
            for i in range(0, SizeL(_handlers)):
                _handlers[i] = _handlers[i].end()
            _depth -= 1
            parent = self
        else:
            parent = _parent
            parent.elementCompleted(self)
        return parent

# #endif
