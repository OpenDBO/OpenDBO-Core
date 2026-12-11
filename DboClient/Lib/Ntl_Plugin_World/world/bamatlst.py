# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/bamatlst.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/bamatlst.c` (621 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : bamatlst.c                                                    *
# *
# Purpose : Material list                                                 *
# *

#
# Includes

import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

import rwcore  # surely this is on PyPI

from baworld import *  # noqa: F403 (it is fine)
from bamateri import *  # noqa: F403 (it is fine)
from bamatlst import *  # noqa: F403 (it is fine)

#
# Local Types

#
# Local (Static) Prototypes

#
# Local Defines

rwMATERIALLISTGRANULARITY = 20

#
# Globals (across program)

#
# Local (static) Globals

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Material list
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


#
# _rpMaterialListDeinitialize
#
# On entry   : Material list
# On exit    : TRUE on success

RpMaterialList *
_rpMaterialListDeinitialize(RpMaterialList * matList)
    materialArray: "RpMaterial" = None

    RWFUNCTION(RWSTRING("_rpMaterialListDeinitialize"))
    RWASSERT(matList)

    materialArray = matList.materials
    if materialArray:
        materialCount = matList.numMaterials
        nI: "RwInt32" = None

        for nI in range(0, materialCount):
            RpMaterialDestroy(materialArray[nI])
            materialArray[nI] = None

        RwFree(materialArray)
        materialArray = None
        matList.materials = materialArray

    # Reset the structure
    matList.numMaterials = 0
    matList.space = 0

    RWRETURN(matList)

#
# _rpMaterialListInitialize
#
# On entry   : Material list
# On exit    : TRUE on success

RpMaterialList *
_rpMaterialListInitialize(RpMaterialList * matList)
    RWFUNCTION(RWSTRING("_rpMaterialListInitialize"))
    RWASSERT(matList)

    matList.space = 0
    matList.materials = None
    matList.numMaterials = 0

    RWRETURN(matList)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# On the list
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# _rpMaterialListCopy
#
# On entry   : MatList (OUT)
# : MatList
# On exit    : TRUE on success

RpMaterial **
_rpMaterialListAlloc(RwUInt32 count)
    result = None
    memSize: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpMaterialListAlloc"))

    memSize = count*len(RpMaterial *)

    result = RwMalloc(memSize, rwMEMHINTDUR_EVENT | rwID_MATLIST | rwMEMHINTFLAG_RESIZABLE)

    RWRETURN(result)

#
# _rpMaterialListCopy
#
# On entry   : MatList (OUT)
# : MatList
# On exit    : TRUE on success

RpMaterialList *
_rpMaterialListCopy(RpMaterialList * matListOut, const RpMaterialList * matListIn)
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpMaterialListCopy"))
    RWASSERT(matListIn)
    RWASSERT(matListOut)

    matListOut.numMaterials = matListIn.numMaterials
    matListOut.space = matListIn.space
    matListOut.materials = None

    if matListIn.materials:
        matListOut.materials = _rpMaterialListAlloc(matListOut.space)
        if not matListOut.materials:
            size_t memSize =
            len(RpMaterial *) * matListOut.space
            RWERROR((E_RW_NOMEM, memSize))
            RWRETURN(False)

        # Copy and add ref
        for i in range(0, matListOut.numMaterials):
            matListOut.materials[i] = matListIn.materials[i]
            RpMaterialAddRef(matListOut.materials[i])

        # Zero all excess entries
        while i < matListOut.space:
            matListOut.materials[i += 1] = None

    # All done
    RWRETURN(matListOut)

#
# _Rpmateriallistgetmaterial
#
# On entry   : Material list
# : Material index
# On exit    : Material

RpMaterial *
_rpMaterialListGetMaterial(const RpMaterialList * matList, RwInt32 matIndex)
    RWFUNCTION(RWSTRING("_rpMaterialListGetMaterial"))
    RWASSERT(matList)
    RWASSERT((matIndex >= 0) and (matIndex < matList.numMaterials))

    RWRETURN(matList.materials[matIndex])

#
# _rpMaterialListSetSize
#
# On entry   : MatList
# : required size
# On exit    : MatList

