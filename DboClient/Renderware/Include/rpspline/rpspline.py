# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpspline/rpspline.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpspline/rpspline.c` (1989 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Functionality for Splines
#
# Copyright (c) Criterion Software Limited

#
# \ingroup rpspline
# \page rpsplineoverview RpSpline Plugin Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rpworld.h, rpspline.h
# \li \b Libraries: rwcore, rpworld, rpspline
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach, \ref RpSplinePluginAttach
#
# \subsection splineoverview Overview
# The RpSpline plugin provides a number of useful API extensions to support
# the use and manipulation of interpolating cubic uniform B-Spline curves.
#
# Functions provided allow you to create splines and store them in RpSpline
# datatypes.
# These splines can then be used within your application.
# Supporting functions include the ability to adjust the control points,
# find a location along a spline and generate Frenet matrices.
#
# For more background on cubic uniform B-Splines, see the page 90 of the book:
# "Advanced Animation and Rendering Techniques",
# Watt and Watt,
# Addison Wesley,
# ISBN 0-201-54412-1.
# http://www.awlonline.com/productpage/?ISBN=0201544121

#
# *
# Module  :    rpspline.c                                                 *
# *
# Purpose :    Spline operations                                          *
# *

#
# Synopsis:             Spline Support For 3d library

#
# Includes

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

# Include this files header

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rpspline import *  # noqa: F403 (it is fine)

#
# Local Types

#
# Binary Representation

_rpSpline = struct _rpSpline
@dataclass  # was a struct
class _rpSpline:
    self.name = [None] * rpSPLINENAMELENGTH  # was RwChar[rpSPLINENAMELENGTH]
    self.numVertices: "RwInt32" = None
    self.splineType: "RwInt32" = None

#
# Local (Static) Prototypes

#
# Local Defines

# #ifndef min  (preprocessor? i barely know her)
min = lambda a, b: (((a) < (b)) ? (a) : (b))
# #endif /* min */

splSIGNIFICANTPOINTS = (10) /* Number of points considered */
splWEIGHTRES = (256) /* Resolution in the weightings */

splLINEARINTERPOLATE = lambda start,weight,stop: None
((((start)) + ( (((weight)) * ( (((stop)) - ( (start))))))))

#
# Globals (across program)

#
# Local (static) Globals

# #if (defined(RWDEBUG))
rpSplineStackDepth = 0
# #endif /* (defined(RWDEBUG)) */

splineModule: "RwModuleInfo" = None

# These are all lookup tables common to all instances of RenderWare
rpGBsplinePosition0 = None
rpGBsplinePosition1 = None
rpGBsplinePosition2 = None
rpGBsplinePosition3 = None

rpGBsplineVelocity0 = None
rpGBsplineVelocity1 = None
rpGBsplineVelocity2 = None
rpGBsplineVelocity3 = None

rpGBsplineAcceleration0 = None
rpGBsplineAcceleration1 = None
rpGBsplineAcceleration2 = None
rpGBsplineAcceleration3 = None

rapGTable = [None] * splSIGNIFICANTPOINTS + 1  # was RwReal[splSIGNIFICANTPOINTS + 1]

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Scaling vectors
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

