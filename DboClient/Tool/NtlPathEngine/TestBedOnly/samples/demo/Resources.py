# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/Resources.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/demo/Resources.cpp` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #pragma warning(disable : 4786)

from Resources import *  # noqa: F403 (it is fine)
from Error import *  # noqa: F403 (it is fine)
from SimpleDOM import *  # noqa: F403 (it is fine)
from Globals import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from i_testbed import *  # noqa: F403 (it is fine)

using str

def __init__(self, shapesScript):
    index: "long" = None
    index = gTestBed.loadSplashImage("demo_begin.png")
    if index == -1:
        Error("Fatal", "Could not find file 'bin\\demo_begin.png'.")
    assertD(index == SPLASH_BEGIN)
    index = gTestBed.loadSplashImage("demo_died.png")
    if index == -1:
        Error("Fatal", "Could not file 'bin\\demo_died.png'.")
    assertD(index == SPLASH_DIED)
    index = gTestBed.loadSplashImage("demo_levelcomplete.png")
    if index == -1:
        Error("Fatal", "Could not file 'bin\\demo_levelcomplete.png'.")
    assertD(index == SPLASH_LEVELCOMPLETE)
    index = gTestBed.loadSplashImage("demo_allcomplete.png")
    if index == -1:
        Error("Fatal", "Could not file 'bin\\demo_allcomplete.png'.")
    assertD(index == SPLASH_ALLCOMPLETE)
    index = gTestBed.loadSplashImage("demo_camera.png")
    if index == -1:
        Error("Fatal", "Could not file 'bin\\demo_camera.png'.")
    assertD(index == SPLASH_CAMERA)

    i: "long" = None
    for i in range(0, long(shapesScript._children.size())):
        element = shapesScript._children[i]
        if element._name != "shape":
            continue
        verticesString = element.getAttribute("vertices")
        ptr = verticesString.c_str()
        coords: "list" = None
        while 1:
            nextPtr: "char" = None
            coords.push_back(strtol(ptr, nextPtr, 10))
            assertR(*nextPtr == ',')
            ptr = nextPtr + 1
            coords.push_back(strtol(ptr, nextPtr, 10))
            if *nextPtr == 0:
                break
            assertR(*nextPtr == ',')
            ptr = nextPtr + 1
        _shapes.push_back(gPathEngine.newShape(coords.size() / 2, coords.front()))

def __del__(self):
    i: "size_t" = None
    for i in range(0, _shapes.size()):
        del _shapes[i]
