# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtmipk.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtmipk.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Mipmap K toolkit

#
# *
# Module  : rtmipk.h                                                      *
# *
# Purpose : To calculate mipmap K values for Sky                          *
# *

# #ifndef RTMIPK_H  (preprocessor? i barely know her)
RTMIPK_H = True

#
# \defgroup rtmipk RtMipmapK
# \ingroup mipmapping
#
# PlayStation 2 / Mipmap K Value Toolkit for RenderWare.

#
# Includes

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Defines

#
# Global Types

#
# Function prototypes

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern void RtMipKWorldCalculateKValues(RpWorld *world, RwCamera *camera)
    extern void RtMipKClumpCalculateKValues(RpClump *clump, RwCamera *camera)

    # #ifdef __cplusplus
# #endif  /* __cplusplus */

# RWPUBLICEND

# #endif /* RTMIPK_H */
