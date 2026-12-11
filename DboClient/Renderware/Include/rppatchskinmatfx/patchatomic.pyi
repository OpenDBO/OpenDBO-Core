# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskinmatfx/patchatomic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatchskinmatfx/patchatomic.h` (132 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef PATCHATOMIC_H  (preprocessor? i barely know her)
PATCHATOMIC_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rppatch import *  # noqa: F403 (it is fine)

# This must be included after rppatch.h
# #if ( defined(GCN_DRVMODEL_H)     ||    \
defined(NULLGCN_DRVMODEL_H) or \
defined(OPENGL_DRVMODEL_H) )
from patchplatform import *  # noqa: F403 (it is fine)
# #endif /* ( defined(GCN_DRVMODEL_H) || defined(OPENGL_DRVMODEL_H) ) */

from patchlod import *  # noqa: F403 (it is fine)
from patchmesh import *  # noqa: F403 (it is fine)

#
# patchplatform.h may provide some defines to extend the plugin function:
#
# EXTEND_PatchAtomicData    A block of elements added to the plugin data
#
# All the additional code blocks execute after the main function's body.
#
# EXTEND_rpPatchAtomicConstructor  Code to extend the constructor.
# It should set object=NULL on error
#
# EXTEND_rpPatchAtomicDestructor   Code to extend the destructor.
# It should set object=NULL on error
#
# EXTEND_rpPatchAtomicCopy         Code to extend the copy constructor.
# It should set dstObject=NULL on error
#
# EXTEND_rpPatchAtomicGetSize      Expression returning an RwInt32 equal to
# the number of additional bytes required
#
# EXTEND_rpPatchAtomicRead         Code to extend the stream read.
# It should set stream=NULL on error
#
# EXTEND_rpPatchAtomicWrite        Code to extend the stream write.
# It should set stream=NULL on error
#
# EXTEND_rpPatchAtomicAlways       Code to extend the always callback.
# It should set result=FALSE on error
#
# EXTEND_rpPatchAtomicRights       Code to extend the rights callback.
# It should set result=FALSE on error

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================
PatchAtomicData = struct PatchAtomicData
@dataclass  # was a struct
class PatchAtomicData:
    self.lod: "PatchAtomicLod" = None
    self.patchMesh: "PatchMesh" = None

    # #ifdef EXTEND_PatchAtomicData
    EXTEND_PatchAtomicData
    # #endif


# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern void *
    _rpPatchAtomicConstructor( void *object, RwInt32 offset, RwInt32 size )
    extern void *
    _rpPatchAtomicDestructor( void *object, RwInt32 offset, RwInt32 size )
    extern void *
    _rpPatchAtomicCopy( void *dstObject, const void *srcObject, RwInt32 offset, RwInt32 size )
    RwInt32: "extern" = None
    _rpPatchAtomicGetSize( const void *atomic, RwInt32 offset, RwInt32 size )
    extern RwStream *
    _rpPatchAtomicRead( RwStream *stream, RwInt32 length, void *atomic, RwInt32 offset, RwInt32 size )

    extern RwStream *
    _rpPatchAtomicWrite( RwStream *stream, RwInt32 length, const void *atomic, RwInt32 offset, RwInt32 size )

    RwBool: "extern" = None
    _rpPatchAtomicAlways( void *object, RwInt32 offset, RwInt32 size )

    RwBool: "extern" = None
    _rpPatchAtomicRights( void *object, RwInt32 offset, RwInt32 size, RwUInt32 extraData)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* PATCHATOMIC_H */