addScaledVector = lambda dest, srce, scale: None
MACRO_START \
{ \
(dest).x += (srce).x * (scale); \
(dest).y += (srce).y * (scale); \
(dest).z += (srce).z * (scale); \
\
MACRO_STOP

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Setting up the spline library
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# _splSetBSpline
#
# Set up the basis for the B-splines.
# Done only once from RpSplineOpen(). Uses floating point for range.
#
# On entry : void
# On exit  : RwBool      TRUE if successful
RwBool: "static" = None
_splSetBspline(void)
    RwReal rT, rSample
    nI: "RwInt32" = None

    RWFUNCTION(RWSTRING("_splSetBspline"))

    rpGBsplinePosition0 = (RwReal *)
    RwMalloc(len(RwReal) * 12 * (splWEIGHTRES + 1), rwID_SPLINEPLUGIN | rwMEMHINTDUR_GLOBAL)
    if rpGBsplinePosition0:
        rpGBsplinePosition1 = rpGBsplinePosition0[splWEIGHTRES + 1]
        rpGBsplinePosition2 = rpGBsplinePosition1[splWEIGHTRES + 1]
        rpGBsplinePosition3 = rpGBsplinePosition2[splWEIGHTRES + 1]

        rpGBsplineVelocity0 = rpGBsplinePosition3[splWEIGHTRES + 1]
        rpGBsplineVelocity1 = rpGBsplineVelocity0[splWEIGHTRES + 1]
        rpGBsplineVelocity2 = rpGBsplineVelocity1[splWEIGHTRES + 1]
        rpGBsplineVelocity3 = rpGBsplineVelocity2[splWEIGHTRES + 1]

        rpGBsplineAcceleration0 =
        &rpGBsplineVelocity3[splWEIGHTRES + 1]
        rpGBsplineAcceleration1 =
        &rpGBsplineAcceleration0[splWEIGHTRES + 1]
        rpGBsplineAcceleration2 =
        &rpGBsplineAcceleration1[splWEIGHTRES + 1]
        rpGBsplineAcceleration3 =
        &rpGBsplineAcceleration2[splWEIGHTRES + 1]

        for nI in range(0, splWEIGHTRES + 1):
            rT = (nI / splWEIGHTRES)

            #
            # splWEIGHTRES samples from Uniform B-Spline basis cubics
            # evalulated with Horner's rule.
            #
            # Reference: "Advanced Animation and Rendering Techniques" p90
            # Watt and Watt
            # Adison Wesley
            # ISBN 0-201-54412-1
            #
            # B-spline has local Matrix formulation:
            # T
            # Q_i(u) = U M P
            # where
            #
            # U = [u^3, u^2, u, 1]
            #
            # M = [ [ -1, 3,  -3, 1 ]
            # [ 3, -6,  3,  0 ]
            # [ -3, 0,  3,  0 ]
            # [ 1,  4,  1,  0 ] ] * 1/6
            #
            # P = [p_i, p_(i + 1), p_(i + 2), p_(i + 3)]
            #

            rSample = (RwReal)
            ((((1.0 * rT + 0.0) * rT + 0.0) * rT + 0.0) / 6.0)
            rpGBsplinePosition0[nI] = rSample

            rSample = (RwReal)
            ((((-3.0 * rT + 3.0) * rT + 3.0) * rT + 1.0) / 6.0)
            rpGBsplinePosition1[nI] = rSample

            rSample = (RwReal)
            ((((3.0 * rT - 6.0) * rT + 0.0) * rT + 4.0) / 6.0)
            rpGBsplinePosition2[nI] = rSample

            rSample = (RwReal)
            ((((-1.0 * rT + 3.0) * rT - 3.0) * rT + 1.0) / 6.0)
            rpGBsplinePosition3[nI] = rSample

            # N.b.
            # Velocity Matrix is
            # [ [ 0,  0,  0,  0 ]
            # [ -1, 3,  -3, 1 ]
            # [ 2,  -4, 2,  0 ]
            # [ -1, 0,  1,  0 ] ] * 1/2

            rSample =
            (((1.0 * rT + 0.0) * rT + 0.0) / 2.0)
            rpGBsplineVelocity0[nI] = rSample

            rSample =
            (((-3.0 * rT + 2.0) * rT + 1.0) / 2.0)
            rpGBsplineVelocity1[nI] = rSample

            rSample =
            (((3.0 * rT + -4.0) * rT + 0.0) / 2.0)
            rpGBsplineVelocity2[nI] = rSample

            rSample =
            (((-1.0 * rT + 2.0) * rT - 1.0) / 2.0)
            rpGBsplineVelocity3[nI] = rSample

            # N.b.
            # Acceleration Matrix is
            # [ [  0,  0,  0,  0 ]
            # [  0,  0,  0,  0 ]
            # [ -1,  3, -3,  1 ]
            # [  1, -2,  1,  0 ] ]

            rSample = (1.0 * rT + 0.0)
            rpGBsplineAcceleration0[nI] = rSample

            rSample = (-3.0 * rT + 1.0)
            rpGBsplineAcceleration1[nI] = rSample

            rSample = (3.0 * rT - 2.0)
            rpGBsplineAcceleration2[nI] = rSample

            rSample = (-1.0 * rT + 1.0)
            rpGBsplineAcceleration3[nI] = rSample
    else:
        RWERROR((E_RW_NOMEM, (len(RwReal) * 12 * (splWEIGHTRES + 1))))

    RWRETURN(rpGBsplinePosition0 != None)


#
# _splBuildSeries
#
# Returns an array of specified length, containing a series implicitely
# defined by the rule:
# first, second, 4 * second - first, 4 * third - second, ...
#
# On entry : RwInt32     nFirst
# RwInt32     nSecond
# RwInt32     nLength      length of the required array
#
# On exit  : RwInt32*    the array containing the series
# or NULL if failed
static RwInt32 *
_splBuildSeries(RwInt32 nFirst, RwInt32 nSecond, RwInt32 nLength)
    RwInt32 nI, *npSeries

    RWFUNCTION(RWSTRING("_splBuildSeries"))

    npSeries = RwMalloc(len(RwInt32) * nLength, rwID_SPLINEPLUGIN | rwMEMHINTDUR_EVENT)

    if not npSeries:
        RWERROR((E_RW_NOMEM, (len(RwInt32) * nLength)))
        RWRETURN(None)

    npSeries[0] = nFirst
    npSeries[1] = nSecond

    for nI in range(2, nLength):
        npSeries[nI] = (4 * npSeries[nI - 1]) - npSeries[nI - 2]

    RWRETURN(npSeries)

#
# _splBuildCoefficientMatrix
#
# Build the coefficient matrix for generating phantom spline points
# for an open loop.
# Called only once at startup from _splSetCoefficients.
#
# On entry : RwInt32     nDimension       dimension of the required matrix
# On exit  : RwReal*     the coefficient matrix
static RwReal *
_splBuildCoefficientMatrix(RwInt32 nDimension)
    RwInt32 *npSeries, nDivisor, nMultiplier, nI, nJ
    rpCoefficient: "RwReal" = None

    RWFUNCTION(RWSTRING("_splBuildCoefficientMatrix"))

    rpCoefficient = (RwReal *)
    RwMalloc(len(RwReal) * nDimension * nDimension, rwID_SPLINEPLUGIN | rwMEMHINTDUR_EVENT)

    if not rpCoefficient:
        RWERROR((E_RW_NOMEM, (len(RwReal) * nDimension * nDimension)))
        RWRETURN(None)

    # Starting at co, set to zero, length third parameter
    memset(rpCoefficient, 0, len(RwReal) * (nDimension * nDimension))

    npSeries = _splBuildSeries(1, 4, nDimension - 1)

    if not npSeries:
        RwFree(rpCoefficient)
        rpCoefficient = None
        RWRETURN(None)

    nDivisor = npSeries[nDimension - 2]
    RwFree(npSeries)
    npSeries = None

    npSeries = _splBuildSeries(1, 2, nDimension)
    if not npSeries:
        RwFree(rpCoefficient)
        rpCoefficient = None
        RWRETURN(None)

    while True:  # was: for(nI = nDimension - 2; nI >= 0; nI -= 2)  TODO(snake): figure out what this loop does
        npSeries[nI] = -npSeries[nI]

    if nDimension & 1:
        nMultiplier = 2
    else:
        nMultiplier = -2

    for nI in range(0, nDimension):
        rpCoefficient[nDimension * nI] =
        ((npSeries[nDimension - 1 - nI]) / nDivisor)

        for nJ in range(1, nI + 1):
            rpCoefficient[nDimension * nI + nJ] = (RwReal)
            (((npSeries[nJ] * npSeries[nDimension - 1 - nI] * nMultiplier)) / nDivisor)
    rpCoefficient[nDimension * nDimension - 1] = rpCoefficient[0]

    for nI in range(0, nDimension):
        while True:  # was: for(nJ = nDimension - 1; nJ > nI; --nJ)  TODO(snake): figure out what this loop does
            rpCoefficient[nI * nDimension + nJ]
            =
            rpCoefficient[nDimension * (nDimension - nI) - 1 - nJ]

    RwFree(npSeries)
    npSeries = None
    RWRETURN(rpCoefficient)

#
# _splSetCoefficients
#
# Builds the table of coefficient matrices.
# Called once from RpSplineOpen.
#
# On entry : void
# On exit  : RwBool      TRUE if successful
RwBool: "static" = None
_splSetCoefficients(void)
    RwInt32 nI, nJ

    RWFUNCTION(RWSTRING("_splSetCoefficients"))

    for nI in range(4, splSIGNIFICANTPOINTS + 1):
        # Build the table of coefficient matrices
        if (rapGTable[nI] = _splBuildCoefficientMatrix(nI)) == None:
            # If problem, free those already allocated
            while True:  # was: for(nJ = --nI; nJ >= 4; --nJ)  TODO(snake): figure out what this loop does
                RwFree(rapGTable[nJ])
                rapGTable[nJ] = None
            # And return false
            RWRETURN(False)
    # Success
    RWRETURN(True)

#
# _splCreateSpline
#
# Create a spline from the specified points by generating a set of phantom
# points such that the spline generated from the phantom points passes through
# the original set of points.
#
# On entry : RpSpline    *splSpline          spline struc
# RwV3d       *points           control points
# On exit  : RpSpline*   spline struc, or NULL if unsuccessful
static RpSpline *
_splCreateSpline(RpSpline * splSpline, RwV3d * points)
    RwV3d *vpTemp, /* temporary pointer */
    vAccu
    /* accumulator */
    RwInt32 nSigPoints, /* significant points */
    nNumPoints, /* original number of points */
    nI, nJ, *npSeries, /* series array */
    nDivisor
    /* series divisor */
    rpCoefs: "RwReal" = None
    /* coefficent matrix */
    recipDivisor: "RwReal" = None

    RWFUNCTION(RWSTRING("_splCreateSpline"))

    RWASSERT(splSpline)
    RWASSERT(points)

    nNumPoints = RpSplineGetNumControlPoints(splSpline)

    vpTemp = splSpline.vPts[0]

    match splSpline.nSplineType:
        case rpSPLINETYPEOPENLOOPBSPLINE:
            /* open ended spline */

        # determine no of significant  points
        nSigPoints = min(nNumPoints, splSIGNIFICANTPOINTS)
        rpCoefs = rapGTable[nSigPoints]
        /* build coefficient matrix */

        if not rpCoefs:
            RWERROR((E_RW_NULLP))
            RWRETURN(None)

        for nI in range(0, nNumPoints):
            vAccu.x = ((RwReal) 0)
            vAccu.y = ((RwReal) 0)
            vAccu.z = ((RwReal) 0)

            if nI < nSigPoints / 2:
                # use start of coefficient matrix for first points
                for nJ in range(0, nSigPoints):
                    addScaledVector(vAccu, points[nJ], rpCoefs[nI * nSigPoints + nJ])
            elif nI < nNumPoints - nSigPoints / 2:
                # use middle for mid points
                for nJ in range(0, nSigPoints):
                    addScaledVector(vAccu, points[nI - nSigPoints / 2 + nJ], rpCoefs[nSigPoints * (nSigPoints / 2) + nJ])
            else:
                pass  # TODO(snake): port the rest of this
                # and the end for last points
            if True:  # scoped block (python does not have those, so here is an if)
                for nJ in range(0, nSigPoints):
                    addScaledVector(vAccu, points[nNumPoints - nSigPoints + nJ], rpCoefs[nSigPoints * (nSigPoints - nNumPoints + nI) + nJ])

            vpTemp[nI + 1] = vAccu
        # first & last points are duplicates of the 2nd & 2nd last. This
        # generates tidy ends for most cases

        vpTemp[0] = vpTemp[2]
        vpTemp[nNumPoints + 1] = vpTemp[nNumPoints - 1]

        break

        case rpSPLINETYPECLOSEDLOOPBSPLINE:
            /* closed loop */

        # determine no of significant points
        nSigPoints = min(nNumPoints, splSIGNIFICANTPOINTS)

        if nSigPoints % 2:
            # odd no of points
            npSeries = _splBuildSeries(1, 3, nSigPoints / 2 + 1)
            if not npSeries:
                RWRETURN(None)
            nDivisor = npSeries[nSigPoints / 2]
            recipDivisor = ((((RwReal) 1)) / ((nDivisor)))
            RwFree(npSeries)
            npSeries = None
            npSeries = _splBuildSeries(1, 5, nSigPoints / 2 + 1)
            if not npSeries:
                RWRETURN(None)
        else:
            # even no of points
            npSeries = _splBuildSeries(1, 4, nSigPoints / 2)
            if not npSeries:
                RWRETURN(None)
            nDivisor = npSeries[nSigPoints / 2 - 1]
            recipDivisor = ((((RwReal) 1)) / ((nDivisor)))
            RwFree(npSeries)
            npSeries = None
            npSeries = _splBuildSeries(1, 2, nSigPoints / 2 + 1)
            if not npSeries:
                RWRETURN(None)
        while True:  # was: for(nI = nSigPoints / 2 - 1; nI >= 0; nI -= 2)  TODO(snake): figure out what this loop does
            npSeries[nI] = -npSeries[nI]

        for nI in range(0, nNumPoints):
            RwV3dScale(vAccu, points[nI % nNumPoints], npSeries[nSigPoints / 2])

            for nJ in range(1, (nSigPoints / 2 + 1)):
                RwV3d *srcePt =
                &points[(nJ + nI) % nNumPoints]

                addScaledVector(vAccu, srcePt, npSeries[nSigPoints / 2 - nJ])
            for nJ in range(1, (nSigPoints + 1) / 2):
                RwV3d *srcePt =
                &points[(nNumPoints + nI - nJ) % nNumPoints]

                addScaledVector(vAccu, srcePt, npSeries[nSigPoints / 2 - nJ])
            RwV3dScale(vpTemp[nI + 1], vAccu, recipDivisor)

        vpTemp[0] = vpTemp[nNumPoints]
        vpTemp[nNumPoints + 1] = vpTemp[1]
        vpTemp[nNumPoints + 2] = vpTemp[2]
        RwFree(npSeries)
        npSeries = None
        break

        case _:
            RWERROR((E_RP_SPLINE_INVTYPE))
        RWRETURN(None)

    RWRETURN(splSpline)

#
# SplineClose
#
# Callback for plugin termination.  On last time through, destroys the global tables.
#
# On entry : engine instance
# : offset of global data in instance
# : size of global data in instance
# On exit  : engine instance on success
static void *
def SplineClose(instance, offset, size):
    RWFUNCTION(RWSTRING("SplineClose"))

    RWASSERT(instance)

    # One less instance, and do we need the tables anymore
    splineModule -= 1.numInstances
    if splineModule.numInstances == 0:
        nI: "RwInt32" = None

        # Free any resources that have been allocated by the spline stuff
        while True:  # was: for(nI = splSIGNIFICANTPOINTS; nI >= 4; --nI)  TODO(snake): figure out what this loop does
            RwFree(rapGTable[nI])
            rapGTable[nI] = None

        RwFree(rpGBsplinePosition0)
        rpGBsplinePosition0 = None

    RWRETURN(instance)

#
# SplineOpen
#
# Callback for plugin initialisation.  On first time through, builds the global tables.
#
# On entry : engine instance
# : offset of global data in instance
# : size of global data in instance
# On exit  : engine instance on success
static void *
def SplineOpen(instance, offset, size):
    RWFUNCTION(RWSTRING("SplineOpen"))

    RWASSERT(instance)

    if splineModule.numInstances == 0:
        if not _splSetBspline():
            RWERROR((E_RP_SPLINE_OPEN))
            RWRETURN(None)
        if not _splSetCoefficients():
            RWERROR((E_RP_SPLINE_OPEN))
            RWRETURN(None)

    splineModule += 1.numInstances

    RWRETURN(instance)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Loading & saving
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rpspline
# \ref RpSplineStreamRead is used to read a spline from the specified
# binary stream.  Note that prior to this function call a binary spline
# chunk must be found in the stream using the \ref RwStreamFindChunk API
# function.
#
# The spline plugin must be attached before using this function.
#
# The sequence to locate and read a spline from a binary stream
# is as follows
# \code
# RwStream *stream;
# RpSpline *newSpline;
#
# stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, "mybinary.xxx");
# if( stream )
# {
# if( RwStreamFindChunk(stream, rwID_SPLINE, NULL, NULL) )
# {
# newSpline = RpSplineStreamRead(stream);
# }
#
# RwStreamClose(stream, NULL);
# }
# \endcode
#
# \param stream  Pointer to the stream.
#
# \return Returns a pointer to the new spline if successful or NULL if
# there is an error.
#
# \see RpSplineStreamWrite
# \see RpSplineStreamGetSize
# \see RwStreamOpen
# \see RwStreamClose
# \see RwStreamFindChunk
# \see RpSplinePluginAttach
#

RpSpline *
def RpSplineStreamRead(stream):
    s: "_rpSpline" = None
    spline: "RpSpline" = None
    points: "RwV3d" = None
    numVertices: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpSplineStreamRead"))

    RWASSERT(stream)
    RWASSERT(splineModule.numInstances)

    if RwStreamRead(stream, s, len(s)) != len(s):
        RWRETURN(None)
    RwMemNative32(s.numVertices, len(s.numVertices))
    RwMemNative32(s.splineType, len(s.splineType))

    numVertices = s.numVertices

    # We now know the name and number of vertices of the spline
    # Allocate memory for the control points
    if not (points = RwMalloc(len(RwV3d) * numVertices, rwID_SPLINEPLUGIN | rwMEMHINTDUR_FUNCTION)):
        RWERROR((E_RW_NOMEM, (len(RwV3d) * numVertices)))
        RWRETURN(None)

    # Read in the points, all in one go
    if not RwStreamReadReal(stream, points, len(RwV3d) * numVertices):
        RWRETURN(None)

    # Create a spline of the correct type
    spline = RpSplineCreate(numVertices, s.splineType, points)

    # Set its name
    rwstrncpy(spline.caName, s.name, rpSPLINENAMELENGTH)

    # set the object type
    spline.tType.type = rwID_SPLINE

    # free up those control points
    RwFree(points)
    points = None

    RWRETURN(spline)

#
# \ingroup rpspline
# \ref RpSplineStreamWrite is used to write the specified spline to
# the given binary stream.  Note that the stream will have been opened
# prior to this function call.
#
# The spline plugin must be attached before using this function.
#
# \param spline  Pointer to the spline.
# \param stream  Pointer to the stream.
#
# \return Returns a pointer to the spline if successful or NULL if there
# is an error.
#
# \see RpSplineStreamRead
# \see RwStreamOpen
# \see RwStreamClose
# \see RpSplinePluginAttach
#

const RpSpline *
def RpSplineStreamWrite(spline, stream):
    s: "_rpSpline" = None

    RWAPIFUNCTION(RWSTRING("RpSplineStreamWrite"))

    RWASSERT(spline)
    RWASSERT(stream)
    RWASSERT(splineModule.numInstances)

    if not RwStreamWriteChunkHeader(stream, rwID_SPLINE, RpSplineStreamGetSize(spline)):
        RWRETURN(None)

    # Write header containing number of vertices, name and type

    s.numVertices = RpSplineGetNumControlPoints(spline)
    if not spline.caName:
        RWERROR((E_RP_SPLINE_INVNAME))
        RWRETURN(None)
    # Copy name to header
    rwstrncpy(s.name, spline.caName, rpSPLINENAMELENGTH)

    # Copy type to header
    s.splineType = spline.nSplineType

    # Write header
    RwMemLittleEndian32(s.numVertices, len(s.numVertices))
    RwMemLittleEndian32(s.splineType, len(s.splineType))

    if not RwStreamWrite(stream, s, len(s)):
        RWRETURN(None)

    # Write the points , all in one go
    if not RwStreamWriteReal(stream, spline.ctrlPoints, len(RwV3d) * RpSplineGetNumControlPoints(spline)):
        RWRETURN(None)

    RWRETURN(spline)

#
# \ingroup rpspline
# \ref RpSplineStreamGetSize is used to determine the size in bytes
# of the binary representation of the specified spline object.  This is
# used in the binary chunk header to indicate the size of the chunk. The
# size does not include the size of the chunk header.
#
# The spline plugin must be attached before using this function.
#
# \param spline  Pointer to the spline.
#
# \return Returns an RwUInt32 value equal to the chunk size of the spline
# if successful or zero if there is an error.
#
# \see RpSplineStreamRead
# \see RpSplineStreamWrite
# \see RpSplinePluginAttach
#

RwUInt32
def RpSplineStreamGetSize(spline):
    size: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RpSplineStreamGetSize"))

    RWASSERT(spline)
    RWASSERT(splineModule.numInstances)

    size = len(_rpSpline)
    size += RpSplineGetNumControlPoints(spline) * len(RwV3d)
    RWRETURN(size)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Creating splines
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rpspline
# \ref RpSplineGetNumControlPoints is used to retrieve the number of
# control points defining the specified spline
#
# The spline plugin must be attached before using this function.
#
# \param spline  Pointer to the spline.
#
# \return Returns an RwInt32 value equal to the number of control points if
# successful or zero if there is an error.
#
# \see RpSplineSetControlPoint
# \see RpSplineGetControlPoint
# \see RpSplineFindPosition
# \see RpSplineFindMatrix
# \see RpSplinePluginAttach
#

RwInt32
def RpSplineGetNumControlPoints(spline):
    RWAPIFUNCTION(RWSTRING("RpSplineGetNumControlPoints"))

    RWASSERT(spline)
    RWASSERT(splineModule.numInstances)

    RWASSERT(spline.tType.type == rwID_SPLINE)

    match spline.nSplineType:
        case rpSPLINETYPEOPENLOOPBSPLINE:
            RWRETURN(spline.numCtrlPoints - 2)
            # break;
        case rpSPLINETYPECLOSEDLOOPBSPLINE:
            RWRETURN(spline.numCtrlPoints - 3)
            # break;
        case _:
            RWERROR((E_RP_SPLINE_INVTYPE))
            RWRETURN(0)
            # break;

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Getting and setting control points
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rpspline
# \ref RpSplineGetControlPoint is used to retrieve the position
# of the given control point in the specified spline.
#
# The spline plugin must be attached before using this function.
#
# \param spline  Pointer to the spline.
# \param control  An RwInt32 value equal to the index of the control point in the
# range of 0 to numPoints-1.
# \param point  Pointer to an RwV3d value that will receive the position of the
# control point.
#
# \return Returns pointer to the control point position if successful or
# NULL is there is an error.
#
# \see RpSplineSetControlPoint
# \see RpSplineGetNumControlPoints
# \see RpSplineFindPosition
# \see RpSplineFindMatrix
# \see RpSplinePluginAttach
#

RwV3d *
def RpSplineGetControlPoint(spline, control, point):
    RWAPIFUNCTION(RWSTRING("RpSplineGetControlPoint"))

    RWASSERT(spline)
    RWASSERT(point)
    RWASSERT(splineModule.numInstances)

    RWASSERT(spline.tType.type == rwID_SPLINE)

    # If control point in range
    if (control >= 0) and (control < RpSplineGetNumControlPoints(spline)):
        *point = spline.ctrlPoints[control]
        RWRETURN(point)
    else:
        RWERROR((E_RW_BADPARAM, RWSTRING("control point out of range")))
        RWRETURN(None)

#
# \ingroup rpspline
# \ref RpSplineSetControlPoint is used to redefine the position of
# the given contrl point in the specified spline and recalculate the
# spline.
#
# The spline plugin must be attached before using this function.
#
# \param spline  Pointer to the spline.
# \param control  An RwInt32 value equal to the index of the control point (index
# of the first control point is zero).
# \param point  Pointer to an RwV3d value equal to the position of the control
# point.
#
# \return Returns a pointer to the spline if successful or NULL if there
# is an error.
#
# \see RpSplineGetControlPoint
# \see RpSplineGetNumControlPoints
# \see RpSplineFindPosition
# \see RpSplineFindMatrix
# \see RpSplinePluginAttach
#

RpSpline *
def RpSplineSetControlPoint(spline, control, point):
    RWAPIFUNCTION(RWSTRING("RpSplineSetControlPoint"))

    RWASSERT(splineModule.numInstances)
    RWASSERT(spline)
    RWASSERT(point)

    # If control point index in range
    if (control >= 0) and (control < RpSplineGetNumControlPoints(spline)):
        spline.ctrlPoints[control] = *point
        if _splCreateSpline(spline, spline.ctrlPoints):
            RWRETURN(spline)

        RWRETURN(None)
    else:
        RWERROR((E_RW_BADPARAM, RWSTRING("control point out of range")))
        RWRETURN(None)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Getting a point along a spline,
# transforming a frame along a spline.
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rpspline
# \ref RpSplineFindPosition is used to calculate the position and the
# unit tangent vector (pointing in the sense of increasing parameter
# value) of a point on the specified spline with the given parameter
# value.
#
# The spline plugin must be attached before using this function.
#
# \param spline  Pointer to the spline.
# \param path  An RwInt32 value equal to the spline path type:
# \li rpSPLINEPATHSMOOTH - "Constant velocity" path.  Note that
# this refers to constant velocity in control point space, and not in
# cartesian space.  The plugin assumes that each control point is one
# unit away from its neighbours.  If you require constant velocity in
# cartesian (world) space then the control points must be distributed
# evenly along the spline in world space.  At this time RenderWare does
# not perform this resampling.
# \li rpSPLINEPATHNICEENDS - "Accelerate" into path, "deccelerate"
# out of path.
# \param where  An RwReal value equal to the position along the spline: start
# position is defined as zero; end position as one.
# \param pos  An RwV3d value that will receive the position of the required
# point.
# \param tangent  An RwV3d value that will receive the position of the end
# point of the unit tangent vector. If the tangent is not required
# to be computed, its value can be set to NULL.
#
# \return Returns an RwV3d value equal to the position of the required
# point if successful or NULL if there is an error.
#
# \see RpSplineFindMatrix
# \see RpSplineGetControlPoint
# \see RpSplineGetNumControlPoints
# \see RpSplinePluginAttach
#

RwV3d *
def RpSplineFindPosition(spline, path, where, pos, tangent):
    RwInt32 nI, nJ, nNumPoints
    rFrac: "RwReal" = None
    rParameter: "RwReal" = None
    rSubSample: "RwReal" = None
    rW0: "RwReal" = None
    rW1: "RwReal" = None
    rW2: "RwReal" = None
    rW3: "RwReal" = None
    splinePts: "RwV3d" = None
    RwV3d *vpV0, *vpV1, *vpV2, *vpV3

    RWAPIFUNCTION(RWSTRING("RpSplineFindPosition"))

    RWASSERT(splineModule.numInstances)
    RWASSERT(spline)
    RWASSERT(pos)

    RWASSERT(spline.tType.type == rwID_SPLINE)

    # Cache the array of points
    splinePts = spline.vPts

    # Number of control points
    nNumPoints = spline.numCtrlPoints

    # Make where positive
    where = RwRealAbs(where)

    # Fix where so it never goes past 1.0
    if (spline.nSplineType == rpSPLINETYPECLOSEDLOOPBSPLINE) and (where > ((RwReal) 1)):
        where = ((where) - ((RwFastRealToUInt32(where))))

    match path:
        case rpSPLINEPATHSMOOTH:
            # No modification
            break
        case rpSPLINEPATHNICEENDS:
            # Slow down towards ends
            if where <= ((RwReal) 0.5):
                where = (where + where) * where
            else:
                where = (((-1.0)) + ((-2.0) * where * where) + ((4.0) * where))
            break
        case _:
            RWERROR((E_RP_SPLINE_INVTYPE))
            RWRETURN(None)

    # General case
    if where != ((RwReal) 1):
        rParameter = (((nNumPoints - 3)) * (where))

        # Integer part of rParameter
        nJ = RwInt32FromRealMacro(rParameter)
        # Fractional part of rParameter
        rFrac = ((rParameter) - ((nJ)))

        # Convert the fractional part into an index & a subsample
        rParameter = ((rFrac) * ((splWEIGHTRES)))

        # Integer part
        nI = RwInt32FromRealMacro(rParameter)
        # Subsample
        rSubSample = ((rParameter) - ((nI)))
    else:
        pass  # TODO(snake): port the rest of this
        # Special case where==1.0 - frig it
    if True:  # scoped block (python does not have those, so here is an if)
        nJ = nNumPoints - 4
        nI = splWEIGHTRES - 1
        rSubSample = ((RwReal) 1)

    vpV0 = splinePts + nJ
    vpV1 = splinePts + nJ + 1
    vpV2 = splinePts + nJ + 2
    vpV3 = splinePts + nJ + 3

    rW3 =
    splLINEARINTERPOLATE(rpGBsplinePosition3[nI], rSubSample, rpGBsplinePosition3[nI + 1])
    rW2 =
    splLINEARINTERPOLATE(rpGBsplinePosition2[nI], rSubSample, rpGBsplinePosition2[nI + 1])
    rW1 =
    splLINEARINTERPOLATE(rpGBsplinePosition1[nI], rSubSample, rpGBsplinePosition1[nI + 1])
    rW0 =
    splLINEARINTERPOLATE(rpGBsplinePosition0[nI], rSubSample, rpGBsplinePosition0[nI + 1])

    RwV3dScale(pos, vpV0, rW3)
    addScaledVector(pos, vpV1, rW2)
    addScaledVector(pos, vpV2, rW1)
    addScaledVector(pos, vpV3, rW0)

    if tangent:
        recipLength: "RwReal" = None

        # Now fill in the vector (which should be tangential (approx.))

        rW3 = (RwReal)
        splLINEARINTERPOLATE(rpGBsplineVelocity3[nI], rSubSample, rpGBsplineVelocity3[nI + 1])
        rW2 =
        splLINEARINTERPOLATE(rpGBsplineVelocity2[nI], rSubSample, rpGBsplineVelocity2[nI + 1])
        rW1 =
        splLINEARINTERPOLATE(rpGBsplineVelocity1[nI], rSubSample, rpGBsplineVelocity1[nI + 1])
        rW0 =
        splLINEARINTERPOLATE(rpGBsplineVelocity0[nI], rSubSample, rpGBsplineVelocity0[nI + 1])

        RwV3dScale(tangent, vpV0, rW3)
        addScaledVector(tangent, vpV1, rW2)
        addScaledVector(tangent, vpV2, rW1)
        addScaledVector(tangent, vpV3, rW0)

        # Normalize vector. If original length 0= 0

        recipLength = _rwV3dNormalize(tangent, tangent)
        if recipLength == ((RwReal) 0):
            tangent.x = (0.)
            tangent.y = ((RwReal) 1)
            tangent.z = (0.)


    RWRETURN(pos)

#
# \ingroup rpspline
# \ref RpSplineFindMatrix is used to calculate a matrix representing
# the Frenet matrix at the given parameter position along the specified
# spline.  This matrix can be used to transform an object's frame to the
# given parameter position and orientation as follows: look-at vector
# tangent to the path (pointing in the sense of increasing parameter
# value), look-up vector as specified by up, and look-right vector
# pointing either towards or away from the center of curvature.
#
# The spline plugin must be attached before using this function.
#
# \param spline  Pointer to the spline.
# \param path  An RwInt32 value equal to the spline path type:
# \li rpSPLINEPATHSMOOTH - "Constant velocity" path.
# \li rpSPLINEPATHNICEENDS - "Acceleration" into path, "decelerate"
# out of path.
# \param where  An RwReal value equal to the position along the spline; start
# position is defined as zero; end position as one.
# \param up  An RwV3d value equal to the frame's look-up vector.  Specifying
# NULL calculates a matrix with look-up vector aligned with that
# of the Frenet frame and a look-right vector pointing towards the
# center of curvature.
# \param matrix  An RwMatrix value that will receive the matrix.
#
# \return Returns an RwReal value equal to the spline's curvature at the
# point in question if successful or -1 if there is an error.
#
# \see RpSplineFindPosition
# \see RpSplineGetControlPoint
# \see RpSplinePluginAttach
#

RwReal
def RpSplineFindMatrix(spline, path, where, up, matrix):
    RwInt32 nJ, nI, nNumPoints
    rCurvature: "RwReal" = None
    rFrac: "RwReal" = None
    rParameter: "RwReal" = None
    rSubSample: "RwReal" = None
    rW0: "RwReal" = None
    rW1: "RwReal" = None
    rW2: "RwReal" = None
    rW3: "RwReal" = None
    recipLength: "RwReal" = None
    vAcceleration: "RwV3d" = None
    vBinormal: "RwV3d" = None
    vVelocity: "RwV3d" = None
    position: "RwV3d" = None
    splinePts: "RwV3d" = None
    vpUnitAt: "RwV3d" = None
    vpUnitRight: "RwV3d" = None
    vpUnitUp: "RwV3d" = None
    vpV0: "RwV3d" = None
    vpV1: "RwV3d" = None
    vpV2: "RwV3d" = None
    vpV3: "RwV3d" = None

    RWAPIFUNCTION(RWSTRING("RpSplineFindMatrix"))

    RWASSERT(splineModule.numInstances)
    RWASSERT(spline)
    RWASSERT(matrix)

    RWASSERT(spline.tType.type == rwID_SPLINE)

    # Cache pointer to control points
    splinePts = spline.vPts

    vpUnitRight = matrix.right
    vpUnitUp = matrix.up
    vpUnitAt = matrix.at
    position = matrix.pos

    nNumPoints = spline.numCtrlPoints

    # Make where positive
    where = RwRealAbs(where)

    # Fix where so it goes past 1.0
    if (spline.nSplineType == rpSPLINETYPECLOSEDLOOPBSPLINE) and (where > ((RwReal) 1)):
        where = ((where) - ((RwFastRealToUInt32(where))))

    match path:
        case rpSPLINEPATHSMOOTH:
            # No modification
            break
        case rpSPLINEPATHNICEENDS:
            # Slow down towards ends
            if where <= ((RwReal) 0.5):
                where = (where + where) * where
            else:
                where = (((-1.0)) + ((-2.0) * where * where) + ((4.0) * where))
            break
        case _:
            RWERROR((E_RP_SPLINE_INVTYPE))
            RWRETURN((-1.0))
    # General case
    if where != ((RwReal) 1):
        rParameter = (((nNumPoints - 3)) * (where))

        # Integer part of rParameter
        nJ = RwInt32FromRealMacro(rParameter)
        # Fractional part of rParameter
        rFrac = ((rParameter) - ((nJ)))

        # Convert the fractional part into an index & a subsample
        rParameter = ((rFrac) * ((splWEIGHTRES)))

        # Integer part of p
        nI = RwInt32FromRealMacro(rParameter)
        # Subsample
        rSubSample = ((rParameter) - ((nI)))
    else:
        pass  # TODO(snake): port the rest of this
        # Special case where == 1.0 - frig it
    if True:  # scoped block (python does not have those, so here is an if)
        nJ = nNumPoints - 4
        nI = splWEIGHTRES - 1
        rSubSample = ((RwReal) 1)

    vpV0 = splinePts + nJ
    vpV1 = splinePts + nJ + 1
    vpV2 = splinePts + nJ + 2
    vpV3 = splinePts + nJ + 3

    # RwMatrixUpdate(matrix);
    RwMatrixOptimize(matrix, None)

    # Interpolate position
    rW3 = (RwReal)
    splLINEARINTERPOLATE(rpGBsplinePosition3[nI], rSubSample, rpGBsplinePosition3[nI + 1])
    rW2 = (RwReal)
    splLINEARINTERPOLATE(rpGBsplinePosition2[nI], rSubSample, rpGBsplinePosition2[nI + 1])
    rW1 = (RwReal)
    splLINEARINTERPOLATE(rpGBsplinePosition1[nI], rSubSample, rpGBsplinePosition1[nI + 1])
    rW0 = (RwReal)
    splLINEARINTERPOLATE(rpGBsplinePosition0[nI], rSubSample, rpGBsplinePosition0[nI + 1])

    RwV3dScale(position, vpV0, rW3)
    addScaledVector(position, vpV1, rW2)
    addScaledVector(position, vpV2, rW1)
    addScaledVector(position, vpV3, rW0)

    # Interpolate velocity
    rW3 = (RwReal)
    splLINEARINTERPOLATE(rpGBsplineVelocity3[nI], rSubSample, rpGBsplineVelocity3[nI + 1])
    rW2 = (RwReal)
    splLINEARINTERPOLATE(rpGBsplineVelocity2[nI], rSubSample, rpGBsplineVelocity2[nI + 1])
    rW1 = (RwReal)
    splLINEARINTERPOLATE(rpGBsplineVelocity1[nI], rSubSample, rpGBsplineVelocity1[nI + 1])
    rW0 = (RwReal)
    splLINEARINTERPOLATE(rpGBsplineVelocity0[nI], rSubSample, rpGBsplineVelocity0[nI + 1])

    RwV3dScale(vVelocity, vpV0, rW3)
    addScaledVector(vVelocity, vpV1, rW2)
    addScaledVector(vVelocity, vpV2, rW1)
    addScaledVector(vVelocity, vpV3, rW0)

    # Interpolate Acceleration
    rW3 = (RwReal)
    splLINEARINTERPOLATE(rpGBsplineAcceleration3[nI], rSubSample, rpGBsplineAcceleration3[nI + 1])
    rW2 =
    splLINEARINTERPOLATE(rpGBsplineAcceleration2[nI], rSubSample, rpGBsplineAcceleration2[nI + 1])
    rW1 =
    splLINEARINTERPOLATE(rpGBsplineAcceleration1[nI], rSubSample, rpGBsplineAcceleration1[nI + 1])
    rW0 =
    splLINEARINTERPOLATE(rpGBsplineAcceleration0[nI], rSubSample, rpGBsplineAcceleration0[nI + 1])

    RwV3dScale(vAcceleration, vpV0, rW3)
    addScaledVector(vAcceleration, vpV1, rW2)
    addScaledVector(vAcceleration, vpV2, rW1)
    addScaledVector(vAcceleration, vpV3, rW0)

    # Find unit at vector
    *vpUnitAt = vVelocity

    recipLength = _rwV3dNormalize(vpUnitAt, vpUnitAt)
    if recipLength == ((RwReal) 0):
        vpUnitAt.x = ((RwReal) 0)
        vpUnitAt.y = ((RwReal) 0)
        vpUnitAt.z = ((RwReal) 1)

    # Find unit up vector
    RwV3dCrossProduct(vBinormal, vAcceleration, vpUnitAt)
    rCurvature = RwV3dNormalize(vBinormal, vBinormal)

    if up:
        # UnitRight should be normal to both up and UnitAt
        *vpUnitUp = *up

        recipLength = _rwV3dNormalize(vpUnitUp, vpUnitUp)
        if recipLength == ((RwReal) 0):
            vpUnitUp.y = ((RwReal) 1)
    else:
        # UnitRight should be normal to both binormal and UnitAt
        *vpUnitUp = vBinormal
        if rCurvature == ((RwReal) 0):
            vpUnitUp.y = ((RwReal) 1)

    # Find unit right vector toward centre of curvature
    RwV3dCrossProduct(vpUnitRight, vpUnitUp, vpUnitAt)

    recipLength = _rwV3dNormalize(vpUnitRight, vpUnitRight)
    if recipLength == ((RwReal) 0):
        vpUnitRight.x = ((RwReal) 1)

    if up:
        # Find actual vpUnitUp vector normal to both UnitAt and UnitRight
        RwV3dCrossProduct(vpUnitUp, vpUnitAt, vpUnitRight)

        recipLength = _rwV3dNormalize(vpUnitUp, vpUnitUp)
        if recipLength == ((RwReal) 0):
            vpUnitUp.y = ((RwReal) 1)

    RWRETURN(rCurvature)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Duplicating, destroying, shutting down
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rpspline
# \ref RpSplineClone copies the specified spline.  This
# function creates a new spline with exactly the same attributes as the
# original.
#
# The spline plugin must be attached before using this function.
#
# \param spline  Pointer to the spline.
#
# \return Returns a pointer to the new spline if successful or NULL if
# there is an error.
#
# \see RpSplineCreate
# \see RpSplineRead
# \see RpSplineStreamRead
# \see RpSplineDestroy
# \see RpSplinePluginAttach
#

RpSpline *
def RpSplineClone(spline):
    slpNewSpline: "RpSpline" = None
    nNumPoints: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpSplineClone"))

    RWASSERT(spline)
    RWASSERT(splineModule.numInstances)

    RWASSERT(spline.tType.type == rwID_SPLINE)

    slpNewSpline = (RpSpline *)
    RwMalloc(len(RpSpline) + len(RwV3d) * (spline.numCtrlPoints - 1), rwID_SPLINE | rwMEMHINTDUR_EVENT)

    if slpNewSpline:
        slpNewSpline.tType.type = rwID_SPLINE
        nNumPoints = RpSplineGetNumControlPoints(spline)
        slpNewSpline.numCtrlPoints = spline.numCtrlPoints
        slpNewSpline.nSplineType = spline.nSplineType
        slpNewSpline.pUser = spline.pUser
        memcpy((void *) slpNewSpline.vPts[0], (void *) spline.vPts[0], len(RwV3d) * spline.numCtrlPoints)

        slpNewSpline.ctrlPoints = (RwV3d *)
        RwMalloc(len(RwV3d) * nNumPoints, rwID_SPLINE | rwMEMHINTDUR_EVENT)
        if slpNewSpline.ctrlPoints:
            memcpy(slpNewSpline.ctrlPoints, spline.ctrlPoints, len(RwV3d) * nNumPoints)

            RWRETURN(slpNewSpline)
        else:
            RWERROR((E_RW_NOMEM, (len(RwV3d) * nNumPoints)))
            RWRETURN(None)
    else:
        RWERROR((E_RW_NOMEM, (len(RwChar) * (len(RpSpline) + len(RwV3d) * (spline.numCtrlPoints - 1)))))

        RWRETURN(None)

#
# \ingroup rpspline
# \ref RpSplineRead is used to read a spline from the given disk
# file.  This function uses the binary stream mechanism for reading the
# spline data.
#
# The spline plugin must be attached before using this function.
#
# \param name  Pointer to a string containing the name of the input file.
#
# \return Returns a pointer to the new spline if successful or NULL if
# there is an error.
#
# \see RpSplineStreamRead
# \see RpSplineWrite
# \see RpSplineStreamWrite
# \see RpSplinePluginAttach
#

RpSpline *
def RpSplineRead(name):
    stream: "RwStream" = None
    spline = None

    RWAPIFUNCTION(RWSTRING("RpSplineRead"))

    RWASSERT(name)
    RWASSERT(splineModule.numInstances)

    stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, name)
    if stream:
        version: "RwUInt32" = None

        # Look for the chunk marker
        if RwStreamFindChunk(stream, rwID_SPLINE, None, version):
            RWASSERT(version >= rwLIBRARYBASEVERSION)
            RWASSERT(version <= rwLIBRARYCURRENTVERSION)

            if (version >= rwLIBRARYBASEVERSION) and (version <= rwLIBRARYCURRENTVERSION):
                spline = RpSplineStreamRead(stream)
            else:
                RWERROR((E_RW_BADVERSION))

        RwStreamClose(stream, None)

    RWRETURN(spline)

