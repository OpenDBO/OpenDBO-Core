# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rtslerp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rtslerp.h` (263 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Data Structures for Slerps/Spherical Linear Interpolations
# See also GemsIII/quatspin.c in
# http://www.acm.org/pubs/tog/GraphicsGems/gemsiii.zip
# Copyright (c) Criterion Software Limited

#
# *
# Module  : rtslerp.h                                                     *
# *
# Purpose : Slerp functionality                                           *
# *

# #ifndef RTSLERP_H  (preprocessor? i barely know her)
RTSLERP_H = True

#
# \defgroup rtslerp RtSlerp
# \ingroup mathtools
#
# Slerp/Spherical Linear Interpolations Toolkit for RenderWare.
#
# See also http://www.cis.ohio-state.edu/~parent/book/Full.html

from rwcore import *  # noqa: F403 (it is fine)
from rtquat import *  # noqa: F403 (it is fine)

#
# Includes

from rtslerp.rpe_________.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

#
# Defines

# Masks for specifying which matrices to store by reference
rtSLERPREFNONE = 0x00
rtSLERPREFSTARTMAT = 0x01
rtSLERPREFENDMAT = 0x02
rtSLERPREFALL = (~rtSLERPREFNONE)

#
# Global Types


RtSlerp = struct RtSlerp
#
# \ingroup rtslerp
# \struct RtSlerp
# structure describing a Slerps/Spherical Linear Interpolations.
# See also GemsIII/quatspin.c in
# http://www.acm.org/pubs/tog/GraphicsGems/gemsiii.zip
@dataclass  # was a struct
class RtSlerp:
    self.matRefMask: "RwInt32" = None
    /**< Which matrices do we NOT own */
    self.startMat: "RwMatrix" = None
    /**< The start matrix */
    self.endMat: "RwMatrix" = None
    /**< The end matrix */
    self.axis: "RwV3d" = None
    /**< The axis of rotation for the slerp */
    RwReal angle; /**< The angle (in degrees) between src & dest */

    # Though a slerp may be a bad idea and opting for a lerp is better
    self.useLerp: "RwBool" = None
    /**< If True, lerps are used. If False, lerps are not used. */

# static frame sequence animation - contains no state


RtQuatSlerpCache = struct RtQuatSlerpCache
#
# \ingroup rtslerp
# \struct RtQuatSlerpCache
# structure describing a SlerpCache,
# which should be initialized with \ref RtQuatSetupSlerpCache.
@dataclass  # was a struct
class RtQuatSlerpCache:
    self.raFrom: "RtQuat" = None
    /**< Scaled initial quaternion */
    self.raTo: "RtQuat" = None
    /**< Scaled final quaternion */
    self.omega: "RwReal" = None
    /**< Angular displacement in radians */
    self.nearlyZeroOm: "RwBool" = None
    /**< Flags near-zero angular
    displacement*/


RtQuatSlerpArgandCache = struct RtQuatSlerpArgandCache
#
# \ingroup rtslerp
# \struct RtQuatSlerpArgandCache
# a structure describing
# an Argand SlerpCache which should be
# initialized with \ref RtQuatSetupSlerpArgandCache.
# See http://www-groups.dcs.st-and.ac.uk/~history/Mathematicians/Argand.html
# Jean Argand was an accountant and amateur mathematician.
# He is famed for his geometrical interpretation of the complex numbers
# where i is interpreted as a rotation through 90.
@dataclass  # was a struct
class RtQuatSlerpArgandCache:
    self.logTo: "RtQuat" = None
    /**< field Logarithm of final quaternion */
    self.logBase: "RtQuat" = None
    /**< Logarithm of initial relative to final quaternion */

