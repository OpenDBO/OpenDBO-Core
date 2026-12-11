# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Application/interface/iGraphicsInterface.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Application/interface/iGraphicsInterface.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

# #ifndef I_GRAPHICS_INTERFACE_INCLUDED  (preprocessor? i barely know her)
I_GRAPHICS_INTERFACE_INCLUDED = True

iRenderGeometry = object  # forward declaration (python: "what is a forward declaration")
cGeometrySet = object  # forward declaration (python: "what is a forward declaration")

class iGraphicsInterface:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass

    @abstractmethod
    def setCamera(self, target, angle1, angle2, distance) -> None: ...

    @abstractmethod
    def setColour(self, colourstring) -> None: ...
    @abstractmethod
    def setColour_RGB(self, r, g, b) -> None: ...
    @abstractmethod
    def setAdditiveBlending(self, alpha) -> None: ...
    @abstractmethod
    def setOpaque(self) -> None: ...
    @abstractmethod
    def setZBias(self, value) -> None: ...

    @abstractmethod
    def newGeometrySet(self) -> "cGeometrySet": ...

    @abstractmethod
    def newLine(self, pointarray, set=0) -> "iRenderGeometry": ...
    @abstractmethod
    def newPolygon(self, points, pointarray, set=0) -> "iRenderGeometry": ...
    @abstractmethod
    def newText_8By16(self, x, y, str, set=0) -> "iRenderGeometry": ...
    @abstractmethod
    def loadImage(self, fileName) -> "tSigned32": ...
    @abstractmethod
    def newSplashImage(self, x, y, loadedImageIndex, set=0) -> "iRenderGeometry": ...
    @abstractmethod
    def newSplashImage(self, loadedImageIndex, set=0) -> "iRenderGeometry": ...

    @abstractmethod
    def deleteGeometrySet(self, set) -> None: ...

    @abstractmethod
    def render(self, iRenderGeometry) -> None: ...
    @abstractmethod
    def render_ScreenSpace(self, iRenderGeometry) -> None: ...

# #endif