#
# \ingroup rpspline
# \ref RpSplineWrite is used to write the specified spline to the
# given disk file.  This function uses the binary stream mechanism for
# writing the spline data.
#
# The spline plugin must be attached before using this function.
#
# \param spline  Pointer to the spline
# \param name  Pointer to a string containing the name of the output file
#
# \return Returns TRUE if successful or FALSE if there is an error
#
# \see RpSplineStreamWrite
# \see RpSplineRead
# \see RpSplineStreamRead
# \see RpSplinePluginAttach
#

RwBool
def RpSplineWrite(spline, name):
    stream: "RwStream" = None

    RWAPIFUNCTION(RWSTRING("RpSplineWrite"))

    RWASSERT(spline)
    RWASSERT(name)
    RWASSERT(splineModule.numInstances)

    stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMWRITE, name)

    if stream:
        if RpSplineStreamWrite(spline, stream):
            RwStreamClose(stream, None)
            RWRETURN(True)

        RwStreamClose(stream, None)

    # Already spat error out when couldn't open file
    RWRETURN(False)

#
# \ingroup rpspline
# \ref RpSplineDestroy is used to destroy the specified spline.
#
# Note this function does not free the memory holding the original
# control point array if the spline was created with \ref RpSplineCreate.
#
# The spline plugin must be attached before using this function.
#
# \param spline  Pointer to the spline.
#
# \return Returns TRUE if successful or FALSE if there is an error
#
# \see RpSplineCreate
# \see RpSplinePluginAttach
#

