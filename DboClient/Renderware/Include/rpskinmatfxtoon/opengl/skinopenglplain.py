# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskinmatfxtoon/opengl/skinopenglplain.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskinmatfxtoon/opengl/skinopenglplain.c` (133 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  skinopenglplain.c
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

from skinopenglplain import *  # noqa: F403 (it is fine)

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


    RWFUNCTION( RWSTRING( "_rpSkinPipelinesCreate" ) )

    while True:  # was: for(pipeline = rpSKINOPENGLPIPELINEGENERIC; pipeline < rpSKINOPENGLPIPELINEMAX; pipeline += (RpSkinOpenGLPipeline)(1))  TODO(snake): figure out what this loop does
        _rpSkinOpenGLPipeline( pipeline ) = None

    _rpSkinOpenGLPipeline( rpSKINOPENGLPIPELINEGENERIC ) = _rpSkinOpenGLPipelineCreate( rpSKINTYPEGENERIC, None )
    RWASSERT( None != _rpSkinOpenGLPipeline( rpSKINOPENGLPIPELINEGENERIC ) )

    # #if (!defined( NOASM ) && defined( RWDEBUG ))

    _rpSkinIntelx86ConfirmConstants()

    # #endif /* (!defined( NOASM ) && defined( RWDEBUG )) */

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
_rpSkinPipelinesAttach( RpAtomic *atomic, RpSkinType type __RWUNUSED__ )
    pipeline: "RxPipeline" = None


    RWFUNCTION( RWSTRING( "_rpSkinPipelinesAttach" ) )

    pipeline = _rpSkinOpenGLPipeline( rpSKINOPENGLPIPELINEGENERIC )
    RWASSERT( None != pipeline )

    atomic = RpAtomicSetPipeline( atomic, pipeline )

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
