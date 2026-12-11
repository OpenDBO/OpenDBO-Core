# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Interface/GraphicsInterfaceRecorder.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Interface/GraphicsInterfaceRecorder.h` (143 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef GRAPHICS_INTERFACE_RECORDER_INCLUDED  (preprocessor? i barely know her)
GRAPHICS_INTERFACE_RECORDER_INCLUDED = True

from libs.TestBed_Application.interface.iGraphicsInterface import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

iRenderGeometry = object  # forward declaration (python: "what is a forward declaration")
cGeometrySet = object  # forward declaration (python: "what is a forward declaration")

class cGraphicsInterfaceRecorder(iGraphicsInterface):
    self._base: "iGraphicsInterface" = None
    list _vector
    self._set: "cGeometrySet" = None

    # public:  (we are all consenting adults here)

    def __init__(self, base):
        _base=base
        _set = base.newGeometrySet()
    def __del__(self):
        _base.deleteGeometrySet(_set)

    def clear(self) -> None:
        _base.deleteGeometrySet(_set)
        _vector.clear()
        _set = _base.newGeometrySet()

    def play(self) -> None:
        i: "tSigned32" = None
        for i in range(0, SizeL(_vector)):
            _base.render(_vector[i])

    # iGraphicsInterface

    def setCamera(self, target, angle1, angle2, distance) -> None:
        invalid()
    def setColour(self, colourstring) -> None:
        invalid()
    def setColour_RGB(self, r, g, b) -> None:
        invalid()
    def setAdditiveBlending(self, value) -> None:
        invalid()
    def setOpaque(self) -> None:
        invalid()
    def setZBias(self, value) -> None:
        invalid()
    def getZBias(self, result) -> None:
        invalid()

    def newGeometrySet(self) -> "cGeometrySet":
        invalid()
        return 0

    def newLine(self, pointArray, set) -> "iRenderGeometry":
        assertD(set == 0)
        _vector.push_back(_base.newLine(pointArray, _set))
        return 0
    def newPolygon(self, points, pointArray, set) -> "iRenderGeometry":
        assertD(set == 0)
        _vector.push_back(_base.newPolygon(points, pointArray, _set))
        return 0
    def newText_8By16(self, x, y, str, set) -> "iRenderGeometry":
        assertD(set == 0)
        _vector.push_back(_base.newText_8By16(x, y, str, _set))
        return 0
    def loadImage(self, fileName) -> "tSigned32":
        invalid()
        return -1
    def newSplashImage(self, x, y, loadedImageIndex, set) -> "iRenderGeometry":
        assertD(set == 0)
        _vector.push_back(_base.newSplashImage(x, y, loadedImageIndex, _set))
        return 0
    def newSplashImage(self, loadedImageIndex, set) -> "iRenderGeometry":
        assertD(set == 0)
        _vector.push_back(_base.newSplashImage(loadedImageIndex, _set))
        return 0

    def deleteGeometrySet(self, set) -> None:
        invalid()

    def render(self, iRenderGeometry) -> None:
        pass  # TODO(snake): port the rest of this
    def render_ScreenSpace(self, iRenderGeometry) -> None:
        invalid()

# #endif
