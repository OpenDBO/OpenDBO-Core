# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/common/palquant.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/common/palquant.h` (131 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : palquant.h                                                        *
# *
# Purpose :                                                               *
# *

# #ifndef PALQUANT_H  (preprocessor? i barely know her)
PALQUANT_H = True

#
# Includes
from baimage import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Defines

RWPALQUANT_MAXDEPTH = 8
RWPALQUANT_MAXCOLOR = (1<<RWPALQUANT_MAXDEPTH)

#
# Global Types

#
# \ingroup rwpalquant
# \struct RwPalQuant
# This opaque type is a structure that stores working data for the palette
# quantization functions. This contains the color quantization tree, which
# has a maximum depth set globally by \ref RwPalQuantSetMaxDepth.
#
# \see RwPalQuantInit
# \see RwPalQuantAddImage
# \see RwPalQuantResolvePalette
# \see RwPalQuantMatchImage
# \see RwPalQuantTerm
RwPalQuant = struct RwPalQuant

# #if (!defined(DOXYGEN))

_rwPalQuantRGBABox = struct _rwPalQuantRGBABox
_rwPalQuantOctNode = struct _rwPalQuantOctNode
_rwPalQuantLeafNode = struct _rwPalQuantLeafNode
_rwPalQuantBranchNode = struct _rwPalQuantBranchNode

@dataclass  # was a struct
class _rwPalQuantRGBABox:
    self.col0 = [None] * 4  # was RwInt32[4]
    /* min value, inclusive */
    self.col1 = [None] * 4  # was RwInt32[4]
    /* max value, exclusive */

@dataclass  # was a struct
class _rwPalQuantLeafNode:
    # Represents stats for both true leaf nodes and also branch nodes
    self.weight: "RwReal" = None
    /* Accumulated weight */
    RwRGBAReal ac; /* Accumulated (weight * color) */
    self.var: "RwReal" = None
    /* Weight * variance */
    self.palIndex: "RwUInt8" = None

@dataclass  # was a struct
class _rwPalQuantBranchNode:
    self.dir = [None] * 16  # was _rwPalQuantOctNode[16]

@dataclass  # was a struct
class _rwPalQuantOctNode:
    self.Leaf: "_rwPalQuantLeafNode" = None
    self.Branch: "_rwPalQuantBranchNode" = None

@dataclass  # was a struct
class RwPalQuant:
    self.Mcube = [None] * RWPALQUANT_MAXCOLOR  # was _rwPalQuantRGBABox[RWPALQUANT_MAXCOLOR]
    self.Mvv = [None] * RWPALQUANT_MAXCOLOR  # was RwReal[RWPALQUANT_MAXCOLOR]
    self.Mvol = [None] * RWPALQUANT_MAXCOLOR  # was _rwPalQuantLeafNode[RWPALQUANT_MAXCOLOR]
    self.root: "_rwPalQuantOctNode" = None
    self.cubefreelist: "RwFreeList" = None

# #endif /* (!defined(DOXYGEN)) */

#
# Function prototypes


# #ifdef    __cplusplus
extern "C"
    # #endif         /* __cplusplus */

    void: "extern" = None
    RwPalQuantSetMaxDepth(RwUInt32 depth)

    RwUInt32: "extern" = None
    RwPalQuantGetMaxDepth(void)

    RwBool: "extern" = None
    RwPalQuantInit(RwPalQuant *pq)

    void: "extern" = None
    RwPalQuantTerm(RwPalQuant *pq)


    void: "extern" = None
    RwPalQuantAddImage(RwPalQuant *pq, RwImage *img, RwReal weight)


    RwInt32: "extern" = None
    RwPalQuantResolvePalette(RwRGBA *palette, RwInt32 maxcols, RwPalQuant *pq)


    void: "extern" = None
    RwPalQuantMatchImage(RwUInt8 *dstpixels, RwInt32 dststride, RwInt32 dstdepth, RwBool dstPacked, RwPalQuant *pq, RwImage *img)

    # #ifdef    __cplusplus
# #endif         /* __cplusplus */

# RWPUBLICEND

# #endif /* PALQUANT_H */
