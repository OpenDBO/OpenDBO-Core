# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtsplpvs.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtsplpvs.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : rtsplpvs.h                                                    *
# *
# Purpose : To generate pvs data for a world froma spline                 *
# *

# #ifndef RTSPLINEPVS_H  (preprocessor? i barely know her)
RTSPLINEPVS_H = True

#
# \defgroup rtsplinepvs RtSplinePVS
# \ingroup pvs
#
# Spline PVS Toolkit for RenderWare.

#
# Includes

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rpspline import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Defines

#
# Global Types

#
# Function prototypes


# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    extern RpWorld *
    RtSplinePVSConstruct(RpWorld * world, RpSpline *spline, RwInt32 samples)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# for back compatibility
RtSplinePVSCreate = (_world, _raster, _zraster,
_mindist, _maxdist, _spline, _samples) \
def RtSplinePVSConstruct(_world, _spline, _samples):
    pass  # TODO(snake): port the rest of this


    # #endif                          /* RTSPLINEPVS_H */
