# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/rttiff.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rttiff/rttiff.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : rttiff.h                                                       *
# *
# Purpose : Load TIFF format files                                         *
# *

# #ifndef RWTIFF_H  (preprocessor? i barely know her)
RWTIFF_H = True

#
# \defgroup rttiff RtTIFF
# \ingroup imageconversiontools
#
# TIFF/Tag Image File Format Image Format Toolkit for RenderWare.
#
# See also http://www.libtiff.org

#
# Includes

# --- Include files ---
from rwcore import *  # noqa: F403 (it is fine)

from rttiff.rpe___.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    extern RwImage *RtTIFFImageRead(const RwChar *imageName)

    # stream function
    extern RwImage *RtTIFFImageReadStream(RwStream *stream, const RwChar * imageName)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RWTIFF_H */
