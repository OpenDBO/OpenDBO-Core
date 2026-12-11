# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/ObstructionsLoader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/ObstructionsLoader.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef OBSTRUCTIONS_LOADER_INCLUDED  (preprocessor? i barely know her)
OBSTRUCTIONS_LOADER_INCLUDED = True

from libs.PathEngine_Core.interface.ObstacleInfo import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.ConvexPoly import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.iXMLHandler import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.string import *  # noqa: F403 (it is fine)

class cObstructionsLoader(iXMLHandler):
    # public:  (we are all consenting adults here)

    self._ids: "list" = None
    self._infos: "list" = None  # _position is not filled in
    self._shapes: "list" = None
    self._loadedPositions: "list" = None

    # interface for iXMLHandler

    def element(self, el, attributes) -> "iXMLHandler": ...

# #endif
