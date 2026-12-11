# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtltmap/alwcren.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtltmap/alwcren.c` (101 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  :   render.c                                                    *
# *
# *

#
# Includes

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI
import math  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
import rwcore  # surely this is on PyPI
import rpdbgerr  # surely this is on PyPI

from rtltmap import *  # noqa: F403 (it is fine)
from fastflit import *  # noqa: F403 (it is fine)

#
# Local variables

areaLightSList: "RwSList" = None

# 

# declare standard names
REALPROXY = True
EXACTPRESTEP = True
INTERP_COUNT_REALP = 0
INTERP_COUNT_REAL = 3
INTERP_COUNT_FIXED = 0
PREFIX = alwci

TRIDECL = True
TRISETUP = lambda Y: None
TRIDY = True

SCANDECL = True
SCANSETUP = lambda X: None

SEGDECL = True
SEGBEGIN = lambda W: None
SEGPIXEL = True
MACRO_START \
{ \
pos: "RwV3d" = None
\
pos = rwSListGetNewEntry(areaLightSList, \ rwID_LTMAPPLUGIN | rwMEMHINTDUR_EVENT); \
pos.x = SB.seg_v.part.r[0]
\
pos.y = SB.seg_v.part.r[1]
\
pos.z = SB.seg_v.part.r[2]
\
\
MACRO_STOP

SEGEND = True

from prolog.c import *  # noqa: F403 (it is fine)

# implement renderer specific functionality here

# 
RwBool
_rtLtMapALWCRenderTriangle(RwSList *list, RwV2d *tri, RwV3d *vWC)
    RWFUNCTION(RWSTRING("_rtLtMapALWCRenderTriangle"))

    RWASSERT(None != list)
    areaLightSList = list

    EDGE[0].x = tri[0].x
    EDGE[0].y = tri[0].y
    EDGE[0].v.part.r[0] = vWC[0].x
    EDGE[0].v.part.r[1] = vWC[0].y
    EDGE[0].v.part.r[2] = vWC[0].z

    EDGE[1].x = tri[1].x
    EDGE[1].y = tri[1].y
    EDGE[1].v.part.r[0] = vWC[1].x
    EDGE[1].v.part.r[1] = vWC[1].y
    EDGE[1].v.part.r[2] = vWC[1].z

    EDGE[2].x = tri[2].x
    EDGE[2].y = tri[2].y
    EDGE[2].v.part.r[0] = vWC[2].x
    EDGE[2].v.part.r[1] = vWC[2].y
    EDGE[2].v.part.r[2] = vWC[2].z

    from body.c import *  # noqa: F403 (it is fine)

    RWRETURN(True)

#
