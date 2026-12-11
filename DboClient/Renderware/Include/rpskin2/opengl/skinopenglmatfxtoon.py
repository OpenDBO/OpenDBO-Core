# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskin2/opengl/skinopenglmatfxtoon.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskin2/opengl/skinopenglmatfxtoon.c` (184 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  skinopenglmatfxtoon.c
#
# Purpose:
#

# =====================================================================
# Includes
# =====================================================================
from rwcore import *  # noqa: F403 (it is fine)
from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from skin import *  # noqa: F403 (it is fine)

from rpmatfx import *  # noqa: F403 (it is fine)
from rptoon import *  # noqa: F403 (it is fine)

from skinopenglmatfx import *  # noqa: F403 (it is fine)
from skinopengltoon import *  # noqa: F403 (it is fine)

from ...toon.pipes import *  # noqa: F403 (it is fine)

# #if defined( _WIN32 )  (preprocessor? i barely know her)
# #if (!defined( NOASM ) && defined( RWDEBUG ))
from x86matbl import *  # noqa: F403 (it is fine)
# #endif /* (!defined( NOASM ) && defined( RWDEBUG )) */
# #endif /* defined( _WIN32 ) */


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
# Function: _rpSkinPipelinesCreate
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RwBool
_rpSkinPipelinesCreate( RwUInt32 pipes __RWUNUSED__ )
    pipeline: "RpSkinOpenGLPipeline" = None

    pipeNode: "RxPipelineNode" = None


    RWFUNCTION( RWSTRING( "_rpSkinPipelinesCreate" ) )

    while True:  # was: for(pipeline = rpSKINOPENGLPIPELINEGENERIC; pipeline < rpSKINOPENGLPIPELINEMAX; pipeline += (RpSkinOpenGLPipeline)(1))  TODO(snake): figure out what this loop does
        _rpSkinOpenGLPipeline( pipeline ) = None

    _rpSkinOpenGLPipeline( rpSKINOPENGLPIPELINEGENERIC ) = _rpSkinOpenGLPipelineCreate( rpSKINTYPEGENERIC, None )
    RWASSERT( None != _rpSkinOpenGLPipeline( rpSKINOPENGLPIPELINEGENERIC ) )

    _rpSkinOpenGLPipeline( rpSKINTYPEMATFX ) = _rpSkinOpenGLPipelineCreate( rpSKINTYPEMATFX, _rpMatFXOpenGLAllInOneRenderCB )
    RWASSERT( None != _rpSkinOpenGLPipeline( rpSKINTYPEMATFX ) )

    _rpSkinOpenGLPipeline( rpSKINTYPETOON ) = _rpSkinOpenGLPipelineCreate( rpSKINTYPETOON, _rpToonOpenGLAllInOneRenderCB )
    RWASSERT( None != _rpSkinOpenGLPipeline( rpSKINTYPETOON ) )

    # disable the lighting callback for the skintoon pipeline
    # all-in-one pipelines only have one node
    pipeNode = RxPipelineFindNodeByIndex( _rpSkinOpenGLPipeline( rpSKINTYPETOON ), 0 )
    RWASSERT( None != pipeNode )

    RxOpenGLAllInOneSetLightingCallBack( pipeNode, None )

    # #if defined( _WIN32 )
    # #if (!defined( NOASM ) && defined( RWDEBUG ))

    _rpSkinIntelx86ConfirmConstants()

    # #endif /* (!defined( NOASM ) && defined( RWDEBUG )) */
    # #endif /* defined( _WIN32 ) */

    RWRETURN( True )


# ---------------------------------------------------------------------
# Function: _rpSkinPipelinesAttach
#
# Purpose :
#
# On entry:
#
# On exit :
# ---------------------------------------------------------------------
RpAtomic *
_rpSkinPipelinesAttach( RpAtomic *atomic, RpSkinType type )
    pipelineIdx: "RpSkinOpenGLPipeline" = None

    skinPipeline: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "_rpSkinPipelinesAttach" ) )

    RWASSERT( None != atomic )

    match type:
        case rpSKINTYPEGENERIC:
            pipelineIdx = rpSKINOPENGLPIPELINEGENERIC
        break

        case rpSKINTYPEMATFX:
            pipelineIdx = rpSKINOPENGLPIPELINEMATFX
        break

        case rpSKINTYPETOON:
            pipelineIdx = rpSKINOPENGLPIPELINETOON
            _rpToonAtomicChainSkinnedAtomicRenderCallback( atomic )
        break

        case _:
            if (RpAtomicGetPluginOffset( rwID_MATERIALEFFECTSPLUGIN ) > 0) and (False != RpMatFXAtomicQueryEffects( atomic )):
                pipelineIdx = rpSKINOPENGLPIPELINEMATFX
            else:
                pipelineIdx = rpSKINOPENGLPIPELINEGENERIC

    skinPipeline = _rpSkinOpenGLPipeline( pipelineIdx )
    RWASSERT( None != skinPipeline )

    atomic = RpAtomicSetPipeline( atomic, skinPipeline )

    RWRETURN( atomic )


# =====================================================================
# Static function definitions
# =====================================================================
