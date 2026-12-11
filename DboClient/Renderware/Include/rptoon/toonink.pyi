# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rptoon/toonink.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rptoon/toonink.h` (215 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File: toonink.c
#
# Purpose: A short description of the file.
#
# Copyright (c) 2002 Criterion Software Ltd.
#

# #ifndef TOONINK_H  (preprocessor? i barely know her)
TOONINK_H = True

#
# Includes
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

#
# Defines

#
# Enums

#
# Typedef Enums

#
# Typedef Structs
# RWPUBLIC
#
# \ingroup rptoon
# \struct RpToonInk
#
# Attributes describing how to draw the edges of toon objects are stored here.
# This should be considered an opaque type.
# Use the RpToon API functions to access.
#
RpToonInk = struct RpToonInk

#
# \ingroup rptoon
# \struct RpToonInkDictionary
#
# Collections of RpToonInks can be stored here and searched
# for by name.  Behavior and functionality is similar to that
# of \ref RwTexDictionary.
# This should be considered an opaque type.
# Use the RpToon API functions to access.
#
RpToonInkDictionary = struct RpToonInkDictionary

rpToonInkID = struct rpToonInkID
# RWPUBLICEND

# RWPUBLIC
#
# Function Pointers
#
# \ingroup rptooninkdictionary
# \ref RpToonInkCallBack
# represents the function called from \ref RpToonInkDictionaryForAllInks
# for all inks in a given paint dictionary. This function should
# return the current ink to indicate success. The callback may return
# NULL to terminate further callbacks on the ink dictionary.
#
# \param  ink   Pointer to the current ink.
#
# \param  data   User-defined data pointer.
#
# \return Pointer to the current ink or NULL
#
# \see RpToonInkDictionaryForAllInks
# typedef RpToonInk * (RpToonInkCallBack)(RpToonInk *ink, void *data)

#
# Structs
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpToonInkID:
    self.name = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]

struct RpToonInk /* groups of edges point to one - per material? per atomic? */
    refCount: "RwInt32" = None

    # ---------- persistent stuff that's streamed --------------------------------

    name = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]

    overallThickness: "RwReal" = None
    /**/
    color: "RwRGBA" = None

    perspectiveScale: "RwReal" = None
    /* vertices at front of object are scaled by perspectiveScale, back by 1 */

    farScale: "RwReal" = None
    /* as bound sphere center approaches far clip, it's scaled by farScale */

    #
    # Other interesting features might be textures, exterior color,
    # blending modes, stroke based properties...

    # ---------- temporaries used during the rendering process -------------------

    # stores factored coefficients for perspective scale effect
    RwReal perspectiveScale_a, perspectiveScale_b, perspectiveScale_zMin

    farScale_factor: "RwReal" = None
    farScale_creasefactor: "RwReal" = None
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
    # INK
    # Create & Destroy
    extern RpToonInk *RpToonInkCreate(void)
    extern void RpToonInkDestroy(RpToonInk *ink)

    # Add ref
    extern void RpToonInkAddRef(RpToonInk *ink)

    # Read & Write
    extern RpToonInk *RpToonInkStreamRead(RwStream *stream)
    extern const RpToonInk *RpToonInkStreamWrite(const RpToonInk *ink, RwStream *stream)

    # Get & Set Thickness
    extern RwReal RpToonInkGetOverallThickness(const RpToonInk *ink)
    extern void RpToonInkSetOverallThickness(RpToonInk *ink, RwReal thickness)

    # Get & Set Color
    extern RwRGBA RpToonInkGetColor(const RpToonInk *ink)
    extern void RpToonInkSetColor(RpToonInk *ink, RwRGBA color)

    # Get & Set Name
    extern const RwChar *RpToonInkGetName(const RpToonInk *ink)
    extern void RpToonInkSetName(RpToonInk *ink, const RwChar *name)

    # Get & Set Perspective Scale
    extern RwReal RpToonInkGetPerspectiveScale(const RpToonInk *ink)
    extern void RpToonInkSetPerspectiveScale(RpToonInk *ink, RwReal perspectiveScale)

    # Get & Set Far Scale
    extern RwReal RpToonInkGetFarScale(const RpToonInk *ink)
    extern void RpToonInkSetFarScale(RpToonInk *ink, RwReal farScale)

    # INK DICTIONARY
    # Create & Destroy
    extern RpToonInkDictionary *RpToonInkDictionaryCreate(void)
    extern void RpToonInkDictionaryDestroy(RpToonInkDictionary *inkDictionary)

    # Add & Remove Ink
    extern RpToonInkDictionary *
    RpToonInkDictionaryAddInk(RpToonInkDictionary *inkDictionary, RpToonInk *ink)
    void: "extern" = None
    RpToonInkDictionaryRemoveInk(RpToonInkDictionary *inkDictionary, RpToonInk *ink)

    # Find Named
    extern RpToonInk *
    RpToonInkDictionaryFindNamedInk(const RpToonInkDictionary *inkDictionary, const RwChar *name)

    # For all Inks
    void: "extern" = None
    RpToonInkDictionaryForAllInks(const RpToonInkDictionary *inkDictionary, RpToonInkCallBack *inkCB, void *data)

    # Read & Write
    extern RpToonInkDictionary *
    RpToonInkDictionaryStreamRead(RwStream *stream)
    extern const RpToonInkDictionary *
    RpToonInkDictionaryStreamWrite(const RpToonInkDictionary *inkDictionary, RwStream *stream)

    # RWPUBLICEND

    # RWPUBLIC
    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# RWPUBLICEND

# #endif /* TOONINK_H */
