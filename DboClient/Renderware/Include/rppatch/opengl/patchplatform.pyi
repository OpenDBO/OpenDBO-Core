# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatch/opengl/patchplatform.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatch/opengl/patchplatform.h` (117 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  patchplatform.h
#
# Purpose:
#

# #if !defined( PATCHPLATFORM_H )  (preprocessor? i barely know her)
PATCHPLATFORM_H = True

# #ifndef RPPATCH_H

# RWPUBLIC

#
# \defgroup rppatchopengl OpenGL
# \ingroup rppatch
#
# OpenGL patch pipeline extension.

# RWPUBLICEND

# #endif /* !RPPATCH_H */

# =====================================================================
# Includes
# =====================================================================


# =====================================================================
# Defines
# =====================================================================
# We need to add to PatchAtomicData

@dataclass  # was a struct
class openglTag:
    self.renderCallback: "RpAtomicCallBackRender" = None

EXTEND_PatchAtomicData = struct openglTag openglLocals

# We also need the constructor, etc

EXTEND_rpPatchAtomicConstructor = True
atomicData.openglLocals.renderCallback = None

EXTEND_rpPatchAtomicCopy = True
dstAtomicData.openglLocals.renderCallback \
= srcAtomicData.openglLocals.renderCallback


# =====================================================================
# Module specific type definitions
# =====================================================================

# #if !defined( RPPATCH_H )

# RWPUBLIC

#
# \ingroup rppatchopengl
# \ref RpPatchOpenGLPipeline rendering pipelines available within the
# \ref rppatch plugin. Use \ref RpPatchGetOpenGLPipeline to retrieve
# the \ref RxPipeline s.
class RpPatchOpenGLPipeline(IntEnum):
    rpNAPATCHOPENGLPIPELINE = 0

    rpPATCHOPENGLPIPELINEGENERIC = 1
    /**<OpenGL generic patch rendering pipeline. */ = auto()
    rpPATCHOPENGLPIPELINEMATFX = 2
    /**<OpenGL material effect patch rendering pipeline. */ = auto()
    rpPATCHOPENGLPIPELINESKINNED = 3
    /**<OpenGL skinned patch rendering pipeline. */ = auto()
    rpPATCHOPENGLPIPELINESKINMATFX = 4
    /**<OpenGL skinned material effect patch rendering pipeline. */ = auto()

    rpPATCHOPENGLPIPELINEMAX = auto()

    rpPATCHOPENGLPIPELINEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpPatchOpenGLPipeline = enum RpPatchOpenGLPipeline

# RWPUBLICEND

# #endif /* !defined( RPPATCH_H ) */

# =====================================================================
# Extern variables
# =====================================================================


# =====================================================================
# Extern function prototypes
# =====================================================================

# #if !defined( RPPATCH_H )

# RWPUBLIC

# #if defined( __cplusplus )
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* defined( __cplusplus ) */

    extern RxPipeline *
    RpPatchGetOpenGLPipeline( RpPatchOpenGLPipeline openglPipeline )

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# RWPUBLICEND

# #endif /* !defined( RPPATCH_H ) */

# #endif /* !defined( PATCHPLATFORM_H ) */
