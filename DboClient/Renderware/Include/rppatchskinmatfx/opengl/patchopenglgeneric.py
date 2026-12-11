# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskinmatfx/opengl/patchopenglgeneric.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatchskinmatfx/opengl/patchopenglgeneric.c` (142 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  patchopenglgeneric.c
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
from patchatomic import *  # noqa: F403 (it is fine)

from patchopengl import *  # noqa: F403 (it is fine)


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

# ---------------------------------------------------------------------
# Function: _rpPatchPipelinesCreate
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool
_rpPatchPipelinesCreate( RwUInt32 pipes )
    pipe: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "_rpPatchPipelinesCreate" ) )

    if 0 != (pipes & rpPATCHPIPELINEGENERIC):
        pipe = _rpPatchOpenGLCreateGenericPipe()
        RWASSERT( None != pipe )
        if None == pipe:
            RWRETURN( False )
        _rpPatchOpenGLPipeline(rpPATCHOPENGLPIPELINEGENERIC) = pipe
        RWASSERT( None != _rpPatchOpenGLPipeline(rpPATCHOPENGLPIPELINEGENERIC) )

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rpPatchPipelinesAttach
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RpAtomic *
_rpPatchPipelinesAttach( RpAtomic *atomic, RpPatchType type __RWUNUSED__ )
    patchMesh: "RpPatchMesh" = None

    openglPatchPipe: "RpPatchOpenGLPipeline" = None

    atomicData: "PatchAtomicData" = None

    curAtomicRenderCB: "RpAtomicCallBackRender" = None

    pipeline: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "_rpPatchPipelinesAttach" ) )

    RWASSERT( None != atomic )

    # get the patch mesh
    patchMesh = RpPatchAtomicGetPatchMesh( atomic )
    RWASSERT( None != patchMesh )

    openglPatchPipe = rpPATCHOPENGLPIPELINEGENERIC

    pipeline = RpPatchGetOpenGLPipeline( openglPatchPipe )
    RWASSERT( None != pipeline )

    atomic = RpAtomicSetPipeline( atomic, pipeline )
    RWASSERT( None != atomic )

    atomicData = PATCHATOMICGETDATA(atomic)

    curAtomicRenderCB = RpAtomicGetRenderCallBack( atomic )

    if curAtomicRenderCB != _rpPatchOpenGLAtomicRenderCB:
        atomicData.openglLocals.renderCallback = curAtomicRenderCB
        RpAtomicSetRenderCallBack( atomic, _rpPatchOpenGLAtomicRenderCB )

    RWRETURN( atomic )


# =====================================================================
# Static function definitions
# =====================================================================