RtQuatSlerpMacro = lambda qpResult, qpFrom, qpTo, rT, sCache: None
MACRO_START \
{ \
if (rT) <= ((RwReal) 0):
    \
{ \
# t is before start
\
*(qpResult) = *(qpFrom); \
\
elif ((RwReal) 1) <= (rT):
    \
{ \
\
# t is after end
\
*(qpResult) = *(qpTo); \
\
else:
    \
{ \
# ... so t must be in the interior then
\
# Calc coefficients rSclFrom, rSclTo
\
rSclFrom = ((RwReal) 1) - (rT); \
rSclTo = (rT); \
\
if not ((sCache).nearlyZeroOm):
    \
{ \
# Standard case: slerp
\
# SLERPMESSAGE(("Neither nearly ZERO nor nearly PI"));
\
\
rSclFrom *= (sCache).omega; \
RwSinMinusPiToPiMacro(rSclFrom, rSclFrom); \
rSclTo *= (sCache).omega; \
RwSinMinusPiToPiMacro(rSclTo, rSclTo); \
\
\
# Calc final values
\
RwV3dScaleMacro(&(qpResult).imag, \ &(sCache).raFrom.imag, rSclFrom); \
RwV3dIncrementScaledMacro(&(qpResult).imag, \ &(sCache).raTo.imag, rSclTo); \
(qpResult).real = \
((sCache).raFrom.real * rSclFrom) + \
((sCache).raTo.real * rSclTo); \
\
\
MACRO_STOP

RtQuatSlerpArgandMacro = lambda qpResult, qpFrom, qpTo, rT, sArgandCache: None
MACRO_START \
{ \
if (rT) <= ((RwReal) 0):
    \
{ \
# t is before start
\
*(qpResult) = *(qpFrom); \
\
elif ((RwReal) 1) <= (rT):
    \
{ \
# t is after end
\
*(qpResult) = *(qpTo); \
\
else:
    \
{ \
logBlend: "RtQuat" = None
\
\
# ... so t must be in the interior then
\
\
logBlend.imag.x = \
(sArgandCache).logBase.imag.x + \
(rT) * (sArgandCache).logTo.imag.x; \
logBlend.imag.y = \
(sArgandCache).logBase.imag.y + \
(rT) * (sArgandCache).logTo.imag.y; \
logBlend.imag.z = \
(sArgandCache).logBase.imag.z + \
(rT) * (sArgandCache).logTo.imag.z; \
logBlend.real = 0
\
\
RtQuatUnitExpMacro((qpResult), logBlend); \
\
\
\
MACRO_STOP

# #if (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ))

RtQuatSlerp = lambda qpResult, qpFrom, qpTo, rT, sCache: None
def RtQuatSlerpMacro(qpResult, qpFrom, qpTo, rT, sCache):

    RtQuatSlerpArgand = lambda qpResult, qpFrom, qpTo, rT, sArgandCache: None
    def RtQuatSlerpArgandMacro(qpResult, qpFrom, qpTo, rT, sArgandCache):

        # #endif /* (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )) */

        #
        # Function prototypes

        # #ifdef    __cplusplus
        extern "C"
    # #endif                          /* __cplusplus */

    # Creating and destroying slerps

    extern RtSlerp *RtSlerpCreate(RwInt32 nMatRefMask)

    extern void RtSlerpDestroy(RtSlerp * spSlerp)

    # setting up a slerp
    extern RtSlerp *RtSlerpInitialize(RtSlerp * spSlerp, RwMatrix * mpMat1, RwMatrix * mpMat2)

    # Get a matrix
    extern RwMatrix *RtSlerpGetMatrix(RtSlerp * spSlerp, RwMatrix * mpResultMat, RwReal nDelta)

    # Set if lerp or slerp
    extern RtSlerp *RtSlerpSetLerp(RtSlerp * spSlerp, RwBool bUseLerp)

    void: "extern" = None
    RtQuatSetupSlerpCache(RtQuat * qpFrom, RtQuat * qpTo, RtQuatSlerpCache * sCache)

    void: "extern" = None
    RtQuatSetupSlerpArgandCache(RtQuat * qpFrom, RtQuat * qpTo, RtQuatSlerpArgandCache * sArgandCache)

    # #if ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )

    void: "extern" = None
    RtQuatSlerp(RtQuat * qpResult, RtQuat * qpFrom, RtQuat * qpTo, RwReal rT, RtQuatSlerpCache * sCache)

    void: "extern" = None
    RtQuatSlerpArgand(RtQuat * qpResult, RtQuat * qpFrom, RtQuat * qpTo, RwReal rT, RtQuatSlerpArgandCache * sArgandCache)

    # #endif /* ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ) */

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif                          /* RTSLERP_H */
