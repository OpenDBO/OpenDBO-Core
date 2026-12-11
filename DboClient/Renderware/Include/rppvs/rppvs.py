# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppvs/rppvs.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppvs/rppvs.c` (4732 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Potentially Visible Set plug-in

#
#
# file :     rppvs.c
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

#
# \ingroup rppvs
# \page rppvsoverview RpPVS Plugin Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rpworld.h, rpcollis.h, rppvs.h
# \li \b Libraries: rwcore, rpworld, rtintsec, rpcollis, rppvs
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach,  \ref RpCollisionPluginAttach
# \ref RpPVSPluginAttach
#
# \subsection pvsoverview Overview
# The RpPVS plugin extends the RenderWare Graphics API to support optimization of
# BSP world rendering using a custom Potentially Visible Sets algorithm. Under
# the right conditions, this algorithm can dramatically reduce the time taken
# to render a large 3D model, such as a level for a game.
#
# This plugin supports both ends of the PVS process: you can use it to create
# PVS data as well as to accelerate rendering using the results.
#
# Potentially Visible Sets processing is usually applied to large 3D models, such
# as one of a large building, where only a small portion is ever expected to be
# visible at any one time. In use, the application developer tells the plugin to
# check a number of points within an RpWorld and determine which RpWorldSector
# objects are visible from each location. When this process is completed, the
# rendering engine can easily determine which RpWorldSector objects are to be
# rendered at any location.
#
# The format of PVS data has changed since release 3.10.  SDK-tools pvscnvrt can
# be used to convert from old-style to new-style PVS data.  It can also be used
# to delete, generate and enhance PVS data.

# --- Include files ---

from string import *  # noqa: F403 (it is fine)
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rpcollis import *  # noqa: F403 (it is fine)
from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rppvs import *  # noqa: F403 (it is fine)
from rppvsaux import *  # noqa: F403 (it is fine)

#
# Global Vars
visual = 0

# #if (defined(RWDEBUG))  (preprocessor? i barely know her)
rpPVSStackDepth = 0
# #endif /* (defined(RWDEBUG)) */

rpPVSGlobals: "RpPVSGlobalVars" = None

EQ2 = lambda _a, _b: ((((_a) - (_b)) < 0.01) and (((_a) - (_b)) > -0.01))

EQ = lambda _a, _b: ((((_a) - (_b)) < rpPVSTINY) and (((_a) - (_b)) > -rpPVSTINY))

PVSVerticesEqual = lambda _a, _b: None
(((((_a).x - (_b).x) < rpPVSSMALL) and (((_a).x - (_b).x) > -rpPVSSMALL)) and \ ((((_a).y - (_b).y) < rpPVSSMALL) and (((_a).y - (_b).y) > -rpPVSSMALL)) and \ ((((_a).z - (_b).z) < rpPVSSMALL) and (((_a).z - (_b).z) > -rpPVSSMALL)))

PVSIsBackFace = lambda Cand, ViewPoint: None
((RwV3dDotProduct((RwV3d *)&(Cand).plane, ViewPoint) + (Cand).plane.w) <= rpPVSSMALL)

PVSDistanceBetweenPointsSquared = lambda _a, _b: None
((((_a).x - (_b).x) * ((_a).x - (_b).x)) + \ (((_a).y - (_b).y) * ((_a).y - (_b).y)) + \ (((_a).z - (_b).z) * ((_a).z - (_b).z)))



# #undef PVSMERGEONLYORTHOGON
# #if (defined(rpPVSORTHOGONALDETESSONLY))
# #if (rpPVSORTHOGONALDETESSONLY != FALSE)
PVSMERGEONLYORTHOGON = True
# #endif /* (rpPVSORTHOGONALDETESSONLY != FALSE) */
# #endif /* (defined(rpPVSORTHOGONALDETESSONLY)) */



RwReal: "static" = None
def PVSAreaOfTriangle(v1, v2, v3):
    # pre-preprocess only
    RwV3d av1, av2, av3
    RwReal a,b,c,s
    x: "RwReal" = None

    RWFUNCTION(RWSTRING("PVSAreaOfTriangle"))

    RwV3dSub(av1, v1, v2)
    RwV3dSub(av2, v2, v3)
    RwV3dSub(av3, v3, v1)
    a = RwV3dLength(av1)
    b = RwV3dLength(av2)
    c = RwV3dLength(av3)
    s = (a + b + c) / 2.0

    x = (s)*(s-a)*(s-b)*(s-c)
    if x>0:
        res: "RwReal" = None

        rwSqrt(res, x)
        RWRETURN(res)
    else:
        RWRETURN(0.0)

RwReal: "static" = None
def PVSAreaOfPolygon(poly):
    # pre-preprocess only
    eval = 0.0
    _rpPVSPolyPtr base, pointA, pointB

    RWFUNCTION(RWSTRING("PVSAreaOfPolygon"))

    base = poly
    pointA = poly.next
    pointB = poly.next.next

    while pointB!=None:
        eval +=(PVSAreaOfTriangle(base.v, pointA.v, pointB.v))
        pointA = pointB
        pointB = pointB.next
    RWRETURN(eval)

#
# PVS World sector replacement callback.
static RpWorldSector *
def PVSWorldSectorRenderCallBack(spSector):
    pvsCache: "RpPVSCache" = None
    result: "RpWorldSector" = None

    RWFUNCTION(RWSTRING("PVSWorldSectorRenderCallBack"))

    pvsCache = PVSCACHEFROMWORLD(rpPVSGlobals.World)

    result = spSector

    # Check if PVS is enabled.
    if pvsCache.hooked:
        # PVS on. Check if the is sector visible.
        if RpPVSWorldSectorVisible(spSector):
            # Sector is visible. Render the sector.
            result = (pvsCache.renderCallBack)(spSector)
            pvsCache.ptotal += RpWorldSectorGetNumTriangles(spSector)
            pvsCache.paccept += RpWorldSectorGetNumTriangles(spSector)
        else:
            # Sector is not visible.
            result = spSector
            pvsCache.ptotal += RpWorldSectorGetNumTriangles(spSector)
    else:
        # PVS off. Render the sector.
        result = (pvsCache.renderCallBack)(spSector)

    RWRETURN(result)

void: "static" = None
def PVSAssignPolygonAttrs(mypoly, geom, plane, priority, original, home, parent, translucent, homeaddr, done, centroid, radius, extreme):
    RWFUNCTION(RWSTRING("PVSAssignPolygonAttrs"))

    # Description
    mypoly.geom = geom
    mypoly.translucent = translucent

    # Precalcs
    mypoly.plane = plane
    mypoly.centroid = centroid
    mypoly.radius = radius
    mypoly.extreme = extreme

    # For sorting
    mypoly.priority = priority

    # For splitting
    mypoly.original = original
    mypoly.parent = parent

    # Sector info
    mypoly.home = home
    mypoly.homeaddr = homeaddr

    # Algorithm info
    mypoly.hasbeenclipper = done

    RWRETURNVOID()

void: "static" = None
def PVSGeneratePlaneEquationFromThreePoints(result, a, b, c):
    RwV3d v1, v2, normal
    D: "RwReal" = None
    RWFUNCTION(RWSTRING("PVSGeneratePlaneEquationFromThreePoints"))

    RWASSERT(None != result)

    RwV3dSub(v1, b, a)
    RwV3dSub(v2, c, b)
    RwV3dCrossProduct(normal, v1, v2)

    result.x = normal.x
    result.y = normal.y
    result.z = normal.z

    D = -RwV3dDotProduct(normal, a)
    result.w = D
    result.l = 1.0 / RwV3dLength(normal)

    RWRETURNVOID()

void: "static" = None
def PVSRemoveBackFaces(Tlist, ViewPoint):
    temp = *Tlist
    post = None
    prev = None
    todel: "_rpPVSPolyListPtr" = None
    pvsCur: "RpPVS" = None

    RWFUNCTION(RWSTRING("PVSRemoveBackFaces"))

    while temp != None:
        post = temp.next
        if PVSIsBackFace(&(temp.data), ViewPoint):
            # Do not destroy polygon,
            # because it is referenced by
            # the root ("rpPVSGlobals.polygons") list
            # extract temp from Tlist
            todel = temp

            pvsCur = PVSFROMWORLDSECTOR(temp.data.homeaddr)

            if prev != None:
                prev.next = temp.next
            else:
                *Tlist = temp.next
            RwFree(todel)
            todel = None
            # prev=prev
        else:
            prev = temp
        temp = post
    RWRETURNVOID()

RwBool: "static" = None
def PVSPointOnPlane2(Cand, Root, Zero):
    scalar: "RwReal" = None

    RWFUNCTION(RWSTRING("PVSPointOnPlane2"))

    scalar =
    (RwV3dDotProduct(Root, Cand) + Root.w) * Root.l

    if scalar <= Zero and scalar >= -Zero:
        RWRETURN(True)
    else:
        RWRETURN(False)

_rpPVSPartitionId: "static" = None
def PVSPointWRTPlane2(Cand, Root, Zero):
    scalar: "RwReal" = None

    RWFUNCTION(RWSTRING("PVSPointWRTPlane2"))

    scalar =
    (RwV3dDotProduct(Root, Cand) + Root.w) * Root.l

    if scalar >= Zero:
        RWRETURN(rpPVSFRONT)
    if scalar <= -Zero:
        RWRETURN(rpPVSBACK)

    RWRETURN(rpPVSSPLIT)

