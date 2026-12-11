# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rtpng.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rtpng.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : rtPng.h                                                       *
# *
# Purpose : Load PNG format files                                         *
# *

# #ifndef RTPNG_H  (preprocessor? i barely know her)
RTPNG_H = True

#
# \defgroup rtpng RtPNG
# \ingroup imageconversiontools
#
# PNG/Portable Network Graphics Image Format Toolkit for RenderWare.
#
# See also http://www.libpng.org/pub/png/

#
# Includes

# --- Include files ---
from rwcore import *  # noqa: F403 (it is fine)

from rtpng.rpe___.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    extern RwImage *RtPNGImageWrite(RwImage * image, const RwChar * imageName)
    extern RwImage *RtPNGImageRead(const RwChar * imageName)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RTPNG_H */
