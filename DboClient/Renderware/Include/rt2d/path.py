# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2d/path.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rt2d/path.c` (2778 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Functionality for 2D rendering
#
# Copyright (c) 1998 Criterion Software Ltd.

#
# *
# Module  :   path.c                                                      *
# *
# Purpose :   Build paths                                                 *
# *

#
# Includes
import string  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rt2d import *  # noqa: F403 (it is fine)
from font import *  # noqa: F403 (it is fine)
from path import *  # noqa: F403 (it is fine)
from tri import *  # noqa: F403 (it is fine)
from gstate import *  # noqa: F403 (it is fine)
from path import *  # noqa: F403 (it is fine)
from stroke import *  # noqa: F403 (it is fine)
from fill import *  # noqa: F403 (it is fine)
from shape import *  # noqa: F403 (it is fine)
from rt2d import *  # noqa: F403 (it is fine)

# #if defined (__MWERKS__)  (preprocessor? i barely know her)
# #if (defined(RWVERBOSE))
# #pragma message (__FILE__ "/" _SKY_EXPAND(__LINE__) ": __MWERKS__ == " _SKY_EXPAND(__MWERKS__))
# #endif /* (defined (__MWERKS__)) */
# #if (__option (global_optimizer))
# #pragma always_inline off
# #endif /* (__option (global_optimizer)) */
# #endif /*  defined (__MWERKS__) */

#
# Local Types

RtCubicBezier = RwV2d

#
# Local (Static) Prototypes

#
# Local Defines
FILE_CURRENT_VERSION = 0x01
FILE_LAST_SUPPORTED_VERSION = 0x01
#
# Globals (across program)

#
# Local (static) Globals

#
# \ingroup rt2dpath
# \page rt2dpathoverview Rt2dPath Overview
#
# This overview explains the basics about creating, rendering and destroying
# paths. Refer to the API reference for more path functions. The User Guide
# chapter \e Using \e the \e 2D \e Toolkit explains the Rt2d toolkit in more
# detail.
#
# \par Creating a Path
#
# To create a path follow these steps:
#
# -#  \ref Rt2dPathCreate is used to create a new path.
# -#  \ref Rt2dPathLock locks the path.
# -#  Use one or more of the following functions to create the lines
# required:
# \li \ref Rt2dPathMoveto is used to define the current point for the
# specified path using the given coordinates.
# \li \ref Rt2dPathCurveto is used to add a curved line segment to the
# specified path. Specifies absolute coordinates.
# \li \ref Rt2dPathLineto is used to add a straight line segment to the
# specified path that extends from the current point to a point
# with the absolute coordinates.
# \li \ref Rt2dPathRCurveto is used to add a curved line segment to the
# specified path. Specifies relative coordinates from the previous
# point in the path.
# \li \ref Rt2dPathRLineto is used to add a straight line segment to the
# specified path that extends from the current point to a point
# with relative coordinates from the previous point in the path.
# \li  \ref Rt2dPathClose is used to add a line segment to the specified path
# that joins the current point with the first point defined for this
# path. This is optional.
#
# -#  \ref Rt2dPathUnlock unlocks the path.
#
#
# \par Creating Rectangles and Ovals
#
# To create rectangles or ovals follow these steps on an existing path:
#
# -# \ref Rt2dPathLock locks the path.
# -# Create the required object using:
# \li \ref Rt2dPathRect creates a rectangle.
# \li \ref Rt2dPathRoundRect creates a rectangle with rounded corners.
# \li \ref Rt2dPathOval creates an outline oval to the specified path
# that has the given position, width and height.
#
# -# \ref Rt2dPathUnlock unlocks the path.
#
# \par Rendering a Path
# \li \ref Rt2dPathFill is used to fill the specified path using the colors
# and texture coordinates of the given brush.
# \li \ref Rt2dPathStroke is used to paint the specified path using the given
# brush.
#
# \par Destroying a Path
# \li \ref Rt2dPathDestroy destroys a path.
# \li \ref Rt2dPathEmpty deletes all data describing the path without
# actually destroying the path.
#

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

# 

# Remove the 'x' enable SubPathPrint2d
RW2Dx = True

# #if (defined(RW2D) && defined(RWDEBUG))

static Rt2dPath *
def SubPathPrint2d(path):
    RWFUNCTION(RWSTRING("SubPathPrint2d"))

    if path:
        pnode: "rt2dPathNode" = None
        RwInt32 vcount, i

        pnode = _rt2dPathGetSegmentArray(path)
        vcount = _rt2dPathGetNumSegment(path)

        # copy prims
        for i in range(0, vcount):
            match pnode[i].type:
                case rt2dMOVE:
                    RWMESSAGE(("[%g %g] rt2dMOVE", pnode[i].pos.x, pnode[i].pos.y))
                break
                case rt2dLINE:
                    RWMESSAGE(("[%g %g] rt2dLINE", pnode[i].pos.x, pnode[i].pos.y))
                break
                case rt2dCURVE:
                    RWMESSAGE(("[%g %g] [%g %g] [%g %g] rt2dCURVE", pnode[i].pos.x, pnode[i].pos.y, pnode[i + 1].pos.x, pnode[i + 1].pos.y, pnode[i + 2].pos.x, pnode[i + 2].pos.y))
                i += 2
                break
                case _:
                    RWMESSAGE(("Unrecognized type"))
                break
        RWMESSAGE(("%s\n", path.closed ? "Closed" : "Open"))

    RWRETURN(path)

RT2DSUBPATHPRINT = lambda path: SubPathPrint2d(path)

# #endif /* ( defined(RW2D) && defined(RWDEBUG) ) */

# #if (!defined(RT2DSUBPATHPRINT))
RT2DSUBPATHPRINT = lambda path: /* No op */
# #endif /* (!defined(RT2DSUBPATHPRINT)) */

# 