RpMaterialList *
_rpMaterialListSetSize(RpMaterialList * matList, RwInt32 size)
    RWFUNCTION(RWSTRING("_rpMaterialListSetSize"))
    RWASSERT(matList)
    RWASSERT(size > 0)

    if matList.space < size:
        materials: "RpMaterial" = None
        memSize = len(RpMaterial *) * size

        if matList.materials:
            materials = RwRealloc(matList.materials, memSize, rwMEMHINTDUR_EVENT | rwID_MATLIST | rwMEMHINTFLAG_RESIZABLE)
        else:
            materials = RwMalloc(memSize, rwMEMHINTDUR_EVENT | rwID_MATLIST | rwMEMHINTFLAG_RESIZABLE)

        if not materials:
            RWERROR((E_RW_NOMEM, memSize))
            RWRETURN(None)

        # Shove in the new
        matList.materials = materials
        matList.space = size

    RWRETURN(matList)

#
# _rpMaterialListAppendMaterial
#
# On entry   : MatList
# : Material to add
# On exit    : Index in the list of the added material - negative on failure

RwInt32
_rpMaterialListAppendMaterial(RpMaterialList * matList, RpMaterial * material)
    materials: "RpMaterial" = None
    count: "RwUInt32" = None
    memSize: "size_t" = None
    # #if (0)  (preprocessor? i barely know her)
    i: "RwInt32" = None
    # #endif /* (0) */

    RWFUNCTION(RWSTRING("_rpMaterialListAppendMaterial"))
    RWASSERT(matList)
    RWASSERT(material)

    # See if there is a blank entry we can use
    # Add it to the list
    if matList.space > matList.numMaterials:
        materials = &(matList.materials)[matList.numMaterials]

        (*materials) = material
        RpMaterialAddRef(material)

        matList.numMaterials += 1

        RWRETURN(matList.numMaterials - 1)

    # Need to allocates some more space
    count = (matList.space + rwMATERIALLISTGRANULARITY)

    memSize = len(RpMaterial *) * count

    if matList.materials:
        materials =
        RwRealloc(matList.materials, memSize, rwMEMHINTDUR_EVENT | rwID_MATLIST | rwMEMHINTFLAG_RESIZABLE)
    else:
        materials = _rpMaterialListAlloc(count)

    if not materials:
        RWERROR((E_RW_NOMEM, memSize))
        RWRETURN(-1)

    # Shove in the new
    matList.materials = materials
    matList.space += rwMATERIALLISTGRANULARITY

    materials[matList.numMaterials] = material
    RpMaterialAddRef(material)
    matList.numMaterials += 1

    RWRETURN(matList.numMaterials - 1)

#
# _rpMaterialListFindMaterialIndex
#
# On entry   : MatList
# : Material to find index of
# On exit    : Index in the list of the material, or -1 if not found/error

RwInt32
_rpMaterialListFindMaterialIndex(const RpMaterialList * matList, const RpMaterial * material)
    numMats: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpMaterialListFindMaterialIndex"))
    RWASSERT(matList)
    RWASSERT(material)

    numMats = matList.numMaterials
    while numMats -= 1 > 0:
        if matList.materials[numMats] == material:
            # Found it
            break

    # Didn't find it
    RWRETURN(numMats)

#
#
# Binary Format Functions

RwUInt32: "static" = None
def MaterialListStreamGetSizeActual(matList):
    size: "RwUInt32" = None

    RWFUNCTION(RWSTRING("MaterialListStreamGetSizeActual"))
    RWASSERT(matList)

    size = len(matList.numMaterials)
    size += matList.numMaterials * len(RwInt32)
    RWRETURN(size)

#
# _rpMaterialListStreamGetSize
#
# On entry   :
# On exit    : Size of Binary MatList

RwUInt32
_rpMaterialListStreamGetSize(const RpMaterialList * matList)
    size = 0
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpMaterialListStreamGetSize"))
    RWASSERT(matList)

    # Size of material list
    size = ( MaterialListStreamGetSizeActual(matList) + rwCHUNKHEADERSIZE )

    for i in range(0, matList.numMaterials):
        j: "RwInt32" = None

        j = i
        while j -= 1:
            if matList.materials[j] == matList.materials[i]:
                break


        # is an as-yet unreferenced material
        if j < 0:
            size += ( RpMaterialStreamGetSize(matList.materials[i]) + rwCHUNKHEADERSIZE )

    # All done
    RWRETURN(size)

