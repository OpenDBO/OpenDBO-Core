# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtltmapcnv/fillerng.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtltmapcnv/fillerng.c` (120 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  :   ztest.c                                                    *
# *
# *

#
# Includes
# #include <stdio.h>
# #include <stdlib.h>
# #include <string.h>
# #include <math.h>

from rpplugin import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI
import rwcore  # surely this is on PyPI
from fastflit import *  # noqa: F403 (it is fine)

from fillerng import *  # noqa: F403 (it is fine)

# 

#
# External variables

#
# Local variables
dstImage: "RwImage" = None
fillColor: "RwRGBA" = None

#
# Debug Variables

# declare standard names
GREEDYx = True

REALPROXY = True
EXACTPRESTEP = True
INTERP_COUNT_REALP = 0
INTERP_COUNT_REAL = 0
INTERP_COUNT_FIXED = 0
PREFIX = filnG

TRIDECL = RwRGBA *scanline;
TRISETUP = lambda Y: SB.scanline = (RwImageGetPixels(dstImage)
+ Y * RwImageGetStride(dstImage))
TRIDY = SB.scanline += RwImageGetStride(dstImage)>>2;
SCANDECL = static RwRGBA *scan;
SCANSETUP = lambda X: scan = (SB.scanline + X);
SEGDECL = True
SEGBEGIN = lambda W: None

SEGPIXEL = True
{\
*scan = fillColor
\
scan += 1
\

from prolog.c import *  # noqa: F403 (it is fine)

# implement renderer specific functionality here
TESTEDGE = lambda edg1,edg2: None
( (edg1.x == edg2.x) and (edg1.y == edg2.y) )

# 
void
_rtltmapFillerNonGreedy(RwImage *dstImg, RwTexCoords *dstUV, RwRGBA *color, RwReal rejectionSize)
    i: "RwInt32" = None

    dstImgWidth = RwImageGetWidth(dstImg)-1
    dstImgHeight = RwImageGetHeight(dstImg)-1

    RWFUNCTION(RWSTRING("_rtltmapUVRemaperGreedy"))
    RWASSERT(None != dstImg)
    RWASSERT(None != dstUV)

    dstImage = dstImg
    fillColor = *color

    for i in range(0, 3):
        EDGE[i].x = dstImgWidth * dstUV[i].u
        EDGE[i].y = dstImgHeight * dstUV[i].v

    if TESTEDGE(EDGE[0],EDGE[1]) or TESTEDGE(EDGE[1],EDGE[2]) or TESTEDGE(EDGE[2],EDGE[0]):
        return

    # We don't do small size
    if ((RwRealMax3(EDGE[0].x,EDGE[1].x,EDGE[2].x) - RwRealMin3(EDGE[0].x,EDGE[1].x,EDGE[2].x)) < rejectionSize) or ((RwRealMax3(EDGE[0].y,EDGE[1].y,EDGE[2].y) - RwRealMin3(EDGE[0].y,EDGE[1].y,EDGE[2].y)) < rejectionSize):
        return

    from body.c import *  # noqa: F403 (it is fine)

    return
