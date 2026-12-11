# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtltmapcnv/rasterng.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtltmapcnv/rasterng.c` (137 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Performance: yes.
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

from rasterng import *  # noqa: F403 (it is fine)

# 

#
# External variables

#
# Local variables
dstImage: "RwImage" = None
srcImage: "RwImage" = None
srcImgWidth: "RwUInt32" = None
srcImgHeight: "RwUInt32" = None

#
# Debug Variables


#
# rasterizer setup


# declare standard names
REALPROXY = True
EXACTPRESTEP = True
INTERP_COUNT_REALP = 0
INTERP_COUNT_REAL = 2
INTERP_COUNT_FIXED = 0
PREFIX = cnvNG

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
offset = (RwInt32FromRealMacro(SB.seg_v.part.r[1]))*\
RwImageGetStride(srcImage) +\
(RwInt32FromRealMacro(SB.seg_v.part.r[0])*4);\
src = ( RwImageGetPixels(srcImage) + offset );\
*scan = *src
\
scan += 1
\


from prolog.c import *  # noqa: F403 (it is fine)

# implement renderer specific functionality here
TESTEDGE = lambda edg1,edg2: None
(( (edg1.x == edg2.x) and (edg1.y == edg2.y) ) or \ ( (edg1.v.part.r[0] == edg2.v.part.r[0] ) and \ (edg1.v.part.r[1] == edg2.v.part.r[1] ) ))

# 
void
_rtltmapUVRemaperNonGreedy(RwImage *dstImg, RwTexCoords *dstUV, RwImage *srcImg, RwTexCoords *srcUV, RwReal rejectionSize)
    i: "RwInt32" = None

    dstImgWidth = RwImageGetWidth(dstImg)-1
    dstImgHeight = RwImageGetHeight(dstImg)-1

    RWFUNCTION(RWSTRING("_rtltmapUVRemaperNonGreedy"))

    srcImgWidth = RwImageGetWidth(srcImg)-1
    srcImgHeight = RwImageGetHeight(srcImg)-1

    dstImage = dstImg
    srcImage = srcImg

    for i in range(0, 3):
        EDGE[i].x = dstImgWidth * dstUV[i].u
        EDGE[i].y = dstImgHeight * dstUV[i].v
        EDGE[i].v.part.r[0] = (srcUV[i].u * srcImgWidth)
        EDGE[i].v.part.r[1] = (srcUV[i].v * srcImgHeight)

    if TESTEDGE(EDGE[0],EDGE[1]) or TESTEDGE(EDGE[1],EDGE[2]) or TESTEDGE(EDGE[2],EDGE[0]):
        RWRETURNVOID()

    # We don't do small size
    if ((RwRealMax3(EDGE[0].x,EDGE[1].x,EDGE[2].x) - RwRealMin3(EDGE[0].x,EDGE[1].x,EDGE[2].x)) < rejectionSize) or ((RwRealMax3(EDGE[0].y,EDGE[1].y,EDGE[2].y) - RwRealMin3(EDGE[0].y,EDGE[1].y,EDGE[2].y)) < rejectionSize):
        RWRETURNVOID()

    from body.c import *  # noqa: F403 (it is fine)

    RWRETURNVOID()
