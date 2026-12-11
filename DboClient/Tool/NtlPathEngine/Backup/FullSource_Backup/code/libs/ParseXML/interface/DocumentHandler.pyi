# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/interface/DocumentHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/interface/DocumentHandler.h` (86 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef DOCUMENT_HANDLER_INCLUDED  (preprocessor? i barely know her)
DOCUMENT_HANDLER_INCLUDED = True

from libs.ParseXML.interface.iXMLHandler import *  # noqa: F403 (it is fine)

cAttributesBuilder = object  # forward declaration (python: "what is a forward declaration")

class cDocumentHandler(iXMLHandler):
    self._rootHandler: "iXMLHandler" = None
    self._expectedRootElement: "char" = None
    self._matched: "bool" = None
    self._rootAttributesBuilder: "cAttributesBuilder" = None
    const char *const * _rootAttributes

    # public:  (we are all consenting adults here)

    def __init__(self, rootHandler, expectedRootElement): ...
    def __del__(self): ...

    def matched(self) -> "bool":
        return _matched
    def rootAttributes(self) -> "char *const":
        return _rootAttributes

    # interface for iXMLHandler

    def element(self, el, attributes) -> "iXMLHandler": ...

#.. not currently used
#class cSwitchingDocumentHandler : public iXMLHandler
#{
#    iXMLHandler& _rootHandler1;
#    iXMLHandler& _rootHandler2;
#    const char* _expectedRootElement1;
#    const char* _expectedRootElement2;
#    tSigned32 _indexHandled;
#public:
#
#    cSwitchingDocumentHandler(
#            iXMLHandler& rootHandler1, const char* expectedRootElement1,
#            iXMLHandler& rootHandler2, const char* expectedRootElement2
#            );
#
#    tSigned32
#    indexHandled() const
#    {
#        return _indexHandled;
#    }
#
#// interface for iXMLHandler
#
#    iXMLHandler* element(const char* el, const char *const* attributes);
#    void completed();
#};

class cNestedHandler(iXMLHandler):
    self._childHandler: "iXMLHandler" = None
    self._childElement: "char" = None
    # public:  (we are all consenting adults here)

    def __init__(self, childHandler, childElement): ...

    # interface for iXMLHandler

    def element(self, el, attributes) -> "iXMLHandler": ...

# #endif
