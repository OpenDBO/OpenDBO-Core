# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Interface/InformationChannels3DLoader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Interface/InformationChannels3DLoader.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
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

# #ifndef INFORMATION_CHANNELS_3D_LOADER_INCLUDED  (preprocessor? i barely know her)
INFORMATION_CHANNELS_3D_LOADER_INCLUDED = True

from libs.ParseXML.interface.iXMLHandler import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

class cInformationChannels3DLoader(iXMLHandler):
    self._facesIn3DMesh: "tSigned32" = None
    self._surfaceTypes: "list" = None
    self._sectionIDs: "list" = None
    self._userData: "list" = None
    self._currentIndex: "tSigned32" = None

    # public:  (we are all consenting adults here)

    def __init__(self, facesIn3DMesh, surfaceTypes, sectionIDs, userData):
        _surfaceTypes(surfaceTypes),
    _sectionIDs(sectionIDs),
    def _userData(self, userData):
        _facesIn3DMesh = facesIn3DMesh
        _surfaceTypes = 0
        _sectionIDs = 0
        _userData = 0

    def processFaceAttributes(self, faceIndex, attributes) -> None: ...

    # interface for iXMLHandler

    def init(self, attr) -> None: ...
    def element(self, el, attributes) -> "iXMLHandler": ...

# #endif
