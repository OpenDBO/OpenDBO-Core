# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/WorldMapScript.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/WorldMapScript.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: WorldMapScript.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 1. 5
# Abstract		:
# Update		:
#
# Desc			: 월드맵에서 쓰이는 맵의 트리구조 스크립트를 읽어들인다

# pragma once: Python only imports a module once, so this is now a feature

CNtlTokenizer = object  # forward declaration (python: "what is a forward declaration")


sMAP_NODE = object  # forward declaration (python: "what is a forward declaration")
MAP_MAPNODE = dict

@dataclass  # was a struct
class sMAP_NODE:
    self.uiNodeID: "RwUInt32" = None

    # for current node
    self.strMainTexture: "str" = None
    self.strChildResourceFile: "str" = None
    self.strChildSurfaceFile: "str" = None

    # for parent node
    self.strFocusSurfaceName: "str" = None

    self.iFocusPosX: "RwInt32" = None
    self.iFocusPosY: "RwInt32" = None

    self.mapChildNode: "MAP_MAPNODE" = None

    def __init__(self, iFocusPosY):
        pass  # TODO(snake): port the rest of this


class CWorldMapScript:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def LoadScript(self) -> "sMAP_NODE": ...

    def UnloadScript(self, pNode) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def LoadChildNode(self, pLexer) -> "sMAP_NODE": ...
