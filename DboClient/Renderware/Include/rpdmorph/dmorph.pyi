# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpdmorph/dmorph.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpdmorph/dmorph.h` (95 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File: dmorph.h
#
# Purpose: A short description of the file.
#
# Copyright (c) 2002 Criterion Software Ltd.
#

# #ifndef DMORPH_H  (preprocessor? i barely know her)
DMORPH_H = True

# RWPUBLIC
#
# \defgroup rpdmorph RpDMorph
# \ingroup deltamorphing
#
# Delta Morphing Plugin for RenderWare Graphics.
# RWPUBLICEND

#
# Includes
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from dmphgeom import *  # noqa: F403 (it is fine)
from dmphintp import *  # noqa: F403 (it is fine)

#
# Defines

#
# Enums

#
# Typedef Enums

#
# Typedef Structs

#
# Function Pointers

#
# Structs
# RWPUBLIC
# #ifdef     __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif  /* __cplusplus */
    # RWPUBLICEND

    #
    # Global Variables
    rpDMorphModule: "RwModuleInfo" = None

    #
    # Function prototypes
    # #if defined(PLATFORM_PIPELINES)
    extern RwBool _rpDMorphPipelinesCreate(RwUInt32 type)
    extern RwBool _rpDMorphPipelinesDestroy(void)
    extern RpAtomic *_rpDMorphPipelinesAttach(RpAtomic *atomic, RpDMorphType type)
    # #endif /* defined(PLATFORM_PIPELINES) */

    # #if defined(PLATFORM_STREAM)
    extern RwInt32 _rwDMorphGeometryNativeStreamSize(const RpGeometry *geometry)
    # #endif /* defined(PLATFORM_STREAM) */

    # #if defined(PLATFORM_GEOM_DTOR)
    void: "extern" = None
    _rpDMorphGeometryDtor(rpDMorphGeometryData *geometryData)
    # #endif /* defined(PLATFORM_GEOM_DTOR) */

    # RWPUBLIC
    extern RwBool RpDMorphPluginAttach( void )

    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# RWPUBLICEND

# #endif /* DMORPH_H */
