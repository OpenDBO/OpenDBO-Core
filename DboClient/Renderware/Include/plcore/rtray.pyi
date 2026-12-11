# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rtray.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rtray.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : rtray.h                                                       *
# *
# Purpose : Picking with rays                                             *
# *

# #ifndef RTRAY_H  (preprocessor? i barely know her)
RTRAY_H = True

#
# \defgroup rtray RtRay
# \ingroup mathtools
#
# Line Toolkit for RenderWare.

#
# Includes

from rwcore import *  # noqa: F403 (it is fine)
from rtray.rpe____.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

#
# Defines


#
# Global Types


# RWPUBLIC
#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Line intersections
    extern RwReal RtLineTriangleIntersectionTest(RwLine *line, RwV3d *normal, RwV3d *v0, RwV3d *v1, RwV3d *v2)
    extern RwBool RtLineSphereIntersectionTest(RwLine *line, RwSphere *sphere, RwReal *centerDist)

    # Line clipping
    extern RwLine *RtLineClipPlane(RwLine *line, RwPlane *plane)
    extern RwLine *RtLineClipBBox(RwLine *line, RwBBox *box)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RTRAY_H */