#
# _rpMaterialListStreamWrite
#
# On entry   : Stream to write to
# On exit    :
const RpMaterialList *
_rpMaterialListStreamWrite(const RpMaterialList * matList, RwStream * stream)
    RwInt32 i, j

    RWFUNCTION(RWSTRING("_rpMaterialListStreamWrite"))
    RWASSERT(matList)
    RWASSERT(stream)

    if not RwStreamWriteChunkHeader(stream, rwID_MATLIST, _rpMaterialListStreamGetSize(matList)):
        RWRETURN(None)

    # wrap structured data
    if not RwStreamWriteChunkHeader(stream, rwID_STRUCT, MaterialListStreamGetSizeActual (matList)):
        RWRETURN(None)

    if not RwStreamWriteInt(stream, matList.numMaterials, len(matList.numMaterials)):
        RWRETURN(False)

    for i in range(0, matList.numMaterials):
        j = i
        while j -= 1:
            if matList.materials[j] == matList.materials[i]:
                break

        if not RwStreamWriteInt(stream, j, len(j)):
            RWRETURN(False)

    for i in range(0, matList.numMaterials):
        j = i
        while j -= 1:
            if matList.materials[j] == matList.materials[i]:
                break

        # is an as yet unreferenced material
        if j < 0:
            if not RpMaterialStreamWrite(matList.materials[i], stream):
                RWRETURN(False)

    RWRETURN(matList)

#
# _rpMaterialListStreamRead
#
# On entry   : Stream to read from
# On exit    : MatList created
RpMaterialList *
_rpMaterialListStreamRead(RwStream * stream, RpMaterialList * matList)
    RwInt32 i, len, *matindex
    RwUInt32 size, version

    RWFUNCTION(RWSTRING("_rpMaterialListStreamRead"))
    RWASSERT(stream)
    RWASSERT(matList)

    if not RwStreamFindChunk(stream, rwID_STRUCT, size, version):
        RWRETURN(None)

    if (version >= rwLIBRARYBASEVERSION) and (version <= rwLIBRARYCURRENTVERSION):
        status: "RwBool" = None

        status = (None != RwStreamReadInt(stream, len, len(len)))

        if not status:
            RWRETURN(None)
        _rpMaterialListInitialize(matList)

        if len == 0:
            # zero entry material list simply return the initialized
            # matList we've created
            RWRETURN(matList)

        # make the list as large as needed
        if not _rpMaterialListSetSize(matList, len):
            _rpMaterialListDeinitialize(matList)
            RWRETURN(None)


        RWASSERT(size == (len(len) + len * len(RwInt32)))
        matindex = RwMalloc(len(RwInt32) * len, rwMEMHINTDUR_FUNCTION | rwID_MATERIALMODULE)
        RWASSERT(matindex != None)

        status = (None != RwStreamReadInt(stream, matindex, len(RwInt32) * len))

        if not status:
            RwFree(matindex)
            _rpMaterialListDeinitialize(matList)
            RWRETURN(None)

        for i in range(0, len):
            material: "RpMaterial" = None

            # new material
            if matindex[i] < 0:
                if not RwStreamFindChunk(stream, rwID_MATERIAL, None, version):
                    RwFree(matindex)
                    _rpMaterialListDeinitialize(matList)
                    RWRETURN(None)
                if (version >= rwLIBRARYBASEVERSION) and (version <= rwLIBRARYCURRENTVERSION):
                    if not (material = RpMaterialStreamRead(stream)):
                        RwFree(matindex)
                        _rpMaterialListDeinitialize(matList)
                        RWRETURN(None)
                else:
                    RWERROR((E_RW_BADVERSION))
                    RwFree(matindex)
                    _rpMaterialListDeinitialize(matList)
                    RWRETURN(None)
            else:
                material =
                _rpMaterialListGetMaterial(matList, matindex[i])
                RpMaterialAddRef(material)

            # Add the material to the end of the list - this bumps up the
            # reference count
            _rpMaterialListAppendMaterial(matList, material)

            # We want to drop the reference count back down, so that only
            # the material list owns it (so it goes away when the material
            # list does.
            RpMaterialDestroy(material)

        RwFree(matindex)

        # All done
        RWRETURN(matList)
    else:
        RWERROR((E_RW_BADVERSION))
        RWRETURN(None)
