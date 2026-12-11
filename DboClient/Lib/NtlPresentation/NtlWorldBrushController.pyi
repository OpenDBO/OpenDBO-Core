# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldBrushController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldBrushController.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


#//////////////////////////////////////////////////////////////////////////////////////////////////


from ntlworldcommon import *  # noqa: F403 (it is fine)
#
# #include "rtti.h"
# #include "d3dx9.h"
# #include "rwplcore.h"
# #include "NtlDebug.h"


#//////////////////////////////////////////////////////////////////////////////////////////////////


class eNTL_BRUSH_TYPE(IntEnum):
    eNBT_CIRCLE = 0
    eNBT_RECTANGLE = auto()
    eNBT_TILE = auto()
    eNBT_TILE_EX = auto()
    eNBT_LINE = auto()
    eNBT_2D_CIRCLE = auto()
    eNBT_RECTANGLE_IN_DETAIL = auto()
    eNBT_FRUSTUM = auto()


#//////////////////////////////////////////////////////////////////////////////////////////////////


CNtlWorldFieldManager = object  # forward declaration (python: "what is a forward declaration")


#//////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlWorldBrushController:
    #CUSTOM_RTTI_SYSTEM_DECL;

    # protected:  (we are all consenting adults here)
    self.m_ID: "eNTL_BRUSH_TYPE" = None
    self.m_PosWorldMin: "RwV2d" = None
    self.m_ExtWorldHSize: "RwInt32" = None
    self.m_Seam2Surface: "RwReal" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def GetID(self) -> "eNTL_BRUSH_TYPE": ...

    # public:  (we are all consenting adults here)
    @abstractmethod
    def Render(self) -> None: ...


#//////////////////////////////////////////////////////////////////////////////////////////////////
