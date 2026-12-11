# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rtnormmap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rtnormmap.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   rtnormmap.h                                                -*
# -                                                                         -*
# -  Purpose :   Normal Maps toolkit public API                             -*
# -                                                                         -*
# ===========================================================================

# #if (!defined(RTNORMMAP_H))  (preprocessor? i barely know her)
RTNORMMAP_H = True

#
# \defgroup rtnormmap RtNormMap
# \ingroup lighting
#
# Normal Maps Toolkit for RenderWare.

#
# Includes

# --- Include files ---
from rwcore import *  # noqa: F403 (it is fine)

from rtnormmap.rpe___.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    extern RwImage *
    RtNormMapCreateFromImage(RwImage *image, RwBool clamp, RwReal bumpiness)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif                          /* (!defined(RTNORMMAP_H)) */
