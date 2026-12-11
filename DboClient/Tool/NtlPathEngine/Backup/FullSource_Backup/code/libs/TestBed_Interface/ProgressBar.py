# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/ProgressBar.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/ProgressBar.cpp` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.ProgressBar import *  # noqa: F403 (it is fine)
from cTestBed import *  # noqa: F403 (it is fine)
from interface.Singletons_TestBed import *  # noqa: F403 (it is fine)
from libs.TestBed_Application.interface.iGraphicsInterface import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

void
def DrawProgressBar(gip, description, percent, baseHeight):
    float sx, sy, ex, ey
    sx = 10.
    sy = float(baseHeight)
    ex = 630.  #....... query actual window width
    ey = float(baseHeight + 20)
    gs = gip.newGeometrySet()
    rg: "iRenderGeometry" = None
    list pointArray(12, 0)

    pointArray[0] = sx
    pointArray[1] = sy
    pointArray[3] = sx
    pointArray[4] = ey
    rg = gip.newLine(pointArray.front(), gs)
    gip.render_ScreenSpace(rg)

    pointArray[0] = sx
    pointArray[1] = sy
    pointArray[3] = ex
    pointArray[4] = sy
    rg = gip.newLine(pointArray.front(), gs)
    gip.render_ScreenSpace(rg)

    pointArray[0] = ex
    pointArray[1] = ey
    pointArray[3] = sx
    pointArray[4] = ey
    rg = gip.newLine(pointArray.front(), gs)
    gip.render_ScreenSpace(rg)

    pointArray[0] = ex
    pointArray[1] = ey
    pointArray[3] = ex
    pointArray[4] = sy
    rg = gip.newLine(pointArray.front(), gs)
    gip.render_ScreenSpace(rg)

    ex = percent * 620 + 10.

    pointArray[0] = sx
    pointArray[1] = sy
    pointArray[3] = sx
    pointArray[4] = ey
    pointArray[6] = ex
    pointArray[7] = ey
    pointArray[9] = ex
    pointArray[10] = sy
    rg = gip.newPolygon(4, pointArray.front(), gs)
    gip.render_ScreenSpace(rg)

    rg = gip.newText_8By16(10, baseHeight + 30, description, gs)
    gip.render_ScreenSpace(rg)

    gip.deleteGeometrySet(gs)

void
def updateProgress(self, description, percent):
    if description != _lastDescription or enoughTimePassed():
        DrawProgressBar(nSingletons.testBed().getGIP(), description, percent, 10)
        nSingletons.testBed().update()
        _lastUpdate.read()
        _lastDescription = description
