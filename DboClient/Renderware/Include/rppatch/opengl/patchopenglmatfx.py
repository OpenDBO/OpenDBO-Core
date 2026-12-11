# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatch/opengl/patchopenglmatfx.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatch/opengl/patchopenglmatfx.c` (214 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  patchopenglmatfx.c
#
# Purpose:
#

# =====================================================================
# Includes
# =====================================================================
from rwcore import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpmatfx import *  # noqa: F403 (it is fine)

from patch import *  # noqa: F403 (it is fine)
from patchatomic import *  # noqa: F403 (it is fine)
from patchmatfx import *  # noqa: F403 (it is fine)

from patchopengl import *  # noqa: F403 (it is fine)
from patchopenglmatfx import *  # noqa: F403 (it is fine)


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

    if 0 != (pipes & rpPATCHPIPELINEMATFX):
        pipe = _rpMatFXOpenGLAtomicPipelineCreate()
        RWASSERT( None != pipe )
        if None == pipe:
            RWRETURN( False )

        pipe.pluginId = rwID_PATCHPLUGIN
        pipe.pluginData = rpPATCHTYPEMATFX

        _rpPatchOpenGLPipeline(rpPATCHOPENGLPIPELINEMATFX) = pipe
        RWASSERT( None != _rpPatchOpenGLPipeline(rpPATCHOPENGLPIPELINEMATFX) )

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
_rpPatchPipelinesAttach( RpAtomic *atomic, RpPatchType type )
    patchMesh: "RpPatchMesh" = None

    matfxEnabled: "RwBool" = None

    openglPatchPipe: "RpPatchOpenGLPipeline" = None

    atomicData: "PatchAtomicData" = None

    curAtomicRenderCB: "RpAtomicCallBackRender" = None

    pipeline: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "_rpPatchPipelinesAttach" ) )

    RWASSERT( None != atomic )

    # get the patch mesh
    patchMesh = RpPatchAtomicGetPatchMesh( atomic )
    RWASSERT( None != patchMesh )

    # has the patch mesh got MatFX data?
    matfxEnabled = (rpMATFXEFFECTNULL != _rpPatchMeshSearchForEffect(patchMesh))

    # do we have a hint?
    if rpNAPATCHTYPE == type:
        if False == matfxEnabled:
            openglPatchPipe = rpPATCHOPENGLPIPELINEGENERIC
        else:
            openglPatchPipe = rpPATCHOPENGLPIPELINEMATFX
    else:
        match type:
            case rpPATCHTYPEGENERIC:
                case rpPATCHTYPESKIN:
                    openglPatchPipe = rpPATCHOPENGLPIPELINEGENERIC
            break

            case rpPATCHTYPEMATFX:
                case rpPATCHTYPESKINMATFX:
                    openglPatchPipe = rpPATCHOPENGLPIPELINEMATFX
            break

            case _:
                openglPatchPipe = rpNAPATCHOPENGLPIPELINE

    RWASSERT( rpNAPATCHOPENGLPIPELINE < openglPatchPipe )
    RWASSERT( rpPATCHOPENGLPIPELINEMAX > openglPatchPipe )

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

# ---------------------------------------------------------------------
# Function:
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
