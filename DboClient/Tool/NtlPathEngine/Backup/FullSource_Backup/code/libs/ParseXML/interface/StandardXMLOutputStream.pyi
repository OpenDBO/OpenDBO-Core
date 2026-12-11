# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/interface/StandardXMLOutputStream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/ParseXML/interface/StandardXMLOutputStream.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef STANDARDXMLOUTPUTSTREAM_HAS_BEEN_INCLUDED  (preprocessor? i barely know her)
STANDARDXMLOUTPUTSTREAM_HAS_BEEN_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.interface.iXMLOutputStream import *  # noqa: F403 (it is fine)

iOutputStream = object  # forward declaration (python: "what is a forward declaration")

class cStandardXMLOutputStream(iXMLOutputStream):
    self._os: "iOutputStream" = None
    self._indent: "tSigned32" = None
    self._hasNoChildren: "bool" = None

    # public:  (we are all consenting adults here)

    def __init__(self, os):
        def _os(self, os):
            _indent = 0
            _hasNoChildren = False
    def __del__(self):
        assertD(_indent == 0)

    # iXMLOutputStream

    def openElement(self, element) -> None: ...
    def addAttribute(self, attribute, value) -> None: ...
    def addAttribute(self, attribute, value) -> None: ...
    def addAttribute(self, attribute, value) -> None: ...
    def closeElement(self, element) -> None: ...

# #endif
