# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtmipkpatch/rtmipk.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtmipkpatch/rtmipk.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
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
