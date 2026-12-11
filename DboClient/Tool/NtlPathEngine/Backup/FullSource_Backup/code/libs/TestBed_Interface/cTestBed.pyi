# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/cTestBed.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/cTestBed.h` (228 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef C_TESTBED_INCLUDED  (preprocessor? i barely know her)
C_TESTBED_INCLUDED = True

from i_testbed import *  # noqa: F403 (it is fine)

from platform_common.LoadSaveBinary import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.AttributesBuilder import *  # noqa: F403 (it is fine)
from DrawMesh import *  # noqa: F403 (it is fine)
from CameraControl import *  # noqa: F403 (it is fine)
from Camera import *  # noqa: F403 (it is fine)
from Draw3D import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from interface.ZoomExtents import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.cMesh import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.cShape import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.Profiler import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from LineCollidesWithTriangle import *  # noqa: F403 (it is fine)
from common.Containers.LazyPointerVector import *  # noqa: F403 (it is fine)

import stdio  # surely this is on PyPI

cMeshRenderInfo = object  # forward declaration (python: "what is a forward declaration")
controlinterface = object  # forward declaration (python: "what is a forward declaration")
iGraphicsInterface = object  # forward declaration (python: "what is a forward declaration")
osinterface = object  # forward declaration (python: "what is a forward declaration")
cGraphicsInterfaceRecorder = object  # forward declaration (python: "what is a forward declaration")
cAgentRenderPreprocess = object  # forward declaration (python: "what is a forward declaration")
cTestBedUserData = object  # forward declaration (python: "what is a forward declaration")

class cTestBed(iTestBed):
    self._expansionRecorders: "cLazyPointerVector<cGraphicsInterfaceRecorder>" = None
    self._smallConvexRecorders: "cLazyPointerVector<cGraphicsInterfaceRecorder>" = None
    self._agentRenderPreprocess: "cLazyPointerVector<cAgentRenderPreprocess>" = None

    self._cachedBoundsToggle: "bool" = None
    self._cachedBoundsValid: "bool" = None
    self._cachedBounds: "cHorizontalRange" = None
    self._cachedBoundsRecorder: "cGraphicsInterfaceRecorder" = None
    self._cachedBounds2Valid: "bool" = None
    self._cachedBounds2: "cHorizontalRange" = None
    self._cachedBounds2Recorder: "cGraphicsInterfaceRecorder" = None

    self.cip: "controlinterface" = None
    self.gip: "iGraphicsInterface" = None
    self.ip: "osinterface" = None

    self._mesh: "cHandle<cMesh>" = None

    self._pickedThisFrame: "bool" = None
    self._pickPosition: "cPosition" = None

    self._pickScreenX: "tSigned32" = None
    self._pickScreenY: "tSigned32" = None

    self._previousMouseValid: "bool" = None
    self._previousMouseX: "tSigned32" = None
    self._previousMouseY: "tSigned32" = None

    tUnsigned32 _startHigh, _startLow
    self._clocksBuffer = [None] * 20  # was double[20]
    self._clocksBufferPos: "int" = None

    self._currentY: "tSigned32" = None

    self._profile: "cProfile" = None

    self._cameraPositionSet: "bool" = None

    def meshUserData(self) -> "cTestBedUserData": ...

    # public:  (we are all consenting adults here)

    #... make private again
    def __init__(self, ip): ...
    def __del__(self): ...

    # iTestBed

    def getVersionAttributes(self) -> "char *const": ...

    def getInterfaceMajorVersion(self) -> "tSigned32":
        return TESTBED_INTERFACE_MAJOR_VERSION
    def getInterfaceMinorVersion(self) -> "tSigned32":
        return TESTBED_INTERFACE_MINOR_VERSION

    def reportError(self, error_type, error_string) -> None:
        Error(error_type,error_string)

    def loadBinary(self, filename, buffer_size) -> "char":
        return LoadBinary_AllocatedBuffer(filename,buffer_size)
    def freeBuffer(self, buffer) -> None:
        del buffer

    def setMesh(self, mesh) -> None: ...
    def setMesh(self, filename) -> None: ...  # 추가 -by Kell(09. 07. 24)
    def releaseMesh(self) -> None: ...

    def zoomExtents(self) -> None: ...

    def receiveKeyMessage(self) -> "char": ...
    def getKeyState(self, keystring) -> "bool": ...
    def getLeftMouseState(self) -> "bool": ...
    def getRightMouseState(self) -> "bool": ...

    def getMouseScreenPosition(self, screenx, screeny) -> None: ...
    def getMouseScreenDelta(self, screendx, screendy) -> None: ...

    def positionAtMouse(self) -> "cPosition": ...
    def positionAtMouse(self, screenx, screeny) -> "cPosition": ...

    def setColour(self, colour) -> None: ...
    def setColourRGB(self, r, g, b) -> None: ...

    def drawMesh(self) -> None: ...
    def drawMeshEdges(self) -> None: ...
    def drawMeshExpansion(self, shape) -> None: ...
    def drawAgent(self, agent, height) -> None: ...
    def drawShape(self, shape, position, height) -> None: ...
    def drawAgentHeading(self, agent, size, height, heading) -> None: ...
    def drawPath(self, path) -> None: ...
    def drawPosition(self, position, size) -> None: ...
    def drawLine(self, start, end) -> None: ...

    def drawSquareBounds(self, start, distance) -> None: ...
    def drawAgentExpansion(self, agent, expandedby) -> None: ...

    def printText8by16(self, x, y, text) -> None: ...
    def printTextLine(self, x, text) -> None: ...

    def update(self) -> None: ...

    def getMesh(self) -> "iMesh":
        return _mesh.get()

    def drawBurntInObstacles(self) -> None: ...
    def drawSmallConvexExpansions(self, shape) -> None: ...

    def drawAgentsInContext(self, context, height) -> None: ...

    def lookAt(self, target, angle, elevation, distance) -> None: ...
    def meshObstructsCamera(self) -> "bool": ...
    def setAdditiveBlending(self, alpha) -> None: ...
    def setOpaque(self) -> None: ...

    def drawAgentWithPrecision(self, agent, height, precisionX, precisionY) -> None: ...
    def drawAgentHeadingWithPrecision(self, agent, size, height, heading, precisionX, precisionY) -> None: ...
    def lookAtWithPrecision(self, target, precisionX, precisionY, angle, elevation, distance) -> None: ...

    def createSound(self, fileName, numberOfBuffers) -> "tSigned32": ...
    def playSound(self, index) -> None: ...

    def loadSplashImage(self, fileName) -> "tSigned32": ...
    def displaySplashImage(self, x, y, imageIndex) -> None: ...
    def displaySplashImage_Centred(self, imageIndex) -> None: ...

    def drawRangeBounds(self, bounds) -> None: ...

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        .operator delete(p)

    #======================

    def update_DontBeginScene(self) -> None: ...
    def update_Redraw(self) -> None: ...
    def beginScene(self) -> None: ...

    def getGIP(self) -> "iGraphicsInterface":
        return gip
    def getIP(self) -> "osinterface":
        return ip
    def getCIP(self) -> "controlinterface":
        return cip

    def refMesh(self) -> "cMesh":
        assertD(_mesh)
        return *_mesh

    def meshHasBeenSet(self) -> "bool":
        return _mesh!=0

    def draw3DMeshInternalEdges(self) -> None: ...
    def drawIntegerCrossesAround(self, position, radius, cross_size) -> None: ...
    def draw3DFace(self, f) -> None: ...
    def draw3DEdge(self, e) -> None: ...


def FromI(ptr) -> "cTestBed":
    return cTestBed(ptr)

# #endif
