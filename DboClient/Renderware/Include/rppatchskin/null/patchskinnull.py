# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskin/null/patchskinnull.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatchskin/null/patchskinnull.c` (212 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpskin import *  # noqa: F403 (it is fine)
from rppatch import *  # noqa: F403 (it is fine)

from patch import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================
PatchGlobals _rpPatchGlobals =
    0, /* RwInt32 engineOffset */
    0, /* RwInt32 atomicOffset */
    0, /* RwInt32 geometryOffset */
    None, /* RwFreeList *atomicFreeList */
    None, /* RwFreeList *geometryFreeList */
        { /* PatchPlatform platform */
        None, /* rpPATCHNULLPIPELINEGENERIC */
        None, /* rpPATCHNULLPIPELINEMATFX */
        None, /* rpPATCHNULLPIPELINESKINNED */
        None /* rpPATCHNULLPIPELINESKINMATFX */

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Types -----------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================
# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================

#
# _rpSkinPipelinesCreate
#
# Create the patch pipelines.
#
# Inputs :   pipes - RwUInt32 bit-field defining which pipes to create
# rpPATCHPIPELINEGENERIC = 0x01,
# rpPATCHPIPELINESKINNED = 0x02,
# rpPATCHPIPELINEMATFX   = 0x04,
# Outputs:   RwBool - on success.
RwBool
_rpPatchPipelinesCreate(RwUInt32 pipes)
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpPatchPipelinesCreate"))

    if pipes & rpPATCHPIPELINEGENERIC:
        pipe = RxPipelineCreate()
        RWASSERT(None != pipe)

        pipe.pluginId = rwID_PATCHPLUGIN
        pipe.pluginData = rpPATCHTYPEGENERIC

        _rpPatchPipeline(rpPATCHNULLPIPELINEGENERIC) = pipe
        RWASSERT(None != _rpPatchPipeline(rpPATCHNULLPIPELINEGENERIC))

    if pipes & rpPATCHPIPELINESKINNED:
        pipe = RxPipelineCreate()
        RWASSERT(None != pipe)

        pipe.pluginId = rwID_PATCHPLUGIN
        pipe.pluginData = rpPATCHTYPESKIN

        _rpPatchPipeline(rpPATCHNULLPIPELINESKINNED) = pipe
        RWASSERT(None != _rpPatchPipeline(rpPATCHNULLPIPELINESKINNED))

    RWRETURN(True)

#
# _rpPatchPipelinesDestroy
#
# Destroy the patch pipelines.
#
# Inputs :   None
# Outputs:   RwBool - on success.
RwBool
_rpPatchPipelinesDestroy(void)
    iPipeline: "RpPatchNullPipeline" = None

    RWFUNCTION(RWSTRING("_rpPatchPipelinesDestroy"))

    while True:  # was: for(iPipeline = rpPATCHNULLPIPELINEGENERIC; iPipeline < rpPATCHNULLPIPELINEMAX; iPipeline = (RpPatchNullPipeline)(1 + (RwUInt32)iPipeline))  TODO(snake): figure out what this loop does
        if None != _rpPatchPipeline(iPipeline):
            RxPipelineDestroy(_rpPatchPipeline(iPipeline))
            _rpPatchPipeline(iPipeline) = None
        RWASSERT(None == _rpPatchPipeline(iPipeline))

    RWRETURN(True)

#
# _rpPatchPipelinesAttach
#
# Attach the correct patch pipeline to the atomic.
#
# Inputs :   atomic *   - Pointer to the atomic.
# type       - RpPatchType requested.
# Outputs:   RpAtomic * - Pointer to the atomic on success.
RpAtomic *
_rpPatchPipelinesAttach( RpAtomic *atomic, RpPatchType type )
    patchMesh: "RpPatchMesh" = None

    skinned: "RwBool" = None

    iPipeline: "RpPatchNullPipeline" = None
    pipeline: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpPatchPipelinesAttach"))
    RWASSERT(None != atomic)

    # Get the patch mesh.
    patchMesh = RpPatchAtomicGetPatchMesh(atomic)
    RWASSERT(None != patchMesh)

    # Get the skin.
    skinned = (RpPatchMeshGetSkin(patchMesh) != None)

    # Do we have a hint?
    if type == rpNAPATCHTYPE:
        iPipeline = (skinned == True) ? rpPATCHNULLPIPELINESKINNED
        super().__init__()  # was a C++ initializer list: rpPATCHNULLPIPELINEGENERIC
    else:
        # Ok we've been given a hint.
        match type:
            case rpPATCHTYPEGENERIC:
                case rpPATCHTYPEMATFX:
                    iPipeline = rpPATCHNULLPIPELINEGENERIC
            break
            case rpPATCHTYPESKIN:
                case rpPATCHTYPESKINMATFX:
                    iPipeline = rpPATCHNULLPIPELINESKINNED
            break
            case _:
                iPipeline = rpNAPATCHNULLPIPELINE
            break

    RWASSERT(rpNAPATCHNULLPIPELINE < iPipeline)
    RWASSERT(rpPATCHNULLPIPELINEMAX > iPipeline)

    pipeline = RpPatchGetNullPipeline(iPipeline)
    RWASSERT(None != pipeline)

    atomic = RpAtomicSetPipeline(atomic, pipeline)
    RWASSERT(None != atomic)

    RWRETURN(atomic)

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
