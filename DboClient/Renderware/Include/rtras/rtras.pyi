# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtras/rtras.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtras/rtras.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : rtRAS.h                                                       *
# *
# Purpose : Load RAS format files                                         *
# *

# #ifndef RTRAS_H  (preprocessor? i barely know her)
RTRAS_H = True

#
# \defgroup rtras RtRAS
# \ingroup imageconversiontools
#
# RAS/Sun Raster File Format Image Format Toolkit for RenderWare.
#
# See also http://www.sworks.com/hollasch/cgindex/formats/sunraster.html
#

#
# Includes

# --- Include files ---
from rwcore import *  # noqa: F403 (it is fine)

from rtras.rpe___.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    extern RwImage *RtRASImageWrite(RwImage * image, const RwChar * imageName)
    extern RwImage *RtRASImageRead(const RwChar * imageName)

    extern void _rwImageGammaUnCorrectArrayOfRGBA(RwRGBA * rgbaOut, RwRGBA * rgbaIn, RwInt32 numEls)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RTRAS_H */
