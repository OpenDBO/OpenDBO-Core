# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskin2/opengl/skinplatform.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpskin2/opengl/skinplatform.h` (108 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  skinplatform.h
#
# Purpose:
#

# #if !defined( SKINPLATFORM_H )  (preprocessor? i barely know her)
SKINPLATFORM_H = True

# RWPUBLIC

#
# \defgroup rpskinopengl OpenGL
# \ingroup rpskin
#
# OpenGL skin pipeline extension.

#
# \defgroup rpskinopenglfeatures Features
# \ingroup rpskinopengl
#
# OpenGL skin pipeline features.

#
# \defgroup rpskinopenglrestrictions Restrictions
# \ingroup rpskinopengl
#
# OpenGL skin pipeline restrictions.

#
# \defgroup rpskinbonelimit Bone limit
# \ingroup rpskinopenglrestrictions
#
# \par Bone limit
# The bone limit is 256 as skinning is performed on the CPU.
#

# RWPUBLICEND

# =====================================================================
# Includes
# =====================================================================


# =====================================================================
# Defines
# =====================================================================


# =====================================================================
# Module specific type definitions
# =====================================================================

# RWPUBLIC

#
# \ingroup rpskinopengl
# \ref RpSkinOpenGLPipeline rendering pipelines available within
# the \ref RpSkin plugin. Use \ref RpSkinGetOpenGLPipeline to
# retrieve the \ref RxPipeline's.
class RpSkinOpenGLPipeline(IntEnum):
    rpNASKINOPENGLPIPELINE = 0
    rpSKINOPENGLPIPELINEGENERIC = 1
    /**<OpenGL skin rendering pipeline. */ = auto()
    rpSKINOPENGLPIPELINEMATFX = 2
    /**<OpenGL material effect skin rendering pipeline.*/ = auto()
    rpSKINOPENGLPIPELINETOON = 3
    /**<OpenGL toon skin rendering pipeline.*/ = auto()
    rpSKINOPENGLPIPELINEMATFXTOON = 4
    /**<OpenGL toon matfx skin rendering pipeline not supported.*/ = auto()
    rpSKINOPENGLPIPELINEMAX = auto()
    rpSKINOPENGLPIPELINEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpSkinOpenGLPipeline = enum RpSkinOpenGLPipeline

# RWPUBLICEND


# =====================================================================
# Extern variables
# =====================================================================


# =====================================================================
# Extern function prototypes
# =====================================================================

# RWPUBLIC

# #if defined( __cplusplus )
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* defined( __cplusplus ) */

    extern RxPipeline *
    RpSkinGetOpenGLPipeline( RpSkinOpenGLPipeline openglPipeline )

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# RWPUBLICEND

# #endif /* !defined( SKINPLATFORM_H ) */
