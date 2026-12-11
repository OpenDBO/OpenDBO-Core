# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppvs/rppvsaux.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppvs/rppvsaux.h` (88 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Potentially Visible Set plug-in

#
#
# file :     rpPVSaux.h
#
# abstract : handle culling of worldsectors in RenderWare
#
#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd. or
# Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 2001 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

def _rpPVSDestroyPoly(P) -> None: ...
def _rpPVSdecapitate(list) -> None: ...
def _rpPVSLinkCardinality(list) -> "RwInt32": ...
def _rpPVSLinkCardinality2(list) -> "RwInt32": ...

def _rpPVSaddendII(end, t) -> None: ...
def _rpPVScreateNode(t) -> "_rpPVSPolyListPtr": ...
def _rpPVSaddendIIp(end, t) -> None: ...
def _rpPVSDestroyPolyList(P) -> None: ...
def _rpPVSWorldGetNumWorldSectors(world) -> "RwInt32": ...

rpPVSSECTORCULL = True /* Tests whole sectors, and avoids testing many individual polygons */
rpPVSTRANSLUCENCY = True /* Treats translucent polygons as a special case: can be occluded, but not occluder */
rpPVSDETESS = True /* Detesselates triangles to improve the preprocessing speed */
rpPVSDECOLINEAR = True /* Removes slivers and colinear vertices to improve speed and accuracy */
rpPVSJUMP = True /* Skips sectors already determined as visible or in a trivial sector: see rpPVSSECTORCULL */
rpPVSORTHOGONALDETESSONLY = False

rpPVSABS = lambda x: ((x)<0.0 ? -(x) : (x)) /* Return absolute value */
rpPVSTHOU = 0.001
rpPVSSMALL = 0.000001 /* A small value to represent geometric zero */
rpPVSTINY = 0.000001 /* A very small value to represent computational zero */
rpPVSPNZ = lambda x: ((x)<-rpPVSSMALL ? -1 : ((x)>rpPVSSMALL ? 1 : 0)) /* Checks the sign of the value,
return s Pos (1), Neg (-1), Zero (0) */
rpPVSMIN = lambda x,y: ((x)<(y) ? (x) : (y))
rpPVSMAX = lambda x,y: ((x)>(y) ? (x) : (y))

rpPVSSECTORCULLTOL = 8

PVSaddendSupremeMacro = lambda _head, _tail, _cell: None
MACRO_START \
{ \
if _tail==None:
    \
{ \
_tail=_cell
\
_cell.next = None; \
_head=_tail
\
\
else:
    \
{ \
_tail.next=_cell
\
_cell.next = None; \
_tail=_tail.next
\
\
\
MACRO_STOP

PVSFindScalarMacro = lambda _px, _py, _pz, _Px, _Py, _Pz, _Pw, _scalar: None
MACRO_START \
{ \
_scalar = _px * _Px + _py * _Py + _pz * _Pz + _Pw
\
\
MACRO_STOP
