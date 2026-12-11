# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/AnchorsLoader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/AnchorsLoader.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef ANCHORS_LOADER_INCLUDED  (preprocessor? i barely know her)
ANCHORS_LOADER_INCLUDED = True

from libs.ParseXML.interface.iXMLHandler import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.string import *  # noqa: F403 (it is fine)

class cAnchorInfo:
    # public:  (we are all consenting adults here)

    self._id: "str" = None
    self._position: "cPosition" = None
    self._orientation: "tSigned32" = None

    def __init__(self, id, position, orientation):
        _id(id),
    _position(position),
    def _orientation(self, orientation):
        pass  # TODO(snake): port the rest of this

class cAnchorsLoader(iXMLHandler):
    # public:  (we are all consenting adults here)

    self._infos: "list" = None

    # interface for iXMLHandler

    def element(self, el, attributes) -> "iXMLHandler": ...

# #endif
