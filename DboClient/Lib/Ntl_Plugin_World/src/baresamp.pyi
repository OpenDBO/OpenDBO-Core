# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/baresamp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/baresamp.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : baresamp.h                                                    *
# *
# Purpose : Re-sampling images                                             *
# *

# #ifndef RWRESAMP_H  (preprocessor? i barely know her)
RWRESAMP_H = True

#
# Includes

from baimage import *  # noqa: F403 (it is fine)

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

    extern RwImage *RwImageResample(RwImage *dstImage, const RwImage *srcImage)
    extern RwImage *RwImageCreateResample(const RwImage *srcImage, RwInt32 width, RwInt32 height)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RWRESAMP_H */
