# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rplodatm.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rplodatm.h` (135 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# RenderWare(TM) Graphics Library     *
# *

#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd.
# to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages
# arising from the use of this file.
#
# Copyright (c) 1998. Criterion Software Ltd.
# All Rights Reserved.

#
# *
# Module  : rplodatm.h                                                    *
# *
# Purpose : LODATM Geometry                                               *
# *

# #ifndef RPLODATM_H  (preprocessor? i barely know her)
RPLODATM_H = True


#
# \defgroup rplodatm RpLODAtomic
# \ingroup scenemanagement
#
# Level of Detail Management Plugin for RenderWare Graphics.

#
# Includes

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpcriter.h__________.__Note__each_vendor_can_choose_their_own_method_for import *  # noqa: F403 (it is fine)
* allocation of unique ID's. This file defines
* the ID's used by Criterion.
*/
from rplodatm.rpe________.__automatically_generated_header_file__. import *  # noqa: F403 (it is fine)

#
# Defines
RPLODATOMICMAXLOD = 10


#
# Type defs
# typedef RwInt32 (*RpLODAtomicLODCallBack)( RpAtomic *atomic )

#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    void: "extern" = None
    RpLODAtomicCacheSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    RwBool: "extern" = None
    RpLODAtomicPluginAttach( void )

    extern RpAtomic *
    RpLODAtomicSetGeometry( RpAtomic *atomic, RwInt32 lodIdx, RpGeometry *geometry )

    extern RpGeometry *
    RpLODAtomicGetGeometry( RpAtomic *atomic, RwInt32 lodIdx )

    extern RpAtomic *
    RpLODAtomicSetCurrentLOD( RpAtomic *atomic, RwInt32 lodIdx )

    RwInt32: "extern" = None
    RpLODAtomicGetCurrentLOD( RpAtomic *atomic )

    extern RpAtomic *
    RpLODAtomicSetRange( RpAtomic *atomic, RwReal farRange )

    RwReal: "extern" = None
    RpLODAtomicGetRange( RpAtomic *atomic )

    void: "extern" = None
    RpLODAtomicSetCamera( RwCamera *camera )

    extern RpAtomic *
    RpLODAtomicSetLODCallBack( RpAtomic *atomic, RpLODAtomicLODCallBack callback )

    extern RpAtomic *
    RpLODAtomicSelectLOD( RpAtomic *atomic )

    extern RpAtomic *
    RpLODAtomicForAllLODGeometries( RpAtomic *atomic, RpGeometryCallBack callback, void *pData )

    extern RpAtomic *
    RpLODAtomicHookRender( RpAtomic *atomic )

    extern RpAtomic *
    RpLODAtomicUnHookRender( RpAtomic *atomic )

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif                          /* RPLODATM_H */