RwBool
def RpSplineDestroy(spline):
    RWAPIFUNCTION(RWSTRING("RpSplineDestroy"))

    RWASSERT(spline)
    RWASSERT(splineModule.numInstances)

    RWASSERT(spline.tType.type == rwID_SPLINE)

    if spline.ctrlPoints:
        RwFree(spline.ctrlPoints)
        spline.ctrlPoints = None

    if spline.pUser:
        RwFree(spline.pUser)
        spline.pUser = None

    RwFree(spline)
    spline = None
    RWRETURN(True)

#
# \ingroup rpspline
# \ref RpSplineCreate is used to create a new interpolating cubic spline
# of the specified type with the given array of control point positions.  The
# number of control points must be greater than or equal to four.
#
# \param numCtrlPoints  An RwInt32 value equal to the number of control points.
# \param type  An RwInt32 value equal to the spline type:
#
# \li rpSPLINETYPEOPENLOOPBSPLINE  Open loop - the curve starts at the
# first control point and ends at the last control point.
#
# \li rpSPLINETYPECLOSEDLOOPBSPLINE Closed loop - the curve at the end control
# point is joined to the curve at the start control point.
#
# \param ctrlPoints  Pointer to an array of RwV3d values containing the positions
# of the control points.
#
# \return Returns a pointer to the new spline if successful or NULL
# is there is an error.
#
# \see RpSplineDestroy
# \see RpSplinePluginAttach
#

