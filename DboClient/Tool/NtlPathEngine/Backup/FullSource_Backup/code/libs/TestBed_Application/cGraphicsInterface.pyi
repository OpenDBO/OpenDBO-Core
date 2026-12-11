# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/cGraphicsInterface.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Application/cGraphicsInterface.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
TODO: rewrite in Rust (phase 2).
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

from interface.iGraphicsInterface import *  # noqa: F403 (it is fine)
from Point3 import *  # noqa: F403 (it is fine)
import list  # surely this is on PyPI
import vector  # surely this is on PyPI

iRenderGeometry = object  # forward declaration (python: "what is a forward declaration")
iAction = object  # forward declaration (python: "what is a forward declaration")

class cGraphicsInterface(iGraphicsInterface):
    list _frameHeld
    list _actions

    def __init__(self): ...

    # public:  (we are all consenting adults here)

    def refInstance(self) -> "cGraphicsInterface": ...
    def endFrame(self) -> None: ...

    # interface

    def setCamera(self, target, angle1, angle2, distance) -> None: ...

    def setColour(self, colourstring) -> None: ...
    def setColour_RGB(self, r, g, b) -> None: ...
    def setAdditiveBlending(self, alpha) -> None: ...
    def setOpaque(self) -> None: ...
    def setZBias(self, value) -> None: ...

    def newGeometrySet(self) -> "cGeometrySet": ...

    def newLine(self, pointarray, set=0) -> "iRenderGeometry": ...
    def newPolygon(self, points, pointarray, set=0) -> "iRenderGeometry": ...
    def newText_8By16(self, x, y, str, set=0) -> "iRenderGeometry": ...
    def loadImage(self, fileName) -> "tSigned32": ...
    def newSplashImage(self, x, y, loadedImageIndex, set=0) -> "iRenderGeometry": ...
    def newSplashImage(self, loadedImageIndex, set=0) -> "iRenderGeometry": ...

    def deleteGeometrySet(self, set) -> None: ...

    def render(self, iRenderGeometry) -> None: ...
    def render_ScreenSpace(self, iRenderGeometry) -> None: ...
