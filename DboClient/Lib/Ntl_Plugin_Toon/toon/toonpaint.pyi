# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Toon/toon/toonpaint.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Toon/toon/toonpaint.h` (204 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File: toonpaint.c
#
# Purpose: A short description of the file.
#
# Copyright (c) 2002 Criterion Software Ltd.
#

# #ifndef TOONPAINT_H  (preprocessor? i barely know her)
TOONPAINT_H = True

#
# Includes
from rwcore import *  # noqa: F403 (it is fine)

#
# Defines

# RWPUBLIC
#
# Enums
#
# \ingroup rptoonpaint
# \ref RpToonPaintType defines the different ways a toon paint can
# be rendered. Once a paint has been created, it's type can be changed
# with \ref RpToonPaintSetType and queried with \ref RpToonPaintGetType.
class RpToonPaintType(IntEnum):
    RPTOON_PAINTTYPE_FLAT = 0
    /**<Flat shading = auto()
    material and texture color is fully bright */ = auto()
    RPTOON_PAINTTYPE_TOONSHADE = auto()
    /**<Toon shading = auto()
    material and texture color blended against shading texture */ = auto()
    RPTOON_PAINTTYPE_COUNT = auto()
    /**<Count of paint types */ = auto()
    RPTOON_PAINTTYPE_FORCEENUMSIZEINT = RWFORCEENUMSIZEINT

#
# Typedef Enums
RpToonPaintType = enum RpToonPaintType

#
# Typedef Structs
rpToonPaintID = struct rpToonPaintID

#
# \ingroup rptoon
# \struct RpToonPaint
#
# Attributes describing how to draw the fill/shading
# of toon objects are stored here.
# This should be considered an opaque type.
# Use the RpToon API functions to access.
#
RpToonPaint = struct RpToonPaint

#
# \ingroup rptoon
# \struct RpToonPaintDictionary
#
# Collections of RpToonPaints can be stored here and searched
# for by name.  Behavior and functionality is similar to that
# of \ref RwTexDictionary.
# This should be considered an opaque type.
# Use the RpToon API functions to access.
#
RpToonPaintDictionary = struct RpToonPaintDictionary

#
# Function Pointers
#
# \ingroup rptoonpaintdictionary
# \ref RpToonPaintCallBack
# represents the function called from \ref RpToonPaintDictionaryForAllPaints
# for all paints in a given paint dictionary. This function should
# return the current paint to indicate success. The callback may return
# NULL to terminate further callbacks on the paint dictionary.
#
# \param  paint   Pointer to the current texture.
#
# \param  data   User-defined data pointer.
#
# \return Pointer to the current paint or NULL
#
# \see RpToonPaintDictionaryForAllPaints
# typedef RpToonPaint * (RpToonPaintCallBack)(RpToonPaint *paint, void *data)

#
# Structs
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpToonPaintID:
    self.name = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]

struct RpToonPaint /* groups of triangles point to one. Store per material? per atomic? per light??? */
    refCount: "RwInt32" = None

    type: "RpToonPaintType" = None

    name = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]

    # texture gradient - diffuse
    gradient: "RwTexture" = None

    #
    # Other interesting features might be specular reflection, god knows what...
    # keep an open mind.
# #endif /* (!defined(DOXYGEN)) */
# RWPUBLICEND

# RWPUBLIC
# #ifdef     __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif  /* __cplusplus */
    # RWPUBLICEND

    #
    # Global Variables

    # RWPUBLIC
    #
    # Function prototypes
    # PAINT
    # Create & Destroy
    extern RpToonPaint * RpToonPaintCreate(void)
    extern void RpToonPaintDestroy(RpToonPaint *paint)

    # Add ref
    extern void RpToonPaintAddRef(RpToonPaint *paint)

    # Get & Set Type
    extern RpToonPaintType RpToonPaintGetType(const RpToonPaint *paint)
    extern void RpToonPaintSetType(RpToonPaint *paint, RpToonPaintType type)

    # Get & Set Name
    extern const RwChar *RpToonPaintGetName(const RpToonPaint *paint)
    extern void RpToonPaintSetName(RpToonPaint *paint, const RwChar *name)

    # Get & Set Gradient Texture
    extern RwTexture *RpToonPaintGetGradientTexture(const RpToonPaint *paint)
    extern void RpToonPaintSetGradientTexture(RpToonPaint *paint, RwTexture *texture)

    # Read & Write
    extern RpToonPaint *RpToonPaintStreamRead(RwStream *stream)
    extern const RpToonPaint *RpToonPaintStreamWrite(const RpToonPaint *paint, RwStream *stream)


    # PAINT DICTIONARY
    # Create & Destroy
    extern RpToonPaintDictionary *RpToonPaintDictionaryCreate(void)
    extern void RpToonPaintDictionaryDestroy(RpToonPaintDictionary *paintDictionary)

    # Add & Remove Paint
    extern RpToonPaintDictionary *
    RpToonPaintDictionaryAddPaint(RpToonPaintDictionary *paintDictionary, RpToonPaint *paint)
    void: "extern" = None
    RpToonPaintDictionaryRemovePaint(RpToonPaintDictionary *paintDictionary, RpToonPaint *paint)

    # Find named
    extern RpToonPaint *
    RpToonPaintDictionaryFindNamedPaint(const RpToonPaintDictionary *paintDictionary, const RwChar *name)

    # For all Paints
    void: "extern" = None
    RpToonPaintDictionaryForAllPaints(const RpToonPaintDictionary *paintDictionary, RpToonPaintCallBack *paintCB, void *data)

    # Read & Write
    extern RpToonPaintDictionary *
    RpToonPaintDictionaryStreamRead(RwStream *stream)
    extern const RpToonPaintDictionary *
    RpToonPaintDictionaryStreamWrite(const RpToonPaintDictionary *paintDictionary, RwStream *stream)
    # RWPUBLICEND

    # RWPUBLIC
    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# RWPUBLICEND

# #endif /* TOONPAINT_H */
