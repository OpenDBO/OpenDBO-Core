# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rtbary.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rtbary.h` (170 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : rtbary.h                                                      *
# *
# Purpose : Barycentric operations                                        *
# *

# #ifndef RTBARY_H  (preprocessor? i barely know her)
RTBARY_H = True

#
# \defgroup rtbary RtBary
# \ingroup mathtools
#
# Barycentric Toolkit for RenderWare.


#
# Includes

import rwcore  # surely this is on PyPI

import rtbary.rpe__________.__automatically_generated_header_file__.  # surely this is on PyPI

# #if (!defined(BARY_EPSILON))
BARY_EPSILON = (((RwReal)1)/((1<<10)))
# #endif /* (!defined(BARY_EPSILON)) */

WithinEpsilonOfZero = lambda _x, _epsilon: None
((-(_epsilon) < (_x)) and ((_x) < (_epsilon)))

#
# Global types

#
# \ingroup rtbary
# \ref RtBaryV4d
# typedef for the 4 element homogeneous row of a transform matrix mapping
# a point from Cartesian space to the barycentric space defined by a triangle.
RtBaryV4d = RwReal

#
# \ingroup rtbary
# \ref RtBaryTransform
# typedef for the 4x4 homogeneous transform matrix mapping a point
# from Cartesian space to the barycentric space defined by a triangle.
RtBaryTransform = RtBaryV4d

#
# Defines

RtBaryV3dFromWeightsMacro = lambda _out, _b, _v0, _v1, _v2: None
MACRO_START \
{ \
(_out).x = ( ((_v0).x * (_b)[0]) + \ ((_v1).x * (_b)[1]) + \ ((_v2).x * (_b)[2]) ); \
(_out).y = ( ((_v0).y * (_b)[0]) + \ ((_v1).y * (_b)[1]) + \ ((_v2).y * (_b)[2]) ); \
(_out).z = ( ((_v0).z * (_b)[0]) + \ ((_v1).z * (_b)[1]) + \ ((_v2).z * (_b)[2]) ); \
\
MACRO_STOP

RtBaryWeightsFromV3dMacro = lambda _out, _m, _in: None
MACRO_START \
{ \
(_out)[0] = ( (_m)[0][0] * (_in).x + \ (_m)[1][0] * (_in).y + \ (_m)[2][0] * (_in).z + \ (_m)[3][0] ); \
(_out)[1] = ( (_m)[0][1] * (_in).x + \ (_m)[1][1] * (_in).y + \ (_m)[2][1] * (_in).z + \ (_m)[3][1] ); \
(_out)[2] = ( (_m)[0][2] * (_in).x + \ (_m)[1][2] * (_in).y + \ (_m)[2][2] * (_in).z + \ (_m)[3][2] ); \
(_out)[3] = ( (_m)[0][3] * (_in).x + \ (_m)[1][3] * (_in).y + \ (_m)[2][3] * (_in).z + \ (_m)[3][3] ); \
\
MACRO_STOP

RtBaryWeightsFromEdgeMacro = lambda _out, _m, _in: None
MACRO_START \
{ \
(_out)[0] = ( (_m)[0][0] * (_in).x + \ (_m)[1][0] * (_in).y + \ (_m)[2][0] * (_in).z ); \
(_out)[1] = ( (_m)[0][1] * (_in).x + \ (_m)[1][1] * (_in).y + \ (_m)[2][1] * (_in).z ); \
(_out)[2] = ( (_m)[0][2] * (_in).x + \ (_m)[1][2] * (_in).y + \ (_m)[2][2] * (_in).z ); \
(_out)[3] = ( (_m)[0][3] * (_in).x + \ (_m)[1][3] * (_in).y + \ (_m)[2][3] * (_in).z ); \
\
MACRO_STOP


# #if (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ))

RtBaryV3dFromWeights = lambda _out, _b, _v0, _v1, _v2: None
def RtBaryV3dFromWeightsMacro(_out, _b, _v0, _v1, _v2):

    RtBaryWeightsFromV3d = lambda _out, _m, _in: None
    def RtBaryWeightsFromV3dMacro(_out, _m, _in):

        # #endif /* (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )) */

        #
        # Function prototypes

        # #ifdef    __cplusplus
        extern "C"
    # #endif                          /* __cplusplus */

    void: "extern" = None
    RtBaryNormalize(RtBaryTransform bary)

    RwBool: "extern" = None
    RtBaryGetTransform(RtBaryTransform m, RwReal * const area, const RwV3d * const v0, const RwV3d * const v1, const RwV3d * const v2)

    # #if ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )

    void: "extern" = None
    RtBaryV3dFromWeights(RwV3d * const out, const RtBaryV4d weights, const RwV3d * const v0, const RwV3d * const v1, const RwV3d * const v2)

    void: "extern" = None
    RtBaryWeightsFromV3d(RtBaryV4d out, RtBaryTransform mat, const RwV3d * const in)

    void: "extern" = None
    RtBaryWeightsFromEdge(RtBaryV4d out, RtBaryTransform mat, const RwV3d * const in)

    # #endif   /* ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ) */

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* RTBARY_H */
