# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskinmatfx/patch.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatchskinmatfx/patch.h` (153 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef PATCH_H  (preprocessor? i barely know her)
PATCH_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rppatch import *  # noqa: F403 (it is fine)

from patchlod import *  # noqa: F403 (it is fine)

# #if (defined(SKY2_DRVMODEL_H))
from sky2.patchsky import *  # noqa: F403 (it is fine)
# #elif (defined(D3D8_DRVMODEL_H))
from d3d8.patchd3d8 import *  # noqa: F403 (it is fine)
# #elif (defined(D3D9_DRVMODEL_H))
from d3d9.patchd3d9 import *  # noqa: F403 (it is fine)
# #elif (defined(OPENGL_DRVMODEL_H))
from opengl.patchopengl import *  # noqa: F403 (it is fine)
# #elif (defined(SOFTRAS_DRVMODEL_H))
from softras.patchsoftras import *  # noqa: F403 (it is fine)
# #elif (defined(XBOX_DRVMODEL_H))
from xbox.patchxbox import *  # noqa: F403 (it is fine)
# #elif (defined(GCN_DRVMODEL_H))
from gcn.patchgcn import *  # noqa: F403 (it is fine)
# #elif (defined(NULLGCN_DRVMODEL_H))
from gcn.patchgcn import *  # noqa: F403 (it is fine)
# #elif (defined(NULL_DRVMODEL_H)    || \
defined(NULLSKY_DRVMODEL_H) or \
defined(NULLXBOX_DRVMODEL_H))
from null.patchnull import *  # noqa: F403 (it is fine)
# #endif

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================
PatchGlobals = struct PatchGlobals
@dataclass  # was a struct
class PatchGlobals:
    self.engineOffset: "RwInt32" = None
    self.atomicOffset: "RwInt32" = None
    self.geometryOffset: "RwInt32" = None
    self.module: "RwModuleInfo" = None
    self.atomicFreeList: "RwFreeList" = None
    self.geometryFreeList: "RwFreeList" = None
    self.platform: "PatchPlatform" = None

class PatchPipeline(IntEnum):
    rpNAPATCHPIPELINE = 0
    rpPATCHPIPELINEGENERIC = 0x01
    rpPATCHPIPELINESKINNED = 0x02
    rpPATCHPIPELINEMATFX = 0x04
    rpPATCHPIPELINEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
PatchPipeline = enum PatchPipeline

PatchEngineData = struct PatchEngineData
@dataclass  # was a struct
class PatchEngineData:
    self.lod: "PatchLod" = None

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================
_rpPatchGlobals: "PatchGlobals" = None

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================
PATCHEXTENSIONGETDATA = lambda type, object, offset: None
(((object) + _rpPatchGlobals.offset))

PATCHEXTENSIONGETCONSTDATA = lambda type, object, offset: None
(((object) + _rpPatchGlobals.offset))

PATCHENGINEGETDATA = lambda engineObject: None
def PATCHEXTENSIONGETDATA(arg0, engineObject, engineOffset):

    PATCHENGINEGETCONSTDATA = lambda engineObject: None
    def PATCHEXTENSIONGETCONSTDATA(arg0, engineObject, engineOffset):

        PATCHATOMICGETDATA = lambda atomicObject: None
        def PATCHEXTENSIONGETDATA(arg0, atomicObject, atomicOffset):

            PATCHATOMICGETCONSTDATA = lambda atomicObject: None
            def PATCHEXTENSIONGETCONSTDATA(arg0, atomicObject, atomicOffset):

                PATCHGEOMETRYGETDATA = lambda geometryObject: None
                def PATCHEXTENSIONGETDATA(arg0, geometryObject, geometryOffset):

                    PATCHGEOMETRYGETCONSTDATA = lambda geometryObject: None
                    def PATCHEXTENSIONGETCONSTDATA(arg0, geometryObject, geometryOffset):

                        # _res is the number of verts along the edge.
                        PATCHQUADNUMVERT = lambda _res: None
                        ((_res) * (_res))

PATCHQUADNUMINDEX = lambda _res: None
((2 * (_res)) * ((_res) - 1))

PATCHQUADNUMTRI = lambda _res: None
(2 * (_res - 1) * (_res - 1))

PATCHTRINUMVERT = lambda _res: None
(((_res) * ((_res) + 1)) / 2)

PATCHTRINUMINDEX = lambda _res: None
(((_res) - 1) * ((_res) + 1))

PATCHTRINUMTRI = lambda _res: None
((_res - 1) * (_res - 1))

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    RwBool: "extern" = None
    _rpPatchPipelinesCreate(RwUInt32 pipes)

    RwBool: "extern" = None
    _rpPatchPipelinesDestroy(void)

    extern RpAtomic *
    _rpPatchPipelinesAttach( RpAtomic *atomic, RpPatchType type )

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* PATCH_H */