RpSpline *
def RpSplineCreate(numCtrlPoints, type, ctrlPoints):
    spline: "RpSpline" = None
    /* returned spline */

    RWAPIFUNCTION(RWSTRING("RpSplineCreate"))

    RWASSERT(ctrlPoints)
    RWASSERT(numCtrlPoints >= 4)
    RWASSERT(splineModule.numInstances)

    # Determine the number of generated spline points and allocate space
    # accordingly. The closed loop case requires one extra point since the
    # interpolation is performed linearly and the beginning must therefore be
    # replicated at the end.

    match type:
        case rpSPLINETYPEOPENLOOPBSPLINE:
            RwUInt32 memSize =
            (len(RpSpline) + len(RwV3d) * (numCtrlPoints + 1))

            spline = RwMalloc(memSize, rwID_SPLINE | rwMEMHINTDUR_EVENT)
            if not spline:
                RWERROR((E_RW_NOMEM, memSize))
                RWRETURN(None)
            spline.numCtrlPoints = numCtrlPoints + 2
            break

        case rpSPLINETYPECLOSEDLOOPBSPLINE:
            RwUInt32 memSize =
            (len(RpSpline) + len(RwV3d) * (numCtrlPoints + 2))

            spline = RwMalloc(memSize, rwID_SPLINE | rwMEMHINTDUR_EVENT)
            if not spline:
                RWERROR((E_RW_NOMEM, memSize))
                RWRETURN(None)
            spline.numCtrlPoints = numCtrlPoints + 3
            break

        case _:
            RWERROR((E_RP_SPLINE_INVTYPE))
            RWRETURN(None)

    # Make sure data pointer is set to Null if unused
    spline.pUser = None

    # Set name to Null too
    spline.caName[0] = (RwChar) 0

    # Set the type in the struc
    spline.nSplineType = type

    # Set the Dive type
    spline.tType.type = rwID_SPLINE

    # Create the spline
    if not _splCreateSpline(spline, ctrlPoints):
        RwFree(spline)
        spline = None
        RWRETURN(None)

    spline.tType.type = rwID_SPLINE

    # Alloc mem for copy of control points
    if not (spline.ctrlPoints = RwMalloc(len(RwV3d) * numCtrlPoints, rwID_SPLINE | rwMEMHINTDUR_EVENT)):
        RwFree(spline)
        spline = None
        RWERROR((E_RW_NOMEM, (len(RwV3d) * numCtrlPoints)))
        RWRETURN(None)

    # Copy control points : dest,src,count
    memcpy(spline.ctrlPoints, ctrlPoints, len(RwV3d) * numCtrlPoints)

    RWRETURN(spline)

#
# \ingroup rpspline
# \ref RpSplinePluginAttach is used to attach the spline plugin to
# the RenderWare system to enable the generation of interpolating cubic
# splines.  The spline plugin must be attached between initializing the
# system with \ref RwEngineInit and opening it with \ref RwEngineOpen.
#
# \note The include file rpspline.h is required and must be included
# by an application wishing the use interpolating cubic splines.
#
# \return Returns TRUE if successful or FALSE if there is an error
#
# \see RwEngineInit
# \see RwEngineOpen
# \see RwEngineStart
#

RwBool
def RpSplinePluginAttach():
    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpSplinePluginAttach"))

    # Add the splines 'plugin'
    offset =
    RwEngineRegisterPlugin(0, rwID_SPLINEPLUGIN, SplineOpen, SplineClose)

    if offset < 0:
        # If any are negative, we've failed
        RWRETURN(False)

    # Hurrah
    RWRETURN(True)
