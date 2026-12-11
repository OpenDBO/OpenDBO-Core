# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Toon/toon/toonmaterial.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Toon/toon/toonmaterial.h` (108 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File: toonmaterial.c
#
# Purpose: A short description of the file.
#
# Copyright (c) 2002 Criterion Software Ltd.
#

# #ifndef TOONMATERIAL_H  (preprocessor? i barely know her)
TOONMATERIAL_H = True

#
# Includes
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from toon import *  # noqa: F403 (it is fine)
from toonpaint import *  # noqa: F403 (it is fine)

# RWPUBLIC
#
# Defines
RPTOONMATERIALGETDATA = lambda materialInstance: None
((RpToonMaterial **) \ ((materialInstance) + \ _rpToonGlobals.materialOffset))

RPTOONMATERIALGETCONSTDATA = lambda materialInstance: None
((const RpToonMaterial * const *) \ ((materialInstance) + \ _rpToonGlobals.materialOffset))

#
# Enums

#
# Typedef Enums

#
# Typedef Structs
#
# \ingroup rptoonmaterial
# \struct RpToonMaterial
#
# RpToon keeps a \ref RpToonPaint name here to identify paints associated with a material
# for streaming.
# This should be considered an opaque type.
# Use the RpToon API functions to access.
#
RpToonMaterial = struct RpToonMaterial

#
# Function Pointers

#
# Structs
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpToonMaterial:
    self.overrideGeometryPaint: "RwBool" = None
    self.paintName = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]
    self.paint: "RpToonPaint" = None
    self.silhouetteInkID: "RwInt32" = None
# #endif /* (!defined(DOXYGEN)) */
# RWPUBLICEND

# RWPUBLIC
# #ifdef     __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif  /* __cplusplus */
    # RWPUBLICEND

    # RWPUBLIC
    #
    # Global Variables

    #
    # Function prototypes
    extern RpToonMaterial *RpToonMaterialCreate(void)
    extern void RpToonMaterialDestroy(RpToonMaterial *mat)

    extern void RpToonMaterialSetPaintID(RpMaterial *mat, const RwChar *name)
    # RWPUBLICEND

    extern RwBool _rpToonMaterialPluginAttach(void)

    # RWPUBLIC
    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# RWPUBLICEND

# #endif /* TOONMATERIAL_H */
