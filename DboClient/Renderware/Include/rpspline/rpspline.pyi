# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpspline/rpspline.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpspline/rpspline.h` (142 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Structure for splines
#
#
# Copyright (c) Criterion Software Limited

# 
# 
# RenderWare(TM) Graphics Library
# 
# 

#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd.
# or Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. and Canon Inc. will not, under any
# circumstances, be liable for any lost revenue or other damages
# arising from the use of this file.
#
# Copyright (c) 1998. Criterion Software Ltd.
# All Rights Reserved.

#
# *
# Module  :    rpspline.h                                                 *
# *
# Purpose :    Spline operations                                          *
# *

# #ifndef RPSPLINE_H  (preprocessor? i barely know her)
RPSPLINE_H = True

#
# \defgroup rpspline RpSpline
# \ingroup mathtools
#
# Spline Plugin for RenderWare Graphics.

#
# Includes

# --- Include files ---
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpspline.rpe____.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

#
# Global Types

rpSPLINENAMELENGTH = (32)

RpSpline = struct RpSpline
#
# \ingroup rpspline
# \struct  RpSpline
# Spline object. This should be considered an opaque type.
# Use the RpSpline API functions to access.
@dataclass  # was a struct
class RpSpline:
    self.tType: "RwObject" = None
    /**< Internal Use */
    self.numCtrlPoints: "RwInt32" = None
    /**< Internal Use */
    self.nSplineType: "RwInt32" = None
    /**< Internal Use */
    self.pUser: "void" = None
    /**< Internal Use */
    self.ctrlPoints: "RwV3d" = None
    /**< Internal Use */
    self.caName = [None] * rpSPLINENAMELENGTH  # was RwChar[rpSPLINENAMELENGTH]
    /**< Internal Use */
    # Keep this at tail
    self.vPts = [None] * 1  # was RwV3d[1]
    /**< Internal Use */

# Spline types
rpSPLINETYPEOPENLOOPBSPLINE = (1) /* Bezier spline, open loop */
rpSPLINETYPECLOSEDLOOPBSPLINE = (2) /* Bezier spline, closed loop */

# Spline path types
rpSPLINEPATHSMOOTH = (10) /* Normal */
rpSPLINEPATHNICEENDS = (11) /* Slows down the path at the ends */

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # Opening the spline plugin
    extern RwBool RpSplinePluginAttach(void)

    # Creating and destroying splines
    extern RpSpline *RpSplineCreate(RwInt32 numCtrlPoints, RwInt32 type, RwV3d *ctrlPoints)
    extern RwBool RpSplineDestroy(RpSpline *spline)

    # Finding a point and its tangent vector on the spline
    extern RwV3d *RpSplineFindPosition(RpSpline *spline, RwInt32 path, RwReal where, RwV3d *pos, RwV3d *tangent)

    # Finding a frame on the spline
    extern RwReal RpSplineFindMatrix(RpSpline *spline, RwInt32 path, RwReal where, RwV3d *up, RwMatrix *matrix)
    # LEGACY-SUPPORT MACRO
    RpSplineFindFrame = RpSplineFindMatrix

    # Getting and setting the control points
    extern RwInt32 RpSplineGetNumControlPoints(const RpSpline *spline)
    extern RwV3d *RpSplineGetControlPoint(RpSpline *spline, RwInt32 control, RwV3d *point)
    extern RpSpline *RpSplineSetControlPoint(RpSpline *spline, RwInt32 control, RwV3d * point)

    # Copy a spline
    extern RpSpline *RpSplineClone(RpSpline *spline)

    # Spline reading and writing helper functions
    extern RpSpline *RpSplineRead(const RwChar *name)
    extern RwBool RpSplineWrite(RpSpline *spline, const RwChar *name)

    # Binary format
    extern RwUInt32 RpSplineStreamGetSize(const RpSpline *spline)
    extern RpSpline *RpSplineStreamRead(RwStream *stream)
    extern const RpSpline *RpSplineStreamWrite(const RpSpline *spline, RwStream *stream)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# #endif /* RPSPLINE_H */
