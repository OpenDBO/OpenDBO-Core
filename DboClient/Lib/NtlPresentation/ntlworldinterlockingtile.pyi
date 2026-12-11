# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/ntlworldinterlockingtile.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/ntlworldinterlockingtile.h` (81 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# ntlworldinterlockingtile_h
#
# copyright (c) 2005 ntl-inc Ltd.
#
# author : woody1019
#
# purpose : creates a bsp in a quad-tree arrangement for the interlocking tiles to reside in.
#

# #ifndef ntlworldinterlockingtile_h  (preprocessor? i barely know her)
ntlworldinterlockingtile_h = True


#
# headers
from ntlworldcommon import *  # noqa: F403 (it is fine)
import d3d9  # surely this is on PyPI


# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    #
    # prototypes

    # 2 access unified index buff
    extern LPDIRECT3DINDEXBUFFER9 GetBody(RwUInt32 MyLvl, RwBool T, RwBool L, RwBool R, RwBool B)
    extern LPDIRECT3DINDEXBUFFER9 GetLink(RwUInt32 MyLvl, RwUInt32 NeiborLvl, RwUInt32 Dir)
    extern RwUInt16* GetSystemBody(RwUInt32 MyLvl, RwBool T, RwBool L, RwBool R, RwBool B)
    extern RwUInt16* GetSystemLink(RwUInt32 MyLvl, RwUInt32 NeiborLvl, RwUInt32 Dir)
    extern RwUInt32 GetBodyPrimitiveNum(RwUInt32 MyLvl, RwBool T, RwBool L, RwBool R, RwBool B)
    extern RwUInt32 GetLinkPrimitiveNum(RwUInt32 MyLvl, RwUInt32 NeiborLvl, RwUInt32 Dir)

    extern int RenderNtlWorldSector()

    # create atomic geometry only for vertices
    sNtlWorldLocals* _RpNtlWorldSectorGeometryCreate(RpWorldSector *pWorldSector)

    #
    # global variables

    #
    # type definitions

    #
    # structures
    sNtlWorldSectorIBInfo = struct sNtlWorldSectorIBInfo
    @dataclass  # was a struct
    class sNtlWorldSectorIBInfo:
        self._pIB: "LPDIRECT3DINDEXBUFFER9" = None
        self._NumIndices: "RwInt32" = None

    sNtlWorldSectorIB = struct sNtlWorldSectorIB
    @dataclass  # was a struct
    class sNtlWorldSectorIB:
        # 4 directions; 2 * 2 * 2 * 2 = 16 cases
        self.Body = [None] * 16  # was sNtlWorldSectorIBInfo[16]

        # linker * x levels;
        self.Linker = [None] * 4  # was sNtlWorldSectorIBInfo[4]

    pNtlWorldSectorIB: "sNtlWorldSectorIB" = None


    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* ntlworldinterlockingtile_h */
