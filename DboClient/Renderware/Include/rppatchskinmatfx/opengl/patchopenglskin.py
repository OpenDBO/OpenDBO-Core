# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskinmatfx/opengl/patchopenglskin.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatchskinmatfx/opengl/patchopenglskin.c` (219 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  patchopenglskin.c
#
# Purpose:
#

# =====================================================================
# Includes
# =====================================================================
from rwcore import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpskin import *  # noqa: F403 (it is fine)

from patch import *  # noqa: F403 (it is fine)
from patchatomic import *  # noqa: F403 (it is fine)
from patchgeom import *  # noqa: F403 (it is fine)
from patchskin import *  # noqa: F403 (it is fine)

from patchopengl import *  # noqa: F403 (it is fine)
from patchopenglskin import *  # noqa: F403 (it is fine)
from patchopenglskinrender import *  # noqa: F403 (it is fine)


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

    if 0 != (pipes & rpPATCHPIPELINESKINNED):
        pipe = _rpSkinOpenGLPipelineCreate( rpSKINTYPEGENERIC, None )
        RWASSERT( None != pipe )
        if None == pipe:
            RWRETURN( False )

        pipe.pluginId = rwID_PATCHPLUGIN
        pipe.pluginData = rpPATCHTYPESKIN

        _rpPatchOpenGLPipeline(rpPATCHOPENGLPIPELINESKINNED) = pipe
        RWASSERT( None != _rpPatchOpenGLPipeline(rpPATCHOPENGLPIPELINESKINNED) )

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

    skinEnabled: "RwBool" = None

    openglPatchPipe: "RpPatchOpenGLPipeline" = None

    atomicData: "PatchAtomicData" = None

    curAtomicRenderCB: "RpAtomicCallBackRender" = None

    pipeline: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "_rpPatchPipelinesAttach" ) )

    RWASSERT( None != atomic )

    # get the patch mesh
    patchMesh = RpPatchAtomicGetPatchMesh( atomic )
    RWASSERT( None != patchMesh )

    # has the patch mesh got skin data?
    skinEnabled = (None != RpPatchMeshGetSkin(patchMesh))

    # do we have a hint?
    if rpNAPATCHTYPE == type:
        if False == skinEnabled:
            openglPatchPipe = rpPATCHOPENGLPIPELINEGENERIC
        else:
            openglPatchPipe = rpPATCHOPENGLPIPELINESKINNED
    else:
        match type:
            case rpPATCHTYPEGENERIC:
                case rpPATCHTYPEMATFX:
                    openglPatchPipe = rpPATCHOPENGLPIPELINEGENERIC
            break

            case rpPATCHTYPESKIN:
                case rpPATCHTYPESKINMATFX:
                    openglPatchPipe = rpPATCHOPENGLPIPELINESKINNED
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

    if False == skinEnabled:
        if curAtomicRenderCB != _rpPatchOpenGLAtomicRenderCB:
            atomicData.openglLocals.renderCallback = curAtomicRenderCB
            RpAtomicSetRenderCallBack( atomic, _rpPatchOpenGLAtomicRenderCB )
    else:
        if curAtomicRenderCB != _rpPatchOpenGLSkinAtomicRenderCB:
            atomicData.openglLocals.renderCallback = curAtomicRenderCB
            RpAtomicSetRenderCallBack( atomic, _rpPatchOpenGLSkinAtomicRenderCB )

    RWRETURN( atomic )


# =====================================================================
# Static function definitions
# =====================================================================
