# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/rtpng.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtpng/rtpng.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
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
    # New API for memory stream
    extern RwImage *RtPNGImageReadStream(RwStream * stream)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RTPNG_H */