Rt2dIsFlatMacro = lambda result, _control: None
MACRO_START \
{ \
RwV2d delta, dir
\
RwReal Sqdist, dot
\
\
RwV2dSub(delta, &(_control)[3], &(_control)[0]); \
Sqdist = RwV2dDotProduct(delta, delta); \
\
RwV2dSub(dir, &(_control)[1], &(_control)[0]); \
dot = RwV2dDotProduct(dir, delta); \
\
result = \
(RwV2dDotProduct(dir, dir) - Rt2dGlobals.sqTolerance) * \
Sqdist < (dot * dot); \
\
if result:
    \
{ \
\
RwV2dSub(dir, &(_control)[2], &(_control)[0]); \
dot = RwV2dDotProduct(dir, delta); \
\
result = \
(RwV2dDotProduct(dir, dir) - Rt2dGlobals.sqTolerance) * \
Sqdist < (dot * dot); \
\
\
\
MACRO_STOP

SubPathMoveto2dMacro = lambda _path, _pt: None
MACRO_START \
{ \
_pnode = (rt2dPathNode *) \
rwSListGetNewEntry((((_path)).segments), \ rwID_2DPLUGIN | rwMEMHINTDUR_EVENT); \
\
_pnode.type = rt2dMOVE
\
_pnode.pos.x = ((_pt)).x; \
_pnode.pos.y = ((_pt)).y; \
# normal unknowable
\
_pnode.normal.x = (RwReal) 0.0; \
_pnode.normal.y = (RwReal) 0.0; \
_pnode.dist = 0.0
\
\
\
MACRO_STOP

# #if (0)
SubPathLineto2dMacro = lambda _path, _pt: None
MACRO_START \
{ \
dir: "RwV2d" = None
\
length: "RwReal" = None
\
_pnode = (rt2dPathNode *) \
rwSListGetNewEntry((((_path)).segments), \ rwID_2DPLUGIN | rwMEMHINTDUR_EVENT); \
\
_pnode.type = rt2dLINE
\
_pnode.pos.x = ((_pt)).x; \
_pnode.pos.y = ((_pt)).y; \
dir.x = ((_pt)).y - (_pnode-1).pos.y; \
dir.y = (_pnode-1).pos.x - ((_pt)).x; \
RwV2dNormalizeMacro(length, _pnode.normal, dir); \
_pnode.dist = (_pnode-1).dist + length; \
_pnode.pos.z = _pnode.dist
\
\
MACRO_STOP
# #endif /* (0) */

SubPathLineto2dMacro = lambda _path, _pt: None
MACRO_START \
{ \
dir: "RwV2d" = None
\
l: "RwReal" = None
\
vcount = \
rwSListGetNumEntries(((_path).segments)); \
_pnode = (rt2dPathNode *) \
rwSListGetNewEntry((((_path)).segments), \ rwID_2DPLUGIN | rwMEMHINTDUR_EVENT); \
\
\
_pnode.type = rt2dLINE
\
_pnode.pos.x = ((_pt)).x; \
_pnode.pos.y = ((_pt)).y; \
dir.x = ((_pt)).y - (_pnode-1).pos.y; \
dir.y = (_pnode-1).pos.x - ((_pt)).x; \
RwV2dNormalizeMacro(l, &(_pnode).normal, dir); \
_pnode.dist = (_pnode-1).dist + l; \
\
if vcount > 1:
    \
{ \
RwV2dAdd(dir, &(_pnode-1).normal, &(_pnode).normal); \
l = 1.0 / RwV2dDotProduct(&(_pnode-1).normal, dir); \
RwV2dScale(&(_pnode-1).normal, dir, l); \
\
else:
    \
{ \
(_pnode-1).normal = (_pnode).normal; \
\
\
MACRO_STOP

SubPathCurveto2dMacro = lambda _path, _pt1,  _pt2, _pt3: None
MACRO_START \
{ \
dir: "RwV2d" = None
\
length: "RwReal" = None
\
vcount = \
rwSListGetNumEntries(((_path).segments)); \
_pnode = (rt2dPathNode *) \
rwSListGetNewEntries((((_path)).segments), \ 3, rwID_2DPLUGIN | rwMEMHINTDUR_EVENT);\
\
_pnode.type = rt2dCURVE
\
_pnode.pos.x = ((_pt1)).x; \
_pnode.pos.y = ((_pt1)).y; \
dir.x = ((_pt1)).y - (_pnode-1).pos.y; \
dir.y = (_pnode-1).pos.x - ((_pt1)).x; \
RwV2dNormalizeMacro(length, _pnode.normal, dir); \
_pnode.dist = (_pnode-1).dist + length; \
\
if vcount > 1:
    \
{ \
RwV2dAdd(dir, &(_pnode-1).normal, &(_pnode).normal); \
length = 1.0 / RwV2dDotProduct(&(_pnode-1).normal, dir); \
RwV2dScale(&(_pnode-1).normal, dir, length); \
\
else:
    \
{ \
(_pnode-1).normal = (_pnode).normal; \
\
\
_pnode += 1
\
_pnode.type = rt2dCURVE
\
_pnode.pos.x = ((_pt2)).x; \
_pnode.pos.y = ((_pt2)).y; \
dir.x = ((_pt2)).y - (_pnode-1).pos.y; \
dir.y = (_pnode-1).pos.x - ((_pt2)).x; \
RwV2dNormalizeMacro(length, _pnode.normal, dir); \
_pnode.dist = (_pnode-1).dist + length; \
\
_pnode += 1
\
_pnode.type = rt2dCURVE
\
_pnode.pos.x = ((_pt3)).x; \
_pnode.pos.y = ((_pt3)).y; \
dir.x = ((_pt3)).y - (_pnode-1).pos.y; \
dir.y = (_pnode-1).pos.x - ((_pt3)).x; \
RwV2dNormalizeMacro(length, _pnode.normal, dir); \
_pnode.dist = (_pnode-1).dist + length; \
\
(_path).flat = False; \
\
MACRO_STOP

SubPathClose2dMacro = lambda _path: None
MACRO_START \
{ \
(_path).closed = True; \
\
MACRO_STOP

# #if (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ))

SubPathMoveto2d = lambda _path, _pt: None
def SubPathMoveto2dMacro(_path, _pt):

    SubPathLineto2d = lambda _path, _pt: None
    def SubPathLineto2dMacro(_path, _pt):

        SubPathCurveto2d = lambda _path, _pt1, _pt2, _pt3: None
        def SubPathCurveto2dMacro(_path, _pt1, _pt2, _pt3):

            SubPathClose2d = lambda _path: None
            def SubPathClose2dMacro(_path):

                # #else /*  (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )) */

                # 

                void: "static" = None
def SubPathMoveto2d(path, pt):
    RWFUNCTION(RWSTRING("SubPathMoveto2d"))
    RWASSERT(_rt2dPathIsLocked(path))

    SubPathMoveto2dMacro(path, pt)

    RWRETURNVOID()

# 

void: "static" = None
def SubPathLineto2d(path, pt):
    RWFUNCTION(RWSTRING("SubPathLineto2d"))
    RWASSERT(_rt2dPathIsLocked(path))

    RWASSERT(rwSListGetNumEntries(((path).segments)) > 0)

    SubPathLineto2dMacro(path, pt)

    RWRETURNVOID()

# 

void: "static" = None
def SubPathCurveto2d(path, pt1, pt2, pt3):
    RWFUNCTION(RWSTRING("SubPathCurveto2d"))
    RWASSERT(_rt2dPathIsLocked(path))

    RWASSERT(rwSListGetNumEntries(((path).segments)) > 0)

    SubPathCurveto2dMacro(path, pt1, pt2, pt3)

    RWRETURNVOID()

# 

void: "static" = None
def SubPathClose2d(path):
    RWFUNCTION(RWSTRING("SubPathClose2d"))

    SubPathClose2dMacro(path)

    RWRETURNVOID()

# 

# #if (0)
RwBool: "static" = None
def IsFlat2d(control):
    result: "RwBool" = None

    RWFUNCTION(RWSTRING("IsFlat2d"))

    Rt2dIsFlatMacro(result, control)

    RWRETURN(result)

# #endif /* (0) */

# #endif /*  (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )) */

# 

static Rt2dPath *
def SubPathDestroy2d(path):
    next: "Rt2dPath" = None

    RWFUNCTION(RWSTRING("SubPathDestroy2d"))

    RWASSERT(path)

    next = path.next

    if path.segments != None:
        if _rt2dPathIsLocked(path):
            rwSListDestroy((path.segments))
        else:
            RwFree(path.segments)

    path.segments = None
    RwFreeListFree(Rt2dGlobals.pathFreeList, path)
    path = next

    # tail of path
    RWRETURN(path)

# 

void: "static" = None
def SubPathEmpty2d(path):
    RWFUNCTION(RWSTRING("SubPathEmpty2d"))
    RWASSERT(path)
    RWASSERT(_rt2dPathIsLocked(path))

    rwSListEmpty((path.segments))
    path.closed = False
    path.flat = True

    RWRETURNVOID()

# 

#
# \ingroup rt2dpath
# \ref Rt2dPathEmpty
# is used to delete all data describing the specified path
# without actually destroying it. This leaves the path empty and ready
# for a new path description to be constructed.
# The include file rt2d.h and the library file rt2d.lib are required to
# use this function.
# \param path  Pointer to the path.
# \return a pointer to the path if successful or NULL if there is an
# error.
# \see Rt2dPathCreate
# \see Rt2dPathDestroy
Rt2dPath *
def Rt2dPathEmpty(path):
    RWAPIFUNCTION(RWSTRING("Rt2dPathEmpty"))

    RWASSERT(None != path)
    RWASSERT(_rt2dPathIsLocked(path))

    Rt2dPathDestroy(path.next)
    path.next = None

    SubPathEmpty2d(path)
    path.curr = path

    RWRETURN(path)

# 

static Rt2dPath *
def SubPathCopy2d(dst, src):
    rt2dPathNode *pnode, *qnode
    vcount: "RwInt32" = None

    RWFUNCTION(RWSTRING("SubPathCopy2d"))

    RWASSERT(src)
    RWASSERT(dst)

    pnode = _rt2dPathGetSegmentArray(src)
    vcount = _rt2dPathGetNumSegment(src)

    if True == _rt2dPathIsLocked(dst):
        Rt2dPathEmpty(dst)

        rwSListGetNewEntries((dst.segments), vcount, rwID_2DPLUGIN | rwMEMHINTDUR_EVENT)
    else:
        RWASSERT(vcount <= _rt2dPathGetNumSegment(dst))

    qnode = _rt2dPathGetSegmentArray(dst)
    memcpy(qnode, pnode, len(rt2dPathNode) * vcount)

    if src.closed:
        SubPathClose2d(dst)

    dst.flat = src.flat

    RWRETURN(dst)

# 

#
# \ingroup rt2dpath
# \ref Rt2dPathCopy
# is used to duplicate the definition of the source path
# and store the result in the destination path.
# Note that the destination path is emptied before the copy is
# performed, therefore, the source and destination path arguments must
# not point to the same path.
# The include file rt2d.h and the library file rt2d.lib are required to
# use this function.
# \param dst  Pointer to the path that will receive the copy.
# \param src  Pointer to the path that is to be copied.
# \return a pointer to the destination path if successful or NULL if
# there is an error.
# \see Rt2dPathCreate
# \see Rt2dPathDestroy
Rt2dPath *
def Rt2dPathCopy(dst, src):
    Rt2dPath *srctarg, *dsttarg

    RWAPIFUNCTION(RWSTRING("Rt2dPathCopy"))

    RWASSERT(src)
    RWASSERT(dst)

    Rt2dPathEmpty(dst)

    SubPathCopy2d(dst, src)
    dsttarg = dst
    while True:  # was: for(srctarg = src->next; srctarg; srctarg = srctarg->next)  TODO(snake): figure out what this loop does
        dsttarg.next = Rt2dPathCreate()
        dsttarg = SubPathCopy2d(dsttarg.next, srctarg)

    RWRETURN(dst)

# 

#
# \ingroup rt2dpath
# \ref Rt2dPathMoveto
# is used to define the current point for the specified
# path using the given coordinates.
# Note that positions are defined in absolute coordinates and are
# subject to the current transformation matrix (CTM).
# The include file rt2d.h and the library file rt2d.lib are required to
# use this function.
# \param path  Pointer to the path.
# \param x  A RwReal value equal to the x-coordinate of the point.
# \param y  A RwReal value equal to the y-coordinate of the point.
# \return a pointer to the path if successful or NULL if there is an
# error.
# \see Rt2dPathLineto
# \see Rt2dPathCurveto
# \see Rt2dPathRLineto
# \see Rt2dPathRCurveto
Rt2dPath *
def Rt2dPathMoveto(path, x, y):

    RWAPIFUNCTION(RWSTRING("Rt2dPathMoveto"))

    RWASSERT(None != path)
    RWASSERT(_rt2dPathIsLocked(path))

    if rwSListGetNumEntries((path.curr.segments)) == 0:
        pt: "RwV2d" = None

        pt.x = x
        pt.y = y
        SubPathMoveto2d(path.curr, pt)
    else:
        # start a new subpath
        path.curr.next = Rt2dPathCreate()
        Rt2dPathLock(path.curr.next)
        path.curr = path.curr.next
        Rt2dPathMoveto(path, x, y)

    RWRETURN(path)

# 

#
# \ingroup rt2dpath
# \ref Rt2dPathLineto
# is used to add a straight line segment to the specified
# path that extends from the current point to a point with the given
# coordinates. After this function has executed the current point is
# equal to the point with the specified position.
# Note that positions are defined in absolute coordinates. Use the
# function \ref Rt2dPathRLineto to specify coordinates relative to the
# current point.
#
# Also note that the positions are subject to the current transformation
# matrix (CTM).
# The include file rt2d.h and the library file rt2d.lib are required to
# use this function.
# \param path  Pointer to the path.
# \param x  A RwReal value equal to the x-coordinate of the line's end-point
# \param y  A RwReal value equal to the y-coordinate of the line's end-point
# \return a pointer to the path if successful or NULL if there is an
# error.
# \see Rt2dPathRLineto
# \see Rt2dPathCurveto
# \see Rt2dPathRCurveto
# \see Rt2dPathMoveto
Rt2dPath *
def Rt2dPathLineto(path, x, y):

    pt: "RwV2d" = None

    RWAPIFUNCTION(RWSTRING("Rt2dPathLineto"))
    RWASSERT(_rt2dPathIsLocked(path))

    RWASSERT(None != path)

    pt.x = x
    pt.y = y
    SubPathLineto2d(path.curr, pt)

    RWRETURN(path)

# 

#
# \ingroup rt2dpath
# \ref Rt2dPathRLineto
# is used to add a straight line segment to the
# specified path that extends from the current point to a point with the
# given coordinates. After this function has executed the current point
# is equal to the point with the specified position.
# Note that positions are defined using coordinates relative to the
# currrent point. Use the function \ref Rt2dPathLineto to specify absolute
# coordinates.
#
# Also note that the positions are subject to the current transformation
# matrix (CTM).
# The include file rt2d.h and the library file rt2d.lib are required to
# use this function.
# \param path  Pointer to the path.
# \param x  A RwReal value equal to the x-coordinate of the line's end-point.
# \param y  A RwReal value equal to the y-coordinate of the line's  end-point.
# \return a pointer to the path if successful or NULL if there is an
# error.
# \see Rt2dPathLineto
# \see Rt2dPathRCurveto
# \see Rt2dPathCurveto
# \see Rt2dPathMoveto
Rt2dPath *
def Rt2dPathRLineto(path, x, y):
    pnode: "rt2dPathNode" = None
    vcount: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("Rt2dPathRLineto"))
    RWASSERT(_rt2dPathIsLocked(path))

    RWASSERT(None != path)

    vcount = rwSListGetNumEntries((path.curr.segments))
    pnode = (rt2dPathNode *)
    _rwSListGetEntry((path.curr.segments), vcount - 1)

    Rt2dPathLineto(path, pnode.pos.x + x, pnode.pos.y + y)

    RWRETURN(path)


# 

#
# \ingroup rt2dpath
# \ref Rt2dPathCurveto
# is used to add a curved line segment to the specified
# path. The curve is defined by the four control points of a cubic
# Bezier whose positions are given by the current point and the points
# passed to this function (in that order). After this function has
# executed, the current point is equal to the last position specified
# here.
#
# Note that positions are defined in absolute coordinates. Use the
# function \ref Rt2dPathRCurveto to specify coordinates relative to the
# current point.
#
# Also note that the positions are subject to the current transformation
# matrix (CTM).
#
# The include file rt2d.h and the library file rt2d.lib are required to
# use this function.
# \param path  Pointer to the path.
# \param x1  A RwReal value equal to the x-coordinate of the second control
# \param y1  A RwReal value equal to the y-coordinate of the second control
# \param x2  A RwReal value equal to the x-coordinate of the third control
# \param y2  A RwReal value equal to the y-coordinate of the third control
# \param x3  A RwReal value equal to the x-coordinate of the fourth control
# \param y3  A RwReal value equal to the y-coordinate of the fourth control
# \return a pointer to the path if successful or NULL if there is an
# error.
# \see Rt2dPathRCurveto
# \see Rt2dPathLineto
# \see Rt2dPathRLineto
# \see Rt2dPathMoveto
Rt2dPath *
def Rt2dPathCurveto(path, x1, y1, x2, y2, x3, y3):
    RwV2d pt1, pt2, pt3

    RWAPIFUNCTION(RWSTRING("Rt2dPathCurveto"))
    RWASSERT(_rt2dPathIsLocked(path))
    RWASSERT(None != path)

    pt1.x = x1
    pt1.y = y1

    pt2.x = x2
    pt2.y = y2

    pt3.x = x3
    pt3.y = y3

    SubPathCurveto2d(path.curr, pt1, pt2, pt3)

    RWRETURN(path)

# 

#
# \ingroup rt2dpath
# \ref Rt2dPathRCurveto
# is used to add a curved line segment to the specified
# path. The curve is defined by the four control points of a cubic
# Bezier whose positions are given by the current point and the points
# passed to this function (in that order). After this function has
# executed, the current point is equal to the last position specified
# here.
#
# Note that positions are defined using coordinates relative to the
# currrent point. Use the function \ref Rt2dPathCurveto to specify absolute
# coordinates.
#
# Also note that the positions are subject to the current transformation
# matrix (CTM).
#
# The include file rt2d.h and the library file rt2d.lib are required to
# use this function.
# \param path  Pointer to the path.
# \param x1  A RwReal value equal to the x-coordinate of the second control
# \param y1  A RwReal value equal to the y-coordinate of the second control
# \param x2  A RwReal value equal to the x-coordinate of the third control
# \param y2  A RwReal value equal to the y-coordinate of the third control
# \param x3  A RwReal value equal to the x-coordinate of the fourth control
# \param y3  A RwReal value equal to the y-coordinate of the fourth control
# \return a pointer to the path if successful or NULL if there is an
# error.
# \see Rt2dPathCurveto
# \see Rt2dPathRLineto
# \see Rt2dPathLineto
# \see Rt2dPathMoveto
Rt2dPath *
def Rt2dPathRCurveto(path, x1, y1, x2, y2, x3, y3):
    pnode: "rt2dPathNode" = None
    vcount: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("Rt2dPathRCurveto"))
    RWASSERT(_rt2dPathIsLocked(path))
    RWASSERT(None != path)

    vcount = rwSListGetNumEntries((path.curr.segments))
    pnode = (rt2dPathNode *)
    rwSListGetEntry((path.curr.segments), vcount - 1)

    Rt2dPathCurveto(path, pnode.pos.x + x1, pnode.pos.y + y1, pnode.pos.x + x2, pnode.pos.y + y2, pnode.pos.x + x3, pnode.pos.y + y3)

    RWRETURN(path)

# 

#
# \ingroup rt2dpath
# \ref Rt2dPathClose
# is used to add a line segment to the specified path that
# joins the current point with the first point defined for this
# path. This operation thus forces the path to define a closed 2D
# region.
#
# The include file rt2d.h and the library file rt2d.lib are required to
# use this function.
#
# \param path  Pointer to the path.
# \return a pointer to the path if successful or NULL if there is an
# error.
# \see Rt2dPathMoveto
# \see Rt2dPathLineto
# \see Rt2dPathCurveto
# \see Rt2dPathRLineto
# \see Rt2dPathRCurveto
# \see Rt2dPathCreate
# \see Rt2dPathDestroy
# \see Rt2dPathEmpty
Rt2dPath *
def Rt2dPathClose(path):
    curr: "Rt2dPath" = None
    vcount: "RwInt32" = None
    rt2dPathNode *firstnode, *lastnode
    RwV2d first, normal
    length: "RwReal" = None

    RWAPIFUNCTION(RWSTRING("Rt2dPathClose"))
    RWASSERT(_rt2dPathIsLocked(path))
    RWASSERT(path)

    curr = path.curr
    RWASSERT(curr)

    vcount = rwSListGetNumEntries((curr.segments))

    firstnode = (rt2dPathNode *)
    rwSListGetArray((curr.segments))
    lastnode = (rt2dPathNode *)
    rwSListGetEntry((curr.segments), vcount - 1)

    first = firstnode.pos

    normal.x = first.y - lastnode.pos.y
    normal.y = lastnode.pos.x - first.x

    # #if (0)

    if (normal.x != 0.0) or (normal.y != 0.0):
        length: "RwReal" = None
        pnode = (rt2dPathNode *)
        rwSListGetNewEntry(curr.segments, rwID_2DPLUGIN | rwMEMHINTDUR_EVENT)

        pnode.type = rt2dLINE
        pnode.pos = first

        RwV2dNormalizeMacro(length, pnode.normal, normal)
        pnode.dist = (pnode - 1).dist + length

        # because we may have reallocated...
        firstnode = rwSListGetArray(curr.segments)
        lastnode = pnode

    # #endif /* (0) */

    if (normal.x != 0.0) or (normal.y != 0.0):
        SubPathLineto2d(path.curr, first)

        firstnode = (rt2dPathNode *)
        rwSListGetArray((curr.segments))
        lastnode = (rt2dPathNode *)
        rwSListGetEntry((curr.segments), vcount)


    RwV2dAdd(normal, firstnode.normal, lastnode.normal)

    length = 1.0 / RwV2dDotProduct(firstnode.normal, normal)
    RwV2dScale(lastnode.normal, normal, length)

    # rt2dMOVE normal now knowable
    firstnode.normal = lastnode.normal

    curr.closed = True

    RWRETURN(path)


# 

#
# \ingroup rt2dpath
# \ref Rt2dPathRect
# is used to add an outline rectangle to the specified path
# that has the given position, width and height.
#
# Note that positions are defined in absolute coordinates and are
# subject to the current transformation matrix (CTM).
#
# The include file rt2d.h and the library file rt2d.lib are required to
# use this function.
# \param path  Pointer to the path.
# \param x  A RwReal value equal to the x-coordinate of the lower-left corner
# the rectangle.
# \param y  A RwReal value equal to the y-coordinate of the lower-left corner
# the rectangle.
# \param w  A RwReal value equal to the width of the rectangle.
# \param h  A RwReal value equal to the height of the rectangle.
# \return a pointer to the path if successful or NULL if there is an
# error.
# \see Rt2dPathRoundRect
# \see Rt2dPathOval
Rt2dPath *
def Rt2dPathRect(path, x, y, w, h):
    RWAPIFUNCTION(RWSTRING("Rt2dPathRect"))
    RWASSERT(_rt2dPathIsLocked(path))
    RWASSERT(None != path)

    Rt2dPathMoveto(path, x, y)

    Rt2dPathLineto(path, x + w, y)
    Rt2dPathLineto(path, x + w, y + h)
    Rt2dPathLineto(path, x, y + h)

    # #if (0)

    # special case rectangle
    pnode = rwSListGetNewEntries(path.segments, 3, rwID_2DPLUGIN | rwMEMHINTDUR_EVENT)

    pnode.type = rt2dLINE
    pnode.pos.x = x + w
    pnode.pos.y = y
    pnode.normal.x = 0.0
    pnode.normal.y = -1.0
    pnode.dist = w

    pnode += 1
    pnode.type = rt2dLINE
    pnode.pos.x = x + w
    pnode.pos.y = y + h
    pnode.normal.x = 1.0
    pnode.normal.y = 0.0
    pnode.dist = w + h

    pnode += 1
    pnode.type = rt2dLINE
    pnode.pos.x = x
    pnode.pos.y = y + h
    pnode.normal.x = 0.0
    pnode.normal.y = 1.0
    pnode.dist = 2 * w + h

    # #endif /* (0) */

    Rt2dPathClose(path)

    RWRETURN(path)

# 

#
# \ingroup rt2dpath
# \ref Rt2dPathRoundRect
# is used to add an outline rectangle with rounded
# corners to the specified path that has the given position, width,
# height and radius of curvature of the corners. The radius must be
# greater than zero.
#
# Note that positions are defined in absolute coordinates and are
# subject to the current transformation matrix (CTM).
#
# The include file rt2d.h and the library file rt2d.lib are required to
# use this function.
# \param path  Pointer to the path.
# \param x  A RwReal value equal to the x-coordinate of the lower-left corner
# the rectangle.
# \param y  A RwReal value equal to the y-coordinate of the lower-left corner
# the rectangle.
# \param w  A RwReal value equal to the width of the rectangle.
# \param h  A RwReal value equal to the height of the rectangle.
# \param radius  A RwReal value equal to the radius of the corners.
# \return a pointer to the path if successful or NULL if there is an
# error.
# \see Rt2dPathRect
# \see Rt2dPathOval
Rt2dPath *
def Rt2dPathRoundRect(path, x, y, w, h, radius):
    ctrlPos = (0.5522847498)

    RWAPIFUNCTION(RWSTRING("Rt2dPathRoundRect"))
    RWASSERT(_rt2dPathIsLocked(path))

    if radius <= (0.0):
        Rt2dPathRect(path, x, y, w, h)
    else:
        hstrut = radius * (2.0) < w
        vstrut = radius * (2.0) < h

        Rt2dPathMoveto(path, x + radius, y)

        if hstrut:
            Rt2dPathLineto(path, x + w - radius, y)

        Rt2dPathCurveto(path, x + w - radius * ((1.0) - ctrlPos), y, x + w, y + radius * ((1.0) - ctrlPos), x + w, y + radius)

        if vstrut:
            Rt2dPathLineto(path, x + w, y + h - radius)

        Rt2dPathCurveto(path, x + w, y + h - radius * ((1.0) - ctrlPos), x + w - radius * ((1.0) - ctrlPos), y + h, x + w - radius, y + h)

        if hstrut:
            Rt2dPathLineto(path, x + radius, y + h)

        Rt2dPathCurveto(path, x + radius * ((1.0) - ctrlPos), y + h, x, y + h - radius * ((1.0) - ctrlPos), x, y + h - radius)

        if vstrut:
            Rt2dPathLineto(path, x, y + radius)

        Rt2dPathCurveto(path, x, y + radius * ((1.0) - ctrlPos), x + radius * ((1.0) - ctrlPos), y, x + radius, y)

        Rt2dPathClose(path)


    RWRETURN(path)


# 

#
# \ingroup rt2dpath
# \ref Rt2dPathOval
# is used to add an outline oval to the specified path that
# has the given position, width and height.
#
# Note that positions are defined in absolute coordinates and are
# subject to the current transformation matrix (CTM).
#
# The include file rt2d.h and the library file rt2d.lib are required to
# use this function.
# \param path  Pointer to the path.
# \param x  A RwReal value equal to the x-coordinate of the lower-left corner
# the oval.
# \param y  A RwReal value equal to the y-coordinate of the lower-left corner
# the oval.
# \param w  A RwReal value equal to the width of the oval.
# \param h  A RwReal value equal to the height of the oval.
# \return a pointer to the path if successful or NULL if there is an
# error.
# \see Rt2dPathRect
# \see Rt2dPathRoundRect
Rt2dPath *
def Rt2dPathOval(path, x, y, w, h):
    ctrlPos = (0.5522847498)

    RWAPIFUNCTION(RWSTRING("Rt2dPathOval"))

    RWASSERT(None != path)
    RWASSERT(_rt2dPathIsLocked(path))

    Rt2dPathMoveto(path, x + w * (0.5), y)

    Rt2dPathCurveto(path, x + w * (0.5) + w * (0.5) * ctrlPos, y, x + w, y + h * (0.5) - h * (0.5) * ctrlPos, x + w, y + h * (0.5))

    Rt2dPathCurveto(path, x + w, y + h * (0.5) + h * (0.5) * ctrlPos, x + w * (0.5) + w * (0.5) * ctrlPos, y + h, x + w * (0.5), y + h)

    Rt2dPathCurveto(path, x + w * (0.5) - w * (0.5) * ctrlPos, y + h, x, y + h * (0.5) + h * (0.5) * ctrlPos, x, y + h * (0.5))

    Rt2dPathCurveto(path, x, y + h * (0.5) - h * (0.5) * ctrlPos, x + w * (0.5) - w * (0.5) * ctrlPos, y, x + w * (0.5), y)

    Rt2dPathClose(path)

    RWRETURN(path)


# 

Rt2dPath *
_rt2dScratchPath(void)
    RWFUNCTION(RWSTRING("_rt2dScratchPath"))

    Rt2dPathEmpty(Rt2dGlobals.scratch)

    RWRETURN(Rt2dGlobals.scratch)

# 

void: "static" = None
def Bisect2d(control, left, right):
    RwV2d vTemp, vTemp2

    RWFUNCTION(RWSTRING("Bisect2d"))

    RwV2dAdd(vTemp2, control[1], control[2])
    RwV2dScale(vTemp2, vTemp2, (0.5))

    RwV2dAdd(vTemp, control[0], control[1])
    RwV2dScale(left[1], vTemp, (0.5))

    RwV2dAdd(vTemp, control[3], control[2])
    RwV2dScale(right[2], vTemp, (0.5))

    RwV2dAdd(vTemp, left[1], vTemp2)
    RwV2dScale(left[2], vTemp, (0.5))

    RwV2dAdd(vTemp, right[2], vTemp2)
    RwV2dScale(right[1], vTemp, (0.5))

    RwV2dAdd(vTemp, left[2], right[1])
    RwV2dScale(left[3], vTemp, (0.5))

    RwV2dAssign(left[0], control[0])
    RwV2dAssign(right[0], left[3])
    RwV2dAssign(right[3], control[3])

    RWRETURNVOID()

# 
void: "static" = None
def Flatten2d(flat, control, depth):
    terminate: "RwBool" = None

    RWFUNCTION(RWSTRING("Flatten2d"))
    RWASSERT(_rt2dPathIsLocked(flat))

    terminate = (depth -= 1 < 0)
    if terminate:
        SubPathLineto2d(flat, control[3])
    else:
        Rt2dIsFlatMacro(terminate, control)
        if terminate:
            SubPathLineto2d(flat, control[3])
        else:
            RtCubicBezier left, right

            Bisect2d(control, left, right)

            Flatten2d(flat, left, depth)
            Flatten2d(flat, right, depth)

    RWRETURNVOID()

# 

Rt2dPath *
_rt2dSubPathFlatten(Rt2dPath * flat, const Rt2dPath * path)
    rt2dPathNode *pnode, *qnode
    RwInt32 vcount, i

    RWFUNCTION(RWSTRING("_rt2dSubPathFlatten"))
    RWASSERT(_rt2dPathIsLocked(flat))

    RWASSERT(None != path)

    # get tolerance in object space
    Rt2dGlobals.sqTolerance = _rt2dGetTolerance()

    pnode = _rt2dPathGetSegmentArray(path)
    vcount = _rt2dPathGetNumSegment(path)

    while True:  # was: for(i = 0; i < vcount; i++, pnode++)  TODO(snake): figure out what this loop does
        if pnode.type == rt2dCURVE:
            control = [None] * 4  # was RwV2d[4]

            control[0] = (pnode - 1).pos
            control[1] = (pnode + 0).pos
            control[2] = (pnode + 1).pos
            control[3] = (pnode + 2).pos
            Flatten2d(flat, control, Rt2dGlobals.flatDepth)
            i += 2
            pnode += 2
        elif pnode.type == rt2dLINE:
            SubPathLineto2d(flat, pnode.pos)
        else:
            qnode = (rt2dPathNode *)
            rwSListGetNewEntry((flat.segments), rwID_2DPATH | rwMEMHINTDUR_EVENT)
            *qnode = *pnode

    if path.closed:
        Rt2dPathClose(flat)

    RWRETURN(flat)

# 
Rt2dBBox *
_rt2dFlatSubPathExtendBBox(const Rt2dPath * path, Rt2dBBox * bbox)
    pnode: "rt2dPathNode" = None
    RwInt32 vcount, i

    RWFUNCTION(RWSTRING("_rt2dFlatSubPathExtendBBox"))

    RWASSERT(None != path)

    pnode = _rt2dPathGetSegmentArray(path)
    vcount = _rt2dPathGetNumSegment(path)

    # determine bbox of subpath
    while True:  # was: for(i = 0; i < vcount; i++, pnode++)  TODO(snake): figure out what this loop does
        if pnode.pos.x < bbox.x:
            bbox.x = pnode.pos.x
        elif pnode.pos.x > bbox.w:
            bbox.w = pnode.pos.x

        if pnode.pos.y < bbox.y:
            bbox.y = pnode.pos.y
        elif pnode.pos.y > bbox.h:
            bbox.h = pnode.pos.y

    RWRETURN(bbox)

# 

static Rt2dBBox *
def PathExtendBBox2d(path, bbox):
    target: "Rt2dPath" = None

    RWFUNCTION(RWSTRING("PathExtendBBox2d"))

    RWASSERT(None != path)
    RWASSERT(None != bbox)

    while True:  # was: for(target = path; NULL != target; target = target->next)  TODO(snake): figure out what this loop does
        if not target.flat:
            Rt2dPath *const flat = _rt2dScratchPath()

            _rt2dSubPathFlatten(flat, target)
            _rt2dFlatSubPathExtendBBox(flat, bbox)
        else:
            _rt2dFlatSubPathExtendBBox(target, bbox)

    RWRETURN(bbox)

# 

#
# \ingroup rt2dpath
# \ref Rt2dPathGetBBox
# is used to determine the parameters of an axis-aligned
# bounding-box that completely encloses the specified path. The box
# determined by this function is the box before the CTM has transformed
# the path.
#
# The include file rt2d.h and the library file rt2d.lib are required to
# use this function.
# \param path  Pointer to the path.
# \param bbox  Pointer to a Rt2dBBox value that will receive the path's
# box.
# \return a pointer to the path if successful or NULL if there is an
# error.
# \see Rt2dVisible
const Rt2dPath *
def Rt2dPathGetBBox(path, bbox):
    pnode: "rt2dPathNode" = None

    RWAPIFUNCTION(RWSTRING("Rt2dPathGetBBox"))

    RWASSERT(path)
    RWASSERT(bbox)

    pnode = _rt2dPathGetSegmentArray(path)
    bbox.x = bbox.w = pnode[0].pos.x
    bbox.y = bbox.h = pnode[0].pos.y

    PathExtendBBox2d(path, bbox)

    bbox.w -= bbox.x
    bbox.h -= bbox.y

    RWRETURN(path)

# 

Rt2dPath *
_rt2dPathOptimize(Rt2dPath * path)
    RWFUNCTION(RWSTRING("_rt2dPathOptimize"))

    # NULL path is valid
    if None != path:
        RWASSERT(_rt2dPathIsLocked(path))
        path.next = _rt2dPathOptimize(path.next)

        # delete degenerate subpaths
        if rwSListGetNumEntries((path.segments)) == 1:
            path = SubPathDestroy2d(path)

    RWRETURN(path)

# #if (defined __ICL)            /* Intel compiler optimises this bit badly */
# #pragma optimize ("", off)
# #endif

# 
static Rt2dPath *
def SubPathInset2d(path, inset):
    rt2dPathNode *pnode, *nextcorner, *firstnode
    RwInt32 vcount, i
    avgnormal: "RwV2d" = None
    pos: "RwV3d" = None

    RWFUNCTION(RWSTRING("SubPathInset2d"))
    RWASSERT(None != path)

    RT2DSUBPATHPRINT(path)

    firstnode = pnode =
    _rt2dPathGetSegmentArray(path)
    vcount = _rt2dPathGetNumSegment(path)

    # segment normal
    nextcorner = pnode
    if not path.closed:
        # NB first path node has no normal iff path is not closed
        nextcorner += 1

    while True:  # was: for(i = 1; i < vcount; i++, pnode++)  TODO(snake): figure out what this loop does
        corner: "rt2dPathNode" = None
        dot: "RwReal" = None

        # segment normal
        corner = nextcorner
        nextcorner = pnode + 1

        # corner normal
        RwV2dAdd(avgnormal, corner.normal, nextcorner.normal)
        dot = RwV2dDotProduct(nextcorner.normal, avgnormal)
        dot = inset / dot
        RwV2dScale(avgnormal, avgnormal, dot)

        RwV2dSub((RwV2d *) & pos, pnode.pos, avgnormal)

    #
    # if (path->closed)
    # {
    # pnode->pos = firstnode->pos;
    # }
    # else
    # {
    # RwV2dScale(&avgnormal, &nextcorner->normal, inset);
    # RwV2dSub(&pos, &pnode->pos, &avgnormal);
    # }
    RWRETURN(path)

# #if (defined __ICL)            /* Intel compiler optimises this bit badly */
# #pragma optimize ("", on)
# #endif

# 

#
# \ingroup rt2dpath
# \ref Rt2dPathInset
# is used to scale the specified path such that the new
# path is parallel to the original at every point. The perpendicular
# distance between the new and old paths is given by the inset; positive
# values result in a new path contained inside the original and vice
# versa.
#
# The include file rt2d.h and the library file rt2d.lib are required to
# use this function.
# \param path  Pointer to the path.
# \param inset  A RwReal value equal to the inset distance.
# \return a pointer to the path if successful or NULL if there is an
# error.
Rt2dPath *
def Rt2dPathInset(path, inset):
    target: "Rt2dPath" = None

    RWAPIFUNCTION(RWSTRING("Rt2dPathInset"))

    RWASSERT(path)

    while True:  # was: for(target = path; NULL != target; target = target->next)  TODO(snake): figure out what this loop does
        target.inset = inset

        target = SubPathInset2d(target, inset)

    RWRETURN(path)

# 

#
# \ingroup rt2dpath
# \ref Rt2dPathFlatten
# is used to convert the specified path to use only
# straight line segments. For the curved portions of the path, the
# degree of flattening may be controlled with a factor specified using
# the function \ref Rt2dDeviceSetFlat, which has a default value of 0.5. This
# factor specifies the maximum pixel error that is tolerated as the
# curves are tessellated.
#
# The include file rt2d.h and the library file rt2d.lib are required to
# use this function.
# \param path  Pointer to the path.
# \return a pointer to the path if successful or NULL if there is an
# error.
# \see Rt2dDeviceSetFlat
Rt2dPath *
def Rt2dPathFlatten(path):
    target: "Rt2dPath" = None

    RWAPIFUNCTION(RWSTRING("Rt2dPathFlatten"))
    RWASSERT(_rt2dPathIsLocked(path))
    RWASSERT(path)

    while True:  # was: for(target = path; NULL != target; target = target->next)  TODO(snake): figure out what this loop does
        if not target.flat:
            flat: "Rt2dPath" = None

            flat = _rt2dScratchPath()
            _rt2dSubPathFlatten(flat, target)
            SubPathEmpty2d(target)
            SubPathCopy2d(target, flat)

    RWRETURN(path)

# 

#
# \ingroup rt2dpath
# \ref Rt2dPathDestroy
# is used to destroy the specified path. All paths
# created by an application must be destroyed before the application
# closes down.
#
# The include file rt2d.h and the library file rt2d.lib are required to
# use this function.
# \param path  Pointer to the path.
# \return TRUE if successful or FALSE if there is an error
# \see Rt2dPathCreate
# \see Rt2dOpen
# \see Rt2dClose
RwBool
def Rt2dPathDestroy(path):
    result: "RwBool" = None

    RWAPIFUNCTION(RWSTRING("Rt2dPathDestroy"))

    # NULL path is valid
    result = (None != path)
    if result:
        Rt2dPathDestroy(SubPathDestroy2d(path))

    RWRETURN(result)

# 
void: "static" = None
rt2dPathDestruct(Rt2dPath *path)
    RWFUNCTION(RWSTRING("rt2dPathDestruct"))
    RWASSERT(path)

    # NULL path is valid
    if _rt2dPathIsLocked(path):
        rwSListDestroy((path.segments))
    elif None != path.segments:
        RwFree(path.segments)

    path.segments = None
    path.numSegment = 0

    if path.next:
        rt2dPathDestruct(path.next)
        Rt2dPathDestroy(path.next)
        path.next = None

    RWRETURNVOID()

# 

#
# \ingroup rt2dpath
# \ref Rt2dPathCreate
# is used to create a new path. The path is initially
# empty and locked but may be constructed using any combination of the
# available primitive line drawing procedures. A path may be closed or open,
# connected or disjoint (that is, have multiple boundaries), depending
# on how it has been constructed.
# The path should be unlocked after editing and before rendering it.
#
# Note that the current point for a newly created path is undefined. To
# establish an initial current point use the function \ref Rt2dPathMoveto.
#
# The include file rt2d.h and the library file rt2d.lib are required to
# use this function.
# \return a pointer to the new path if successful or NULL if there is an
# error.
# \see Rt2dPathDestroy
# \see Rt2dPathMoveto
# \see Rt2dPathLineto
# \see Rt2dPathCurveto
# \see Rt2dPathRLineto
# \see Rt2dPathRCurveto
# \see Rt2dPathRect
# \see Rt2dPathRoundRect
# \see Rt2dPathOval
# \see Rt2dPathLock
# \see Rt2dPathUnlock
Rt2dPath *
def Rt2dPathCreate():
    path: "Rt2dPath" = None

    RWAPIFUNCTION(RWSTRING("Rt2dPathCreate"))

    path = RwFreeListAlloc(Rt2dGlobals.pathFreeList, rwID_2DPATH | rwMEMHINTDUR_EVENT)
    if None != path:
        path.segments = None
        path.numSegment = 0
        path.closed = False
        path.flat = True
        path.next = None
        path.curr = path
        path.inset = 0

        Rt2dPathLock(path)

    RWRETURN(path)

# 

#
# \ingroup rt2dpath
# \ref Rt2dPathLock
# is used to lock a new path. This should be done before any modification
# append to the path.
#
# The include file rt2d.h and the library file rt2d.lib are required to
# use this function.
# \return a pointer to the new path if successful or NULL if there is an
# error.
# \see Rt2dPathCreate
# \see Rt2dPathUnlock
# \see Rt2dPathMoveto
# \see Rt2dPathLineto
# \see Rt2dPathCurveto
# \see Rt2dPathRLineto
# \see Rt2dPathRCurveto
# \see Rt2dPathRect
# \see Rt2dPathRoundRect
# \see Rt2dPathOval
Rt2dPath *
def Rt2dPathLock(path):
    result = path
    RWAPIFUNCTION(RWSTRING("Rt2dPathLock"))

    if None != path and not _rt2dPathIsLocked(path):
        list: "RwSList" = None
        list = _rwSListCreate(len(rt2dPathNode), rwID_2DPATH | rwMEMHINTDUR_EVENT)

        if list:
            pnode: "rt2dPathNode" = None
            dst: "rt2dPathNode" = None
            vcount: "RwInt32" = None

            pnode = _rt2dPathGetSegmentArray(path)
            vcount = _rt2dPathGetNumSegment(path)

            if vcount:
                RWASSERT(pnode)

                dst = (rt2dPathNode *)
                _rwSListGetNewEntries(list, vcount, rwID_2DPATH | rwMEMHINTDUR_EVENT)
                RWASSERT(dst)
                if dst:
                    memcpy(dst,pnode,len(rt2dPathNode)*vcount)

                RwFree(pnode)

            path.numSegment = -1
            path.segments = list
            Rt2dPathLock(path.next)

        else:
            result = None



    RWRETURN(result)
# 

#
# \ingroup rt2dpath
# \ref Rt2dPathUnlock
# is used to unlock a previously locked path. This should be done after any modification
# append to the path, not doing so can highly degrade performences.
#
# The include file rt2d.h and the library file rt2d.lib are required to
# use this function.
# \param path  Pointer to the path.
# \return a pointer to the new path if successful or NULL if there is an
# error.
# \see Rt2dPathCreate
# \see Rt2dPathLock
# \see Rt2dPathMoveto
# \see Rt2dPathLineto
# \see Rt2dPathCurveto
# \see Rt2dPathRLineto
# \see Rt2dPathRCurveto
# \see Rt2dPathRect
# \see Rt2dPathRoundRect
# \see Rt2dPathOval

Rt2dPath *
def Rt2dPathUnlock(path):
    result = path
    RWAPIFUNCTION(RWSTRING("Rt2dPathUnlock"))

    if None != path and _rt2dPathIsLocked(path):
        vcount = rwSListGetNumEntries((path.segments))
        dst: "rt2dPathNode" = None

        dst = (rt2dPathNode *)
        _rwSListToArray((path.segments))


        # Not needed as _rwSListToArray is destroying the list it self
        # _rwSListDestroy(path->segments);
        path.segments = dst
        path.numSegment = vcount

        Rt2dPathUnlock(path.next)

    RWRETURN(result)

# 

void
_rt2dPathClose(void)
    RWFUNCTION(RWSTRING("_rt2dPathClose"))

    Rt2dPathDestroy(Rt2dGlobals.scratch)

    RwFreeListDestroy(Rt2dGlobals.pathFreeList)

    Rt2dGlobals.pathFreeList = None

    RWRETURNVOID()

_rt2dPathFreeListBlockSize = 32,
_rt2dPathFreeListPreallocBlocks = 1
_rt2dPathFreeList: "RwFreeList" = None

#
# \ingroup rt2d
# \ref Rt2dPathSetFreeListCreateParams allows the developer to specify
# how many \ref Rt2dPath s to preallocate space for.
# Call before \ref RwEngineInit.
#
# \param blockSize  number of entries per freelist block.
# \param numBlocksToPrealloc  number of blocks to allocate on
# \ref RwFreeListCreateAndPreallocateSpace.
#
# \see RwFreeList
#
void
def Rt2dPathSetFreeListCreateParams(blockSize, numBlocksToPrealloc):
    # cannot use debugging macros since the debugger is not initialized before RwEngineInit
    #
    # RWAPIFUNCTION( RWSTRING( "Rt2dPathSetFreeListCreateParams" ) );

    _rt2dPathFreeListBlockSize = blockSize
    _rt2dPathFreeListPreallocBlocks = numBlocksToPrealloc

    #
    # RWRETURNVOID();

# 

RwBool
_rt2dPathOpen(void)
    RWFUNCTION(RWSTRING("_rt2dPathOpen"))

    Rt2dGlobals.pathFreeList =
    RwFreeListCreateAndPreallocateSpace(len(Rt2dPath), _rt2dPathFreeListBlockSize, len(RwInt32), _rt2dPathFreeListPreallocBlocks, _rt2dPathFreeList, rwID_2DPATH | rwMEMHINTDUR_GLOBAL)

    Rt2dGlobals.scratch = Rt2dPathCreate()
    Rt2dPathLock(Rt2dGlobals.scratch)
    RWRETURN(True)

#
# \ingroup rt2dpath
# \ref Rt2dPathStreamGetSize is used to  determine the size in bytes
# of the binary representation of the given path. This is used in
# the binary chunk header to indicate the size of the chunk. The size does
# include the size of the chunk header.
#
#
# \param path Pointer to the path.
#
# \return Returns a RwUInt32 value equal to the chunk size (in bytes) of
# the path or zero if there is an error.
#
# \see Rt2dPathStreamRead
# \see Rt2dPathStreamWrite
#
RwUInt32
def Rt2dPathStreamGetSize(path):
    size = 0
    wrkPath: "Rt2dPath" = None

    RWAPIFUNCTION(RWSTRING("Rt2dPathStreamGetSize"))

    if None == path:
        RWRETURN(0)

    # wrkPath = path->curr;
    wrkPath = path

    while None != wrkPath:
        size += len(_rt2streamPath)
        size += _rt2dPathGetNumSegment(wrkPath)*len(rt2dPathNode)

        size += rwCHUNKHEADERSIZE
        wrkPath = wrkPath.next


    RWRETURN(size)

#
# \ingroup rt2dpath
# \ref Rt2dPathStreamWrite is used to write the specified path to the
# given binary stream.
# Note that the stream will have been opened prior to this function call.
#
# \param path  Pointer to the path.
# \param stream  Pointer to the stream.
#
# \return Returns pointer to the path if successful or NULL if
# there is an error.
#
# \see Rt2dPathStreamRead
# \see Rt2dPathStreamGetSize
# \see RwStreamOpen
# \see RwStreamClose
#
Rt2dPath *
def Rt2dPathStreamWrite(path, stream):
    size: "RwUInt32" = None
    numSegment: "RwInt32" = None
    sPath: "_rt2streamPath" = None
    wrkPath: "Rt2dPath" = None
    wrkSrcNode: "rt2dPathNode" = None
    wrkDstNode: "rt2dPathNode" = None
    WriteNode: "rt2dPathNode" = None
    i: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("Rt2dPathStreamWrite"))

    if None == path or None == stream:
        RWRETURN(None)

    wrkPath = path
    size = Rt2dPathStreamGetSize(wrkPath)

    if not RwStreamWriteChunkHeader(stream, rwID_2DPATH, size):
        RWRETURN(None)

    # Set and Write Header
    sPath.version = FILE_CURRENT_VERSION
    numSegment = _rt2dPathGetNumSegment(wrkPath)
    sPath.numSegment = numSegment
    sPath.flag = 0

    if True == wrkPath.closed:
        sPath.flag |= RT2DSTREAMPATHFLAGCLOSED

    if True == wrkPath.flat:
        sPath.flag |= RT2DSTREAMPATHFLAGFLAT

    if None != wrkPath.next:
        sPath.flag |= RT2DSTREAMPATHFLAGGOTSUBPATH

    sPath.inset = wrkPath.inset
    RwMemRealToFloat32(sPath.inset, len(sPath.inset))
    RwMemLittleEndian32(sPath, len(sPath))

    if not RwStreamWrite(stream, sPath, len(_rt2streamPath)):
        RWRETURN(None)

    # Set and write PathNodes
    if numSegment:
        wrkSrcNode = _rt2dPathGetSegmentArray(wrkPath)
        WriteNode = RwMalloc(len(rt2dPathNode)*numSegment, rwID_2DPATH | rwMEMHINTDUR_EVENT)
        if None==WriteNode:
            RWRETURN(None)

        memcpy(WriteNode,wrkSrcNode,len(rt2dPathNode)*numSegment)

        wrkDstNode = WriteNode

        for i in range(0, numSegment):
            RwMemRealToFloat32(wrkDstNode.pos.x, len(wrkDstNode.pos.x))
            RwMemRealToFloat32(wrkDstNode.pos.y, len(wrkDstNode.pos.y))
            RwMemRealToFloat32(wrkDstNode.normal.x, len(wrkDstNode.normal.x))
            RwMemRealToFloat32(wrkDstNode.normal.y, len(wrkDstNode.normal.y))
            RwMemRealToFloat32(wrkDstNode.dist, len(wrkDstNode.dist))

            wrkDstNode += 1

        RwMemLittleEndian32(WriteNode, len(rt2dPathNode)*numSegment)

        # No segments, no write

        if not RwStreamWrite(stream, WriteNode, len(rt2dPathNode)*numSegment):
            RWRETURN(None)

        RwFree(WriteNode)

    if wrkPath.next:
        wrkPath = Rt2dPathStreamWrite(wrkPath.next,stream)

    if wrkPath:
        RWRETURN(path); /* Return the one submited rather than the actual main path */

    RWRETURN(None)

static Rt2dPath *
rt2dPathStreamRead_V0x01(Rt2dPath *path, _rt2streamPath *sPath, RwStream *stream)
    wrkPath: "Rt2dPath" = None
    rt2dPathNode *nodes, *wrkNodes
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("rt2dPathStreamRead_V0x01"))
    RWASSERT(stream)
    RWASSERT(sPath)
    RWASSERT(path)

    rt2dPathDestruct(path)

    path.curr = path

    path.numSegment = sPath.numSegment

    path.closed = (sPath.flag & RT2DSTREAMPATHFLAGCLOSED) ? True : False
    path.flat = (sPath.flag & RT2DSTREAMPATHFLAGFLAT) ? True : False
    path.inset = sPath.inset

    nodes = (rt2dPathNode *)
    RwMalloc(len(rt2dPathNode) * path.numSegment, rwID_2DPATH | rwMEMHINTDUR_EVENT)
    if None == nodes:
        RWRETURN(None)

    if path.numSegment:
        if RwStreamRead(stream, nodes, len(rt2dPathNode) * path.numSegment) != (len(rt2dPathNode) * path.numSegment):
            RWRETURN(None)

        RwMemLittleEndian32(nodes, len(rt2dPathNode) * path.numSegment)

    wrkNodes = nodes
    for i in range(0, sPath.numSegment):
        RwMemRealToFloat32(wrkNodes.pos.x, len(wrkNodes.pos.x))
        RwMemRealToFloat32(wrkNodes.pos.y, len(wrkNodes.pos.y))
        RwMemRealToFloat32(wrkNodes.normal.x, len(wrkNodes.normal.x))
        RwMemRealToFloat32(wrkNodes.normal.y, len(wrkNodes.normal.y))
        RwMemRealToFloat32(wrkNodes.dist, len(wrkNodes.dist))

        wrkNodes += 1

    path.segments = nodes

    if sPath.flag & RT2DSTREAMPATHFLAGGOTSUBPATH:
        if RwStreamFindChunk(stream, rwID_2DPATH, None, None):
            path.next = Rt2dPathStreamRead(stream)
        else:
            RWRETURN(None)


    wrkPath = path.next
    while None != wrkPath:
        wrkPath.curr = path
        wrkPath = wrkPath.next

    RWRETURN(path)

Rt2dPath *
_rt2dPathStreamReadTo(Rt2dPath *path, RwStream *stream)
    sPath: "_rt2streamPath" = None
    RWFUNCTION(RWSTRING("_rt2dPathStreamReadTo"))


    # Read the Path header
    if RwStreamRead(stream, sPath, len(sPath)) != len(sPath):
        RWRETURN(None)

    # Convert it
    RwMemNative32(sPath, len(sPath))

    RwMemFloat32ToReal(sPath.inset, len(sPath.inset))


    RWASSERT(sPath.version <= FILE_LAST_SUPPORTED_VERSION and sPath.version >= FILE_CURRENT_VERSION)

    match sPath.version:
        case 0x01:
            /* FILE_CURRENT_VERSION */
        path = rt2dPathStreamRead_V0x01(path,sPath,stream)
        break
        case _:
            RWMESSAGE(((RWSTRING("Rt2dPath Unsupported Version %d\n")), sPath.version))
        break

    RWRETURN(path)


#
# \ingroup rt2dpath
# \ref Rt2dPathStreamRead is used to read a path object from the
# specified binary stream. Note that prior to this function call a
# path chunk must be found in the stream using the
# \ref RwStreamFindChunk API function.
#
# The sequence to locate and read a path from a binary stream is
# as follows:
# \code
# RwStream *stream;
# Rt2dPath *newPath;
#
# stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, "mybinary.xxx");
# if( stream )
# {
# if( RwStreamFindChunk(stream, rwID_2DPATH, NULL, NULL) )
# {
# newPath = Rt2dPathStreamRead(stream);
# }
#
# RwStreamClose(stream, NULL);
# }
# \endcode
#
# \param stream  Pointer to the stream.
#
# \return Returns pointer to the path if successful or NULL if there is an error.
#
# \see Rt2dPathStreamWrite
# \see Rt2dPathStreamGetSize
# \see RwStreamOpen
# \see RwStreamClose
Rt2dPath *
def Rt2dPathStreamRead(stream):
    path = Rt2dPathCreate()
    result = None
    RWAPIFUNCTION(RWSTRING("Rt2dPathStreamRead"))

    result = _rt2dPathStreamReadTo(path,stream)

    if None == result:
        Rt2dPathDestroy(path)

    RWRETURN(result)

#
# \ingroup rt2dpath
# \ref Rt2dPathCreateMorphResultPath is used to create a
# result path for a morphing operation. The created path will be used as
# a result for morph animation, allowing to apply geometrics modification
# of the path without the need to keep it locked
#
# \param path  Pointer to source path
#
# \return Returns pointer to the created path if successful or NULL if there is an error.
#
# \see Rt2dPathMorph
# \see Rt2dPathLock
# \see Rt2dPathUnlock
Rt2dPath *
def Rt2dPathCreateMorphResultPath(path):
    result = None

    RWAPIFUNCTION(RWSTRING("Rt2dPathCreateMorphResultPath"))

    if None == path:
        RWRETURN(None)

    result = Rt2dPathCreate()

    if None == result:
        RWRETURN(None)

    Rt2dPathLock(result)

    Rt2dPathCopy(result,path)

    Rt2dPathUnlock(result)


    RWRETURN(result)

#
# \ingroup rt2dpath
# \ref Rt2dPathMorph is used to apply a morphing animation to two path.
# the result of this operation will be stored in a result path, created using
# \ref Rt2dPathCreateMorphResultPath. An alpha value, indicating the degree
# of morphing between the source and the destination path should be provided.
# \li if Alpha = 0, the result path will be equal to the source path
# \li if Alpha = 1, the result path will be equal to the destination path
#
# \param result Pointer to the result path
# \param source  Pointer to the source path
# \param destination  Pointer to the destination path
# \param alpha  an RwReal value indicating the degree of morphing
#
# \return Returns pointer to the result path if successful or NULL if there is an error.
#
# \see Rt2dPathCreateMorphResultPath
Rt2dPath *
def Rt2dPathMorph(result, source, destination, alpha):
    rt2dPathNode *dstNode, *srcNode, *resNode
    RwInt32 dstCount, srcCount, resCount
    RWAPIFUNCTION(RWSTRING("Rt2dPathMorph"))

    RWASSERT(result)
    RWASSERT(source)
    RWASSERT(destination)

    dstCount = _rt2dPathGetNumSegment(destination)
    srcCount = _rt2dPathGetNumSegment(source)
    resCount = _rt2dPathGetNumSegment(result)

    RWASSERT(resCount == dstCount)
    RWASSERT(srcCount == dstCount)

    dstNode = _rt2dPathGetSegmentArray(destination)
    srcNode = _rt2dPathGetSegmentArray(source)
    resNode = _rt2dPathGetSegmentArray(result)

    if 1.0 == alpha:
        memcpy(resNode, dstNode, len(rt2dPathNode) * resCount)
    elif 0.0 == alpha:
        memcpy(resNode, srcNode, len(rt2dPathNode) * resCount)
    else:
        i: "RwInt32" = None
        tmp: "RwV2d" = None

        for i in range(0, resCount):
            # resNode.type; no change
            RwV2dSub (tmp, dstNode.pos, srcNode.pos)
            RwV2dScale(tmp,tmp,alpha)
            RwV2dAdd(resNode.pos,srcNode.pos,tmp)

            RwV2dSub (tmp, dstNode.normal, srcNode.normal)
            RwV2dScale(tmp,tmp,alpha)
            RwV2dAdd(resNode.normal,srcNode.normal,tmp)

            resNode.dist = srcNode.dist + (dstNode.dist - srcNode.dist)*alpha

            dstNode += 1
            srcNode += 1
            resNode += 1


    if None != result.next:
        if None == Rt2dPathMorph(result.next, source.next, destination.next, alpha):
            RWRETURN(None)


    RWRETURN(result)

p = point
p1 = nodeList.pos
p2 = nodeListb.pos

RwBool: "static" = None
_RwV2dIsInPathAlgo1(RwV2d *point, Rt2dPath *path)
    rt2dPathNode *nodeList, *nodeListb
    i: "RwInt32" = None
    xinter: "RwReal" = None
    counter = 0

    RWFUNCTION(RWSTRING("_RwV2dIsInPathAlgo1"))

    nodeList = _rt2dPathGetSegmentArray(path)
    nodeListb = nodeList

    for i in range(0, _rt2dPathGetNumSegment(path)-1):
        nodeListb += 1

        if p.y > RwRealMin2(p1.y,p2.y):
            if p.y <= RwRealMax2(p1.y,p2.y):
                if p.x <= RwRealMax2(p1.x,p2.x):
                    if p1.y != p2.y:
                        xinter = (p.y-p1.y)*(p2.x-p1.x)/(p2.y-p1.y)+p1.x
                        if p1.x == p2.x or p.x <= xinter:
                            counter += 1

        nodeList += 1


    RWRETURN((counter % 2)!=0)

#
# \ingroup rt2drwv2d
# \ref RwV2dIsInPath is used to test if a point is inside a path.
# the path should be a closed flat path
#
# \param point Pointer to the tested point
# \param path Pointer to the path
#
# \return Returns TRUE if the point is inside the path or TRUE if it is not.
#
# \see Rt2dPathCreateMorphResultPath
RwBool
def RwV2dIsInPath(point, path):
    result = False

    RWAPIFUNCTION(RWSTRING("RwV2dIsInPath"))

    RWASSERT(point)
    RWASSERT(path)
    RWASSERT(True == path.closed)
    # RWASSERT(TRUE == path->flat);

    result = _RwV2dIsInPathAlgo1(point, path)

    RWRETURN(result)

#
# \ingroup rt2drwv2d
# \ref RwV2dInvertTransform is used to transform a point specified in screen space
# ( 0.0f -> 1.0f  on both axes, origin in Top Left corner )
# into the current CTM coordinate space
#
# \param pointOut Pointer to the transformed point
# \param pointIn Pointer to the point to transform
#
# \return Returns the pointer to the transformed point on succes, or NULL on error.
#
# \see Rt2dPathCreateMorphResultPath
RwV2d *
def RwV2dInvertTransform(pointOut, pointIn):
    rpoint: "RwV3d" = None
    mtx: "RwMatrix" = None
    RWAPIFUNCTION(RWSTRING("RwV2dInvertTransform"))
    RWASSERT(pointOut)
    RWASSERT(pointIn)

    memcpy(rpoint,pointIn,len(RwV2d))
    rpoint.z = 0.0

    RwMatrixInvert( mtx, Rt2dGlobals.ctm[Rt2dGlobals.mtos])
    RwV3dTransformPoint(rpoint, rpoint, mtx)

    memcpy(pointOut,rpoint,len(RwV2d))

    RWRETURN(pointOut)


# ongoing work..


# 


# #if (0)

void: "static" = None
def LineInset2d(target, source, R):
    normal: "RwV2d" = None
    delta: "RwV2d" = None

    RWFUNCTION(RWSTRING("LineInset2d"))

    RwV2dLineNormal(normal, source[1], source[2])
    RwV2dScale(delta, normal, R)

    RwV2dAdd(target[0], source[0], delta)
    RwV2dAdd(target[3], source[1], delta)

    target[1].x = target[0].x - normal.y
    target[1].y = target[0].y + normal.x

    target[2].x = target[3].x + normal.y
    target[2].y = target[3].y - normal.x

    RWRETURNVOID()

# 
void: "static" = None
def BezierInset2d(target, source, R):

    RwV2d P0, D1, D2, P3
    RwV2d Q0, E1, E2, Q3

    RWFUNCTION(RWSTRING("BezierInset2d"))

    P0.x = source[0].x
    P0.y = source[0].y
    P3.x = source[3].x
    P3.y = source[3].y
    D1.x = source[1].x - P0.x
    D1.y = source[1].y - P0.y
    D2.x = source[2].x - P3.x
    D2.y = source[2].y - P3.y

    Q0.x =
    P0.x + 3 * (D1.y * R) / sqrt(9 * RwPow(D1.y, 2) + 9 * RwPow(D1.x, 2))
    Q0.y =
    P0.y - 3 * (D1.x * R) / sqrt(9 * RwPow(D1.y, 2) + 9 * RwPow(D1.x, 2))
    Q3.x =
    2 * P0.x - 2 * P3.x + 3 * D1.x - 3 * D2.x + 3 * (P3.x - P0.x - 2 * D1.x + D2.x) +
    3 * D1.x + P0.x +
    (3 * (2 * P0.y - 2 * P3.y + 3 * D1.y - 3 * D2.y) + 6 * (P3.y - P0.y - 2 * D1.y + D2.y) + 3 * D1.y) * R / sqrt(RwPow(3 * (2 * P0.y - 2 * P3.y + 3 * D1.y - 3 * D2.y) + 6 * (P3.y - P0.y - 2 * D1.y + D2.y) + 3 * D1.y, 2) + RwPow(3 * (2 * P3.x - 2 * P0.x - 3 * D1.x + 3 * D2.x) + 6 * (P0.x - P3.x + 2 * D1.x - D2.x) - 3 * D1.x, 2))
    Q3.y =
    2 * P0.y - 2 * P3.y + 3 * D1.y - 3 * D2.y + 3 * (P3.y - P0.y - 2 * D1.y + D2.y) +
    3 * D1.y + P0.y +
    (3 * (2 * P3.x - 2 * P0.x - 3 * D1.x + 3 * D2.x) + 6 * (P0.x - P3.x + 2 * D1.x - D2.x) - 3 * D1.x) * R / sqrt(RwPow(3 * (2 * P0.y - 2 * P3.y + 3 * D1.y - 3 * D2.y) + 6 * (P3.y - P0.y - 2 * D1.y + D2.y) + 3 * D1.y, 2) + RwPow(3 * (2 * P3.x - 2 * P0.x - 3 * D1.x + 3 * D2.x) + 6 * (P0.x - P3.x + 2 * D1.x - D2.x) - 3 * D1.x, 2))
    E1.x =
    3 * D1.x +
    6 * (R * (P3.y - P0.y - 2 * D1.y + D2.y)) / sqrt(9 * RwPow(D1.y, 2) + 9 * RwPow(D1.x, 2)) -
    1.5 * (D1.y * (R * (36 * (D1.y * (P3.y - P0.y - 2 * D1.y + D2.y)) - 36 * (D1.x * (P0.x - P3.x + 2 * D1.x - D2.x))))) /
    RwPow(9 * RwPow(D1.y, 2) + 9 * RwPow(D1.x, 2), (3.0 / 2.0))
    E1.y =
    3 * D1.y +
    6 * (R * (P0.x - P3.x + 2 * D1.x - D2.x)) / sqrt(9 * RwPow(D1.y, 2) + 9 * RwPow(D1.x, 2)) +
    1.5 * (D1.x * (R * (36 * (D1.y * (P3.y - P0.y - 2 * D1.y + D2.y)) - 36 * (D1.x * (P0.x - P3.x + 2 * D1.x - D2.x))))) /
    RwPow(9 * RwPow(D1.y, 2) + 9 * RwPow(D1.x, 2), (3.0 / 2.0))
    E2.x =
    3 * (2 * P0.x - 2 * P3.x + 3 * D1.x - 3 * D2.x) + 6 * (P3.x - P0.x - 2 * D1.x + D2.x) +
    3 * D1.x +
    R * (6 * (2 * P0.y - 2 * P3.y + 3 * D1.y - 3 * D2.y) + 6 * (P3.y - P0.y - 2 * D1.y + D2.y)) / sqrt(RwPow(3 * (2 * P0.y - 2 * P3.y + 3 * D1.y - 3 * D2.y) + 6 * (P3.y - P0.y - 2 * D1.y + D2.y) + 3 * D1.y, 2) + RwPow(3 * (2 * P3.x - 2 * P0.x - 3 * D1.x + 3 * D2.x) + 6 * (P0.x - P3.x + 2 * D1.x - D2.x) - 3 * D1.x, 2)) -
    0.5 *
    ((3 * (2 * P0.y - 2 * P3.y + 3 * D1.y - 3 * D2.y) + 6 * (P3.y - P0.y - 2 * D1.y + D2.y) + 3 * D1.y) * (R * (2 * ((3 * (2 * P0.y - 2 * P3.y + 3 * D1.y - 3 * D2.y) + 6 * (P3.y - P0.y - 2 * D1.y + D2.y) + 3 * D1.y) * (6 * (2 * P0.y - 2 * P3.y + 3 * D1.y - 3 * D2.y) + 6 * (P3.y - P0.y - 2 * D1.y + D2.y))) + 2 * ((3 * (2 * P3.x - 2 * P0.x - 3 * D1.x + 3 * D2.x) + 6 * (P0.x - P3.x + 2 * D1.x - D2.x) - 3 * D1.x) * (6 * (2 * P3.x - 2 * P0.x - 3 * D1.x + 3 * D2.x) + 6 * (P0.x - P3.x + 2 * D1.x - D2.x)))))) /
    RwPow(RwPow (3 * (2 * P0.y - 2 * P3.y + 3 * D1.y - 3 * D2.y) + 6 * (P3.y - P0.y - 2 * D1.y + D2.y) + 3 * D1.y, 2) + RwPow(3 * (2 * P3.x - 2 * P0.x - 3 * D1.x + 3 * D2.x) + 6 * (P0.x - P3.x + 2 * D1.x - D2.x) - 3 * D1.x, 2), (3.0 / 2.0))
    E2.y =
    3 * (2 * P0.y - 2 * P3.y + 3 * D1.y - 3 * D2.y) + 6 * (P3.y - P0.y - 2 * D1.y + D2.y) +
    3 * D1.y +
    R * (6 * (2 * P3.x - 2 * P0.x - 3 * D1.x + 3 * D2.x) + 6 * (P0.x - P3.x + 2 * D1.x - D2.x)) / sqrt(RwPow(3 * (2 * P0.y - 2 * P3.y + 3 * D1.y - 3 * D2.y) + 6 * (P3.y - P0.y - 2 * D1.y + D2.y) + 3 * D1.y, 2) + RwPow(3 * (2 * P3.x - 2 * P0.x - 3 * D1.x + 3 * D2.x) + 6 * (P0.x - P3.x + 2 * D1.x - D2.x) - 3 * D1.x, 2)) -
    0.5 *
    ((3 * (2 * P3.x - 2 * P0.x - 3 * D1.x + 3 * D2.x) + 6 * (P0.x - P3.x + 2 * D1.x - D2.x) - 3 * D1.x) * (R * (2 * ((3 * (2 * P0.y - 2 * P3.y + 3 * D1.y - 3 * D2.y) + 6 * (P3.y - P0.y - 2 * D1.y + D2.y) + 3 * D1.y) * (6 * (2 * P0.y - 2 * P3.y + 3 * D1.y - 3 * D2.y) + 6 * (P3.y - P0.y - 2 * D1.y + D2.y))) + 2 * ((3 * (2 * P3.x - 2 * P0.x - 3 * D1.x + 3 * D2.x) + 6 * (P0.x - P3.x + 2 * D1.x - D2.x) - 3 * D1.x) * (6 * (2 * P3.x - 2 * P0.x - 3 * D1.x + 3 * D2.x) + 6 * (P0.x - P3.x + 2 * D1.x - D2.x)))))) /
    RwPow(RwPow (3 * (2 * P0.y - 2 * P3.y + 3 * D1.y - 3 * D2.y) + 6 * (P3.y - P0.y - 2 * D1.y + D2.y) + 3 * D1.y, 2) + RwPow(3 * (2 * P3.x - 2 * P0.x - 3 * D1.x + 3 * D2.x) + 6 * (P0.x - P3.x + 2 * D1.x - D2.x) - 3 * D1.x, 2), (3.0 / 2.0))

    target[0].x = Q0.x
    target[0].y = Q0.y

    target[3].x = Q3.x
    target[3].y = Q3.y

    target[1].x = target[0].x + E1.x * (1.0 / 3.0)
    target[1].y = target[0].y + E1.y * (1.0 / 3.0)

    target[2].x = target[3].x - E2.x * (1.0 / 3.0)
    target[2].y = target[3].y - E2.y * (1.0 / 3.0)

    RWRETURNVOID()
# #endif /* (0) */

# #if defined (__MWERKS__)
# #if (defined(RWVERBOSE))
# #pragma message (__FILE__ "/" _SKY_EXPAND(__LINE__) ": __MWERKS__ == " _SKY_EXPAND(__MWERKS__))
# #endif /* (defined (__MWERKS__)) */
# #if (__option (global_optimizer))
# #pragma always_inline on
# #endif /* (__option (global_optimizer)) */
# #endif /*  defined (__MWERKS__) */
