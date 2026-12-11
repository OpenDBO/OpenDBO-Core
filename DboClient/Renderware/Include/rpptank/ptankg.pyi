# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpptank/ptankg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpptank/ptankg.h` (207 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd.
# or Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. and Canon Inc. will not, under any
# circumstances, be liable for any lost revenue or other damages
# arising from the use of this file.
#
# Copyright (c) 2001 Criterion Software Ltd.
# All Rights Reserved.
#

#
#
# ptankg.h
#
# Copyright (C) 2001 Criterion Technologies.
#
#
# #ifndef PTANKG_H  (preprocessor? i barely know her)
PTANKG_H = True


# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */



    RwBool: "extern" = None
    _rpPTankGenCreate(RpAtomic *atomic, RwInt32 maxPCount, RwUInt32 dataFlags)

    RwBool: "extern" = None
    _rpPTankGENInstance(RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 actPCount, RwUInt32 instFlags)

    void: "extern" = None
    _rpPTankGENInstanceSelectCB(RpAtomic *atomic)

    void: "extern" = None
    _rpPTankGENKill(RpAtomic *atomic, RwInt32 start, RwInt32 end)


    void: "extern" = None
    rpPTankGENInsPosNCCSNR(RpPTankLockStruct *dstCluster, RwV3d *right, RwV3d *up, RwInt32 pCount, RpPTankData *ptankGlobal)
    # no center, constant size, no rotation
    void: "extern" = None
    rpPTankGENInsPosCCCSNR(RpPTankLockStruct *dstCluster, RwV3d *right, RwV3d *up, RwInt32 pCount, RpPTankData *ptankGlobal)
    # center, constant size, no rotation
    void: "extern" = None
    rpPTankGENInsPosNCCSPR(RpPTankLockStruct *dstCluster, RwV3d *right, RwV3d *up, RwInt32 pCount, RpPTankData *ptankGlobal)
    # no center, constant size, per particle rotation

    void: "extern" = None
    rpPTankGENInsPosNCPSNR(RpPTankLockStruct *dstCluster, RwV3d *right, RwV3d *up, RwInt32 pCount, RpPTankData *ptankGlobal)
    # no center, per particle size, no rotation
    void: "extern" = None
    rpPTankGENInsPosNCPSPR(RpPTankLockStruct *dstCluster, RwV3d *right, RwV3d *up, RwInt32 pCount, RpPTankData *ptankGlobal)
    # no center, constant size, per particle rotation

    void: "extern" = None
    rpPTankGENInsPosCCCSPR(RpPTankLockStruct *dstCluster, RwV3d *right, RwV3d *up, RwInt32 pCount, RpPTankData *ptankGlobal)
    # constant center, constant size, per particle rotation

    void: "extern" = None
    rpPTankGENInsPosCCPSNR(RpPTankLockStruct *dstCluster, RwV3d *right, RwV3d *up, RwInt32 pCount, RpPTankData *ptankGlobal)
    # constant center, per particle size, no rotation

    void: "extern" = None
    rpPTankGENInsPosCCPSPR(RpPTankLockStruct *dstCluster, RwV3d *right, RwV3d *up, RwInt32 pCount, RpPTankData *ptankGlobal)
    # constant center, per particle size, per particle rotation

    void: "extern" = None
    rpPTankGENInsPosNCPM(RpPTankLockStruct *dstCluster, RwV3d *_right, RwV3d *_up, RwInt32 pCount, RpPTankData *ptankGlobal)


    void: "extern" = None
    rpPTankGENInsPosCCPM(RpPTankLockStruct *dstCluster, RwV3d *_right, RwV3d *_up, RwInt32 pCount, RpPTankData *ptankGlobal)
    # constant center (use mtx pos), per particle matrix

    void: "extern" = None
    rpPTankGENInsColorPP(RpPTankLockStruct *dstCluster, RwInt32 pCount, RpPTankData *ptankGlobal)
    # 1 Color per particle

    void: "extern" = None
    rpPTankGENInsColorPV(RpPTankLockStruct *dstCluster, RwInt32 pCount, RpPTankData *ptankGlobal)
    # 1 Color per vertex

    void: "extern" = None
    rpPTankGENInsColorPVC(RpPTankLockStruct *dstCluster, RwInt32 pCount, RpPTankData *ptankGlobal)
    # 1 constant Color per vertex

    void: "extern" = None
    rpPTankGENInsColorPPC(RpPTankLockStruct *dstCluster, RwInt32 pCount, RpPTankData *ptankGlobal)
    # 1 constant Color per particle
    void: "extern" = None
    rpPTankGENInsUV2(RpPTankLockStruct *dstCluster, RwInt32 pCount, RpPTankData *ptankGlobal)
    # 2 pair of uvs per particle

    void: "extern" = None
    rpPTankGENInsUV4(RpPTankLockStruct *dstCluster, RwInt32 pCount, RpPTankData *ptankGlobal)
    # 4 pair of uvs per particle

    void: "extern" = None
    rpPTankGENInsUV2C(RpPTankLockStruct *dstCluster, RwInt32 pCount, RpPTankData *ptankGlobal)
    # 2 pair of uvs per system

    void: "extern" = None
    rpPTankGENInsUV4C(RpPTankLockStruct *dstCluster, RwInt32 pCount, RpPTankData *ptankGlobal)
    # 4 pair of uvs per particle

    void: "extern" = None
    rpPTankGENInsNormals(RpPTankLockStruct *dstCluster, RwInt32 pCount, RpPTankData *ptankGlobal)
    # one normal per particles



    #
    #
    void: "extern" = None
    rpPTankGENInsSetup(RpPTANKInstanceSetupData *data, RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 actPCount, RwUInt32 instFlags)

    void: "extern" = None
    rpPTankGENInsEnding(RpPTANKInstanceSetupData *data, RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 actPCount, RwUInt32 instFlags)

    RwBool: "extern" = None
    _rpPTankGENRenderCallBack(RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 actPCount)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# #endif /* SPR3DGEN_H */
