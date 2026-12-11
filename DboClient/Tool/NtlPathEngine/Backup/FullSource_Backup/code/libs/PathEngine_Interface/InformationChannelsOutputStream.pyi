# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/InformationChannelsOutputStream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/InformationChannelsOutputStream.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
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

# #ifndef INFORMATION_CHANNELS_OUTPUT_STREAM  (preprocessor? i barely know her)
INFORMATION_CHANNELS_OUTPUT_STREAM = True

from common.interface.iXMLOutputStream import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

class cInformationChannelsOutputStream(iXMLOutputStream):
    self._base: "iXMLOutputStream" = None
    self._depth: "tSigned32" = None
    self._inMesh3D: "bool" = None
    self._currentIndex: "tSigned32" = None
    self._surfaceTypes: "list" = None
    self._sectionIDs: "list" = None
    self._userData: "list" = None

    # public:  (we are all consenting adults here)

    def __init__(self, base, surfaceTypes, sectionIDs, userData):
        def _base(self, base):
            _depth = 0
            _inMesh3D = False
            _surfaceTypes = surfaceTypes
            _sectionIDs = sectionIDs
            _userData = userData

    # iXMLOutputStream

    def openElement(self, element) -> None: ...
    def addAttribute(self, attribute, value) -> None: ...
    def addAttribute(self, attribute, value) -> None: ...
    def addAttribute(self, attribute, value) -> None: ...
    def closeElement(self, element) -> None: ...

# #endif
