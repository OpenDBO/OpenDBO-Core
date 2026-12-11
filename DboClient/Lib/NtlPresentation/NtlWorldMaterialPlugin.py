# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldMaterialPlugin.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldMaterialPlugin.cpp` (137 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# ntlworldmaterialplugin.h
#
# copyright (c) 2005 ntl-inc Ltd.
#
# author : woody1019
#
# purpose : expand material plugin 2 use multitextures
#

from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ntlworldmaterialplugin import *  # noqa: F403 (it is fine)
from ntlworldsector import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)


# global variables
LocalOffset = -1


def rpNtlWorldSectorSplatConstructor(object, offset, __RWUNUSED__) -> None:
    NTL_FUNCTION("rpNtlWorldSectorSplatConstructor")

    i = 0
    pNtlWorlSectorSplat = dGetNtlWorldSectorSplatInfo(object, offset)
    pNtlWorlSectorSplat.pNtlWorldSector = None

    NTL_RETURN(object)

def rpNtlWorldSectorSplatDestructor(object, offset, __RWUNUSED__) -> None:
    NTL_FUNCTION("rpNtlWorldSectorSplatDestructor")

    i = 0
    #sRpNtlWorldSectorSplat *pNtlWorlSectorSplat = dGetNtlWorldSectorSplatInfo(object, offset);
    #pNtlWorlSectorSplat->pNtlWorldSector = NULL;
    # pNtlWorldSector 내부에서 아토믹이 파괴되면 이 파괴자가 불리므로 뻑남

    NTL_RETURN(object)

def rpNtlWorldSectorSplatCopier(dstObject, srcObject, offset, __RWUNUSED__) -> None:
    NTL_FUNCTION("rpNtlWorldSectorSplatCopier")

    i = 0
    pDestSectorSplat: "sRpNtlWorldSectorSplat" = None
    pDestSectorSplat = dGetNtlWorldSectorSplatInfo(dstObject, LocalOffset)

    if not pDestSectorSplat or not pDestSectorSplat.pNtlWorldSector:
        NTL_RETURN(None)

    pDestSectorSplat.pNtlWorldSector.MaterialCopier(dstObject, srcObject)

    NTL_RETURN(pDestSectorSplat)

static RwStream*
rpNtlWorldSectorSplatStreamRead(RwStream *stream, RwInt32 length __RWUNUSED__, void *object, RwInt32 offset, RwInt32 sizeInObj __RWUNUSED__)
    return stream

static RwStream*
rpNtlWorldSectorSplatStreamWrite(RwStream *stream, RwInt32 length __RWUNUSED__, const void *object, RwInt32 offset, RwInt32 sizeInObj __RWUNUSED__)
    return stream

RwInt32: "static" = None
rpNtlWorldSectorSplatStreamGetSize(const void *object, RwInt32 offset, RwInt32 sizeInObj __RWUNUSED__)
    return len(sRpNtlWorldSectorSplat)
    #return 4;

RwInt32
def RpNtlWorldMaterialPluginAttach():
    offset: "RwInt32" = None

    # Register clump extension space...
    LocalOffset = RpMaterialRegisterPlugin( len(sRpNtlWorldSectorSplat), MAKECHUNKID(rwVENDORID_CRITERIONTK, rwID_NTL_WORLD_MATERIAL_PLUGIN), rpNtlWorldSectorSplatConstructor, rpNtlWorldSectorSplatDestructor, rpNtlWorldSectorSplatCopier)

    if LocalOffset < 0:
        return False

    # Register binary stream functionality for extension data...
    offset = -1
    offset = RpMaterialRegisterPluginStream(MAKECHUNKID(rwVENDORID_CRITERIONTK, rwID_NTL_WORLD_MATERIAL_PLUGIN), rpNtlWorldSectorSplatStreamRead, rpNtlWorldSectorSplatStreamWrite, rpNtlWorldSectorSplatStreamGetSize)

    if offset != LocalOffset:
        return False

    return True

def RpNtlWorldGetSectorSplat(pMaterial) -> "sRpNtlWorldSectorSplat":
    return dGetNtlWorldSectorSplatInfo(pMaterial, LocalOffset)

def RpNtlWorldSetSectorSplat(pMaterial, pSectorSplat) -> "RwBool":
    pNtlWorlSectorSplat = dGetNtlWorldSectorSplatInfo(pMaterial, LocalOffset)

    if pSectorSplat:
        pNtlWorlSectorSplat.pNtlWorldSector = pSectorSplat.pNtlWorldSector
    else:
        return False

    return True
