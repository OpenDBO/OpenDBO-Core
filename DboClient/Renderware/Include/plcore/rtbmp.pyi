# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rtbmp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rtbmp.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : rtBMP.h                                                       *
# *
# Purpose : Load BMP format files                                         *
# *

# #ifndef RTBMP_H  (preprocessor? i barely know her)
RTBMP_H = True

#
# \defgroup rtbmp RtBMP
# \ingroup imageconversiontools
#
# BMP Image Format Toolkit for RenderWare.
#
# See also http://www.daubnet.com/formats/BMP.html

#
# Includes

# --- Include files ---
from rwcore import *  # noqa: F403 (it is fine)

from rtbmp.rpe___.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    extern RwImage *RtBMPImageWrite(RwImage * image, const RwChar * imageName)
    extern RwImage *RtBMPImageRead(const RwChar * imageName)


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RTBMP_H */
