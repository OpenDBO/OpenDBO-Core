# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/LayerMisc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/LayerMisc.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from ResourceLayer import *  # noqa: F403 (it is fine)
from SurfaceLayer import *  # noqa: F403 (it is fine)

class CLayerMisc:
    # protected:  (we are all consenting adults here)
    def __init__(self): ...
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    class LAYER(IntEnum):
        RESOURCE_LAYER = 0
        SURFACE_LAYER = auto()
        COMPONENT_LAYER = auto()
        LAYER_MAXCOUNT = auto()

    def GetLayer(self, nIndex) -> "CView": ...
    def SetLayer(self, nIndex) -> None: ...

    def GetInstance(self) -> "CLayerMisc": ...

    # protected:  (we are all consenting adults here)

    self.m_nCurrentLayer: "LAYER" = None
