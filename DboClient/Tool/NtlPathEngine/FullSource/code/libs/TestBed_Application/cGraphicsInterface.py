# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Application/cGraphicsInterface.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Application/cGraphicsInterface.cpp` (328 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from cGraphicsInterface import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from Colours import *  # noqa: F403 (it is fine)
from D3D import *  # noqa: F403 (it is fine)
from VertexTypes import *  # noqa: F403 (it is fine)
from VertexBufferManager import *  # noqa: F403 (it is fine)
from RenderGeometry import *  # noqa: F403 (it is fine)
import list  # surely this is on PyPI

def __init__(self):
    pass  # TODO(snake): port the rest of this

cGraphicsInterface&
def refInstance(self):
    theInterface: "cGraphicsInterface" = None
    return theInterface

void
def endFrame(self):
    context: "cActionContext" = None
    i: "size_t" = None
    for i in range(0, _actions.size()):
        _actions[i].perform(context)
    context._renderBlended = True
    for i in range(0, _actions.size()):
        _actions[i].perform(context)
    for i in range(0, _actions.size()):
        if not _actions[i].isRenderGeometry():
            del _actions[i]
    _actions.clear()

    while not _frameHeld.empty():
        del _frameHeld.front()
        _frameHeld.pop_front()

class cSetCameraAction(iAction):
    self._target = [None] * 3  # was float[3]
    float _angle1, _angle2, _distance

    # public:  (we are all consenting adults here)

    def __init__(self, target, angle1, angle2, distance):
        _target[0] = target[0]
        _target[1] = target[1]
        _target[2] = target[2]
        _angle1 = angle1
        _angle2 = angle2
        _distance = distance
    def perform(self, context) -> None:
        cD3D.refInstance().setCamera3D(_target, _angle1, _angle2, _distance)

void
def setCamera(self, target, angle1, angle2, distance):
    _actions.push_back(cSetCameraAction(target, angle1, angle2, distance))

void
def setColour(self, colourString):
    float r, g, b
    RGBForString(colourString, r, g, b)
    setColour_RGB(r, g, b)

class cSetColourAction(iAction):
    float r, g, b
    # public:  (we are all consenting adults here)
    def __init__(self, r, g, b):
        def r(self, b):
            pass  # TODO(snake): port the rest of this
    def perform(self, context) -> None:
        cD3D.refInstance().setLightColour(r, g, b)

void
def setColour_RGB(self, r, g, b):
    _actions.push_back(cSetColourAction(r, g, b))

class cSetTransparencyAction(iAction):
    self.a: "float" = None
    # public:  (we are all consenting adults here)
    def __init__(self, a):
        def a(self, a):
            pass  # TODO(snake): port the rest of this
    def perform(self, context) -> None:
        cD3D.refInstance().setAlpha(a)
        context._blendingOn = (a != 1.0)

class cSetAdditiveAction(iAction):
    self.a: "float" = None
    # public:  (we are all consenting adults here)
    def __init__(self, a):
        def a(self, a):
            pass  # TODO(snake): port the rest of this
    def perform(self, context) -> None:
        cD3D.refInstance().setAlpha(a)
        context._blendingOn = True
void
def setAdditiveBlending(self, alpha):
    _actions.push_back(cSetAdditiveAction(alpha))

class cSetOpaqueAction(iAction):
    # public:  (we are all consenting adults here)
    def perform(self, context) -> None:
        cD3D.refInstance().setAlpha(1.0)
        context._blendingOn = False
void
def setOpaque(self):
    _actions.push_back(cSetOpaqueAction())

class cSetZBiasAction(iAction):
    self.value: "float" = None
    # public:  (we are all consenting adults here)
    def __init__(self, value):
        def value(self, value):
            pass  # TODO(snake): port the rest of this
    def perform(self, context) -> None:
        cD3D.refInstance().setZBias(value)

void
def setZBias(self, value):
    _actions.push_back(cSetZBiasAction(value))

class cGeometrySet:
    # public:  (we are all consenting adults here)

    list _held

cGeometrySet*
def newGeometrySet(self):
    return cGeometrySet

iRenderGeometry*
def newLine(self, pointarray, set):
    result = cLine(pointarray)
    if set:
        set._held.push_back(result)
    else:
        _frameHeld.push_back(result)
    return result
iRenderGeometry*
def newPolygon(self, points, pointarray, set):
    result = cPolygon(points, pointarray)
    if set:
        set._held.push_back(result)
    else:
        _frameHeld.push_back(result)
    return result
iRenderGeometry*
def newText_8By16(self, x, y, str, set):
    result = cText(x, y, str)
    if set:
        set._held.push_back(result)
    else:
        _frameHeld.push_back(result)
    return result

tSigned32
def loadImage(self, fileName):
    return cD3D.refInstance().loadImage(fileName)

iRenderGeometry*
def newSplashImage(self, x, y, loadedImageIndex, set):
    tSigned32 width, height
    width = cD3D.refInstance().getImageWidth(loadedImageIndex)
    height = cD3D.refInstance().getImageHeight(loadedImageIndex)
    result = cSplashImage(x, y, width, height, loadedImageIndex)
    if set:
        set._held.push_back(result)
    else:
        _frameHeld.push_back(result)
    return result
iRenderGeometry*
def newSplashImage(self, loadedImageIndex, set):
    tSigned32 x, y, width, height
    width = cD3D.refInstance().getImageWidth(loadedImageIndex)
    height = cD3D.refInstance().getImageHeight(loadedImageIndex)
    x = (cD3D.refInstance().getSizeX() - width) / 2
    y = (cD3D.refInstance().getSizeY() - height) / 2
    result = cSplashImage(x, y, width, height, loadedImageIndex)
    if set:
        set._held.push_back(result)
    else:
        _frameHeld.push_back(result)
    return result

void
def deleteGeometrySet(self, set):
    if set:
        _frameHeld.splice(_frameHeld.end(), set._held)
    del set

void
def render(self, element):
    #    element->render();
    _actions.push_back(element)

class cInto2DAction(iAction):
    # public:  (we are all consenting adults here)
    def perform(self, context) -> None:
        cD3D.refInstance().into2D()
class cOutOf2DAction(iAction):
    # public:  (we are all consenting adults here)
    def perform(self, context) -> None:
        cD3D.refInstance().outOf2D()

void
def render_ScreenSpace(self, element):
    _actions.push_back(cInto2DAction())
    _actions.push_back(element)
    _actions.push_back(cOutOf2DAction())
