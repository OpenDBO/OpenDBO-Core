# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpitexd.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtpitexd.h` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  rtpitexd.h
#
# Purpose: Platform Independent Texture Dictionaries
#

# #if !defined( RTPITEXD_H )  (preprocessor? i barely know her)
RTPITEXD_H = True

#
# \defgroup rtpitexd RtPITexD
# \ingroup texturedictionaries
#
# Platform Independent Texture Dictionaries
#


# =====================================================================
# Includes
# =====================================================================
from rwcore import *  # noqa: F403 (it is fine)
from rtpitexd.rpe_____.__automatically_generated__. import *  # noqa: F403 (it is fine)


# =====================================================================
# Defines
# =====================================================================


# =====================================================================
# Module specific type definitions
# =====================================================================

# =====================================================================
# Extern variables
# =====================================================================


# =====================================================================
# Extern function prototypes
# =====================================================================

# #if defined( __cplusplus )
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* defined( __cplusplus ) */

    textureTKList: "RwPluginRegistry" = None

    # RWPUBLIC

    RwUInt32: "extern" = None
    RtPITexDictionaryStreamGetSize( const RwTexDictionary *texDict )

    extern RwTexDictionary *
    RtPITexDictionaryStreamRead( RwStream *stream )

    extern RwTexDictionary *
    RtPITexDictionaryStreamWrite( RwTexDictionary *texDict, RwStream *stream )

    # RWPUBLICEND

    void: "extern" = None
    _rwImageGammaUnCorrectArrayOfRGBA( RwRGBA * rgbaOut, RwRGBA * rgbaIn, RwInt32 numEls )

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# #endif /* !defined( RTPITEXD_H ) */
