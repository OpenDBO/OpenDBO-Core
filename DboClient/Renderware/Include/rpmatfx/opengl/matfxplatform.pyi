# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmatfx/opengl/matfxplatform.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpmatfx/opengl/matfxplatform.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  matfxplatform.h
#
# Purpose:
#

# #if !defined( MATFXPLATFORM_H )  (preprocessor? i barely know her)
MATFXPLATFORM_H = True

# RWPUBLIC

#
# \defgroup rpmatfxopengl OpenGL
# \ingroup rpmatfx
#
# OpenGL specific documentation.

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
# \ingroup rpmatfxopengl
# \ref RpMatFXOpenGLPipeline
class RpMatFXOpenGLPipeline(IntEnum):
    rpNAMATFXOPENGLPIPELINE = 0
    rpMATFXOPENGLATOMICPIPELINE = 1
    /**<OpenGL atomic material effect rendering pipeline. */ = auto()
    rpMATFXOPENGLWORLDSECTORPIPELINE = 2
    /**<OpenGL world sector material effect rendering pipeline. */ = auto()
    rpMATFXOPENGLPIPELINEMAX = auto()
    rpMATFXOPENGLPIPELINEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RpMatFXOpenGLPipeline = enum RpMatFXOpenGLPipeline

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
    RpMatFXGetOpenGLPipeline( RpMatFXOpenGLPipeline openglPipeline )

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# RWPUBLICEND

# #endif /* !defined( MATFXPLATFORM_H ) */
