# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/opengl/teamskinopengl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpteam/opengl/teamskinopengl.h` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Module:  teamskinopengl.h
#
# Purpose:
#

# #if !defined( TEAMSKINOPENGL_H )  (preprocessor? i barely know her)
TEAMSKINOPENGL_H = True

# =====================================================================
# Includes
# =====================================================================


# =====================================================================
# Defines
# =====================================================================


# =====================================================================
# Module specific type definitions
# =====================================================================


# #if defined( __cplusplus )
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* defined( __cplusplus ) */

    # =====================================================================
    # Extern variables
    # =====================================================================
    _rpTeamOpenGLSkinDefaultReinstanceCB: "RxOpenGLAllInOneReinstanceCallBack" = None


    # =====================================================================
    # Extern function prototypes
    # =====================================================================

    extern RwMatrix *
    _rpTeamSkinMatBlendUpdating( RpSkin *skin, RwFrame *frame, RpHAnimHierarchy *hierarchy, RwMatrix *matrixArray )

    extern RxPipeline *
    _rpSkinOpenGLPipelineCreate( const RpSkinType type, RxOpenGLAllInOneRenderCallBack renderCB )

    RwBool: "extern" = None
    _rpTeamOpenGLSkinAllInOneAtomicReinstanceCB( void *object, RwResEntry *resEntry, const RpMeshHeader *meshHeader, const RwBool instanceDLandVA, RxOpenGLAllInOneInstanceCallBack instanceCB )

    void: "extern" = None
    _rpTeamOpenGLSkinAllInOneRenderCB( RwResEntry *repEntry, void *object, const RwUInt8 type, const RwUInt32 flags )

    # #if defined( __cplusplus )
# #endif /* defined( __cplusplus ) */

# #endif /* !defined( TEAMSKINOPENGL_H ) */