PVSSphereWRTPlaneMACRO = lambda _centre, _radius, _plane: None
MACRO_START \
{ \
scalar: "RwReal" = None
\
\
PVSFindScalarMacro( (_centre.x), (_centre.y), (_centre.z), \ (_plane.x), (_plane.y), (_plane.z), (_plane.w), \ (scalar)); \
scalar*=_plane.l
\
\
if scalar>=_radius:
    _plane.lastresult=rpPVSFRONT
    \
elif scalar<=-_radius:
    _plane.lastresult=rpPVSBACK
    \
else:
    _plane.lastresult=rpPVSSPLIT
    \
\
MACRO_STOP

PVSPolygonWRTPlaneMACRO = lambda _polygon, _plane, _result, _zero: None
MACRO_START \
{ \
scalar: "RwReal" = None
\
temp: "_rpPVSPolyPtr" = None
\
isonback = False, isonfront=False
\
\
temp=_polygon
\
while temp!=None:
    \
{ \
PVSFindScalarMacro( (temp.v.x), (temp.v.y), (temp.v.z), \ (_plane.x), (_plane.y), (_plane.z), (_plane.w), \ (scalar)); \
scalar*=_plane.l
\
\
if scalar>(_zero):
    isonfront=True
    \
elif scalar<-(_zero):
    isonback=True
    \
\
\
if (isonback) and (isonfront):
    break
    \
\
temp=temp.next
\
\
if isonfront and isonback:
    _result=rpPVSSPLIT
    \
elif isonback:
    _result=rpPVSBACK
    \
elif isonfront:
    _result=rpPVSFRONT
    \
else:
    _result=rpPVSCOPLANAR
    \
\
MACRO_STOP

_rpPVSPartitionId: "static" = None
def PVSClassifyPolygonWRTPlane(t, ClipPlane, zero):
    # Returns back if polygon is behind, on or very close; split; or front

    # biggest time waster - make more efficient
    isonback = False, isonfront = False
    temp: "_rpPVSPolyPtr" = None
    Clip = *ClipPlane
    scalar: "RwReal" = None
    vert: "RwV3d" = None

    RWFUNCTION(RWSTRING("PVSClassifyPolygonWRTPlane"))

    # check and assign the signed distance
    # of each vertex to the clipping plane...
    temp = t.geom
    while temp != None:
        vert = temp.v

        PVSFindScalarMacro((vert.x), (vert.y), (vert.z), (Clip.x), (Clip.y), (Clip.z), (Clip.w), (scalar))

        scalar *= Clip.l

        temp.scalar = scalar
        temp.pscalar = rpPVSPNZ(scalar)

        if scalar > zero:
            isonfront = True
        elif scalar < -zero:
            isonback = True

        # Assign values for subsequent clipping
        temp = temp.next

    if (isonfront) and (isonback):
        RWRETURN(rpPVSSPLIT)
    elif isonback:
        RWRETURN(rpPVSBACK)
    elif isonfront:
        RWRETURN(rpPVSFRONT)

    RWRETURN(rpPVSCOPLANAR)

void: "static" = None
def PVSFindCentroidandRadius(t, centroid, radius, extreme):
    temp: "_rpPVSPolyPtr" = None
    Count = 0
    lensq = 0.0

    RWFUNCTION(RWSTRING("PVSFindCentroidandRadius"))

    *radius = 0.0
    centroid.x = 0.0
    centroid.y = 0.0
    centroid.z = 0.0

    temp = *t
    while temp != None:
        centroid.x += temp.v.x
        centroid.y += temp.v.y
        centroid.z += temp.v.z
        Count += 1

        temp = temp.next
    centroid.x /= Count
    centroid.y /= Count
    centroid.z /= Count

    temp = *t
    while temp != None:
        lensq = (temp.v.x - centroid.x) * (temp.v.x - centroid.x) +
        (temp.v.y - centroid.y) * (temp.v.y - centroid.y) +
        (temp.v.z - centroid.z) * (temp.v.z - centroid.z)

        if lensq > *radius:
            *radius = lensq
            *extreme = temp.v
        temp = temp.next
    rwSqrt(radius, *radius)

    RWRETURNVOID()

void: "static" = None
def PVSGenerateShadowCone(poly):
    # find cone radius...
    # line of sight
    RwV3d L1, L2
    val = 1.0, coneRadius = 1.0, length1, length2
    ptemp: "_rpPVSPolyPtr" = None
    viewPoint = rpPVSGlobals.ViewPos

    RWFUNCTION(RWSTRING("PVSGenerateShadowCone"))


    RwV3dSub(L1, poly.centroid, viewPoint)
    length1 = RwV3dLength(L1)



    # along surface of cone from apex
    ptemp = poly.geom
    while ptemp!=None:


        RwV3dSub(L2, ptemp.v, viewPoint)
        length2 = RwV3dLength(L2)

        val = ((RwV3dDotProduct(L1, L2)) / (length1 * length2))
        if val < coneRadius:
            coneRadius = val

        ptemp = ptemp . next
    poly.coneRadius = (RwACos(rpPVSMIN(coneRadius, 1.0)))

    RWRETURNVOID()
_rpPVSPartitionId: "static" = None
def PVSDivide(t, __RWUNUSED__, inPart, outPart):
    RwInt32 i, s, fill
    end = None
    inend = None
    outend = None
    traverse: "_rpPVSPolyPtr" = None
    tnxt: "_rpPVSPolyPtr" = None
    temp: "_rpPVSPolyPtr" = None
    previn: "_rpPVSPolyPtr" = None
    prevout: "_rpPVSPolyPtr" = None
    superPoly = None
    intersection: "RwV3d" = None
    in = None
    out = None
    invct = 0, outvct = 0
    radius: "RwReal" = None
    RwV3d centroid, extreme

    RWFUNCTION(RWSTRING("PVSDivide"))
    # polygon needs to be divided since
    # some parts are on the front and
    # some on the back of the clipper

    # firstly, create one polygon of points that is
    # the union of the subsequent rpPVSGlobals.polygons
    # with colicloses verts intact...
    traverse = t.geom
    superPoly = None
    i = 0
    s = 0

    # memory TIME WASTER
    while traverse != None:
        # assign first vertex from clippee polygon to superPoly...
        _rpPVSaddendIIp(end, &(traverse.v))
        if superPoly == None:
            superPoly = end

        # assign scalar to pscalar array...
        end.scalar = traverse.scalar
        end.pscalar = traverse.pscalar

        i += 1

        if traverse.next != None:
            tnxt = traverse.next
        else:
            tnxt = t.geom

        if end.pscalar * tnxt.pscalar < -rpPVSSMALL * rpPVSSMALL:
            # Before we reach the next vertex, we have a split
            RwReal tv =
            (rpPVSABS(tnxt.scalar)) /
            ((rpPVSABS(traverse.scalar) + rpPVSABS(tnxt.scalar)))

            intersection.x =
            ((traverse.v.x - tnxt.v.x) * tv) + tnxt.v.x
            intersection.y =
            ((traverse.v.y - tnxt.v.y) * tv) + tnxt.v.y
            intersection.z =
            ((traverse.v.z - tnxt.v.z) * tv) + tnxt.v.z

            # assign intersection to next superPoly point...
            _rpPVSaddendIIp(end, &(intersection))

            end.scalar = 0.0
            end.pscalar = 0

            i += 1
        s += 1

        traverse = traverse.next

    # we now have to put parts of super polygon into two next parts...

    fill = 0
    previn = None
    prevout = None
    temp = superPoly
    while temp != None:
        if temp.pscalar <= 0:
            _rpPVSaddendIIp(inend, &(temp.v))
            inend.pscalar = temp.pscalar
            inend.scalar = temp.scalar

            if in == None:
                in = inend
            invct += 1
            previn = temp
        if temp.pscalar >= 0:
            _rpPVSaddendIIp(outend, &(temp.v))
            outend.pscalar = temp.pscalar
            outend.scalar = temp.scalar

            if out == None:
                out = outend
            outvct += 1
            prevout = temp
        temp = temp.next
        fill += 1

    PVSFindCentroidandRadius(in, centroid, radius, extreme)
    if invct >= 3:
        PVSAssignPolygonAttrs(inPart, in, t.plane, t.priority, False, t.home, t.parent, t.translucent, t.homeaddr, t.hasbeenclipper, centroid, radius, extreme)


    PVSFindCentroidandRadius(out, centroid, radius, extreme)
    if outvct >= 3:
        PVSAssignPolygonAttrs(outPart, out, t.plane, t.priority, False, t.home, t.parent, t.translucent, t.homeaddr, t.hasbeenclipper, centroid, radius, extreme)



    _rpPVSDestroyPoly(superPoly)

    RWASSERT(invct >= 3 and outvct >= 3)

    RWRETURN(rpPVSSPLIT)

RwBool: "static" = None
def PVSPolygonTrivByFace(t, Clipper):

    poly = &((*t).data)

    RWFUNCTION(RWSTRING("PVSPolygonTrivByFace"))

    # Check if polygon (bounding sphere) is on front of clipper - and thus by definition
    # cannot be shadowed
    PVSSphereWRTPlaneMACRO(poly.centroid, poly.radius, Clipper.plane)

    if Clipper.plane.lastresult == rpPVSFRONT:
        RWRETURN(True)
        /* completely on front - visible */


    # Check if clipper (bounding sphere) is on back of polygon - and thus by definition
    # cannot be shadowed
    PVSSphereWRTPlaneMACRO((Clipper.centroid), (Clipper.radius), poly.parent.data.plane)

    if poly.parent.data.plane.lastresult == rpPVSBACK:
        RWRETURN(True)
        /* completely on front - visible */

    RWRETURN(False)

RwBool: "static" = None
def PVSPolygonTrivByCone(t, Clipper):
    intersectRadius: "RwReal" = None
    RwV3d L1, L2
    RwReal length2, length1
    diff: "RwReal" = None
    poly = &((*t).data)
    viewPoint = rpPVSGlobals.ViewPos
    coneRadius = Clipper.coneRadius

    RWFUNCTION(RWSTRING("PVSPolygonTrivByCone"))

    # line of sight
    RwV3dSub(L1, Clipper.centroid, viewPoint)
    length1 = RwV3dLength(L1)

    # find poly centroid radius...
    RwV3dSub(L2, poly.centroid, viewPoint)
    length2 = RwV3dLength(L2)

    intersectRadius = ((RwV3dDotProduct(L1, L2)) / (length1 * length2)); /* based on centre */
    intersectRadius = (RwACos(rpPVSMIN(intersectRadius, 1.0)))

    diff = (RwASin(poly.radius / length2))
    if intersectRadius < diff:
        RWRETURN(False)
    intersectRadius -= diff

    if intersectRadius >= coneRadius:
        RWRETURN(True)
        /* out - keep */

    RWRETURN(False)

RwBool: "static" = None
def PVSPolygonTrivByVolume(t, Clipper):
    # time waster - make more efficient
    Slice: "_rpPVSPartitionId" = None
    shadowsPtr: "_rpPVSPolyPtr" = None
    Split = True

    RWFUNCTION(RWSTRING("PVSPolygonTrivByVolume"))

    # See if polygon's bounding sphere does not intersect clipper's planes...
    Split = False
    shadowsPtr = Clipper.geom
    while shadowsPtr != None:
        PVSSphereWRTPlaneMACRO(((*t).data.centroid), ((*t).data.radius), (shadowsPtr.shadowPlane))
        Slice = shadowsPtr.shadowPlane.lastresult

        if Slice == rpPVSFRONT:
            RWRETURN(True); /* completely on front - visible */
        elif Slice == rpPVSSPLIT:
            Split = True
        shadowsPtr = shadowsPtr.next

    if not Split:
        /* completely on back - invisible */
        if not (*t).data.original:
            _rpPVSDestroyPoly(&((*t).data.geom)); /* memory time waster */
        RwFree(*t)
        *t = None

        RWRETURN(True)
    # undetermined - let's use the actual polygon, not its bounding sphere...



    Split = False

    # True clip against shadow face...
    if Clipper.plane.lastresult != rpPVSSPLIT:
        Slice = Clipper.plane.lastresult
    else:
        PVSPolygonWRTPlaneMACRO(((*t).data.geom), (Clipper.plane), (Slice), rpPVSSMALL)

    if Slice == rpPVSFRONT:
        RWRETURN(True); /* completely on front - visible */

    # True clip against shadow edges...
    shadowsPtr = Clipper.geom
    while shadowsPtr != None:
        if shadowsPtr.shadowPlane.lastresult != rpPVSSPLIT:
            Slice = shadowsPtr.shadowPlane.lastresult
        else:
            PVSPolygonWRTPlaneMACRO(((*t).data.geom), (shadowsPtr.shadowPlane), (Slice), rpPVSSMALL)

        if Slice == rpPVSFRONT:
            RWRETURN(True);/* completely on front - visible */
        elif Slice == rpPVSSPLIT:
            Split = True
        shadowsPtr = shadowsPtr.next
    if not Split:
        /* completely on back - invisible */
        if not (*t).data.original:
            _rpPVSDestroyPoly(&((*t).data.geom)); /* memory time waster */
        RwFree(*t)
        *t = None

        RWRETURN(True)
    else:
        RWRETURN(False); /* Need to splitnot */

void: "static" = None
def PVSPolygonClipByVolume(t, Clipper, inList, inListTail, outList, outListTail, side):
    # Volume to clip against will be based on
    # the semi-infinite frustrum created by
    # each edge of the Clipper and the ViewPoint

    Slice: "_rpPVSPartitionId" = None
    _rpPVSPolyRecord inPart, outPart
    i = 0
    shadowsPtr: "_rpPVSPolyPtr" = None

    RWFUNCTION(RWSTRING("PVSPolygonClipByVolume"))

    # Now clip against shadow edges...
    shadowsPtr = Clipper.geom
    while i += 1 < side:
        shadowsPtr = shadowsPtr.next

    Slice =
    PVSClassifyPolygonWRTPlane(&((*t).data), &(shadowsPtr.shadowPlane), rpPVSSMALL)

    if Slice == rpPVSFRONT:
        PVSaddendSupremeMacro((*outList), (*outListTail), (*t))
    elif Slice == rpPVSBACK or Slice == rpPVSCOPLANAR:

        if shadowsPtr.next != None:
            /* otherwise all clip edges are done */
            # Recursively call...
            PVSPolygonClipByVolume(t, Clipper, inList, inListTail, outList, outListTail, side + 1)
        else:
            PVSaddendSupremeMacro((*inList), (*inListTail), (*t))
    else:
        /* Slide==rpPVSSPLIT */

        tmpi = None
        tmpo = None

        PVSDivide(&((*t).data), shadowsPtr.shadowPlane, inPart, outPart)

        if not (*t).data.original:
            _rpPVSDestroyPoly(&((*t).data.geom)); /* memory time waster */
        RwFree(*t)
        *t = None

        tmpo = _rpPVScreateNode(outPart)
        PVSaddendSupremeMacro((*outList), (*outListTail), (tmpo))

        tmpi = _rpPVScreateNode(inPart)

        if shadowsPtr.next != None:
            /* otherwise all clip edges are done */
            # Recursively call...
            PVSPolygonClipByVolume(tmpi, Clipper, inList, inListTail, outList, outListTail, side + 1)
        else:
            PVSaddendSupremeMacro((*inList), (*inListTail), (tmpi))

    RWRETURNVOID()

static RpWorldSector *
def PVSWAClassifyPotOccSector(sector, data):
    ppTo = PVSFROMWORLDSECTOR(sector)
    RwV3d sup, inf, Corner[8]
    i: "RwInt32" = None
    shadowsPtr: "_rpPVSPolyPtr" = None
    OnFront = False, OnBack = False
    test: "_rpPVSPartitionId" = None
    Clipper = data

    RWFUNCTION(RWSTRING("PVSWAClassifyPotOccSector"))

    if ppTo.numpols <= rpPVSSECTORCULLTOL:
        # Does not matter about assignment,
        # since there few or no polygons
        ppTo.potential = rpPVSSPLIT
        RWRETURN(sector)

    if PVSVISMAPGETSECTOR (rpPVSGlobals.CurrPVS.vismap, ppTo.sectorID):
        # Already known visible, so treat as front
        ppTo.potential = rpPVSFRONT
        RWRETURN(sector)

    if Clipper.homeaddr == sector:
        # This is the current sector so it must be split by definition
        ppTo.potential = rpPVSSPLIT
        RWRETURN(sector)

    # Use gbox, since we're culling
    sup = ppTo.gbox.sup
    inf = ppTo.gbox.inf

    Corner[0].x = sup.x
    Corner[0].y = sup.y
    Corner[0].z = sup.z
    Corner[1].x = sup.x
    Corner[1].y = sup.y
    Corner[1].z = inf.z
    Corner[2].x = sup.x
    Corner[2].y = inf.y
    Corner[2].z = sup.z
    Corner[3].x = sup.x
    Corner[3].y = inf.y
    Corner[3].z = inf.z
    Corner[4].x = inf.x
    Corner[4].y = sup.y
    Corner[4].z = sup.z
    Corner[5].x = inf.x
    Corner[5].y = sup.y
    Corner[5].z = inf.z
    Corner[6].x = inf.x
    Corner[6].y = inf.y
    Corner[6].z = sup.z
    Corner[7].x = inf.x
    Corner[7].y = inf.y
    Corner[7].z = inf.z

    # Sector clip against shadow face
    OnFront = False
    OnBack = False
    for i in range(0, 8):
        test =
        PVSPointWRTPlane2(&(Corner[i]), &(Clipper.plane), rpPVSSMALL)
        if test == rpPVSBACK:
            OnBack = True
        else:
            OnFront = True

    if OnFront == True and OnBack == False:
        ppTo.potential = rpPVSFRONT
        RWRETURN(sector)
    elif OnFront == True and OnBack == True:
        ppTo.potential = rpPVSSPLIT
        /* Complex */
        RWRETURN(sector)
    # else cant be sure yet

    # Sector clip against shadow volume edges
    shadowsPtr = Clipper.geom
    while shadowsPtr != None:
        OnFront = False
        OnBack = False
        for i in range(0, 8):
            test =
            PVSPointWRTPlane2(&(Corner[i]), &(shadowsPtr.shadowPlane), rpPVSSMALL)
            if test == rpPVSBACK:
                OnBack = True
            else:
                OnFront = True
        shadowsPtr = shadowsPtr.next

        if OnFront == True and OnBack == False:
            ppTo.potential = rpPVSFRONT
            RWRETURN(sector)
        elif OnFront == True and OnBack == True:
            ppTo.potential = rpPVSSPLIT
            /* Complex */
            RWRETURN(sector)
        # else cant be sure yet

    # Can be sure of back, now
    ppTo.potential = rpPVSBACK
    RWRETURN(sector)

RwBool: "static" = None
def PVSCoplanar(polygonA, polygonB):
    RWFUNCTION(RWSTRING("PVSCoplanar"))

    if (PVSPointOnPlane2 (&(polygonB.geom.v), &(polygonA.plane), rpPVSTHOU)) and (PVSPointOnPlane2 (&(polygonB.geom.next.v), &(polygonA.plane), rpPVSTHOU)) and (PVSPointOnPlane2 (&(polygonB.geom.next.next.v), &(polygonA.plane), rpPVSTHOU)):
        RWRETURN(True)

    RWRETURN(False)

void: "static" = None
def PVSWASubdivide(ClipperElement, Tlist):
    # Using a Clipper polygon, Clips all rpPVSGlobals.polygons in Tlist

    temp = None
    post = None
    prev: "_rpPVSPolyListPtr" = None
    todel: "_rpPVSPolyListPtr" = None
    end: "_rpPVSPolyListPtr" = None
    ttt = None
    inList = None
    outList = None
    inListTail = None
    outListTail = None

    RWFUNCTION(RWSTRING("PVSWASubdivide"))

    # Classify each sector as definately invisible (in),
    # definately visibile (out), or not sure (split) - more work
    if rpPVSSECTORCULL:
        RpWorldForAllWorldSectors(rpPVSGlobals.World, PVSWAClassifyPotOccSector, ClipperElement)

    ClipperElement.hasbeenclipper = True
    # Clip t against Clipper,
    # and add to inList or outList, or parts to both...
    temp = *Tlist
    prev = None

    while temp != None:

        # for each poly in Tlist,
        # check whether it is visible wrt clipper element
        RpPVS *ppTo =
        PVSFROMWORLDSECTOR(temp.data.homeaddr)

        # If clippee is in visible sector or
        # cannot be obscured since it resides in an 'out' sector,
        # don't bother clipping, and jump to next sectors polygons
        if rpPVSJUMP:
            while temp != None and ((PVSVISMAPGETSECTOR (rpPVSGlobals.CurrPVS.vismap, temp.data.home)) or (ppTo.potential != rpPVSSPLIT)):
                if ppTo.potential == rpPVSBACK:
                    end = ppTo.sectailpoly.next
                    while temp != None and temp != end:
                        if not temp.data.original:
                            _rpPVSDestroyPoly(&(temp.data.geom))

                        todel = temp
                        if *Tlist == todel:
                            *Tlist = temp.next
                        temp = temp.next
                        RwFree(todel)
                        todel = None

                    if prev != None:
                        prev.next = temp
                    if temp != None:
                        ppTo = PVSFROMWORLDSECTOR(temp.data.homeaddr)
                else:

                    prev = ppTo.sectailpoly

                    RWASSERT(prev != None)

                    temp = ppTo.sectailpoly.next

                    if temp != None:
                        ppTo = PVSFROMWORLDSECTOR(temp.data.homeaddr)

        if temp != None:
            tempisend = False

            post = temp.next
            if temp == ppTo.sectailpoly:
                tempisend = True

            # Test to see if clipping is necessary.  It is necessary if
            # i.   The clipper and clippee are in different sectors (it's inefficient
            # and inaccurate to clip mutual sector polygons)
            # ii.  The clipper and clippee do not share edges (for same reason as i.
            # but this is mainly catered for in i. so it is not tested here.)
            # iii. Clipper and clippee don't have same parent (this is the case after
            # i. so is not tested here)
            # iv.  Clippee is on back of clipper, and clipper is on front of clippee -
            # otherwise all hell breaks loose
            # v.   Clippee is inside the conical shadow volume of the clipper - this saves
            # a load of unneccessary clipping - if rather expensive
            # vi.  Clippee is inside the edge-wise shadow volume of the clipper
            if (ClipperElement.homeaddr != temp.data.homeaddr) and /* i */ /*(not PVSSharedEdge(temp.data, ClipperElement)) and */ /* ii */ /*(ClipperElement.parent != temp.data.parent) and */ /* iii */ (not PVSPolygonTrivByFace(temp, ClipperElement)) and /* iv */ (not PVSPolygonTrivByVolume(temp, ClipperElement)) and /* v */ (not PVSPolygonTrivByCone(temp, ClipperElement)):
                /* vi */

                inList = None
                outList = None
                inListTail = None
                outListTail = None

                PVSPolygonClipByVolume(temp, ClipperElement, inList, inListTail, outList, outListTail, 0)
                # else, split - orig removed

                # Remove things in inlist
                ttt = inList
                while ttt != None:
                    if not ttt.data.original:
                        # memory time waster
                        _rpPVSDestroyPoly(&(ttt.data.geom))

                    todel = ttt
                    ttt = ttt.next
                    RwFree(todel)
                    todel = None

                # Put new (outlist) fragments onto list

                if prev != None:
                    prev.next = outList
                else:
                    *Tlist = outList
                outListTail.next = post
                prev = outListTail

                # Check jump info....
                if tempisend and temp == None:
                    # temp polygon was at end of
                    # the polygon list for that sector
                    ppTo.sectailpoly = prev
                    # assign end fragment (from original) as sector tail

            else:
                # Check jump info....
                if tempisend and temp == None:
                    # temp polygon was at end of
                    # the polygon list for that sector
                    if prev != None:
                        if PVSFROMWORLDSECTOR(prev.data.homeaddr) == ppTo:
                            # assign the previous cell as the end
                            ppTo.sectailpoly = prev
                        else:
                            # no more polygons in this sector!
                            ppTo.sectailpoly = None

                    else:
                        # no more polygons in this sector
                        # (we're at head too)!
                        ppTo.sectailpoly = None

                if temp != None:
                    prev = temp
                else:
                    if prev != None:
                        prev.next = post
                    else:
                        *Tlist = post

            temp = post


    RWRETURNVOID()

void: "static" = None
def PVSAssignPriorities(Tlist, ViewPoint):
    Vec: "RwV3d" = None
    lasthome = -1
    lastpriority = 0.0
    addpri: "RwReal" = None
    temp: "_rpPVSPolyListPtr" = None
    t: "RwV3d" = None

    RWFUNCTION(RWSTRING("PVSAssignPriorities"))

    temp = *Tlist
    while temp != None:
        /* assign priorities to each polygon */
        if temp.data.home != lasthome:
            # Sort by sector first (make most significant)

            RpPVS *pvsCur =
            PVSFROMWORLDSECTOR(temp.data.homeaddr)

            if pvsCur != rpPVSGlobals.CurrPVS:
                i: "int" = None

                # Zsort - nearest z
                temp.data.priority=RwRealMAXVAL
                for i in range(0, 8):
                    # Use gbox since we're sorting by potential occluders
                    if i%2==0:
                        t.x=pvsCur.gbox.inf.x
                    else:
                        t.x=pvsCur.gbox.sup.x

                    if (i/2)%2==0:
                        t.y=pvsCur.gbox.inf.y
                    else:
                        t.y=pvsCur.gbox.sup.y

                    if i<4:
                        t.z=pvsCur.gbox.inf.z
                    else:
                        t.z=pvsCur.gbox.sup.z

                    RwV3dSub(Vec, t, ViewPoint)
                    temp.data.priority = rpPVSMIN(temp.data.priority,RwV3dDotProduct(Vec, Vec))
            else:
                temp.data.priority = -1.0

            lasthome = temp.data.home
            lastpriority = temp.data.priority

        # Subsort by polygon (make least significant)
        temp.data.priority = lastpriority

        RwV3dSub(Vec, temp.data.centroid, ViewPoint)
        # Zsort - nearest z
        addpri = RwV3dDotProduct(Vec, Vec)

        temp.data.priority += addpri * RwRealMINVAL

        temp = temp.next

    RWRETURNVOID()

void: "static" = None
def PVSAssignJumpInfo(data):
    temp = *data
    currid: "RwInt32" = None

    RWFUNCTION(RWSTRING("PVSAssignJumpInfo"))

    while temp != None:
        currid = temp.data.home
        if temp.next == None or temp.next.data.home != currid:
            RpPVS *pvsCur =
            PVSFROMWORLDSECTOR(temp.data.homeaddr)
            pvsCur.sectailpoly = temp
        temp = temp.next

    RWRETURNVOID()

void: "static" = None
def PVSSortList(Tlist, end):
    # find last element in list
    sorted: "RwBool" = None
    _rpPVSPolyListPtr tempa, tempb, preva, postb, last, newlast

    RWFUNCTION(RWSTRING("PVSSortList"))

    last = *end
    newlast = last

    # sort through to last position that was swapped

    if *Tlist != *end:
        /* Otherwise only one element, and thus already sorted */
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            sorted = True
            tempa = *Tlist
            tempb = tempa.next
            postb = tempb.next
            preva = None

            while tempa != last:
                if tempb.data.priority < tempa.data.priority:
                    sorted = False

                    if preva == None:
                        (*Tlist) = tempb
                    else:
                        preva.next = tempb
                    newlast = tempa
                    preva = tempb

                    tempb.next = tempa
                    tempa.next = postb

                    tempa = tempb.next
                    tempb = tempa.next

                    if tempa.next == None:
                        last = tempa
                        *end = tempa
                    if postb != None:
                        postb = postb.next
                        /* else last interation anyway */
                else:
                    preva = tempa
                    tempa = tempa.next
                    tempb = tempb.next
                    if postb != None:
                        postb = postb.next
                        /* else last interation anyway */
            last = newlast
        while not sorted:
            pass  # TODO(snake): port the rest of this
        RWRETURNVOID()

void: "static" = None
def PVSSortSectors(Tlist):
    last = None
    newlast: "_rpPVSPolyListPtr" = None
    nexthead: "_rpPVSPolyListPtr" = None
    nexttail: "_rpPVSPolyListPtr" = None
    nexttailnext: "_rpPVSPolyListPtr" = None
    prevtemphead: "_rpPVSPolyListPtr" = None
    temphead: "_rpPVSPolyListPtr" = None
    temptail: "_rpPVSPolyListPtr" = None
    sorted: "RwBool" = None

    RWFUNCTION(RWSTRING("PVSSortSectors"))

    # find last element in list
    temphead = *Tlist
    while temphead != None:
        temphead =
        PVSFROMWORLDSECTOR(temphead.data.homeaddr).sectailpoly.
        next
        if temphead != None:
            last = temphead
    newlast = last

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        sorted = True

        prevtemphead = None
        temphead = *Tlist
        /* temp points to head of list */
        while temphead != last:
            temptail =
            PVSFROMWORLDSECTOR(temphead.data.homeaddr).
            sectailpoly
            nexthead = temptail.next
            if nexthead == None:
                break
                /* We reached the end of swappability */
            nexttail =
            PVSFROMWORLDSECTOR(nexthead.data.homeaddr).
            sectailpoly
            nexttailnext = nexttail.next

            if nexthead.data.priority < temphead.data.priority:
                # swap span neighbours
                sorted = False
                if prevtemphead == None:
                    (*Tlist) = nexthead
                else:
                    prevtemphead.next = nexthead
                nexttail.next = temphead
                temptail.next = nexttailnext
                # temphead=temphead;
                prevtemphead = nexttail
            else:
                prevtemphead = temptail
                temphead = nexthead
        last = newlast
    while not sorted:

        RWRETURNVOID()

void: "static" = None
def PVSSortSubSectors(Tlist):
    _rpPVSPolyListPtr head, tail, prev = None, temp

    RWFUNCTION(RWSTRING("PVSSortSubSectors"))

    head = *Tlist
    while head != None:
        tail = PVSFROMWORLDSECTOR(head.data.homeaddr).sectailpoly

        temp = tail.next
        tail.next = None
        PVSSortList(head, tail)
        tail.next = temp

        if prev != None:
            prev.next = head
        else:
            *Tlist = head

        prev = tail
        head = tail.next

    RWRETURNVOID()

void: "static" = None
def PVSDeleteColinearsAndSlivers(polygon):
    _rpPVSPolyPtr Pnext, Pnn, todel, P
    RwV3d v1, v2


    RWFUNCTION(RWSTRING("PVSDeleteColinearsAndSlivers"))

    P = *polygon


    # First rid identical vertices
    while P != None:
        /* go round polygon */
        Pnext = P.next
        if Pnext == None:
            Pnext = *polygon

        Pnn = Pnext.next
        if Pnn == None:
            Pnn = *polygon

        if PVSVerticesEqual(P.v, Pnext.v):
            # Identical vertices
            todel = Pnext
            if P.next != None:
                P.next = Pnext.next
            else:
                *polygon = Pnn
                P = None; /* we're at the end so can quit */
            RwFree(todel)
            todel = None

            if _rpPVSLinkCardinality2(*polygon) < 3:
                # During our efforts, we seem to have found a sliver;
                # we shall remove it
                _rpPVSDestroyPoly(polygon)
                RWRETURNVOID()

        else:
            P = P.next

    # now rid colinears
    P = *polygon
    while P != None:
        /* go round polygon */
        cosAngle: "RwReal" = None

        Pnext = P.next
        if Pnext == None:
            Pnext = *polygon
        Pnn = Pnext.next
        if Pnn == None:
            Pnn = *polygon

        RwV3dSub(v1, &(Pnext.v), &(P.v))
        RwV3dNormalize(v1, v1)
        RwV3dSub(v2, &(Pnn.v), &(Pnext.v))
        RwV3dNormalize(v2, v2)

        cosAngle = RwV3dDotProduct(v1, v2)

        if cosAngle > 0.9998:
            # Same gradient:
            # Pnext is a relative colinear point and is redundant
            todel = Pnext
            if P.next != None:
                P.next = Pnext.next
            else:
                *polygon = Pnn
                P = None; /* we're at the end so can quit */
            RwFree(todel)
            todel = None
        else:
            P = P.next

    # Check that triangle is at least topologically ok
    if _rpPVSLinkCardinality2(*polygon) < 3:
        _rpPVSDestroyPoly(polygon)
        RWRETURNVOID()

    # Check that triangle is at least topologically ok
    if (PVSAreaOfPolygon(*polygon)) < rpPVSTINY:
        _rpPVSDestroyPoly(polygon)
        RWRETURNVOID()
    RWRETURNVOID()

RwInt32: "static" = None
def PVSPointWRTPlane3(Cand, Root, Zero):
    scalar: "RwReal" = None

    RWFUNCTION(RWSTRING("PVSPointWRTPlane3"))

    scalar =
    (RwV3dDotProduct(Root, Cand) + Root.w) * Root.l

    if scalar >= Zero:
        RWRETURN(1)
    if scalar <= -Zero:
        RWRETURN(2)

    RWRETURN(0)

# #if (defined(PVSMERGEONLYORTHOGON))

RwInt32: "static" = None
def PVSOrthogonal(myPoly):
    RWFUNCTION(RWSTRING("PVSOrthogonal"))

    if (EQ(myPoly.geom.v.x, myPoly.geom.next.v.x)) and (EQ(myPoly.geom.next.v.x, myPoly.geom.next.next.v.x)):
        RWRETURN(0)
    if (EQ(myPoly.geom.v.y, myPoly.geom.next.v.y)) and (EQ(myPoly.geom.next.v.y, myPoly.geom.next.next.v.y)):
        RWRETURN(4)
    if (EQ(myPoly.geom.v.z, myPoly.geom.next.v.z)) and (EQ(myPoly.geom.next.v.z, myPoly.geom.next.next.v.z)):
        RWRETURN(8)

    RWRETURN(-1)

# #endif /* (defined(PVSMERGEONLYORTHOGON)) */

#
# Given a polygon and a polygon,
# test if they can be merged into a single polygon;
# if so, do it, put result back into polygon and
# return true, else false
RwBool: "static" = None
def PVSMergeGeometry2(polygonA, polygonB):
    geom = None
    pend = None
    RwV3d castPoint, StartPoint
    _rpPVSPolyPtr TG, PG, T, P, Pn, temp, outer, outern, inner
    refside = rpPVSSPLIT, oppside = rpPVSSPLIT
    concave: "RwBool" = None
    shadowplane: "_rpPVSPlaneEq" = None
    switches = 0
    swPoint = [None] * 2  # was RwV3d[2]
    mutuallySeparable = False, areConcave = False, isConnected = False
    RwInt32 side, thisSide

    RWFUNCTION(RWSTRING("PVSMergeGeometry2"))

    castPoint.x = polygonB.centroid.x + polygonB.plane.x
    castPoint.y = polygonB.centroid.y + polygonB.plane.y
    castPoint.z = polygonB.centroid.z + polygonB.plane.z


    # Check if polygonB is coplanar with polygonA

    # #if (defined(PVSMERGEONLYORTHOGON))
    if True:  # scoped block (python does not have those, so here is an if)
        # Only merge orthogonal polygons
        RwInt32 orientationA, orientationB

        orientationA = PVSOrthogonal(polygonA)
        orientationB = PVSOrthogonal(polygonB)
        if (orientationA == -1) or (orientationB == -1) or (orientationA != orientationB):
            RWRETURN(False)
        if orientationA == 0:
            if not EQ(polygonA.geom.v.x, polygonB.geom.v.x):
                RWRETURN(False)
        if orientationA == 4:
            if not EQ(polygonA.geom.v.y, polygonB.geom.v.y):
                RWRETURN(False)
        if orientationA == 8:
            if not EQ(polygonA.geom.v.z, polygonB.geom.v.z):
                RWRETURN(False)
    # #else /* (defined(PVSMERGEONLYORTHOGON)) */
    if True:  # scoped block (python does not have those, so here is an if)
        if not PVSCoplanar(polygonA, polygonB):
            RWRETURN(False)
    # #endif /* (defined(PVSMERGEONLYORTHOGON)) */

    # Check if polygonB facing same way as polygonA
    if PVSPointWRTPlane2(castPoint, &(polygonB.plane), 0.0) != PVSPointWRTPlane2(castPoint, &(polygonA.plane), 0.0):
        RWRETURN(False)


    # Check if polygonB and polygonA have different opacity
    if polygonA.translucent != polygonB.translucent:
        RWRETURN(False)


    # NOW, A MOST IMPORTANT TEST...
    #
    # See if the polys are mutually separable - i.e. not overlapping, and
    # check for the guaranteed potential for concavities
    #
    # Algorithm: from cast point, use edge P->Pn to generate a plane.
    # If all points in T are on or outside plane, accept
    # However, if a point of T is on back, and a point is on front, it will be concave!
    TG = polygonB.geom
    PG = polygonA.geom
    P = PG
    while P!=None:
        verticesConnected = 0

        Pn = P.next
        if Pn == None:
            Pn = PG


        PVSGeneratePlaneEquationFromThreePoints(shadowplane, castPoint, &(P.v), &(Pn.v))

        side = 0
        T = TG
        while T!=None:
            thisSide = PVSPointWRTPlane3(T.v, shadowplane, rpPVSTHOU)
            if thisSide == 0:
                verticesConnected += 1
            side |= thisSide
            T = T.next
        if verticesConnected >= 2:
            isConnected = True


        if side == 1:
            mutuallySeparable = True
        elif side == 3:
            areConcave = True
        # else, nothing determined.


        if areConcave:
            RWRETURN(False)
        # NB Need all tests, as mutSep and areCon can BOTH be true

        P = P.next
    if not mutuallySeparable or not isConnected:
        RWRETURN(False)



    TG = polygonB.geom
    PG = polygonA.geom

    # must start on a non-common vertex!
    T = TG
    P = PG
    switches = 0

    # check for identical polygons...
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        switches = 0
        T = TG
        while T != None:
            /* go round tri */
            if (T != P) and (PVSVerticesEqual(P.v, T.v)):
                switches = 1
            T = T.next
        if switches:
            P = P.next
        if P == None and switches:
            RWRETURN(False); /* identical polygons exist */
    while switches:

        StartPoint = P.v

    # merge the two polygons...
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        /* go round polygonA */

        _rpPVSaddendIIp(pend, &(P.v))
        if geom == None:
            geom = pend
        T = TG
        while T != None:
            /* go round tri */
            if switches>2:
                break
            if PVSVerticesEqual(P.v, T.v) and switches<2:
                swPoint[switches] = P.v
                switches += 1
                temp = TG
                TG = PG
                PG = temp
                P = T

                T = None
            else:
                T = T.next
        P = P.next
        if P == None:
            P = PG
        if switches>2:
            break
    while not PVSVerticesEqual(P.v, StartPoint):

        if switches != 2 or PVSVerticesEqual(swPoint[0], swPoint[1]):
            # Doh! There was an error - probably caused by tiny fragments - so
            # we won't merge - to save later problems
            _rpPVSDestroyPoly(geom)
            RWRETURN(False)



    # CHECK POLYGON IS CONVEX...
    PVSDeleteColinearsAndSlivers(geom); /* self removes colinears before concavity check */
    if geom == None:
        RWRETURN(False)

    while refside == rpPVSSPLIT:
        refside =
        PVSPointWRTPlane2(castPoint, polygonB.plane, 0.0)

    if refside == rpPVSFRONT:
        oppside = rpPVSBACK
    else:
        oppside = rpPVSFRONT

    RWASSERT(refside != rpPVSSPLIT)

    outer = geom
    concave = False
    while outer != None and not concave:
        /* go round polygon */
        outern = outer.next
        if outern == None:
            outern = geom

        PVSGeneratePlaneEquationFromThreePoints(shadowplane, castPoint, &(outern.v), &(outer.v))

        inner = geom
        while inner != None and not concave:
            if ((inner != outer) and (inner != outern)) and (PVSPointWRTPlane2(&(inner.v), shadowplane, 0.0)) == oppside:
                # 0 is CRITICAL - do not use "rpPVSSMALL" - can't allow even minor
                # concavities!
                concave = True
            inner = inner.next
        outer = outer.next
    # ...END CHECK POLYGON IS CONVEX

    if True:  # scoped block (python does not have those, so here is an if)
        combArea = PVSAreaOfPolygon(geom)
        expArea = PVSAreaOfPolygon(polygonB.geom) + PVSAreaOfPolygon(polygonA.geom)
        err: "RwReal" = None

        err = combArea/expArea

        if err > 1.01 or err < 0.99:
            _rpPVSDestroyPoly(geom)
            RWRETURN(False)

    if not concave and _rpPVSLinkCardinality2(geom) >= 3:
        _rpPVSDestroyPoly(polygonA.geom)
        _rpPVSDestroyPoly(polygonB.geom)

        polygonA.geom = geom
        T = polygonA.geom

        RWRETURN(True)
    else:
        _rpPVSDestroyPoly(geom)
        RWRETURN(False)

static RpWorldSector *
def PVSCopyAndTag(sector, __RWUNUSED__):
    # Number of iterations for detesselator (done just numiters times)
    numiters = 3
    mypoly: "_rpPVSPolyRecord" = None
    ply: "RwInt32" = None
    geom = None
    pend = None
    _rpPVSPolyListPtr PolygonsEnd, TailOfLastSectorsPolys
    rwTri: "RpTriangle" = None
    rwVert: "RwV3d" = None
    RwInt32 numPoly, numVert
    fixiters: "RwInt32" = None
    pvsCur = PVSFROMWORLDSECTOR(sector)
    RpPVSCache *pvsCache =
    PVSCACHEFROMWORLD(rpPVSGlobals.World)
    temp = None
    post = None
    todel = None
    prev = None

    RWFUNCTION(RWSTRING("PVSCopyAndTag"))

    PolygonsEnd = pvsCache.polygons
    if PolygonsEnd != None:
        while PolygonsEnd.next != None:
            PolygonsEnd = PolygonsEnd.next
    TailOfLastSectorsPolys = PolygonsEnd

    numVert = (RpWorldSectorGetNumVertices(sector))
    numPoly = (RpWorldSectorGetNumTriangles(sector))

    # Get the world sector's verts and poly indices.
    rwVert = sector.vertices
    rwTri = sector.triangles

    # Assign the vertices
    for ply in range(0, numPoly):
        mat: "RpMaterial" = None
        color: "RwRGBA" = None
        tex: "RwTexture" = None
        matid: "RwInt32" = None
        translucent = False
        myplaneeq: "_rpPVSPlaneEq" = None
        radius: "RwReal" = None
        RwV3d centroid, extreme

        matid = sector.matListWindowBase + rwTri[ply].matIndex
        mat =
        rpMaterialListGetMaterial(rpPVSGlobals.World.matList, matid)
        color = RpMaterialGetColor(mat)
        tex = RpMaterialGetTexture(mat)

        if rpPVSTRANSLUCENCY and (color.alpha < 255 or (tex and tex.mask[0])):
            translucent = True

        pend = None

        _rpPVSaddendIIp(pend, &(rwVert[rwTri[ply].vertIndex[0]]))
        geom = pend
        _rpPVSaddendIIp(pend, &(rwVert[rwTri[ply].vertIndex[1]]))
        _rpPVSaddendIIp(pend, &(rwVert[rwTri[ply].vertIndex[2]]))

        if rpPVSDECOLINEAR:
            PVSDeleteColinearsAndSlivers(geom)
        if geom != None:

            PVSGeneratePlaneEquationFromThreePoints(myplaneeq , &(geom.v), &(geom.next.v), &(geom.next.next.v))

            PVSFindCentroidandRadius(geom, centroid, radius, extreme)
            PVSAssignPolygonAttrs(mypoly, geom, myplaneeq, -1, True, pvsCur.sectorID, None, translucent, sector, False, centroid, radius, extreme)

            _rpPVSaddendII(PolygonsEnd, mypoly)
            if pvsCache.polygons == None:
                pvsCache.polygons = PolygonsEnd

            PolygonsEnd.data.parent = PolygonsEnd

        if not rpPVSGlobals.bfc:
            # add back face too!
            pend = None

            _rpPVSaddendIIp(pend, &(rwVert[rwTri[ply].vertIndex[2]]))
            geom = pend
            _rpPVSaddendIIp(pend, &(rwVert[rwTri[ply].vertIndex[1]]))
            _rpPVSaddendIIp(pend, &(rwVert[rwTri[ply].vertIndex[0]]))

            if rpPVSDECOLINEAR:
                PVSDeleteColinearsAndSlivers(geom)
            if geom != None:
                PVSGeneratePlaneEquationFromThreePoints(myplaneeq, &(geom.v), &(geom.next.v), &(geom.next.next.v))

                PVSFindCentroidandRadius(geom, centroid, radius, extreme)
                PVSAssignPolygonAttrs(mypoly, geom, myplaneeq, -1, True, pvsCur.sectorID, None, translucent, sector, False, centroid, radius, extreme)

                _rpPVSaddendII(PolygonsEnd, mypoly)
                if pvsCache.polygons == None:
                    pvsCache.polygons = PolygonsEnd

                PolygonsEnd.data.parent = PolygonsEnd
        /* end addition of backface */


    # Detesselation...
    for fixiters in range(0, numiters):
        if (rpPVSDETESS) and (numPoly > 1) and (pvsCache.polygons != None):
            outer = None
            innerprev = None
            inner = None
            todel = None

            if TailOfLastSectorsPolys != None:
                outer = TailOfLastSectorsPolys.next
            else:
                outer = pvsCache.polygons

            while outer != None:
                # initially point to first polygon in current sector
                innerprev = outer
                inner = outer.next
                while inner != None:
                    if outer != inner and (PVSMergeGeometry2 (&(outer.data), &(inner.data))):

                        # outer now holds merged shape, inner is redundant
                        todel = inner
                        innerprev.next = inner.next
                        RwFree(todel)
                        todel = None
                        inner = innerprev.next
                        # innerprev=innerprev;

                        # reassign some attrs...
                        PVSGeneratePlaneEquationFromThreePoints(outer.data.plane, &(outer.data.geom.v), &(outer.data.geom.next.v), &(outer.data.geom.next.next.v))
                        PVSFindCentroidandRadius(&(outer.data.geom), &(outer.data. centroid), &(outer.data.radius), &(outer.data. extreme))
                    else:
                        inner = inner.next
                        innerprev = innerprev.next

                outer = outer.next


    if TailOfLastSectorsPolys != None:
        pvsCur.numpols = _rpPVSLinkCardinality(TailOfLastSectorsPolys)
        pvsCur.numpols -= 1
    elif pvsCache.polygons != None:
        pvsCur.numpols = _rpPVSLinkCardinality(pvsCache.polygons)

    # Decolinearizer...
    if rpPVSDECOLINEAR:
        if TailOfLastSectorsPolys != None:
            temp = TailOfLastSectorsPolys.next
        else:
            temp = pvsCache.polygons
        while temp != None:
            post = temp.next

            PVSDeleteColinearsAndSlivers(&(temp.data.geom))
            if temp.data.geom == None:
                todel = temp
                if prev != None:
                    prev.next = temp.next
                else:
                    pvsCache.polygons = temp.next
                RwFree(todel)
                todel = None
                temp = post
            else:
                prev = temp
                temp = post

    # #if 0
    # small bug which means we can't calculate these...but they aren't really used,
    # not critical, so not worthy of my debugging it
    if TailOfLastSectorsPolys != None:
        pvsCur.numpols = _rpPVSLinkCardinality(TailOfLastSectorsPolys)
        pvsCur.numpols -= 1
    elif pvsCache.polygons != None:
        pvsCur.numpols = _rpPVSLinkCardinality(pvsCache.polygons)
    # #endif

    if pvsCur.numpols == 0:
        pvsCur.sectailpoly = None

    RWRETURN(sector)

void: "static" = None
def PVSDivideBox(box, value, lbox, rbox, align):
    RWFUNCTION(RWSTRING("PVSDivideBox"))

    # First make boxes the same as the root
    lbox . inf.x = box . inf.x
    lbox . inf.y = box . inf.y
    lbox . inf.z = box . inf.z
    lbox . sup.x = box . sup.x
    lbox . sup.y = box . sup.y
    lbox . sup.z = box . sup.z

    rbox . sup.x = box . sup.x
    rbox . sup.y = box . sup.y
    rbox . sup.z = box . sup.z
    rbox . inf.x = box . inf.x
    rbox . inf.y = box . inf.y
    rbox . inf.z = box . inf.z

    # Now adjust the relevant coordinate
    if align==0:
        lbox . sup.x = value
        rbox . inf.x = value
    elif align==4:
        lbox . sup.y = value
        rbox . inf.y = value
    elif align==8:
        lbox . sup.z = value
        rbox . inf.z = value
    RWRETURNVOID()

RwReal: "static" = None
def PVSFindDiagonalSizeOfBBox(boundingBox):
    diag: "RwV3d" = None
    size: "RwReal" = None

    RWFUNCTION(RWSTRING("PVSFindDiagonalSizeOfBBox"))

    diag.x = (boundingBox.sup.x - boundingBox.inf.x)
    diag.y = (boundingBox.sup.y - boundingBox.inf.y)
    diag.z = (boundingBox.sup.z - boundingBox.inf.z)
    size = RwV3dLength(diag)

    RWRETURN(size)

static RpSector *
def PVSCalculateSectorBounds(spSector, box):
    pvsCur: "RpPVS" = None
    wpSector: "RpWorldSector" = None
    leftbox: "RwBBox" = None
    rightbox: "RwBBox" = None
    gbox: "RwBBox" = None

    RWFUNCTION(RWSTRING("PVSCalculateSectorBounds"))
    RWASSERT(spSector)
    RWASSERT(box)

    if spSector.type < 0:
        #
        # It's an atomic sector, assign large and small bounding boxes
        # - one for the sector, one for the geometry respectively
        wpSector = spSector
        pvsCur = PVSFROMWORLDSECTOR(wpSector)
        pvsCur.sbox.inf.x = box.inf.x
        pvsCur.sbox.inf.y = box.inf.y
        pvsCur.sbox.inf.z = box.inf.z
        pvsCur.sbox.sup.x = box.sup.x
        pvsCur.sbox.sup.y = box.sup.y
        pvsCur.sbox.sup.z = box.sup.z

        gbox = (RpWorldSectorGetBBox(spSector))
        pvsCur.gbox.inf.x = gbox.inf.x
        pvsCur.gbox.inf.y = gbox.inf.y
        pvsCur.gbox.inf.z = gbox.inf.z
        pvsCur.gbox.sup.x = gbox.sup.x
        pvsCur.gbox.sup.y = gbox.sup.y
        pvsCur.gbox.sup.z = gbox.sup.z

        pvsCur.diagonal = PVSFindDiagonalSizeOfBBox(pvsCur.sbox)
    else:
        # It's a plane
        pspPlane = spSector

        PVSDivideBox(box, pspPlane.value, leftbox, rightbox, spSector.type)
        # Left then right

        PVSCalculateSectorBounds(pspPlane.leftSubTree, (leftbox))
        PVSCalculateSectorBounds(pspPlane.rightSubTree, (rightbox))
    RWRETURN(spSector)

static RpWorldSector *
def PVSCopyAndTagSectors(sector, __RWUNUSED__):
    pvsCur = PVSFROMWORLDSECTOR(sector)
    v: "RwV3d" = None
    max: "RwReal" = None
    diagshift: "RwV3d" = None
    box: "RwBBox" = None

    RWFUNCTION(RWSTRING("PVSCopyAndTagSectors"))
    RWASSERT(rpPVSGlobals.World)

    # Use sbox because we're sampling from here
    box = pvsCur.sbox

    pvsCur.centre.x =
    (box.sup.x + box.inf.x) / 2.0
    pvsCur.centre.y =
    (box.sup.y + box.inf.y) / 2.0
    pvsCur.centre.z =
    (box.sup.z + box.inf.z) / 2.0

    RwV3dSub(v, box.sup, box.inf)

    # Now determine significance of axes of the box
    # i.e. The number of samples taken along each axis
    # is based on the value in axessig, which will be 0 for the most
    # significant axes, and 0 or less for the other depending on their length...
    diagshift.x = box.sup.x - box.inf.x
    diagshift.y = box.sup.y - box.inf.y
    diagshift.z = box.sup.z - box.inf.z

    max = rpPVSMAX(diagshift.x, diagshift.y)
    max = rpPVSMAX(diagshift.z, max)

    diagshift.x/=max
    diagshift.y/=max
    diagshift.z/=max

    pvsCur.axessig[0] =
    -RwInt32FromRealMacro(((((RwLog((1.0) / diagshift.x)) / RwLog(2.0)))))
    pvsCur.axessig[1] =
    -RwInt32FromRealMacro(((((RwLog((1.0) / diagshift.y)) / RwLog(2.0)))))
    pvsCur.axessig[2] =
    -RwInt32FromRealMacro(((((RwLog((1.0) / diagshift.z)) / RwLog(2.0)))))

    RWRETURN(sector)

void: "static" = None
def PVSScalePolygon(t, scale):
    temp: "_rpPVSPolyPtr" = None

    RWFUNCTION(RWSTRING("PVSScalePolygon"))

    temp = t.geom
    while temp != None:
        temp.v.x =
        ((temp.v.x - t.centroid.x) * scale) + t.centroid.x
        temp.v.y =
        ((temp.v.y - t.centroid.y) * scale) + t.centroid.y
        temp.v.z =
        ((temp.v.z - t.centroid.z) * scale) + t.centroid.z
        temp = temp.next

    RWRETURNVOID()



void: "static" = None
def PVSGenerateShadowPlanes(poly):
    scalebase = 2.0
    scalepercent: "RwReal" = None
    dist: "RwReal" = None
    result: "RwV3d" = None
    # percentage increase in size of shadow caster -
    # avoids 'cracks' and 'light escape'
    _rpPVSPolyPtr ptemp, ptempn
    viewPoint = rpPVSGlobals.ViewPos


    RWFUNCTION(RWSTRING("PVSGenerateShadowPlanes"))

    RwV3dSub(result, viewPoint, poly.centroid)
    dist = RwV3dLength(result)

    scalepercent = (dist / poly.radius) * scalebase

    if scalepercent < scalebase:
        scalepercent = scalebase

    PVSScalePolygon(poly, 1.0 + (scalepercent / 100.0))
    poly.hasbeenclipper = False
    ptemp = poly.geom
    while ptemp != None:
        /* for each vertex */
        ptempn = ptemp.next
        if ptempn == None:
            ptempn = poly.geom
        # non-memory time waster
        PVSGeneratePlaneEquationFromThreePoints(ptemp.shadowPlane, viewPoint, &(ptemp.v), &(ptempn.v))
        ptemp = ptemp.next

    PVSScalePolygon(poly, 1.0 / (1.0 + (scalepercent / 100.0)))

    RWRETURNVOID()



void: "static" = None
def PVSWeilerAtherton(Tlist, pvsCur):
    _rpPVSPolyListPtr head, temp

    RWFUNCTION(RWSTRING("PVSWeilerAtherton"))
    RWASSERT(Tlist)
    RWASSERT(*Tlist)

    # set to uninitialized the shadows...
    temp = *Tlist
    while temp != None:
        /* for each polygon */
        temp.data.parent.data.coneRadius = -1
        # PVSGenerateShadowPlanes(&temp->data);
        temp = temp.next

    head = *Tlist
    # Note, we may assume that the clipper is visible since sorting might
    # have failed due to overlapping sectors.  But we can assume very first
    # sector is visible, since we are in it
    PVSVISMAPSETSECTOR(pvsCur.vismap, head.data.home)

    while head != None:
        /* for each polygon */
        # do PVSWeilerAtherton subdivision
        # with head one tlist (containing all polygons)
        if not head.data.parent.data.hasbeenclipper:
            RWASSERT(head.data.home >= 0)
            RWASSERT(pvsCur)
            RWASSERT(pvsCur.vismap)

            if not head.data.parent.data.translucent:
                if head.data.parent.data.coneRadius == -1:
                    # Assign the shadow planes...
                    PVSGenerateShadowCone(head.data.parent.data)
                    PVSGenerateShadowPlanes(head.data.parent.data)
                PVSWASubdivide(&(head.data.parent.data), Tlist)
        head = head.next

    RWRETURNVOID()

void: "static" = None
def PVSInitialize():
    id = 0
    RpPVSCache *pvsCache =
    PVSCACHEFROMWORLD(rpPVSGlobals.World)

    RWFUNCTION(RWSTRING("PVSInitialize"))

    # Create and classify the data from each sector
    RpWorldForAllWorldSectors(rpPVSGlobals.World, PVSCopyAndTag, id)

    pvsCache.formatted = True

    RWRETURNVOID()

void: "static" = None
def PVSInitializeSectors():
    RpPVSCache *PVSCache =
    PVSCACHEFROMWORLD(rpPVSGlobals.World)

    RWFUNCTION(RWSTRING("PVSInitializeSectors"))
    RWASSERT(rpPVSGlobals.World)

    PVSCache.NumWorldSectors =
    _rpPVSWorldGetNumWorldSectors(rpPVSGlobals.World)

    rpPVSGlobals.diagonal = PVSFindDiagonalSizeOfBBox(rpPVSGlobals.World.boundingBox)

    PVSCalculateSectorBounds((rpPVSGlobals.World).rootSector, RpWorldGetBBox(rpPVSGlobals.World))

    # Create and classify the data from each sector
    RpWorldForAllWorldSectors(rpPVSGlobals.World, PVSCopyAndTagSectors, None)

    RWRETURNVOID()

void: "static" = None
def PVSDeinitialize(wpWorld):
    RpPVSCache *pvsCache =
    PVSCACHEFROMWORLD(wpWorld)
    temp = pvsCache.polygons

    RWFUNCTION(RWSTRING("PVSDeinitialize"))

    if not pvsCache.formatted:
        RWRETURNVOID()

    while temp != None:
        _rpPVSDestroyPoly(&(temp.data.geom))
        temp = temp.next
    # #if (!visual)
    _rpPVSDestroyPolyList(pvsCache.polygons)
    # #endif
    pvsCache.formatted = False

    RWRETURNVOID()

#
# Creates PVS data for a given ViewPoint and
# assigns the new data to the current sector
copyList = None

void: "static" = None
def PVSCreateViewPointPVS(ViewPoint, pvsCur):
    temp: "_rpPVSPolyListPtr" = None
    copyListTail = None
    RpPVSCache *pvsCache =
    PVSCACHEFROMWORLD(rpPVSGlobals.World)

    RWFUNCTION(RWSTRING("PVSCreateViewPointPVS"))
    RWASSERT(rpPVSGlobals.World)
    RWASSERT((pvsCache.formatted and pvsCache.polygons!=None) or (not pvsCache.formatted and pvsCache.polygons==None))

    # #if (!visual)
    if copyList!=None:
        _rpPVSDestroyPolyList(copyList)
        /* incase we kept it for debug reasons */
    # #endif

    rpPVSGlobals.ViewPos.x = ViewPoint.x
    rpPVSGlobals.ViewPos.y = ViewPoint.y
    rpPVSGlobals.ViewPos.z = ViewPoint.z

    # Prioritize by sector distance and polygon distance
    PVSAssignPriorities(pvsCache.polygons, ViewPoint)

    # Sort list by sector
    PVSAssignJumpInfo(pvsCache.polygons)
    PVSSortSectors(pvsCache.polygons)

    # Sort list within each sector
    PVSAssignJumpInfo(pvsCache.polygons)
    PVSSortSubSectors(pvsCache.polygons)

    # Copy data, since it will be destroyed 'en route'
    # and we need to keep original
    copyList = None
    copyListTail = None
    temp = pvsCache.polygons
    while temp != None:
        _rpPVSaddendII(copyListTail, &(temp.data))
        if copyList == None:
            copyList = copyListTail

        temp.data.hasbeenclipper = False
        temp = temp.next


    # Remove backfaces since they are invisible -
    # no need to cull & cannot be cullers
    PVSRemoveBackFaces(copyList, ViewPoint)

    PVSAssignJumpInfo(copyList)

    # Do the PVS using WA algorithm
    PVSWeilerAtherton(copyList, pvsCur)

    # Remove the fragments on the visible (copy) list and set visibility
    # (all other frags should have been deleted)
    temp = copyList
    while temp != None:
        /* for each geom in vis list */
        if not PVSVISMAPGETSECTOR(rpPVSGlobals.CurrPVS.vismap, temp.data.home):
            if (temp.data.original) or (PVSAreaOfPolygon(temp.data.geom) > (rpPVSGlobals.diagonal * rpPVSTHOU)):
                # if remainder is not a tiny fragment, tag its sector as visible
                PVSVISMAPSETSECTOR(rpPVSGlobals.CurrPVS.vismap, temp.data.home)
        # #if (!visual)
        if not temp.data.original:
            _rpPVSDestroyPoly(&(temp.data.geom))
        # #endif
        temp = temp.next
    # #if (!visual)
    _rpPVSDestroyPolyList(copyList)
    # #endif

    RWRETURNVOID()

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    dist: "RwReal" = None
    facing: "RwBool" = None
GridCollTri

#
# Function:   TrianglePointNearestPoint
# Purpose:    given a point and a description of a triangle,
# return the point within the triangle that is closest to
# that point
# On entry:   triangle's vertex array,
# triangle's normal,
# reference point
# On exit:    return value is the distance from the
# triangle to the supplied reference point,
# vpPt now holds the near point of the
# triangle to the input point
CONSTREALASINT = lambda r: ( ((const RwSplitBits *)&(r)).nInt )
REALSIGNSNEQ = lambda a, b: ( (CONSTREALASINT(a) ^ CONSTREALASINT(b)) < 0 )

TRIAREA = lambda vpA, vpB, vpC, _X, _Y: None
( (((vpB)._X) - ((vpA)._X)) * (((vpC)._Y) - ((vpA)._Y)) - \ (((vpB)._Y) - ((vpA)._Y)) * (((vpC)._X) - ((vpA)._X)) )

RWSNAPEDGE = lambda _rResult, _A, _B, _X, _Y, _Z: None
MACRO_START \
{ \
vEdge: "RwV3d" = None
\
\
vEdge._X = vpaVertices[_B]._X - vpaVertices[_A]._X
\
vEdge._Y = vpaVertices[_B]._Y - vpaVertices[_A]._Y
\
\
MACRO_START \
{ \
rSubtend = \
( vEdge._X * ((vProj._Y) - (vpaVertices[_A]._Y)) - \ vEdge._Y * ((vProj._X) - (vpaVertices[_A]._X)) ); \
outsideEdge = \
REALSIGNSNEQ(rSubtend, rTriangle); \
\
if outsideEdge:
    \
{ \
mu: "RwReal" = None
\
vCandidate: "RwV3d" = None
\
\
vEdge._Z = vpaVertices[_B]._Z - vpaVertices[_A]._Z
\
\
mu = RwV3dDotProduct(vProj, vEdge) - \
RwV3dDotProduct(vpaVertices[_A], vEdge); \
\
if mu <= 0:
    \
{ \
vCandidate = *vpaVertices[_A]
\
\
else:
    \
{ \
denom = RwV3dDotProduct(vEdge, vEdge); \
\
bEdgeInternal = ((0 < denom) and (mu < denom)); \
if bEdgeInternal:
    \
{ \
mu /= denom
\
RwV3dScale(vCandidate, vEdge, mu); \
RwV3dAdd(vCandidate, vCandidate, vpaVertices[_A]); \
\
else:
    \
{ \
vCandidate = *vpaVertices[_B]
\
\
\
\
RwV3dSub(vEdge, vPtAsPassed, vCandidate); \
rDist2 = RwV3dDotProduct(vEdge, vEdge); \
\
if (not bSnapped) or ((_rResult) > rDist2):
    \
{ \
*vpPt = vCandidate
\
(_rResult) = rDist2; \
\
\
bSnapped |= outsideEdge
\
\
MACRO_STOP
\
\
MACRO_STOP

RWPLANEPROCESS = lambda _result, _X, _Y, _Z: None
MACRO_START \
{ \
bEdgeInternal = 0
\
rTriangle = TRIAREA(vpaVertices[0], \ vpaVertices[1], \ vpaVertices[2], \ _X, _Y); \
\
RWSNAPEDGE(_result, 1, 2, _X, _Y, _Z); \
if not bEdgeInternal:
    \
{ \
RWSNAPEDGE(_result, 2, 0, _X, _Y, _Z); \
if not bEdgeInternal:
    \
{ \
RWSNAPEDGE(_result, 0, 1, _X, _Y, _Z); \
\
\
\
MACRO_STOP

RwReal: "static" = None
def TrianglePointNearestPoint(vpaVertices, vpNormal, vpPt):
    rResult = 0.0
    vPtAsPassed: "RwV3d" = None
    vProj: "RwV3d" = None
    rDistPt2Plane: "RwReal" = None
    bSnapped = 0
    rDist2: "RwReal" = None

    # work in 2-D plane of greatest projection
    const RwInt32 nAbsX =
    CONSTREALASINT(vpNormal.x) & 0x7FFFFFFF
    const RwInt32 nAbsY =
    CONSTREALASINT(vpNormal.y) & 0x7FFFFFFF
    const RwInt32 nAbsZ =
    CONSTREALASINT(vpNormal.z) & 0x7FFFFFFF

    RWFUNCTION(RWSTRING("TrianglePointNearestPoint"))

    vPtAsPassed = *vpPt

    # project point onto plane of triangle
    # (cost of using two dot products vs. V3dSub and one is 3 multiplies,
    # but loss of precision is minimized )
    rDistPt2Plane =
    RwV3dDotProduct(vpaVertices[0], vpNormal) -
    RwV3dDotProduct(vpPt, vpNormal)

    RwV3dScale(vProj, vpNormal, rDistPt2Plane)
    RwV3dAdd(vProj, vProj, vpPt)

    if nAbsZ > nAbsY:
        if nAbsZ > nAbsX:
            RWPLANEPROCESS(rResult, x, y, z)
        else:
            RWPLANEPROCESS(rResult, y, z, x)
    else:
        if nAbsY > nAbsX:
            RWPLANEPROCESS(rResult, z, x, y)
        else:
            RWPLANEPROCESS(rResult, y, z, x)

    if not bSnapped:
        *vpPt = vProj
        rDist2 = rDistPt2Plane * rDistPt2Plane
        rResult = rDist2

    RWRETURN(rResult)

static RpCollisionTriangle *
colltest(RpIntersection * is, RpWorldSector * sector __RWUNUSED__, RpCollisionTriangle * collPlane, RwReal distance __RWUNUSED__, void *pData)
    colltri = pData
    dist: "RwReal" = None
    pos: "RwV3d" = None

    RWFUNCTION(RWSTRING("colltest"))

    # find nearest point of polygon to collision sphere centre
    pos = is.t.sphere.center
    dist =
    TrianglePointNearestPoint(collPlane.vertices, collPlane.normal, pos)
    if dist < colltri.dist:
        cosAngle: "RwReal" = None
        toward: "RwV3d" = None

        # is it facing center?
        RwV3dSub(toward, collPlane.vertices[0], is.t.sphere.center)
        RwV3dNormalize(toward, toward)
        cosAngle = RwV3dDotProduct(toward, collPlane.normal)

        # ignore oblique front faces (THIS IS CRITICAL TO CORRECT PVS!!!)...
        if not ((cosAngle < 0.0) and (cosAngle > -0.05)):
            colltri.facing = cosAngle < 0.0

            # bias against facing polygons (back facing should 'win')
            if colltri.facing:
                dist *= 1.005

            colltri.dist = dist

    RWRETURN(collPlane)

RwBool: "static" = None
inouttest(RwV3d * pos, RwReal radius)
    isSphere: "RpIntersection" = None
    neartri = [0.0, False]

    RWFUNCTION(RWSTRING("inouttest"))

    if radius > rpPVSGlobals.diagonal:
        RWRETURN(False)

    isSphere.type = rpINTERSECTSPHERE
    isSphere.t.sphere.center = *pos
    isSphere.t.sphere.radius = radius
    neartri.dist = radius * radius * 2.0
    /* See note below */

    RpCollisionWorldForAllIntersections(rpPVSGlobals.World, isSphere, colltest, neartri)

    # NB! Precision may have changed due to some extraordinary bug,
    # this is why 2 (could be any value (> 1)) is multiplied to the neartri.dist,
    # to make sure the following if is false if no intersection was found
    if neartri.dist < radius * radius:
        RWRETURN(neartri.facing)
    else:
        # enlarge the search
        RWRETURN(inouttest(pos, radius * 2.0))

static RpCollisionTriangle *
def PVSSphereCollision(__RWUNUSED__, __RWUNUSED__, __RWUNUSED__, __RWUNUSED__, pData):
    hitcount = pData

    RWFUNCTION(RWSTRING("PVSSphereCollision"))

    *hitcount = True

    RWRETURN(None)

#
# \ingroup rppvs
# \ref RpPVSSetCollisionDetection
# is used to turn collision detection on or off.  With collision detection on,
# only sample points within the geometry of a sector will be chosen.
#
# \param collis  A boolean to specify whether collision should be on.
#
# \return Result of collision detection, i.e. collis.
#
# \see RpPVSConstruct
# \see RpPVSSamplePOV
RwBool
def RpPVSSetCollisionDetection(collis):
    RWAPIFUNCTION(RWSTRING("RpPVSSetCollisionDetection"))

    rpPVSGlobals.collis = collis

    RWRETURN(rpPVSGlobals.collis)

#
# \ingroup rppvs
# \ref RpPVSSetBackFaceCulling
# is used to turn back face culling on or off.  By default, it is TRUE.
#
# IMPORTANT NOTES:
#
# \li It is ONLY recommended to set this to FALSE, if your world is constructed
# from polygons that are visible from both sides - otherwise unexpected results
# are likely to occur.
#
# \li This flag must be set BEFORE any calls to an RpPVS function (but after
# RpPVSPluginAttach), since it affects initialization of the geometry in the world.
# If an RpPVS function has already been used, RpPVSDestroy must be called
# before this function call can take effect.
#
# \li If, in the world, the viewer is allowed to wander 'outside' the geometry,
# which in a world made with double sided faces may take on a different meaning,
# then \ref RpPVSSetCollisionDetection must be called with
# the FALSE parameter - otherwise some legitimate sample points may be tagged as
# invalid.
#
# \param bfc  A boolean to specify whether backface culling should be on.
#
# \return The culling flag.
#
# \see RpPVSConstruct
# \see RpPVSSamplePOV
# \see RpPVSDestroy
# \see RpPVSPluginAttach
RwBool
def RpPVSSetBackFaceCulling(bfc):
    pvsCache: "RpPVSCache" = None

    RWAPIFUNCTION(RWSTRING("RpPVSSetBackFaceCulling"))

    RWASSERT(rpPVSGlobals.World)
    pvsCache = PVSCACHEFROMWORLD(rpPVSGlobals.World)

    RWASSERT(not pvsCache.formatted)



    rpPVSGlobals.bfc = bfc

    RWRETURN(rpPVSGlobals.bfc)

#
# \ingroup rppvs
# \ref RpPVSGeneric
# is the RenderWare supplied function for sampling within a world
# sector. The samples are non-uniformly distributed in a regular grid.
#
# This requires the private data to be a pointer to a RwReal, in the range
# 0.01 to 1.0, to specify the sampling distance between two points. The
# number is the fraction of the major axis length of the world's bounding box.
#
# The include file rppvs.h and the library file rppvs.lib are required
# to use this function. The library file rpworld.lib is also required.
#
# \param spSect  A pointer to the RpWorldSector being sampled.
# \param box  The bounding box of the sector.
# \param pData  A pointer to private data for the sampling function.
#
# \return RpWorldSector if successful or NULL if there is an error.
#
# \see RpPVSSetWorldSectorVisibility
# \see RpPVSConstruct
# \see RpPVSSamplePOV
RpWorldSector *
def RpPVSGeneric(spSect, box, pData):
    pvsCur = PVSFROMWORLDSECTOR(spSect)
    pvsCache = PVSCACHEFROMWORLD(rpPVSGlobals.World)
    samp: "RwV3d" = None
    /* fraction along axes for sample */
    ViewPoint: "RwV3d" = None
    /* Viewpoint defined by fraction along axes */
    fit = 1.99
    /* to align samples 'optimally' */
    sd = RwInt32FromRealMacro((1.0 / (*(pData)))+ rpPVSSMALL)
    # recip of sampling density
    expected = (sd+1)*(sd+1)*(sd+1); /* expected number of samples */
    succeeded = 0
    /* number of samples succeeded */
    depth = 1
    /* Sampling distribution depth */
    maxdepth = 5
    /* max distribution/saturation */
    absolutemaxdepth = 8
    /* for enhancing */
    scatter: "RwV3d" = None
    /* integer sampling rate */
    recscatter: "RwV3i" = None
    /* reciprocal of integer sampling rate */
    inc: "RwV3i" = None
    /* current stage the sampling algorithm has got to */
    lindex: "RwV3i" = None
    /* Last stage the samping algorithm got to */
    key: "RwInt32" = None
    /* key that represents the sampling done in the past */

    RWAPIFUNCTION(RWSTRING("RpPVSGeneric"))

    RWASSERT(spSect)

    # Might need lots of candidate sample point for a sector that is largely empty, but
    # but has a little geometry inside it, but for an empty sector, the point are likely
    # to be all invalid or all valid, so we set the search depth differently

    if spSect.numTriangles == 0:
        maxdepth = 4
        /* max distribution/saturation */
        absolutemaxdepth = 7

    # Let's see where we got to last time we sampled (if at all)
    key = pvsCur.sampleKey
    depth = (key & 255) + 1
    maxdepth = rpPVSMAX(rpPVSMIN(absolutemaxdepth, depth + 1),maxdepth); /* increase max depth if user is trying to improve results */

    lindex.z = ((key>>=8) & 255)
    lindex.y = ((key>>=8) & 255)
    lindex.x = ((key>>=8) & 255)

    while (succeeded < expected) and (depth<=maxdepth):
        # For each independent (progressive) mesh
        recscatter.x = (1 << (rpPVSMAX(depth + pvsCur.axessig[0],1)-1)); /* 2^RHS */
        recscatter.y = (1 << (rpPVSMAX(depth + pvsCur.axessig[1],1)-1)); /* 2^RHS */
        recscatter.z = (1 << (rpPVSMAX(depth + pvsCur.axessig[2],1)-1)); /* 2^RHS */

        scatter.x = 1.0 / recscatter.x
        scatter.y = 1.0 / recscatter.y
        scatter.z = 1.0 / recscatter.z

        while True:  # was: for(inc.x=lindex.x; inc.x<recscatter.x; inc.x++)  TODO(snake): figure out what this loop does
            # For x-axis samples
            samp.x = (scatter.x * 0.5) + (inc.x * scatter.x)

            ViewPoint.x =
            box.inf.x * samp.x +
            box.sup.x * (1.0 - samp.x);/* low-to-hi */
            ViewPoint.x = ((ViewPoint.x - pvsCur.centre.x) * fit) + pvsCur.centre.x

            if (ViewPoint.x > box.sup.x) or (ViewPoint.x < box.inf.x):
                continue

            while True:  # was: for(inc.y=lindex.y; inc.y<recscatter.y; inc.y++)  TODO(snake): figure out what this loop does
                # For y-axis samples
                samp.y = (scatter.y * 0.5) + (inc.y * scatter.y)

                ViewPoint.y =
                box.sup.y * samp.y +
                box.inf.y * (1.0 - samp.y); /* hi-to-low */
                ViewPoint.y = ((ViewPoint.y - pvsCur.centre.y) * fit) + pvsCur.centre.y

                if (ViewPoint.y > box.sup.y) or (ViewPoint.y < box.inf.y):
                    continue

                while True:  # was: for(inc.z=lindex.z; inc.z<recscatter.z; inc.z++)  TODO(snake): figure out what this loop does
                    # For z-axis samples
                    samp.z = (scatter.y * 0.5) + (inc.z * scatter.z)

                    ViewPoint.z =
                    box.inf.z * samp.z +
                    box.sup.z * (1.0 - samp.z); /* low-to-hi */
                    ViewPoint.z = ((ViewPoint.z - pvsCur.centre.z) * fit) + pvsCur.centre.z

                    if (ViewPoint.z > box.sup.z) or (ViewPoint.z < box.inf.z):
                        continue

                    # set curr sector (changes insector)
                    RpPVSSetViewPosition(rpPVSGlobals.World, ViewPoint)


                    if rpPVSGlobals.InSector == pvsCur.sectorID:

                        if RpPVSSamplePOV(ViewPoint, rpPVSGlobals.collis):
                            succeeded += 1
                            rpPVSGlobals.progress_count += 1

                            # Progress
                            if pvsCache.progressCallBack:
                                progress: "RwReal" = None

                                progress =
                                (rpPVSGlobals. progress_count) /
                                (pvsCache.viscount * pvsCache. NumWorldSectors) *
                                (100.0)

                                if not (pvsCache.progressCallBack (rpPVSPROGRESSUPDATE, progress)):
                                    RWRETURN(None)
                    if succeeded >= expected:
                        break
                /* endfor z */
                if succeeded >= expected:
                    break
            /* endfor y */
            if succeeded >= expected:
                break
        /* endfor x */

        # Remember what rate we completed our samples at...
        pvsCur.sampleKey = inc.x
        pvsCur.sampleKey = (pvsCur.sampleKey << 8) + inc.y
        pvsCur.sampleKey = (pvsCur.sampleKey << 8) + inc.z
        pvsCur.sampleKey = (pvsCur.sampleKey << 8) + depth-1

        depth += 1
        lindex.x = 0
        lindex.y = 0
        lindex.z = 0
    /* endwhile */
    rpPVSGlobals.progress_count += (expected-succeeded)

    RWRETURN(spSect)

#
# Gets the current outer sector from the current viewpoint
static RpWorldSector *
def GetEntireSector(sector, data):
    PVSSector = PVSFROMWORLDSECTOR(sector)
    index = (data)

    RWFUNCTION(RWSTRING("GetEntireSector"))

    # Use sbox, because we want to locate ourself
    if (rpPVSGlobals.InSector == -1) or /* Set default to sector zero */ ((rpPVSGlobals.ViewPos.x <= PVSSector.sbox.sup.x and rpPVSGlobals.ViewPos.x >= PVSSector.sbox.inf.x) and (rpPVSGlobals.ViewPos.y <= PVSSector.sbox.sup.y and rpPVSGlobals.ViewPos.y >= PVSSector.sbox.inf.y) and (rpPVSGlobals.ViewPos.z <= PVSSector.sbox.sup.z and rpPVSGlobals.ViewPos.z >= PVSSector.sbox.inf.z)):
        rpPVSGlobals.InSector = *index
        rpPVSGlobals.CurrPVS = PVSFROMWORLDSECTOR(sector)
    PVSFROMWORLDSECTOR(sector).sectailpoly = None

    (*index)++

    RWRETURN(sector)

#
# \ingroup rppvs
# \ref RpPVSSetViewPosition
# is used to set the viewing sector for subsequent PVS culling.
# NB: This is the alternative function to \ref RpPVSSetViewSector, which
# is overridden by this function call.
# It selects the appropriate visibility map for PVS culling. This function
# must be called before any render function otherwise incorrect culling
# will occur.
#
# RpPVSSetViewSector is typically used immediately prior to a frame
# render by setting the view position equal to that of the current
# camera.
#
# The PVS plugin must be attached before using this function.
#
# The include file rppvs.h and the library file rppvs.lib are required
# to use this function. The library file rpworld.lib is also required.
#
# \param wpWorld  A pointer to the RpWorld containing the PVS data.
# \param pos  A pointer to a RwV3d which specifies
# the current viewing position.
#
# \return RpWorldSector if sucessful, NULL otherwise.
#
# \see RpPVSAtomicVisible
# \see RpPVSDestroy
# \see RpPVSGetProgressCallBack
# \see RpPVSHook
# \see RpPVSPluginAttach
# \see RpPVSQuery
# \see RpPVSSetProgressCallBack
# \see RpPVSStatisticsGet
# \see RpPVSUnhook
# \see RpPVSWorldSectorVisible
RpWorldSector *
def RpPVSSetViewPosition(wpWorld, pos):
    id = 0
    PVSCache: "RpPVSCache" = None

    RWAPIFUNCTION(RWSTRING("RpPVSSetViewPosition"))

    RWASSERT(wpWorld)
    RWASSERT(pos)

    rpPVSGlobals.World = wpWorld
    PVSCache = PVSCACHEFROMWORLD(rpPVSGlobals.World)

    rpPVSGlobals.ViewPos = *pos
    rpPVSGlobals.InSector = -1
    rpPVSGlobals.CurrPVS = None

    id = 0
    if rpPVSGlobals.InSector == -1:
        RpWorldForAllWorldSectors(wpWorld, GetEntireSector, id)

    RWASSERT(rpPVSGlobals.InSector>=0 and rpPVSGlobals.InSector<PVSCache.NumWorldSectors)

    RWRETURN(WORLDSECTORFROMPVS(rpPVSGlobals.CurrPVS))

#
# \ingroup rppvs
# \ref RpPVSSetViewSector
# is used to set the viewing sector for subsequent PVS culling.
# NB: This is the alternative function to \ref RpPVSSetViewPosition, which
# is overridden by this function call.
# It selects the appropriate visibility map for PVS culling. This function
# must be called before any render function otherwise incorrect culling
# will occur.
#
# RpPVSSetViewSector is typically used immediately prior to a frame
# render by setting the view position equal to that of the current
# camera.
#
# The PVS plugin must be attached before using this function.
#
# The include file rppvs.h and the library file rppvs.lib are required
# to use this function. The library file rpworld.lib is also required.
#
# \param wpWorld  A pointer to the RpWorld containing the PVS data.
# \param spSect   A pointer to the sector which specifies
# the current viewing position.
#
# \return RpWorldSector if sucessful, NULL otherwise.
#
# \see RpPVSAtomicVisible
# \see RpPVSDestroy
# \see RpPVSGetProgressCallBack
# \see RpPVSHook
# \see RpPVSPluginAttach
# \see RpPVSQuery
# \see RpPVSSetProgressCallBack
# \see RpPVSStatisticsGet
# \see RpPVSUnhook
# \see RpPVSWorldSectorVisible
RpWorldSector *
def RpPVSSetViewSector(wpWorld, spSect):
    pp = PVSFROMWORLDSECTOR(spSect)

    RWAPIFUNCTION(RWSTRING("RpPVSSetViewSector"))

    RWASSERT(wpWorld)
    RWASSERT(spSect)

    rpPVSGlobals.World = wpWorld
    rpPVSGlobals.InSector = pp.sectorID
    rpPVSGlobals.CurrPVS = PVSFROMWORLDSECTOR(spSect)

    RWASSERT(rpPVSGlobals.InSector>=0 and rpPVSGlobals.InSector < PVSCACHEFROMWORLD(rpPVSGlobals.World).NumWorldSectors)

    RWRETURN(WORLDSECTORFROMPVS(rpPVSGlobals.CurrPVS))

#
# \ingroup rppvs
# \ref RpPVSWorldSectorVisible
# is used to determine if the sector is visible using
# the current visibility map.
#
# The include file rppvs.h and the library file rppvs.lib are
# required to use this function. The library file rpworld.lib is also
# required.
#
# \param spSect  A pointer to a RpWorldSector to be determined.
#
# \return TRUE if visible, FALSE otherwise.
#
# \see RpPVSAtomicVisible
# \see RpPVSDestroy
# \see RpPVSGetProgressCallBack
# \see RpPVSHook
# \see RpPVSPluginAttach
# \see RpPVSQuery
# \see RpPVSSetProgressCallBack
# \see RpPVSSetViewPosition
# \see RpPVSStatisticsGet
# \see RpPVSUnhook
RwBool
def RpPVSWorldSectorVisible(spSect):
    pvsCur = rpPVSGlobals.CurrPVS
    ppOther = PVSFROMWORLDSECTOR(spSect)
    visible: "RwBool" = None

    RWAPIFUNCTION(RWSTRING("RpPVSWorldSectorVisible"))

    visible = (PVSVISMAPGETSECTOR(pvsCur.vismap, ppOther.sectorID)) != 0

    RWRETURN(visible)

#
# \ingroup rppvs
# \ref RpPVSSetWorldSectorVisibility
# is to mark the given world sector as visible (or not)
# from the current sector (set by calling \ref RpPVSSetViewPosition).
#
# The include file rppvs.h and the library file rppvs.lib are
# required to use this function. The library file rpworld.lib is also
# required.
#
# \param spSect  A pointer to a RpWorldSector.
# \param visible  Flag to set the visibility.
#
# \return RpWorldSector if sucessful, NULL otherwise.
#
# \see RpPVSGeneric
# \see RpPVSConstruct
# \see RpPVSSamplePOV
# \see RpPVSSetWorldSectorPairedVisibility
RpWorldSector *
def RpPVSSetWorldSectorVisibility(spSect, visible):
    pvsCur = rpPVSGlobals.CurrPVS
    ppOther = PVSFROMWORLDSECTOR(spSect)

    RWAPIFUNCTION(RWSTRING("RpPVSSetWorldSectorVisibility"))
    RWASSERT(rpPVSGlobals.CurrPVS != None); /* Call RpPVSSetViewPosition first */
    RWASSERT(spSect)
    RWASSERT(rpPVSGlobals.World)

    PVSVISMAPSETSECTOR(pvsCur.vismap, ppOther.sectorID); /* make sure it is set */
    if not visible:
        PVSVISMAPUNSETSECTOR(pvsCur.vismap, ppOther.sectorID); /* set it to zero */

    RWRETURN(spSect)

#
# \ingroup rppvs
# \ref RpPVSSetWorldSectorPairedVisibility
# is to mark the first given world sector with the required visibility from
# the second given world sector, and vice versa if the mutal flag is set
# to TRUE.
#
# The include file rppvs.h and the library file rppvs.lib are
# required to use this function. The library file rpworld.lib is also
# required.
#
# \param spSectA  A pointer to a RpWorldSector.
# \param spSectB  A pointer to a RpWorldSector.
# \param visible  Flag to set the visibility.
# \param mutual   Flag to say if visibility is to be mutual.
#
# \return RpWorldSector if sucessful, NULL otherwise.
#
# \see RpPVSGeneric
# \see RpPVSConstruct
# \see RpPVSSamplePOV
# \see RpPVSSetWorldSectorVisibility
RpWorldSector *
def RpPVSSetWorldSectorPairedVisibility(spSectA, spSectB, visible, mutual):
    ppA = PVSFROMWORLDSECTOR(spSectA)
    ppB = PVSFROMWORLDSECTOR(spSectB)

    RWAPIFUNCTION(RWSTRING("RpPVSSetWorldSectorPairedVisibility"))
    RWASSERT(spSectA)
    RWASSERT(spSectB)
    RWASSERT(rpPVSGlobals.World)

    PVSVISMAPSETSECTOR(ppA.vismap, ppB.sectorID); /* make sure it is set */
    if not visible:
        PVSVISMAPUNSETSECTOR(ppA.vismap, ppB.sectorID); /* set it to zero */
    if mutual:
        PVSVISMAPSETSECTOR(ppB.vismap, ppA.sectorID); /* make sure it is set */
        if not visible:
            PVSVISMAPUNSETSECTOR(ppB.vismap, ppA.sectorID); /* set it to zero */
    RWRETURN(spSectA)

static RpWorldSector *
def PVSAlloc(sect, __RWUNUSED__):
    pvsCur = PVSFROMWORLDSECTOR(sect)
    RpPVSCache *PVSCache =
    PVSCACHEFROMWORLD(rpPVSGlobals.World)

    RWFUNCTION(RWSTRING("PVSAlloc"))

    # assign room for vismap
    if pvsCur.vismaplength==0:
        pvsCur.sectorID = PVSCache.nextID

        PVSVISMAPLENGTH(pvsCur.vismaplength, PVSCache.NumWorldSectors)

        pvsCur.vismap =
        RwMalloc(pvsCur.vismaplength * len(RpPVSVisMap), rwID_GPVSPLUGIN | rwMEMHINTDUR_EVENT)

        memset(pvsCur.vismap, 0, pvsCur.vismaplength * len(RpPVSVisMap))

        PVSCache.nextID += 1
    /* else already exists */
    RWRETURN(sect)

static RpWorldSector *
def PVSDispatch(worldSector, voidbundlecb):
    pvsCur: "RpPVS" = None
    world: "RpWorld" = None
    sectorBBox: "RwBBox" = None
    bundlecb = voidbundlecb

    RWFUNCTION(RWSTRING("PVSDispatch"))

    world = rpPVSGlobals.World
    pvsCur = PVSFROMWORLDSECTOR(worldSector)

    # Use sbox because we're sampling
    sectorBBox = (pvsCur.sbox)

    if bundlecb.callback(worldSector, sectorBBox, bundlecb.data) != worldSector:
        # halt PVS generation
        RpPVSDestroy(world)
        RWRETURN(None)

    # Progress
    RWRETURN(worldSector)

#
# \ingroup rppvs
# \ref RpPVSConstruct
# is used to create Potential Visibility Set, PVS, for the world. The
# PVS is created by taking samples within each world sector to build a
# visibility map.  This map indicates which other world sectors are
# visible from within its boundary.
#
# The \ref RpPVSCallBack callback function is used for sampling within a
# world sector.  This can be \ref RpPVSGeneric or a user own private
# function for specific samples distribution.
#
# \note If this function is called more than once, the world should have
# collision data. This is for reasons of efficiency.
#
# The include file rppvs.h and the library file rppvs.lib are
# required to use this function. The library file rpworld.lib is also
# required.
#
# \param wpWorld  A pointer to a RpWorld with PVS.
# \param callback  A pointer to the \ref RpPVSCallBack function for sampling a world sector.
# \param pData  A pointer to private data for the callback.
#
# \return RpWorld if successful or NULL if there is an error.
#
# \see RpPVSSetWorldSectorVisibility
# \see RpPVSGeneric
# \see RpPVSSamplePOV
RpWorld *
def RpPVSConstruct(wpWorld, callback, pData):
    pvsCache = PVSCACHEFROMWORLD(wpWorld)
    bundlecb: "_RpPVSCallBack" = None
    recipplone: "RwInt32" = None
    collData = False

    RWAPIFUNCTION(RWSTRING("RpPVSConstruct"))
    RWASSERT(wpWorld)

    bundlecb.callback = callback
    bundlecb.data = pData

    pvsCache.NumWorldSectors = 0
    rpPVSGlobals.InSector = -1

    # Clear the progress count.
    rpPVSGlobals.progress_count = 0


    rpPVSGlobals.World = wpWorld
    if pData != None:
        rpPVSGlobals.gran = *(pData)
    recipplone = RwInt32FromRealMacro((1.0 / rpPVSGlobals.gran) + 1.0 + rpPVSSMALL)
    pvsCache.viscount = recipplone * recipplone * recipplone
    pvsCache.nextID = 0


    PVSInitializeSectors()

    # assign space and clear down for a vismap for each sector
    RpWorldForAllWorldSectors(wpWorld, PVSAlloc, None)



    if rpPVSGlobals.collis and callback:
        # Any collision data? There should be. Build them if none
        collData = RpCollisionWorldQueryData(wpWorld)
        if collData == False:
            RWMESSAGE((RWSTRING("The world should have collision data to be efficient!")))
            RpCollisionWorldBuildData(wpWorld, None)

    if not pvsCache.formatted and callback!=None:
        PVSInitialize(); /* Put the data into PVS useable form,
    (if we're gonna do sampling) */

    if callback:
        # so we can pass a single pointer
        bundlecb.callback = callback
        bundlecb.data = pData

        # determine visibility
        if pvsCache.progressCallBack:
            pvsCache.progressCallBack(rpPVSPROGRESSSTART, 0.0)
        RpWorldForAllWorldSectors(wpWorld, PVSDispatch, bundlecb)

        if pvsCache.progressCallBack:
            pvsCache.progressCallBack(rpPVSPROGRESSEND, 100.0)


    pvsCache.processed = True


    # Destroy collision data if it was generated by the pvs
    if rpPVSGlobals.collis and callback and not collData:
        RpCollisionWorldDestroyData(wpWorld)

    RWRETURN(wpWorld)

#
# \ingroup rppvs
# \ref RpPVSConstructSector
# is used to create Potential Visibility Set, PVS, for the given world sector. The
# PVS is created by taking samples within the world sector to build a
# visibility map.  This map indicates which other world sectors are
# visible from within its boundary.
#
# \note If this function is called more than once, the world should have
# collision data. This is for reasons of efficiency.
#
# The include file rppvs.h and the library file rppvs.lib are
# required to use this function. The library file rpworld.lib is also
# required.
#
# \param wpWorld  A pointer to an RpWorld with PVS.
# \param spSector  A pointer to an RpWorldSector with PVS.
# \param callback  A pointer to the \ref RpPVSCallBack function for sampling a world sector.
# \param pData  A pointer to private data for the callback.
#
# \return RpWorld if successful or NULL if there is an error.
#
# \see RpPVSSetWorldSectorVisibility
# \see RpPVSGeneric
# \see RpPVSSamplePOV
RpWorld*
def RpPVSConstructSector(wpWorld, spSector, callback, pData):
    pvsCache = PVSCACHEFROMWORLD(wpWorld)
    bundlecb: "_RpPVSCallBack" = None
    recipplone: "RwInt32" = None
    collData = False

    RWAPIFUNCTION(RWSTRING("RpPVSConstructSector"))
    RWASSERT(wpWorld)

    bundlecb.callback = callback
    bundlecb.data = pData

    pvsCache.NumWorldSectors = 0
    rpPVSGlobals.InSector = -1

    # Clear the progress count.
    rpPVSGlobals.progress_count = 0


    rpPVSGlobals.World = wpWorld
    if pData != None:
        rpPVSGlobals.gran = *(pData)
    recipplone = RwInt32FromRealMacro((1.0 / rpPVSGlobals.gran) + 1.0 + rpPVSSMALL)
    pvsCache.viscount = recipplone * recipplone * recipplone
    pvsCache.nextID = 0


    PVSInitializeSectors()

    # assign space and clear down for a vismap for each sector
    RpWorldForAllWorldSectors(wpWorld, PVSAlloc, None)


    if rpPVSGlobals.collis and callback:
        # Any collision data? There should be. Build them if none
        collData = RpCollisionWorldQueryData(wpWorld)
        if collData == False:
            RWMESSAGE((RWSTRING("The world should have collision data to be efficient!")))
            RpCollisionWorldBuildData(wpWorld, None)


    if not pvsCache.formatted and callback!=None:
        PVSInitialize(); /* Put the data into PVS useable form,
    (if we're gonna do sampling) */

    if callback:
        # so we can pass a single pointer
        bundlecb.callback = callback
        bundlecb.data = pData

        # determine visibility
        if pvsCache.progressCallBack:
            pvsCache.progressCallBack(rpPVSPROGRESSSTART, 0.0)
        PVSDispatch(spSector, bundlecb)

        if pvsCache.progressCallBack:
            pvsCache.progressCallBack(rpPVSPROGRESSEND, 100.0)


    pvsCache.processed = True

    # Destroy collision data if it was generated by the pvs
    if rpPVSGlobals.collis and callback and not collData:
        RpCollisionWorldDestroyData(wpWorld)

    RWRETURN(wpWorld)


#
# \ingroup rppvs
# \ref RpPVSSamplePOV
# is used to update the current visibility map with a sample using the given
# position.
#
# It is possible for the PVS to drop sectors incorrectly due to insufficient
# sampling. RpPVSSamplePOV can be used to repair such errors by adding
# extra samples at specific positions.
#
# This functions assumes PVS data is already present in a world.
#
# \note If this function is called more than once, the world should have
# collision data. This is for reasons of efficiency.
#
# The include file rppvs.h and the library file rppvs.lib are
# required to use this function. The library file rpworld.lib is also
# required.
#
# \param pos  A pointer to a RwV3d which specifies the current viewing position.
# \param colltest If TRUE, it only uses the viewpoint if it is inside the geometry
# of the sector.  NB: This temporaily overrides the parameters set by
# \ref RpPVSSetCollisionDetection
#
# \return TRUE if successful or FALSE if the sample point was rejected.
#
# \see RpPVSSetWorldSectorVisibility
# \see RpPVSSamplePOV
# \see RpPVSGeneric
# \see RpPVSConstruct
RwBool
def RpPVSSamplePOV(pos, colltest):
    RpPVSCache *pvsCache =
    PVSCACHEFROMWORLD(rpPVSGlobals.World)
    isSphere: "RpIntersection" = None
    hitcount: "RwInt32" = None
    collData = False

    RWAPIFUNCTION(RWSTRING("RpPVSSamplePOV"))

    if colltest:
        # Any collision data? There should be. Build them if none
        collData = RpCollisionWorldQueryData(rpPVSGlobals.World)
        if collData == False:
            RWMESSAGE((RWSTRING("The world should have collision data to be efficient!")))
            RpCollisionWorldBuildData(rpPVSGlobals.World, None)

    if not pvsCache.formatted:
        PVSInitialize()

    RpPVSSetViewPosition(rpPVSGlobals.World, pos)
    if colltest:
        isSphere.type = rpINTERSECTSPHERE
        isSphere.t.sphere.center = *pos
        isSphere.t.sphere.radius = 0.1

        hitcount = False
        RpCollisionWorldForAllIntersections(rpPVSGlobals.World, isSphere, PVSSphereCollision, hitcount)

        isSphere.t.sphere.radius = rpPVSMAX(rpPVSGlobals.CurrPVS.diagonal / 100.0, rpPVSGlobals.diagonal / 10000.0)

        if not hitcount:
            # if point is not on the infinite (w/ tolerance) face of any poly
            if inouttest(pos, isSphere.t.sphere.radius):
                # set curr sector
                PVSCreateViewPointPVS(pos, rpPVSGlobals.CurrPVS)
            else:
                # Destroy collision data if it was generated by the pvs
                if colltest and not collData:
                    RpCollisionWorldDestroyData(rpPVSGlobals.World)

                RWRETURN(False)
    else:
        # set curr sector
        PVSCreateViewPointPVS(pos, rpPVSGlobals.CurrPVS)

    # Destroy collision data if it was generated by the pvs
    if colltest and not collData:
        RpCollisionWorldDestroyData(rpPVSGlobals.World)

    RWRETURN(True)


static RpWorldSector *
def PVSnull(sect, __RWUNUSED__):
    PVS = PVSFROMWORLDSECTOR(sect)

    RWFUNCTION(RWSTRING("PVSnull"))

    RwFree(PVS.vismap)
    PVS.vismap = None
    PVS.vismaplength=0
    PVS.sampleKey = 0
    PVS.sectorID = -1

    RWRETURN(sect)

#
# \ingroup rppvs
# \ref RpPVSDestroy
# is used to destroy the PVS for the given world.
#
# The include file rppvs.h and the library file rppvs.lib are
# required to use this function. The library file rpworld.lib is also
# required.
#
# \param wpWorld  A pointer to a RpWorld containing the PVS data.
#
# \return RpWorld if sucessful, NULL otherwise.
#
# \see RpPVSAtomicVisible
# \see RpPVSGetProgressCallBack
# \see RpPVSHook
# \see RpPVSPluginAttach
# \see RpPVSQuery
# \see RpPVSSetProgressCallBack
# \see RpPVSSetViewPosition
# \see RpPVSStatisticsGet
# \see RpPVSUnhook
# \see RpPVSWorldSectorVisible
RpWorld *
def RpPVSDestroy(wpWorld):
    pvsCache: "RpPVSCache" = None

    RWAPIFUNCTION(RWSTRING("RpPVSDestroy"))

    RpPVSUnhook(wpWorld)

    pvsCache = PVSCACHEFROMWORLD(wpWorld)

    PVSDeinitialize(wpWorld)

    if pvsCache.processed:
        RpWorldForAllWorldSectors(wpWorld, PVSnull, None)
        pvsCache.processed = False
    rpPVSGlobals.World = None

    RWRETURN(wpWorld)

static void *
def PVSWorldConstructor(wpWorld, __RWUNUSED__, __RWUNUSED__):
    pvsCache = PVSCACHEFROMWORLD(wpWorld)

    RWFUNCTION(RWSTRING("PVSWorldConstructor"))

    # pipeline hooking
    pvsCache.hooked = False
    # used during vismap allocation
    pvsCache.nextID = 0

    pvsCache.progressCallBack = None

    pvsCache.ptotal = 0
    pvsCache.paccept = 0

    pvsCache.formatted = False
    pvsCache.processed = False

    pvsCache.viscount = 0
    pvsCache.polygons = None

    pvsCache.renderCallBack =
    None

    rpPVSGlobals.World = wpWorld
    rpPVSGlobals.collis = True
    rpPVSGlobals.bfc = True

    rpPVSGlobals.InSector = -1

    PVSInitializeSectors()

    RWRETURN(wpWorld)

static void *
def PVSWorldDestructor(wpWorld, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("PVSWorldDestructor"))

    RpPVSUnhook(wpWorld)

    PVSDeinitialize(wpWorld)

    rpPVSGlobals.World = None

    RWRETURN(wpWorld)

static void *
def PVSSectorConstructor(sector, __RWUNUSED__, __RWUNUSED__):
    pvsCur = PVSFROMWORLDSECTOR(sector)

    RWFUNCTION(RWSTRING("PVSSectorConstructor"))

    pvsCur.sectorID = ~0
    pvsCur.sectailpoly = None
    pvsCur.potential = rpPVSSPLIT
    pvsCur.sampleKey = 0
    pvsCur.vismap = None
    pvsCur.vismaplength = 0
    pvsCur.numpols = 0

    RWRETURN(sector)

static void *
def PVSSectorDestructor(sector, __RWUNUSED__, __RWUNUSED__):
    pvsCur = PVSFROMWORLDSECTOR(sector)

    RWFUNCTION(RWSTRING("PVSSectorDestructor"))

    pvsCur.sectorID = ~0
    pvsCur.sampleKey = 0

    if pvsCur.vismap != None:
        RwFree(pvsCur.vismap)
        pvsCur.vismap = None
    RWRETURN(sector)

#
# \ingroup rppvs
# \ref RpPVSHook is used to enable rendering of the specified world
# using the world's PVS data.  Typically used prior to a frame render
# (and followed afterwards by \ref RpPVSUnhook) but may be permanently
# enabled if PVS rendering is always required.  If \ref RpPVSHook is not used
# all world sectors in the current camera's view frustum are rendered.
#
# Note that this function overrides the world sector render callback
# which is only returned to its original form when \ref RpPVSUnhook is
# called.
#
# The PVS plugin must be attached before using this function.
#
# The include file rppvs.h and the library file rppvs.lib are required
# to use this function. The library file rpworld.lib is also required.
#
# \param wpWorld  A pointer to a RpWorld with PVS data.
#
# \return RpWorld if sucessful, NULL otherwise.
#
# \see RpPVSAtomicVisible
# \see RpPVSDestroy
# \see RpPVSGetProgressCallBack
# \see RpPVSPluginAttach
# \see RpPVSQuery
# \see RpPVSSetProgressCallBack
# \see RpPVSSetViewPosition
# \see RpPVSStatisticsGet
# \see RpPVSUnhook
# \see RpPVSWorldSectorVisible
RpWorld *
def RpPVSHook(wpWorld):
    pvsCache = PVSCACHEFROMWORLD(wpWorld)

    RWAPIFUNCTION(RWSTRING("RpPVSHook"))
    RWASSERT(wpWorld)

    if pvsCache.processed:
        if not pvsCache.hooked:
            pvsCache.hooked = True

            RWASSERT(pvsCache.renderCallBack == None)

            # Swap the render callback.
            pvsCache.renderCallBack =
            RpWorldGetSectorRenderCallBack(wpWorld)

            RpWorldSetSectorRenderCallBack(wpWorld, PVSWorldSectorRenderCallBack)

    RWRETURN(wpWorld)

#
# \ingroup rppvs
# \ref RpPVSUnhook is used to disable rendering of the
# specified world using the world's PVS data.  Typically used just after
# to a frame render (which followed a call to \ref RpPVSHook) but may be
# permanently disabled if PVS rendering is not required.
#
# Note that the function \ref RpPVSHook overrides the world sector
# render callback which is only returned to its original form when
# RpPVSUnhook is called.  The PVS plugin must be attached before using
# this function.
#
# The include file rppvs.h and the library file rppvs.lib are required
# to use this function. The library file rpworld.lib is also required.
#
# \param wpWorld  A pointer to a RpWorld containing PVS data.
#
# \return RpWorld if sucessful, NULL otherwise.
#
# \see RpPVSAtomicVisible
# \see RpPVSDestroy
# \see RpPVSGetProgressCallBack
# \see RpPVSHook
# \see RpPVSPluginAttach
# \see RpPVSQuery
# \see RpPVSSetProgressCallBack
# \see RpPVSSetViewPosition
# \see RpPVSStatisticsGet
# \see RpPVSWorldSectorVisible
RpWorld *
def RpPVSUnhook(wpWorld):
    pvsCache = PVSCACHEFROMWORLD(wpWorld)

    RWAPIFUNCTION(RWSTRING("RpPVSUnhook"))
    RWASSERT(wpWorld)

    if pvsCache.hooked:
        pvsCache.hooked = False

        # Check that the current render call is the PVS one.
        RWASSERT(PVSWorldSectorRenderCallBack == RpWorldGetSectorRenderCallBack(wpWorld))

        # Swap the render callback.
        RpWorldSetSectorRenderCallBack(wpWorld, pvsCache.renderCallBack)

        pvsCache.renderCallBack =
        None

    RWRETURN(wpWorld)

#
# \ingroup rppvs
# \ref RpPVSGetProgressCallBack is used to retrieve PVS creation
# progress callback function of the specified world.  The callback is
# called from \ref RpPVSGeneric every time it has processed a single
# world sector, enabling an application to monitor how the generation of
# PVS data is progressing and, possibly, to provide feedback to the
# user.
#
# \param wpWorld  A pointer to a RpWorld.
#
# \return The \ref RpPVSProgressCallBack function if sucessful, NULL otherwise.
#
# \see RpPVSAtomicVisible
# \see RpPVSDestroy
# \see RpPVSHook
# \see RpPVSPluginAttach
# \see RpPVSQuery
# \see RpPVSSetProgressCallBack
# \see RpPVSSetViewPosition
# \see RpPVSStatisticsGet
# \see RpPVSUnhook
# \see RpPVSWorldSectorVisible
RpPVSProgressCallBack
def RpPVSGetProgressCallBack(wpWorld):
    pvsCache = PVSCACHEFROMWORLD(wpWorld)

    RWAPIFUNCTION(RWSTRING("RpPVSGetProgressCallBack"))
    RWASSERT(wpWorld)

    if wpWorld:
        RWRETURN(pvsCache.progressCallBack)

        RWERROR((E_RW_NULLP))
        RWRETURN(None)

    RWERROR((E_RW_NULLP))
    RWRETURN(None)

#
# \ingroup rppvs
# \ref RpPVSSetProgressCallBack is used to define a PVS creation
# progress callback function for the specified world.  The callback is
# called from \ref RpPVSGeneric every time it has processed a single
# world sector, enabling an application to monitor how the generation of
# PVS data is progressing and, possibly, to provide feedback to the
# user.
#
# \param wpWorld  A pointer to a RpWorld.
# \param callback  A pointer to the \ref RpPVSProgressCallBack function.
#
# \return RpWorld if sucessful, NULL otherwise.
#
# \see RpPVSAtomicVisible
# \see RpPVSDestroy
# \see RpPVSGetProgressCallBack
# \see RpPVSHook
# \see RpPVSPluginAttach
# \see RpPVSQuery
# \see RpPVSSetViewPosition
# \see RpPVSStatisticsGet
# \see RpPVSUnhook
# \see RpPVSWorldSectorVisible
RpWorld *
def RpPVSSetProgressCallBack(wpWorld, callback):
    pvsCache = PVSCACHEFROMWORLD(wpWorld)

    RWAPIFUNCTION(RWSTRING("RpPVSSetProgressCallBack"))
    RWASSERT(wpWorld)

    if wpWorld:
        if pvsCache:
            pvsCache.progressCallBack = callback
            RWRETURN(wpWorld)

        RWERROR((E_RW_NULLP))
        RWRETURN(None)

    RWERROR((E_RW_NULLP))
    RWRETURN(None)

# Serialization for the sectors...
RwInt32: "static" = None
def PVSSectorGetChunkSize(spSect, __RWUNUSED__, __RWUNUSED__):
    len: "RwInt32" = None
    pvsCur = PVSFROMCONSTWORLDSECTOR(spSect)

    RWFUNCTION(RWSTRING("PVSSectorGetChunkSize"))

    if pvsCur.sectorID==-1:
        len = 0
    else:
        len = (len(pvsCur.sectorID) + len(pvsCur.vismaplength) + len(pvsCur.sampleKey) + pvsCur.vismaplength * len(RpPVSVisMap)); /* the vismap */

    RWRETURN(len)


static RwStream *
def PVSSectorWriteChunk(s, __RWUNUSED__, spSect, __RWUNUSED__, __RWUNUSED__):
    pvsCur = PVSFROMCONSTWORLDSECTOR(spSect)

    RWFUNCTION(RWSTRING("PVSSectorWriteChunk"))
    # sector's data....

    RwStreamWriteInt32(s, pvsCur.sectorID, len(pvsCur.sectorID))

    RwStreamWriteInt32(s, pvsCur.vismaplength, len(pvsCur.vismaplength))

    RwStreamWriteInt32(s, pvsCur.sampleKey, len(pvsCur.sampleKey))

    # and the vismap....
    if pvsCur.vismaplength != 0:
        RwStreamWrite(s, pvsCur.vismap, pvsCur.vismaplength * len(RpPVSVisMap))

    RWRETURN(s)

static RwStream *
def PVSSectorReadChunk(s, __RWUNUSED__, spSect, __RWUNUSED__, __RWUNUSED__):
    pvsCur = PVSFROMWORLDSECTOR(spSect)

    RWFUNCTION(RWSTRING("PVSSectorReadChunk"))

    # sector's data....
    RwStreamReadInt32(s, pvsCur.sectorID, len(pvsCur.sectorID))
    RwStreamReadInt32(s, pvsCur.vismaplength, len(pvsCur.vismaplength))
    RwStreamReadInt32(s, pvsCur.sampleKey, len(pvsCur.sampleKey))

    # allocate space
    if pvsCur.vismaplength != 0:
        pvsCur.vismap = (RpPVSVisMap *)
    RwMalloc(pvsCur.vismaplength * len(RpPVSVisMap), rwID_GPVSPLUGIN | rwMEMHINTDUR_EVENT)

    # read the vismap...
    if pvsCur.vismaplength != 0:
        RwStreamRead(s, pvsCur.vismap, pvsCur.vismaplength * len(RpPVSVisMap))

    RWRETURN(s)

# Serialization for the world/cache ...
RwInt32: "static" = None
def PVSWorldGetChunkSize(wpWorld, __RWUNUSED__, __RWUNUSED__):
    pvsCache = PVSCACHEFROMCONSTWORLD(wpWorld)

    RWFUNCTION(RWSTRING("PVSWorldGetChunkSize"))

    if not pvsCache.processed:
        RWRETURN(0)
    RWRETURN(len(pvsCache.processed) + len(pvsCache.hooked))

static RwStream *
def PVSWorldWriteChunk(s, __RWUNUSED__, wpWorld, __RWUNUSED__, __RWUNUSED__):
    pvsCache = PVSCACHEFROMCONSTWORLD(wpWorld)

    RWFUNCTION(RWSTRING("PVSWorldWriteChunk"))

    # set current world
    rpPVSGlobals.World = wpWorld

    RwStreamWriteInt32(s, pvsCache.processed, len(pvsCache.processed))
    RwStreamWriteInt32(s, pvsCache.hooked, len(pvsCache.hooked))

    RWRETURN(s)

static RwStream *
def PVSWorldReadChunk(s, __RWUNUSED__, wpWorld, __RWUNUSED__, __RWUNUSED__):
    pvsCache = PVSCACHEFROMWORLD(wpWorld)

    RWFUNCTION(RWSTRING("PVSWorldReadChunk"))

    RwStreamReadInt32(s, pvsCache.processed, len(pvsCache.processed))
    RwStreamReadInt32(s, pvsCache.hooked, len(pvsCache.hooked))
    pvsCache.hooked = False

    rpPVSGlobals.World = wpWorld
    rpPVSGlobals.bfc = True


    PVSInitializeSectors()

    RWRETURN(s)

#
# \ingroup rppvs
# \ref RpPVSPluginAttach is used to attach the PVS
# plugin to the RenderWare system to enable the building and use of
# potentially visible sets.  The PVS plugin must be attached between
# initializing the system with \ref RwEngineInit and opening it with
# \ref RwEngineOpen.
#
# \note The PVS plugin requires the world plugin to be attached.
#
# The include file rppvs.h is also required and must be included by an
# application wishing to use PVS.  Note also that when linking the PVS
# plugin library, rppvs.lib, into an application, make sure the
# following RenderWare library is made available to the linker:
# rtray.lib.
#
# \return TRUE if successful or FALSE if there is an error
#
# \see RpPVSAtomicVisible
# \see RpPVSDestroy
# \see RpPVSGetProgressCallBack
# \see RpPVSHook
# \see RpPVSQuery
# \see RpPVSSetProgressCallBack
# \see RpPVSSetViewPosition
# \see RpPVSStatisticsGet
# \see RpPVSUnhook
# \see RpPVSWorldSectorVisible
# \see RpWorldPluginAttach
# \see RwEngineInit
# \see RwEngineOpen
# \see RwEngineStart
RwBool
def RpPVSPluginAttach():
    # Note the plugin id is should be rwID_GPVSPLUGIN to avoid
    # problems with the retired PVS plugin

    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpPVSPluginAttach"))

    rpPVSGlobals.World = None

    rpPVSGlobals.worldOffset =
    RpWorldRegisterPlugin(len(RpPVSCache), rwID_GPVSPLUGIN, PVSWorldConstructor, PVSWorldDestructor, None)
    if rpPVSGlobals.worldOffset < 0:
        RWRETURN(False)

    offset =
    RpWorldRegisterPluginStream(rwID_GPVSPLUGIN, PVSWorldReadChunk, PVSWorldWriteChunk, PVSWorldGetChunkSize)

    if offset < 0:
        RWRETURN(False)

    rpPVSGlobals.sectorOffset =
    RpWorldSectorRegisterPlugin(len(RpPVS), rwID_GPVSPLUGIN, PVSSectorConstructor, PVSSectorDestructor, None)
    if rpPVSGlobals.sectorOffset < 0:
        RWRETURN(False)

    offset =
    RpWorldSectorRegisterPluginStream(rwID_GPVSPLUGIN, PVSSectorReadChunk, PVSSectorWriteChunk, PVSSectorGetChunkSize)

    if offset < 0:
        RWRETURN(False)

    RWRETURN(True)

#
# \ingroup rppvs
# \ref RpPVSQuery is used to determine whether the specified world
# contains PVS data, that is, if it has already been processed using
# \ref RpPVSConstruct.
#
# The PVS plugin must be attached before using this function.
#
# The include file rppvs.h and the library file rppvs.lib are
# required to use this function. The library file rpworld.lib is also
# required.
#
# \param wpWorld  A pointer to a RpWorld to be queried.
#
# \return TRUE if PVS data is present, FALSE otherwise.
#
# \see RpPVSAtomicVisible
# \see RpPVSDestroy
# \see RpPVSGetProgressCallBack
# \see RpPVSHook
# \see RpPVSPluginAttach
# \see RpPVSSetProgressCallBack
# \see RpPVSSetViewPosition
# \see RpPVSStatisticsGet
# \see RpPVSUnhook
# \see RpPVSWorldSectorVisible
RwBool
def RpPVSQuery(wpWorld):
    pvsCache = PVSCACHEFROMWORLD(wpWorld)

    RWAPIFUNCTION(RWSTRING("RpPVSQuery"))

    rpPVSGlobals.World = wpWorld
    RWRETURN(pvsCache.processed)

static RpWorldSector *
def PVSSectorVis(sector, data):
    isvisible = data

    RWFUNCTION(RWSTRING("PVSSectorVis"))

    if RpPVSWorldSectorVisible(sector):
        (*isvisible) = True
        RWRETURN(None); /* force break in iterator, now we know */

    RWRETURN(sector)

#
# \ingroup rppvs
# \ref RpPVSAtomicVisible
# is used to determine if the atomic is visible from the current visibility
# map.
#
# The include file rppvs.h and the library file rppvs.lib are
# required to use this function. The library file rpworld.lib is also
# required.
#
# \param atom  A pointer to a RpAtomic.
#
# \return TRUE if visible, FALSE otherwise.
#
# \see RpPVSDestroy
# \see RpPVSGetProgressCallBack
# \see RpPVSHook
# \see RpPVSPluginAttach
# \see RpPVSQuery
# \see RpPVSSetProgressCallBack
# \see RpPVSSetViewPosition
# \see RpPVSStatisticsGet
# \see RpPVSUnhook
# \see RpPVSWorldSectorVisible
RwBool
def RpPVSAtomicVisible(atom):
    isvisible: "RwBool" = None

    RWAPIFUNCTION(RWSTRING("RpPVSAtomicVisible"))

    isvisible = False
    RpAtomicForAllWorldSectors(atom, PVSSectorVis, isvisible)

    RWRETURN(isvisible)

#
# \ingroup rppvs
# \ref RpPVSStatisticsGet is used to retrieve statistics relating to the
# rendering perfomance of the PVS data in the specified world.  The figures
# obtained from this function are:
# (a) the total number of triangles that would have been rendered if PVS data
# was not used, and
# (b) the total number of triangles that have been rendered using the PVS data.
# Typically used immediately after a frame render.
#
# The PVS plugin must be attached before using this function.
#
# \param wpWorld  A pointer to a RpWorld with PVS data.
# \param ptotal  A pointer to a RwInt32 to return number of polygons before PVS culling.
# \param paccept  A pointer to a RwInt32 to return number of polygons after PVS culling.
#
# \return RpWorld if sucessful, NULL otherwise.
#
# \see RpPVSAtomicVisible
# \see RpPVSDestroy
# \see RpPVSGetProgressCallBack
# \see RpPVSHook
# \see RpPVSPluginAttach
# \see RpPVSQuery
# \see RpPVSSetProgressCallBack
# \see RpPVSSetViewPosition
# \see RpPVSUnhook
# \see RpPVSWorldSectorVisible
RpWorld *
def RpPVSStatisticsGet(wpWorld, ptotal, paccept):
    pvsCache = PVSCACHEFROMWORLD(wpWorld)

    RWAPIFUNCTION(RWSTRING("RpPVSStatisticsGet"))

    RWASSERT(wpWorld)
    RWASSERT(ptotal)
    RWASSERT(paccept)

    rpPVSGlobals.World = wpWorld

    # read tally..
    *ptotal = pvsCache.ptotal
    *paccept = pvsCache.paccept

    # and zero them
    pvsCache.ptotal = 0
    pvsCache.paccept = 0

    RWRETURN(wpWorld)

#
# local defines

NUMCLUSTERSOFINTEREST = 1
NUMOUTPUTS = 1

MESSAGE = lambda _string: None
def RwDebugSendMessage(rwDEBUGMESSAGE, arg1, _string):

    #
    # local (static) prototypes
    RwInt32: "static" = None
def PVSWorldSectorNodeFn(__RWUNUSED__, params):
    visible: "RwBool" = None
    pvsCache: "RpPVSCache" = None
    pvs: "RpPVS" = None
    worldSector: "RpWorldSector" = None
    world: "RpWorld" = None

    RWFUNCTION(RWSTRING("PVSWorldSectorNodeFn"))

    RWASSERT(None != self)

    worldSector = RxPipelineNodeParamGetData(params)
    RWASSERT(None != worldSector)

    world = rpPVSGlobals.World

    pvs = PVSFROMWORLDSECTOR(worldSector)
    RWASSERT(None != pvs)
    pvsCache = PVSCACHEFROMWORLD(world)
    RWASSERT(None != pvsCache)

    # Don't reject empty sectors since they may contain visible atomics.

    visible = True

    if (worldSector.numTriangles > 0) and (None != pvs.vismap):
        sectorID = pvs.sectorID

        pvsCache.ptotal += worldSector.numTriangles

        if PVSVISMAPGETSECTOR(pvs.vismap, sectorID):
            visible = True
        else:
            visible = False

    if visible:
        pvsCache.paccept += worldSector.numTriangles

        # Make the rest of the pipe execute
        RxPacketDispatch(None, 0, self)

    # If we're not visible, we didn't dispatch, so the pipe will unwind
    # (without error) without going beyond this point
    RWRETURN(True)

#
# \ingroup rppvs
# \ref RxNodeDefinitionGetPVSWorldSectorCSL
# returns a pointer to a node implementing PVS culling in custom world
# sector object pipelines.
#
# This nodes prevents world sectors from being rendered if they are
# culled by the PVS visilibility map.
#
# This node should be inserted at the beginning of a world sector object
# pipeline. It must come before any nodes which create or expect packets
# (e.g an instancing node), as it does not itself create or use them.
# If a world sector is visible, execution continues to the next node in
# the pipeline, otherwise the pipeline is terminated.
#
# The node has one output and no clusters of interest.
#
# \return pointer to a node for PVS culling in custom world sector
# pipelines on success, NULL otherwise
#
RxNodeDefinition *
def RxNodeDefinitionGetPVSWorldSectorCSL():
    _PVSData_csl = RWSTRING("PVSData.csl")

    clusterPVSData = [ _PVSData_csl,
    0,
    0,
    None

# TODO: can you not have nodes without any clusters of interest?
# This cluster is entirely useless...
gPVSNodeClusters = [  # initializer list, now a list
    ,
    ]

gPVSNodeReqs = [  # initializer list, now a list
    rxCLREQ_DONTWANT,
    ]

gPVSNodeValid = [  # initializer list, now a list
    rxCLVALID_VALID,
    ]

_Output = RWSTRING("Output")

gPVSNodeOutputs = [  # initializer list, now a list
    ,
    ]

static RwChar _PVSWorldSector_csl[] =
def RWSTRING(csl): ...

nodePVSWorldSectorCSL = [ /* */
_PVSWorldSector_csl, /* Name */
{ /* nodemethods */
PVSWorldSectorNodeFn, /* +nodebody -= 1 */
None,
None,
None,
None,
None,
None},
{ /* Io */
NUMCLUSTERSOFINTEREST, /* +NumClustersOfInterest -= 1 */
gPVSNodeClusters, /* +ClustersOfInterest -= 1 */
gPVSNodeReqs, /* +InputRequirements -= 1 */
NUMOUTPUTS, /* +NumOutputs -= 1 */
gPVSNodeOutputs /* +Outputs -= 1 */
,
0,
False,
0

result = &nodePVSWorldSectorCSL

def RWAPIFUNCTION(RxNodeDefinitionGetPVSWorldSectorCSL): ...

# RWMESSAGE((RWSTRING("Pipeline II node")));

def RWRETURN(result): ...
