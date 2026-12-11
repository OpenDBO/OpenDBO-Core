# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatch/opengl/patchplatform.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatch/opengl/patchplatform.c` (95 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  patchplatform.c
#
# Purpose:
#

# =====================================================================
# Includes
# =====================================================================
from rwcore import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from patch import *  # noqa: F403 (it is fine)


# =====================================================================
# Defines
# =====================================================================


# =====================================================================
# Module specific type definitions
# =====================================================================


# =====================================================================
# Static variables
# =====================================================================

# =====================================================================
# Global variables
# =====================================================================


# =====================================================================
# Static function prototypes
# =====================================================================


# =====================================================================
# Global function definitions
# =====================================================================

#
# \ingroup rppatchopengl
# \ref RpPatchGetOpenGLPipeline returns a pointer to the \ref RxPipeline that has
# been created for the specific type of patch renderer. \e openglPipeline can
# be one of \ref RpPatchOpenGLPipeline.
#
# The \ref rppatch plugin must be attached before using this function.
#
# \param openglPipeline \ref RpPatchOpenGLPipeline
#
# \return Pointer to the \ref RxPipeline associated with the specified patch renderer.
#
# \see RpPatchAtomicSetType
# \see RpPatchAtomicGetType
RxPipeline *
def RpPatchGetOpenGLPipeline(openglPipeline):
    pipeline: "RxPipeline" = None


    RWAPIFUNCTION( RWSTRING( "RpPatchGetOpenGLPipeline" ) )

    RWASSERT( 0 < _rpPatchGlobals.module.numInstances )
    RWASSERT( rpNAPATCHOPENGLPIPELINE < openglPipeline )
    RWASSERT( rpPATCHOPENGLPIPELINEMAX > openglPipeline )

    pipeline = _rpPatchOpenGLPipeline( openglPipeline )

    RWRETURN( pipeline )


# =====================================================================
# Static function definitions
# =====================================================================

# ---------------------------------------------------------------------
# Function:
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
