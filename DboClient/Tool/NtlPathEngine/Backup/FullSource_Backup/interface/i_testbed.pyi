# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/interface/i_testbed.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/interface/i_testbed.h` (138 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# Thomas Young, PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef TESTBED_INTERFACE_HAS_BEEN_INCLUDED  (preprocessor? i barely know her)
TESTBED_INTERFACE_HAS_BEEN_INCLUDED = True

# #if defined(__GNUC__) && defined(__x86_64__)
tSigned32 = int
tUnsigned32 = unsigned int
# #else
tSigned32 = long
tUnsigned32 = unsigned long
# #endif

TESTBED_INTERFACE_MAJOR_VERSION = 3
TESTBED_INTERFACE_MINOR_VERSION = 0

# #ifndef PATHENGINE_POD_CLASSES_HAVE_BEEN_DEFINED
PATHENGINE_POD_CLASSES_HAVE_BEEN_DEFINED = True
class cPosition:
    # public:  (we are all consenting adults here)
    def __init__(self, cell):
        pass
    tSigned32 x, y, cell
    self.operator = =(const cPosition& rhs) const
        if cell == -1:
            return cell == rhs.cell
        return cell == rhs.cell and x == rhs.x and y == rhs.y
    bool operator!=(const cPosition& rhs) const
        return not ((*self) == rhs)
class cHorizontalRange:
    # public:  (we are all consenting adults here)
    tSigned32 minX, minY, maxX, maxY
    self.operator = =(const cHorizontalRange& rhs) const
        return minX == rhs.minX and minY == rhs.minY and maxX == rhs.maxX and maxY == rhs.maxY
    bool operator!=(const cHorizontalRange& rhs) const
        return not ((*self) == rhs)
# #endif

iShape = object  # forward declaration (python: "what is a forward declaration")
iMesh = object  # forward declaration (python: "what is a forward declaration")
iAgent = object  # forward declaration (python: "what is a forward declaration")
iPath = object  # forward declaration (python: "what is a forward declaration")
iPathEngine = object  # forward declaration (python: "what is a forward declaration")
iCollisionContext = object  # forward declaration (python: "what is a forward declaration")

class iTestBed:
    def __operator__64_65_6c_65_74_65__(self, void_pointer) -> None:
        pass
    # public:  (we are all consenting adults here)

    @abstractmethod
    def getVersionAttributes(self) -> "char *const": ...
    @abstractmethod
    def getInterfaceMajorVersion(self) -> "tSigned32": ...
    @abstractmethod
    def getInterfaceMinorVersion(self) -> "tSigned32": ...

    @abstractmethod
    def reportError(self, error_type, error_string) -> None: ...

    @abstractmethod
    def loadBinary(self, filename, buffer_size) -> "char": ...
    @abstractmethod
    def freeBuffer(self, buffer) -> None: ...

    @abstractmethod
    def setMesh(self, mesh) -> None: ...
    @abstractmethod
    def setMesh(self, filename) -> None: ...  # 추가 -by Kell(09. 07. 24)
    @abstractmethod
    def releaseMesh(self) -> None: ...
    @abstractmethod
    def getMesh(self) -> "iMesh": ...

    @abstractmethod
    def receiveKeyMessage(self) -> "char": ...
    @abstractmethod
    def getKeyState(self, keystring) -> "bool": ...
    @abstractmethod
    def getLeftMouseState(self) -> "bool": ...
    @abstractmethod
    def getRightMouseState(self) -> "bool": ...
    @abstractmethod
    def getMouseScreenPosition(self, screenx, screeny) -> None: ...
    @abstractmethod
    def getMouseScreenDelta(self, screendx, screendy) -> None: ...

    @abstractmethod
    def positionAtMouse(self) -> "cPosition": ...
    @abstractmethod
    def positionAtMouse(self, screenx, screeny) -> "cPosition": ...

    @abstractmethod
    def setColour(self, colour) -> None: ...
    @abstractmethod
    def setColourRGB(self, r, g, b) -> None: ...
    @abstractmethod
    def setAdditiveBlending(self, alpha) -> None: ...
    @abstractmethod
    def setOpaque(self) -> None: ...

    @abstractmethod
    def zoomExtents(self) -> None: ...
    @abstractmethod
    def lookAt(self, target, angle, elevation, distance) -> None: ...
    @abstractmethod
    def lookAtWithPrecision(self, target, precisionX, precisionY, angle, elevation, distance) -> None: ...
    @abstractmethod
    def meshObstructsCamera(self) -> "bool": ...

    @abstractmethod
    def drawMesh(self) -> None: ...
    @abstractmethod
    def drawMeshEdges(self) -> None: ...
    @abstractmethod
    def drawBurntInObstacles(self) -> None: ...
    @abstractmethod
    def drawMeshExpansion(self, shape) -> None: ...
    @abstractmethod
    def drawSmallConvexExpansions(self, shape) -> None: ...
    @abstractmethod
    def drawAgent(self, agent, height) -> None: ...
    @abstractmethod
    def drawAgentWithPrecision(self, agent, height, precisionX, precisionY) -> None: ...
    @abstractmethod
    def drawAgentHeading(self, agent, size, height, heading) -> None: ...
    @abstractmethod
    def drawAgentHeadingWithPrecision(self, agent, size, height, heading, precisionX, precisionY) -> None: ...
    @abstractmethod
    def drawAgentExpansion(self, agent, expandedby) -> None: ...
    @abstractmethod
    def drawAgentsInContext(self, context, height) -> None: ...
    @abstractmethod
    def drawShape(self, shape, position, height) -> None: ...
    @abstractmethod
    def drawPath(self, path) -> None: ...
    @abstractmethod
    def drawPosition(self, position, size) -> None: ...
    @abstractmethod
    def drawLine(self, start, end) -> None: ...

    @abstractmethod
    def drawSquareBounds(self, start, distance) -> None: ...

    @abstractmethod
    def printText8by16(self, x, y, text) -> None: ...
    @abstractmethod
    def printTextLine(self, x, text) -> None: ...

    @abstractmethod
    def update(self) -> None: ...

    @abstractmethod
    def createSound(self, fileName, numberOfBuffers) -> "tSigned32": ...
    @abstractmethod
    def playSound(self, index) -> None: ...

    @abstractmethod
    def loadSplashImage(self, fileName) -> "tSigned32": ...
    @abstractmethod
    def displaySplashImage(self, x, y, imageIndex) -> None: ...
    @abstractmethod
    def displaySplashImage_Centred(self, imageIndex) -> None: ...

    @abstractmethod
    def drawRangeBounds(self, bounds) -> None: ...

# #endif // Include guard
