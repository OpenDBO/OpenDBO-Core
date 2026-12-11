# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpuserdat/rpusrdat.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpuserdat/rpusrdat.c` (2420 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# User Data plugin

#
# \ingroup rpuserdata
# \page rpuserdataoverview RpUserData Plugin Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rpworld.h, rpusrdat.h
# \li \b Libraries: rwcore, rpworld, rpusrdat
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach, \ref RpUserDataPluginAttach
#
# \subsection userdataoverview Overview
# The RpUserData plugin provides functionality for storing user defined
# data with geometry. The plugin extends \ref RpGeometry and \ref RpWorldSector
# objects. Notionally, the plugin allows array of \ref RpUserDataArray structures
# to be attached to these objects. Each \ref RpUserDataArray structure has an
# identifier string, a data type (int, float, string), a number of elements
# and a pointer to the data.
#
# Requires: Core Library and RpWorld Plugin.
#

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpusrdat import *  # noqa: F403 (it is fine)

OBJECTGETUSERDATALIST = lambda object, offset: None
(((object) + \ offset))

OBJECTGETCONSTUSERDATALIST = lambda object, offset: None
(((object) + \ offset))

RPGEOMETRYGETUSERDATALIST = lambda geometry: None
(((geometry) + \ userDataGeometryOffset))

RPGEOMETRYGETCONSTUSERDATALIST = lambda geometry: None
(((geometry) + \ userDataGeometryOffset))

RPWORLDSECTORGETUSERDATALIST = lambda sector: None
(((sector) + userDataWorldSectorOffset))

RPWORLDSECTORGETCONSTUSERDATALIST = lambda sector: None
(((sector) + userDataWorldSectorOffset))

RWFRAMEGETUSERDATALIST = lambda frame: None
(((frame) + \ userDataFrameOffset))

RWFRAMEGETCONSTUSERDATALIST = lambda frame: None
(((frame) + \ userDataFrameOffset))

RWCAMERAGETUSERDATALIST = lambda camera: None
(((camera) + \ userDataCameraOffset))

RWCAMERAGETCONSTUSERDATALIST = lambda camera: None
(((camera) + \ userDataCameraOffset))

RPLIGHTGETUSERDATALIST = lambda light: None
(((light) + \ userDataLightOffset))

RPLIGHTGETCONSTUSERDATALIST = lambda light: None
(((light) + \ userDataLightOffset))

RPMATERIALGETUSERDATALIST = lambda material: None
(((material) + \ userDataMaterialOffset))

RPMATERIALGETCONSTUSERDATALIST = lambda material: None
(((material) + \ userDataMaterialOffset))

RWTEXTUREGETUSERDATALIST = lambda texture: None
(((texture) + \ userDataTextureOffset))

RWTEXTUREGETCONSTUSERDATALIST = lambda texture: None
(((texture) + \ userDataTextureOffset))

# #if (defined(RWDEBUG))  (preprocessor? i barely know her)
rpUserDataStackDepth = 0
# #endif /* (defined(RWDEBUG)) */

userDataModule: "RwModuleInfo" = None

userDataGeometryOffset = 0
userDataGeometryStreamOffset = 0

userDataWorldSectorOffset = 0
userDataWorldSectorStreamOffset = 0

userDataFrameOffset = 0
userDataFrameStreamOffset = 0

userDataCameraOffset = 0
userDataCameraStreamOffset = 0

userDataLightOffset = 0
userDataLightStreamOffset = 0

userDataMaterialOffset = 0
userDataMaterialStreamOffset = 0

userDataTextureOffset = 0
userDataTextureStreamOffset = 0

RpUserDataList = struct RpUserDataList

@dataclass  # was a struct
class RpUserDataList:
    self.numElements: "RwInt32" = None
    self.userData: "RpUserDataArray" = None

# User Data functions

static void *
def UserDataOpen(instance, offset, size):
    RWFUNCTION(RWSTRING("UserDataOpen"))
    RWASSERT(instance)

    userDataModule += 1.numInstances

    RWRETURN(instance)

static void *
def UserDataClose(instance, offset, size):
    RWFUNCTION(RWSTRING("UserDataClose"))
    RWASSERT(instance)

    userDataModule -= 1.numInstances

    RWRETURN(instance)

void: "static" = None
def UserDataDestruct(userData):
    RWFUNCTION(RWSTRING("UserDataDestruct"))

    if userData.name != None:
        RwFree(userData.name)
        userData.name = None

    if userData.format == rpSTRINGUSERDATA:
        i: "RwInt32" = None
        charData = userData.data

        for i in range(0, userData.numElements):
            if charData[i] != None:
                RwFree(charData[i])

    if userData.data != None:
        RwFree(userData.data)
        userData.data = None

    RWRETURNVOID()

void: "static" = None
def UserDataCopy(dstUserData, srcUserData):
    dataSize: "RwInt32" = None

    RWFUNCTION(RWSTRING("UserDataCopy"))

    # dstUserData must be empty

    dstUserData.format = srcUserData.format
    dstUserData.numElements = srcUserData.numElements

    if srcUserData.name != None:
        rwstrdup(dstUserData.name, srcUserData.name)

    if srcUserData.data != None:
        dataSize =
        dstUserData.numElements *
        RpUserDataGetFormatSize(dstUserData.format)

        dstUserData.data = RwMalloc(dataSize, rwID_USERDATAPLUGIN | rwMEMHINTDUR_EVENT)

        if dstUserData.format == rpSTRINGUSERDATA:
            i: "RwInt32" = None
            RwChar **srcCharData =
            srcUserData.data
            RwChar **dstCharData =
            dstUserData.data

            for i in range(0, dstUserData.numElements):
                if srcCharData[i] == None:
                    dstCharData[i] = None
                else:
                    rwstrdup(dstCharData[i], srcCharData[i])
        else:
            memcpy(dstUserData.data, srcUserData.data, dataSize)

    RWRETURNVOID()

static RwStream *
def UserDataStreamRead(userData, stream):
    RwInt32 i, length
    intData: "RwInt32" = None
    realData: "RwReal" = None
    charData: "RwChar" = None

    RWFUNCTION(RWSTRING("UserDataStreamRead"))

    if not RwStreamReadInt(stream, length, len(RwInt32)):
        RWRETURN(None)

    if length > 0:
        userData.name = RwMalloc(len(RwChar) * length, rwID_USERDATAPLUGIN | rwMEMHINTDUR_EVENT)

        if userData.name == None:
            RWRETURN(None)

        if not RwStreamRead (stream, userData.name, len(RwChar) * length):
            RWRETURN(None)

    if not RwStreamReadInt (stream, (RwInt32 *) & userData.format, len(RwInt32)):
        RWRETURN(None)

    if not RwStreamReadInt (stream, userData.numElements, len(RwInt32)):
        RWRETURN(None)

    match userData.format:
        case rpINTUSERDATA:
            userData.data =
        RwMalloc(len(RwInt32) * userData.numElements, rwID_USERDATAPLUGIN | rwMEMHINTDUR_EVENT)

        if userData.data == None:
            RWRETURN(None)

        intData = userData.data

        if not RwStreamReadInt(stream, intData, len(RwInt32) * userData.numElements):
            RWRETURN(None)
        break
        case rpREALUSERDATA:
            userData.data =
        RwMalloc(len(RwReal) * userData.numElements, rwID_USERDATAPLUGIN | rwMEMHINTDUR_EVENT)

        if userData.data == None:
            RWRETURN(None)

        realData = userData.data

        if not RwStreamReadReal(stream, realData, len(RwReal) * userData.numElements):
            RWRETURN(None)
        break
        case rpSTRINGUSERDATA:
            userData.data =
        RwMalloc(len(RwChar *) * userData.numElements, rwID_USERDATAPLUGIN | rwMEMHINTDUR_EVENT)

        if userData.data == None:
            RWRETURN(None)

        charData = userData.data

        for i in range(0, userData.numElements):
            if not RwStreamReadInt(stream, length, len(RwInt32)):
                RWRETURN(None)

            if length > 0:
                charData[i] =
                RwMalloc(len(RwChar) * length, rwID_USERDATAPLUGIN | rwMEMHINTDUR_EVENT)

                if charData[i] == None:
                    RWRETURN(None)

                if not RwStreamRead (stream, charData[i], len(RwChar) * length):
                    RWRETURN(None)
            else:
                charData[i] = None
        break
        case _:
            RWRETURN(None)
        break

    RWRETURN(stream)

static RwStream *
def UserDataStreamWrite(userData, stream):
    RwInt32 i, length
    intData: "RwInt32" = None
    realData: "RwReal" = None
    charData: "RwChar" = None

    RWFUNCTION(RWSTRING("UserDataStreamWrite"))

    if userData.name != None:
        length = rwstrlen(userData.name) + 1
    else:
        length = 0

    if not RwStreamWriteInt(stream, length, len(RwInt32)):
        RWRETURN(None)

    if length > 0:
        if not RwStreamWrite (stream, userData.name, len(RwChar) * length):
            RWRETURN(None)

    if not RwStreamWriteInt (stream, (RwInt32 *) & userData.format, len(RwInt32)):
        RWRETURN(None)

    if not RwStreamWriteInt (stream, userData.numElements, len(RwInt32)):
        RWRETURN(None)

    match userData.format:
        case rpINTUSERDATA:
            intData = userData.data
        if not RwStreamWriteInt(stream, intData, len(RwInt32) * userData.numElements):
            RWRETURN(None)
        break
        case rpREALUSERDATA:
            realData = userData.data
        if not RwStreamWriteReal(stream, realData, len(RwReal) * userData.numElements):
            RWRETURN(None)
        break
        case rpSTRINGUSERDATA:
            charData = userData.data
        for i in range(0, userData.numElements):
            if charData[i] != None:
                length = rwstrlen(charData[i]) + 1
            else:
                length = 0

            if not RwStreamWriteInt(stream, length, len(RwInt32)):
                RWRETURN(None)

            if length > 0:
                if not RwStreamWrite (stream, charData[i], len(RwChar) * length):
                    RWRETURN(None)
        break
        case _:
            RWRETURN(None)
        break

    RWRETURN(stream)

RwInt32: "static" = None
def UserDataGetSize(userData):
    RwInt32 i, length
    size = 0
    charData: "RwChar" = None

    RWFUNCTION(RWSTRING("UserDataGetSize"))

    if userData != None:
        size += len(RwInt32)

        if userData.name != None:
            length = rwstrlen(userData.name) + 1
            size += (len(RwChar) * length)

        size += (2 * len(RwInt32))

        match userData.format:
            case rpINTUSERDATA:
                size += (len(RwInt32) * userData.numElements)
            break
            case rpREALUSERDATA:
                size += (len(RwReal) * userData.numElements)
            break
            case rpSTRINGUSERDATA:
                charData = userData.data
            for i in range(0, userData.numElements):
                size += len(RwInt32)

                if charData[i] != None:
                    length = rwstrlen(charData[i]) + 1

                    size += (len(RwChar) * length)
            break
            case _:
                break

    RWRETURN(size)

# User Data list functions

void: "static" = None
def UserDataListConstruct(userDataList):
    RWFUNCTION(RWSTRING("UserDataListConstruct"))

    userDataList.numElements = 0
    userDataList.userData = None

    RWRETURNVOID()

void: "static" = None
def UserDataListDestruct(userDataList):
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("UserDataListDestruct"))

    if userDataList.userData != None:
        for i in range(0, userDataList.numElements):
            UserDataDestruct(userDataList.userData[i])

        RwFree(userDataList.userData)

    userDataList.userData = None
    userDataList.numElements = 0

    RWRETURNVOID()

void: "static" = None
def UserDataListCopy(dstList, srcList):
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("UserDataListCopy"))

    UserDataListDestruct(dstList)

    dstList.numElements = srcList.numElements

    if dstList.numElements > 0:
        dstList.userData = (RpUserDataArray *)
        RwMalloc(len(RpUserDataArray) * dstList.numElements, rwID_USERDATAPLUGIN | rwMEMHINTDUR_EVENT)

        for i in range(0, dstList.numElements):
            UserDataCopy(&(dstList.userData[i]), &(srcList.userData[i]))

    RWRETURNVOID()

static RwStream *
def UserDataListStreamRead(list, stream):
    RwInt32 i, numElements

    RWFUNCTION(RWSTRING("UserDataListStreamRead"))

    if list != None:
        if not RwStreamReadInt(stream, numElements, len(RwInt32)):
            RWRETURN(None)

        list.numElements = numElements

        list.userData = (RpUserDataArray *)
        RwMalloc(len(RpUserDataArray) * list.numElements, rwID_USERDATAPLUGIN | rwMEMHINTDUR_EVENT)

        for i in range(0, list.numElements):
            stream = UserDataStreamRead(list.userData[i], stream)

        RWRETURN(stream)
    RWRETURN(None)

static RwStream *
def UserDataListStreamWrite(list, stream):
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("UserDataListStreamWrite"))

    if (list != None) and (list.numElements > 0):
        numElementsToStream = 0

        for i in range(0, list.numElements):
            if list.userData[i].format != rpNAUSERDATAFORMAT:
                numElementsToStream += 1

        if numElementsToStream > 0:
            if not RwStreamWriteInt (stream, (RwInt32 *)&numElementsToStream, len(RwInt32)):
                RWRETURN(None)

            for i in range(0, list.numElements):
                if list.userData[i].format != rpNAUSERDATAFORMAT:
                    stream = UserDataStreamWrite(list.userData[i], stream)

        RWRETURN(stream)
    RWRETURN(None)

RwInt32: "static" = None
def UserDataListGetSize(list):
    i: "RwInt32" = None
    size = 0

    RWFUNCTION(RWSTRING("UserDataListGetSize"))

    if (list != None) and (list.numElements > 0):
        for i in range(0, list.numElements):
            if list.userData[i].format != rpNAUSERDATAFORMAT:
                size += UserDataGetSize(list.userData[i])

        if size > 0:
            size += len(RwInt32)

    RWRETURN(size)

RwInt32: "static" = None
def UserDataListGetNumElements(list):
    numElements = 0
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("UserDataListGetNumElements"))

    RWASSERT(None != list)

    for i in range(0, list.numElements):
        if None != list.userData[i].data:
            numElements += 1
            RWASSERT(None != list.userData[i].name)
            RWASSERT(rpNAUSERDATAFORMAT != list.userData[i].format)
            RWASSERT(0 != list.userData[i].numElements)

    RWRETURN(numElements)

RwInt32: "static" = None
def UserDataListAddElement(list, name, format, numElements):
    userData = None
    index = -1
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("UserDataListAddElement"))

    RWASSERT(0 < numElements)

    # Search for an empty slot
    for i in range(0, list.numElements):
        if None == list.userData[i].data:
            userData = list.userData[i]
            index = i
            RWASSERT(None == list.userData[i].name)
            RWASSERT(rpNAUSERDATAFORMAT == list.userData[i].format)
            RWASSERT(0 == list.userData[i].numElements)

            break
            /*Exit for loop so first empty slot is used.*/

    if -1 == index:
        # We didn't find an empty slot, so grow the array
        newUserData = None
        if list.userData != None:
            newUserData = RwMalloc(len(RpUserDataArray) * (list.numElements + 1), rwID_USERDATAPLUGIN | rwMEMHINTDUR_EVENT)

            if newUserData == None:
                RWRETURN(-1)

            memcpy(newUserData, list.userData, len(RpUserDataArray) * (list.numElements))

            RwFree(list.userData)
            list.userData = newUserData
        else:
            list.userData = (RpUserDataArray *)
            RwMalloc(len(RpUserDataArray) * (list.numElements + 1), rwID_USERDATAPLUGIN | rwMEMHINTDUR_EVENT)

            if list.userData == None:
                RWRETURN(-1)
        index = list.numElements
        list += 1.numElements

    userData = &(list.userData[index])

    userData.data = RwMalloc(RpUserDataGetFormatSize(format) * numElements, rwID_USERDATAPLUGIN | rwMEMHINTDUR_EVENT)

    if userData.data == None:
        RWRETURN(-1)
    # Initialize the data to 0's
    memset(userData.data, 0, RpUserDataGetFormatSize(format) * numElements)

    rwstrdup(userData.name, name)
    userData.format = format
    userData.numElements = numElements

    RWRETURN(index)

void: "static" = None
def UserDataListRemoveElement(list, index):
    userData: "RpUserDataArray" = None

    RWFUNCTION(RWSTRING("UserDataListRemoveElement"))

    RWASSERT(None != list.userData)
    RWASSERT(index < list.numElements)

    userData = &(list.userData[index])

    RWASSERT(None != userData.data)
    UserDataDestruct(userData)

    userData.format = rpNAUSERDATAFORMAT
    userData.numElements = 0

    # Now pack down the array to ensure that all used entries are at
    # the start
    index += 1
    while index < list.numElements:
        list.userData[index-1].format = list.userData[index].format
        list.userData[index-1].data = list.userData[index].data
        list.userData[index-1].name = list.userData[index].name
        list.userData[index-1].numElements = list.userData[index].numElements
        index += 1
    # Ensure the last entry is blank
    list.userData[list.numElements-1].format = rpNAUSERDATAFORMAT
    list.userData[list.numElements-1].data = None
    list.userData[list.numElements-1].name = None
    list.userData[list.numElements-1].numElements = 0

    RWRETURNVOID()



# Generic callback functions

static void *
def UserDataObjectConstruct(object, offset, size):
    userDataList: "RpUserDataList" = None

    RWFUNCTION(RWSTRING("UserDataObjectConstruct"))
    RWASSERT(object)

    userDataList = OBJECTGETUSERDATALIST(object, offset)

    UserDataListConstruct(userDataList)

    RWRETURN(object)

static void *
def UserDataObjectDestruct(object, offset, size):
    userDataList: "RpUserDataList" = None

    RWFUNCTION(RWSTRING("UserDataObjectDestruct"))
    RWASSERT(object)

    userDataList = OBJECTGETUSERDATALIST(object, offset)

    UserDataListDestruct(userDataList)

    RWRETURN(object)

static void *
def UserDataObjectCopy(destinationObject, sourceObject, offset, size):
    dstUserDataList: "RpUserDataList" = None
    srcUserDataList: "RpUserDataList" = None

    RWFUNCTION(RWSTRING("UserDataObjectCopy"))
    RWASSERT(destinationObject)
    RWASSERT(sourceObject)

    dstUserDataList = OBJECTGETUSERDATALIST(destinationObject, offset)
    srcUserDataList = OBJECTGETCONSTUSERDATALIST(sourceObject, offset)

    #@{ 2007/01/20 burumal
    if not dstUserDataList or not srcUserDataList:
        return
    #@}

    UserDataListCopy(dstUserDataList, srcUserDataList)

    RWRETURN(destinationObject)

static RwStream *
def UserDataObjectStreamRead(stream, binaryLength, object, offset, size):
    userDataList: "RpUserDataList" = None

    RWFUNCTION(RWSTRING("UserDataObjectStreamRead"))
    RWASSERT(stream)
    RWASSERT(object)

    userDataList = OBJECTGETUSERDATALIST(object, offset)

    UserDataListStreamRead(userDataList, stream)

    RWRETURN(stream)

static RwStream *
def UserDataObjectStreamWrite(stream, binaryLength, object, offset, size):
    userDataList: "RpUserDataList" = None

    RWFUNCTION(RWSTRING("UserDataObjectStreamWrite"))
    RWASSERT(stream)
    RWASSERT(object)

    userDataList = OBJECTGETCONSTUSERDATALIST(object, offset)

    UserDataListStreamWrite(userDataList, stream)

    RWRETURN(stream)

RwInt32: "static" = None
def UserDataObjectGetSize(object, offsetInObject, sizeInObject):
    userDataList: "RpUserDataList" = None
    size = 0

    RWFUNCTION(RWSTRING("UserDataObjectGetSize"))
    RWASSERT(object)

    userDataList = OBJECTGETCONSTUSERDATALIST(object, offsetInObject)

    size += UserDataListGetSize(userDataList)

    RWRETURN(size)


# Geometry API

#
# \ingroup rpuserdata
# \ref RpGeometryAddUserDataArray is used to allocate and add a new
# \ref RpUserDataArray to a \ref RpGeometry object.
# The UserData plugin must be attached before using this function.
#
# \param geometry pointer to the geometry object
# \param name an identifier string for the the user data
# \param format the format of the user data array elements
# \param numElements the number of elements on the user data array
#
# \return an index to the user data array on success, -1 on failure.
#
# \see RpGeometryGetUserDataArray
# \see RpGeometryRemoveUserDataArray
# \see RpUserDataPluginAttach
RwInt32
def RpGeometryAddUserDataArray(geometry, name, format, numElements):
    index: "RwInt32" = None
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RpGeometryAddUserDataArray"))
    RWASSERT(geometry)

    userDataList = RPGEOMETRYGETUSERDATALIST(geometry)

    index =
    UserDataListAddElement(userDataList, name, format, numElements)

    RWRETURN(index)

#
# \ingroup rpuserdata
# \ref RpGeometryRemoveUserDataArray is used to remove and
# deallocate a \ref RpUserDataArray added to a \ref RpGeometry object
# by \ref RpGeometryAddUserDataArray.
#
# After calling this function any indices used to reference userdata
# arrays on this object should be treated as invalid and recalculated.
#
# The UserData plugin must be attached before using this function.
#
# \param geometry  pointer to the geometry object
# \param index     the index of the array to remove
#
# \return a pointer to the geometry on success, otherwise NULL
#
# \see RpGeometryGetUserDataArray
# \see RpGeometryAddUserDataArray
# \see RpUserDataPluginAttach
RpGeometry *
def RpGeometryRemoveUserDataArray(geometry, index):
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RpGeometryRemoveUserDataArray"))
    RWASSERT(geometry)

    userDataList = RPGEOMETRYGETUSERDATALIST(geometry)
    UserDataListRemoveElement(userDataList, index)

    RWRETURN(geometry)

#
# \ingroup rpuserdata
# \ref RpGeometryGetUserDataArrayCount is used to retrieve the number of
# \ref RpUserDataArray stored with a \ref RpGeometry.
# The UserData plugin must be attached before using this function.
#
# \param geometry pointer to the geometry object
#
# \return the number of user data array stored with the geometry on success, otherwise -1
#
# \see RpGeometryGetUserDataArray
# \see RpUserDataPluginAttach
RwInt32
def RpGeometryGetUserDataArrayCount(geometry):
    userDataList: "RpUserDataList" = None
    numElements: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpGeometryGetUserDataArrayCount"))
    RWASSERT(geometry)

    userDataList = RPGEOMETRYGETCONSTUSERDATALIST(geometry)
    numElements = UserDataListGetNumElements(userDataList)

    RWRETURN(numElements)

#
# \ingroup rpuserdata
# \ref RpGeometryGetUserDataArray is used to retrieve a \ref RpUserDataArray object
# stored on a \ref RpGeometry.
# The UserData plugin must be attached before using this function.
#
# \param geometry pointer to the geometry object
# \param data the index of the user data array object to retrieve
#
# \return a pointer to the user data array object if it exists, NULL otherwise
#
# \see RpGeometryGetUserDataArrayCount
# \see RpUserDataPluginAttach
RpUserDataArray *
def RpGeometryGetUserDataArray(geometry, data):
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RpGeometryGetUserDataArray"))
    RWASSERT(geometry)

    userDataList = RPGEOMETRYGETCONSTUSERDATALIST(geometry)

    if data < userDataList.numElements:
        RWRETURN(&(userDataList.userData[data]))
    else:
        RWRETURN(None)

# World Sector API

#
# \ingroup rpuserdata
# \ref RpWorldSectorAddUserDataArray is used to allocate and add a new
# \ref RpUserDataArray to a \ref RpWorldSector object.
# The UserData plugin must be attached before using this function.
#
# \param sector pointer to the world sector object
# \param name an identifier string for the the user data array
# \param format the format of the user data array elements
# \param numElements the number of elements on the user data array
#
# \return an index to the user data array on success, -1 on failure.
#
# \see RpWorldSectorGetUserDataArray
# \see RpWorldSectorRemoveUserDataArray
# \see RpUserDataPluginAttach
RwInt32
def RpWorldSectorAddUserDataArray(sector, name, format, numElements):
    index: "RwInt32" = None
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RpWorldSectorAddUserDataArray"))
    RWASSERT(sector)

    userDataList = RPWORLDSECTORGETUSERDATALIST(sector)

    index =
    UserDataListAddElement(userDataList, name, format, numElements)

    RWRETURN(index)

#
# \ingroup rpuserdata
# \ref RpWorldSectorRemoveUserDataArray is used to remove and
# deallocate a \ref RpUserDataArray added to a \ref RpWorldSector object
# by \ref RpWorldSectorAddUserDataArray.
#
# After calling this function any indices used to reference userdata
# arrays on this object should be treated as invalid and recalculated.
#
# The UserData plugin must be attached before using this function.
#
# \param sector  pointer to the world sector object
# \param index   the index of the array to remove
#
# \return a pointer to the world sector on success, otherwise NULL
#
# \see RpWorldSectorGetUserDataArray
# \see RpWorldSectorAddUserDataArray
# \see RpUserDataPluginAttach
RpWorldSector *
def RpWorldSectorRemoveUserDataArray(sector, index):
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RpWorldSectorRemoveUserDataArray"))
    RWASSERT(sector)

    userDataList = RPWORLDSECTORGETUSERDATALIST(sector)
    UserDataListRemoveElement(userDataList, index)

    RWRETURN(sector)

#
# \ingroup rpuserdata
# \ref RpWorldSectorGetUserDataArrayCount is used to retrieve the number of
# \ref RpUserDataArray stored with a \ref RpWorldSector.
# The UserData plugin must be attached before using this function.
#
# \param sector pointer to the world sector object
#
# \return the number of user data arrays stored with the world sector on success, otherwise -1
#
# \see RpWorldSectorGetUserDataArray
# \see RpUserDataPluginAttach
RwInt32
def RpWorldSectorGetUserDataArrayCount(sector):
    userDataList: "RpUserDataList" = None
    numElements: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpWorldSectorGetUserDataArrayCount"))
    RWASSERT(sector)

    userDataList = RPWORLDSECTORGETCONSTUSERDATALIST(sector)
    numElements = UserDataListGetNumElements(userDataList)

    RWRETURN(numElements)

#
# \ingroup rpuserdata
# \ref RpWorldSectorGetUserDataArray is used to retrieve a
# \ref RpUserDataArray object stored on a \ref RpWorldSector.
# The UserData plugin must be attached before using this function.
#
# \param sector pointer to the world sector object
# \param data the index of the user data array object to retrieve
#
# \return a pointer to the user data array object if it exists, NULL otherwise
#
# \see RpWorldSectorGetUserDataArrayCount
# \see RpUserDataPluginAttach
RpUserDataArray *
def RpWorldSectorGetUserDataArray(sector, data):
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RpWorldSectorGetUserDataArray"))
    RWASSERT(sector)

    userDataList = RPWORLDSECTORGETCONSTUSERDATALIST(sector)

    if data < userDataList.numElements:
        RWRETURN(&(userDataList.userData[data]))
    else:
        RWRETURN(None)


# Frame API

#
# \ingroup rpuserdata
# \ref RwFrameAddUserDataArray is used to allocate and add a new
# \ref RpUserDataArray to a \ref RwFrame object.
# The UserData plugin must be attached before using this function.
#
# \param frame pointer to the frame object
# \param name an identifier string for the the user data array
# \param format the format of the user data array elements
# \param numElements the number of elements on the user data array
#
# \return an index to the user data array on success, -1 on failure.
#
# \see RwFrameGetUserDataArray
# \see RwFrameRemoveUserDataArray
# \see RpUserDataPluginAttach
RwInt32
def RwFrameAddUserDataArray(frame, name, format, numElements):
    index: "RwInt32" = None
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RwFrameAddUserDataArray"))
    RWASSERT(frame)

    userDataList = RWFRAMEGETUSERDATALIST(frame)

    index =
    UserDataListAddElement(userDataList, name, format, numElements)

    RWRETURN(index)

#
# \ingroup rpuserdata
# \ref RwFrameRemoveUserDataArray is used to remove and
# deallocate a \ref RpUserDataArray added to a \ref RwFrame object
# by \ref RwFrameAddUserDataArray.
#
# After calling this function any indices used to reference userdata
# arrays on this object should be treated as invalid and recalculated.
#
# The UserData plugin must be attached before using this function.
#
# \param frame  pointer to the frame object
# \param index  the index of the array to remove
#
# \return a pointer to the frame on success, otherwise NULL
#
# \see RwFrameGetUserDataArray
# \see RwFrameAddUserDataArray
# \see RpUserDataPluginAttach
RwFrame *
def RwFrameRemoveUserDataArray(frame, index):
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RwFrameRemoveUserDataArray"))
    RWASSERT(frame)

    userDataList = RWFRAMEGETUSERDATALIST(frame)
    UserDataListRemoveElement(userDataList, index)

    RWRETURN(frame)

#
# \ingroup rpuserdata
# \ref RwFrameGetUserDataArrayCount is used to retrieve the number of
# user data arrays stored with a \ref RwFrame.
# The UserData plugin must be attached before using this function.
#
# \param frame pointer to the frame object
#
# \return the number of user data array stored with the frame on success, otherwise -1
#
# \see RwFrameGetUserDataArray
# \see RpUserDataPluginAttach
RwInt32
def RwFrameGetUserDataArrayCount(frame):
    userDataList: "RpUserDataList" = None
    numElements: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwFrameGetUserDataArrayCount"))
    RWASSERT(frame)

    userDataList = RWFRAMEGETCONSTUSERDATALIST(frame)
    numElements = UserDataListGetNumElements(userDataList)

    RWRETURN(numElements)

#
# \ingroup rpuserdata
# \ref RwFrameGetUserDataArray is used to retrieve a \ref RpUserDataArray
# object stored on a \ref RwFrame.
# The UserData plugin must be attached before using this function.
#
# \param frame pointer to the frame object
# \param data the index of the user data array object to retrieve
#
# \return a pointer to the user data array object if it exists, NULL otherwise
#
# \see RwFrameGetUserDataArrayCount
# \see RpUserDataPluginAttach
RpUserDataArray *
def RwFrameGetUserDataArray(frame, data):
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RwFrameGetUserDataArray"))
    RWASSERT(frame)

    userDataList = RWFRAMEGETCONSTUSERDATALIST(frame)

    if data < userDataList.numElements:
        RWRETURN(&(userDataList.userData[data]))
    else:
        RWRETURN(None)

# Camera API

#
# \ingroup rpuserdata
# \ref RwCameraAddUserDataArray is used to allocate and add a new
# \ref RpUserDataArray to a \ref RwCamera object.
# The UserData plugin must be attached before using this function.
#
# \param camera pointer to the camera object
# \param name an identifier string for the the user data array
# \param format the format of the user data array elements
# \param numElements the number of elements on the user data array
#
# \return an index to the user data array on success, -1 on failure.
#
# \see RwCameraGetUserDataArray
# \see RwCameraRemoveUserDataArray
# \see RpUserDataPluginAttach
RwInt32
def RwCameraAddUserDataArray(camera, name, format, numElements):
    index: "RwInt32" = None
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RwCameraAddUserDataArray"))
    RWASSERT(camera)

    userDataList = RWCAMERAGETUSERDATALIST(camera)

    index =
    UserDataListAddElement(userDataList, name, format, numElements)

    RWRETURN(index)

#
# \ingroup rpuserdata
# \ref RwCameraRemoveUserDataArray is used to remove and
# deallocate a \ref RpUserDataArray added to a \ref RwCamera object
# by \ref RwCameraAddUserDataArray.
#
# After calling this function any indices used to reference userdata
# arrays on this object should be treated as invalid and recalculated.
#
# The UserData plugin must be attached before using this function.
#
# \param camera  pointer to the camera object
# \param index  the index of the array to remove
#
# \return a pointer to the camera on success, otherwise NULL
#
# \see RwCameraGetUserDataArray
# \see RwCameraAddUserDataArray
# \see RpUserDataPluginAttach
RwCamera *
def RwCameraRemoveUserDataArray(camera, index):
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RwCameraRemoveUserDataArray"))
    RWASSERT(camera)

    userDataList = RWCAMERAGETUSERDATALIST(camera)
    UserDataListRemoveElement(userDataList, index)

    RWRETURN(camera)

#
# \ingroup rpuserdata
# \ref RwCameraGetUserDataArrayCount is used to retrieve the number of
# user data arrays stored with a \ref RwCamera.
# The UserData plugin must be attached before using this function.
#
# \param camera pointer to the camera object
#
# \return the number of user data array stored with the camera on success, otherwise -1
#
# \see RwCameraGetUserDataArray
# \see RpUserDataPluginAttach
RwInt32
def RwCameraGetUserDataArrayCount(camera):
    userDataList: "RpUserDataList" = None
    numElements: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwCameraGetUserDataArrayCount"))
    RWASSERT(camera)

    userDataList = RWCAMERAGETCONSTUSERDATALIST(camera)
    numElements = UserDataListGetNumElements(userDataList)

    RWRETURN(numElements)

#
# \ingroup rpuserdata
# \ref RwCameraGetUserDataArray is used to retrieve a \ref RpUserDataArray
# object stored on a \ref RwCamera.
# The UserData plugin must be attached before using this function.
#
# \param camera pointer to the camera object
# \param data the index of the user data array object to retrieve
#
# \return a pointer to the user data array object if it exists, NULL otherwise
#
# \see RwCameraGetUserDataArrayCount
# \see RpUserDataPluginAttach
RpUserDataArray *
def RwCameraGetUserDataArray(camera, data):
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RwCameraGetUserDataArray"))
    RWASSERT(camera)

    userDataList = RWCAMERAGETCONSTUSERDATALIST(camera)

    if data < userDataList.numElements:
        RWRETURN(&(userDataList.userData[data]))
    else:
        RWRETURN(None)

# Light API

#
# \ingroup rpuserdata
# \ref RpLightAddUserDataArray is used to allocate and add a new
# \ref RpUserDataArray to a \ref RpLight object.
# The UserData plugin must be attached before using this function.
#
# \param light pointer to the light object
# \param name an identifier string for the the user data array
# \param format the format of the user data array elements
# \param numElements the number of elements on the user data array
#
# \return an index to the user data array on success, -1 on failure.
#
# \see RpLightGetUserDataArray
# \see RpLightRemoveUserDataArray
# \see RpUserDataPluginAttach
RwInt32
def RpLightAddUserDataArray(light, name, format, numElements):
    index: "RwInt32" = None
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RpLightAddUserDataArray"))
    RWASSERT(light)

    userDataList = RPLIGHTGETUSERDATALIST(light)

    index =
    UserDataListAddElement(userDataList, name, format, numElements)

    RWRETURN(index)

#
# \ingroup rpuserdata
# \ref RpLightRemoveUserDataArray is used to remove and
# deallocate a \ref RpUserDataArray added to a \ref RpLight object
# by \ref RpLightAddUserDataArray.
#
# After calling this function any indices used to reference userdata
# arrays on this object should be treated as invalid and recalculated.
#
# The UserData plugin must be attached before using this function.
#
# \param light  pointer to the light object
# \param index  the index of the array to remove
#
# \return a pointer to the camera on success, otherwise NULL
#
# \see RpLightGetUserDataArray
# \see RpLightAddUserDataArray
# \see RpUserDataPluginAttach
RpLight *
def RpLightRemoveUserDataArray(light, index):
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RpLightRemoveUserDataArray"))
    RWASSERT(light)

    userDataList = RPLIGHTGETUSERDATALIST(light)
    UserDataListRemoveElement(userDataList, index)

    RWRETURN(light)

#
# \ingroup rpuserdata
# \ref RpLightGetUserDataArrayCount is used to retrieve the number of
# user data arrays stored with a \ref RpLight.
# The UserData plugin must be attached before using this function.
#
# \param light pointer to the light object
#
# \return the number of user data array stored with the light on success, otherwise -1
#
# \see RpLightGetUserDataArray
# \see RpUserDataPluginAttach
RwInt32
def RpLightGetUserDataArrayCount(light):
    userDataList: "RpUserDataList" = None
    numElements: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpLightGetUserDataArrayCount"))
    RWASSERT(light)

    userDataList = RPLIGHTGETCONSTUSERDATALIST(light)
    numElements = UserDataListGetNumElements(userDataList)

    RWRETURN(numElements)

#
# \ingroup rpuserdata
# \ref RpLightGetUserDataArray is used to retrieve a \ref RpUserDataArray
# object stored on a \ref RpLight.
# The UserData plugin must be attached before using this function.
#
# \param light pointer to the light object
# \param data the index of the user data array object to retrieve
#
# \return a pointer to the user data array object if it exists, NULL otherwise
#
# \see RpLightGetUserDataArrayCount
# \see RpUserDataPluginAttach
RpUserDataArray *
def RpLightGetUserDataArray(light, data):
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RpLightGetUserDataArray"))
    RWASSERT(light)

    userDataList = RPLIGHTGETCONSTUSERDATALIST(light)

    if data < userDataList.numElements:
        RWRETURN(&(userDataList.userData[data]))
    else:
        RWRETURN(None)

# Material API

#
# \ingroup rpuserdata
# \ref RpMaterialAddUserDataArray is used to allocate and add a new
# \ref RpUserDataArray to a \ref RpMaterial object.
# The UserData plugin must be attached before using this function.
#
# \param material pointer to the material object
# \param name an identifier string for the the user data array
# \param format the format of the user data array elements
# \param numElements the number of elements on the user data array
#
# \return an index to the user data array on success, -1 on failure.
#
# \see RpMaterialGetUserDataArray
# \see RpMaterialRemoveUserDataArray
# \see RpUserDataPluginAttach
RwInt32
def RpMaterialAddUserDataArray(material, name, format, numElements):
    index: "RwInt32" = None
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RpMaterialAddUserDataArray"))
    RWASSERT(material)

    userDataList = RPMATERIALGETUSERDATALIST(material)

    index =
    UserDataListAddElement(userDataList, name, format, numElements)

    RWRETURN(index)

#
# \ingroup rpuserdata
# \ref RpMaterialRemoveUserDataArray is used to remove and
# deallocate a \ref RpUserDataArray added to a \ref RpMaterial object
# by \ref RpMaterialAddUserDataArray.
#
# After calling this function any indices used to reference userdata
# arrays on this object should be treated as invalid and recalculated.
#
# The UserData plugin must be attached before using this function.
#
# \param material  pointer to the material object
# \param index  the index of the array to remove
#
# \return a pointer to the material on success, otherwise NULL
#
# \see RpMaterialGetUserDataArray
# \see RpMaterialAddUserDataArray
# \see RpUserDataPluginAttach
RpMaterial *
def RpMaterialRemoveUserDataArray(material, index):
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RpMaterialRemoveUserDataArray"))
    RWASSERT(material)

    userDataList = RPMATERIALGETUSERDATALIST(material)
    UserDataListRemoveElement(userDataList, index)

    RWRETURN(material)

#
# \ingroup rpuserdata
# \ref RpMaterialGetUserDataArrayCount is used to retrieve the number of
# user data arrays stored with a \ref RpMaterial.
# The UserData plugin must be attached before using this function.
#
# \param material pointer to the material object
#
# \return the number of user data array stored with the material on success, otherwise -1
#
# \see RpMaterialGetUserDataArray
# \see RpUserDataPluginAttach
RwInt32
def RpMaterialGetUserDataArrayCount(material):
    userDataList: "RpUserDataList" = None
    numElements: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpMaterialGetUserDataArrayCount"))
    RWASSERT(material)

    userDataList = RPMATERIALGETCONSTUSERDATALIST(material)
    numElements = UserDataListGetNumElements(userDataList)

    RWRETURN(numElements)

#
# \ingroup rpuserdata
# \ref RpMaterialGetUserDataArray is used to retrieve a \ref RpUserDataArray
# object stored on a \ref RpMaterial.
# The UserData plugin must be attached before using this function.
#
# \param material pointer to the material object
# \param data the index of the user data array object to retrieve
#
# \return a pointer to the user data array object if it exists, NULL otherwise
#
# \see RpMaterialGetUserDataArrayCount
# \see RpUserDataPluginAttach
RpUserDataArray *
def RpMaterialGetUserDataArray(material, data):
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RpMaterialGetUserDataArray"))
    RWASSERT(material)

    userDataList = RPMATERIALGETCONSTUSERDATALIST(material)

    if data < userDataList.numElements:
        RWRETURN(&(userDataList.userData[data]))
    else:
        RWRETURN(None)

# Texture API

#
# \ingroup rpuserdata
# \ref RwTextureAddUserDataArray is used to allocate and add a new
# \ref RpUserDataArray to a \ref RwTexture object.
# The UserData plugin must be attached before using this function.
#
# \param texture pointer to the texture object
# \param name an identifier string for the the user data array
# \param format the format of the user data array elements
# \param numElements the number of elements on the user data array
#
# \return an index to the user data array on success, -1 on failure.
#
# \see RwTextureGetUserDataArray
# \see RwTextureRemoveUserDataArray
# \see RpUserDataPluginAttach
RwInt32
def RwTextureAddUserDataArray(texture, name, format, numElements):
    index: "RwInt32" = None
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RwTextureAddUserDataArray"))
    RWASSERT(texture)

    userDataList = RWTEXTUREGETUSERDATALIST(texture)

    index =
    UserDataListAddElement(userDataList, name, format, numElements)

    RWRETURN(index)

#
# \ingroup rpuserdata
# \ref RwTextureRemoveUserDataArray is used to remove and
# deallocate a \ref RpUserDataArray added to a \ref RwTexture object
# by \ref RwTextureAddUserDataArray.
#
# After calling this function any indices used to reference userdata
# arrays on this object should be treated as invalid and recalculated.
#
# The UserData plugin must be attached before using this function.
#
# \param texture  pointer to the texture object
# \param index  the index of the array to remove
#
# \return a pointer to the texture on success, otherwise NULL
#
# \see RwTextureGetUserDataArray
# \see RwTextureAddUserDataArray
# \see RpUserDataPluginAttach
RwTexture *
def RwTextureRemoveUserDataArray(texture, index):
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RwTextureRemoveUserDataArray"))
    RWASSERT(texture)

    userDataList = RWTEXTUREGETUSERDATALIST(texture)
    UserDataListRemoveElement(userDataList, index)

    RWRETURN(texture)

#
# \ingroup rpuserdata
# \ref RwTextureGetUserDataArrayCount is used to retrieve the number of
# user data arrays stored with a \ref RwTexture.
# The UserData plugin must be attached before using this function.
#
# \param texture pointer to the texture object
#
# \return the number of user data array stored with the texture on success, otherwise -1
#
# \see RwTextureGetUserDataArray
# \see RpUserDataPluginAttach
RwInt32
def RwTextureGetUserDataArrayCount(texture):
    userDataList: "RpUserDataList" = None
    numElements: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwTextureGetUserDataArrayCount"))
    RWASSERT(texture)

    userDataList = RWTEXTUREGETCONSTUSERDATALIST(texture)
    numElements = UserDataListGetNumElements(userDataList)

    RWRETURN(numElements)

#
# \ingroup rpuserdata
# \ref RwTextureGetUserDataArray is used to retrieve a \ref RpUserDataArray
# object stored on a \ref RwTexture.
# The UserData plugin must be attached before using this function.
#
# \param texture pointer to the texture object
# \param data the index of the user data array object to retrieve
#
# \return a pointer to the user data array object if it exists, NULL otherwise
#
# \see RwTextureGetUserDataArrayCount
# \see RpUserDataPluginAttach
RpUserDataArray *
def RwTextureGetUserDataArray(texture, data):
    userDataList: "RpUserDataList" = None

    RWAPIFUNCTION(RWSTRING("RwTextureGetUserDataArray"))
    RWASSERT(texture)

    userDataList = RWTEXTUREGETCONSTUSERDATALIST(texture)

    if data < userDataList.numElements:
        RWRETURN(&(userDataList.userData[data]))
    else:
        RWRETURN(None)


# User Data Array API

#
# \ingroup rpuserdata
# \ref RpUserDataArrayGetName is used to retrieve the identifier string
# attached to a a \ref RpUserDataArray object.
# The UserData plugin must be attached before using this function.
#
# \param userData pointer to the user data array object
#
# \return the identifier string of the user data array object.
#
# \see RpGeometryGetUserDataArray
# \see RpWorldSectorGetUserDataArray
# \see RwFrameGetUserDataArray
# \see RpUserDataPluginAttach
RwChar *
def RpUserDataArrayGetName(userData):
    RWAPIFUNCTION(RWSTRING("RpUserDataArrayGetName"))
    RWASSERT(userData)

    RWRETURN(userData.name)

#
# \ingroup rpuserdata
# \ref RpUserDataArrayGetFormat is used to get format of the data elements
# stored by a \ref RpUserDataArray object.
# The UserData plugin must be attached before using this function.
#
# \param userData pointer to the user data array object
#
# \return the format of the elements stored by the user data array object.
#
# \see RpGeometryGetUserDataArray
# \see RpWorldSectorGetUserDataArray
# \see RwFrameGetUserDataArray
# \see RpUserDataPluginAttach
RpUserDataFormat
def RpUserDataArrayGetFormat(userData):
    RWAPIFUNCTION(RWSTRING("RpUserDataArrayGetFormat"))
    RWASSERT(userData)

    RWRETURN(userData.format)

#
# \ingroup rpuserdata
# \ref RpUserDataArrayGetNumElements
# is used to get the number of data elements
# stored by a \ref RpUserDataArray object.
# The UserData plugin must be attached before using this function.
#
# \param userData pointer to the user data array object
#
# \return the number of elements stored by the user data array object.
#
# \see RpGeometryGetUserDataArray
# \see RpWorldSectorGetUserDataArray
# \see RwFrameGetUserDataArray
# \see RpUserDataPluginAttach
RwInt32
def RpUserDataArrayGetNumElements(userData):
    RWAPIFUNCTION(RWSTRING("RpUserDataArrayGetNumElements"))
    RWASSERT(userData)

    RWRETURN(userData.numElements)

#
# \ingroup rpuserdata
# \ref RpUserDataArrayGetInt is used to get the integer stored at entry
# index in the \ref RpUserDataArray object.
# The UserData plugin must be attached before using this function.
#
# \param userData poinnter to the user data array object
# \param index the index in the data array to be retrieved
#
# \return the integer element
#
# \see RpGeometryGetUserDataArray
# \see RpWorldSectorGetUserDataArray
# \see RwFrameGetUserDataArray
# \see RpUserDataArraySetInt
# \see RpUserDataPluginAttach
RwInt32
def RpUserDataArrayGetInt(userData, index):
    RWAPIFUNCTION(RWSTRING("RpUserDataArrayGetInt"))

    RWASSERT(userData)
    RWASSERT(index < userData.numElements)
    RWASSERT(userData.format == rpINTUSERDATA)

    RWRETURN((userData.data)[index])

#
# \ingroup rpuserdata
# \ref RpUserDataArrayGetReal is used to get the real stored at entry
# index in the \ref RpUserDataArray object.
# The UserData plugin must be attached before using this function.
#
# \param userData pointer to the user data array object
# \param index the index in the data array to be retrieved
#
# \return the real element
#
# \see RpGeometryGetUserDataArray
# \see RpWorldSectorGetUserDataArray
# \see RwFrameGetUserDataArray
# \see RpUserDataArraySetReal
# \see RpUserDataPluginAttach
RwReal
def RpUserDataArrayGetReal(userData, index):
    RWAPIFUNCTION(RWSTRING("RpUserDataArrayGetReal"))

    RWASSERT(userData)
    RWASSERT(index < userData.numElements)
    RWASSERT(userData.format == rpREALUSERDATA)

    RWRETURN((userData.data)[index])

#
# \ingroup rpuserdata
# \ref RpUserDataArrayGetString is used to get the string stored at entry
# index in the \ref RpUserDataArray object.
# The UserData plugin must be attached before using this function.
#
# \param userData pointer to the user data array object
# \param index the index in the data array to be retrieved
#
# \return the string element
#
# \see RpGeometryGetUserDataArray
# \see RpWorldSectorGetUserDataArray
# \see RwFrameGetUserDataArray
# \see RpUserDataArraySetString
# \see RpUserDataPluginAttach
RwChar *
def RpUserDataArrayGetString(userData, index):
    RWAPIFUNCTION(RWSTRING("RpUserDataArrayGetString"))

    RWASSERT(userData)
    RWASSERT(index < userData.numElements)
    RWASSERT(userData.format == rpSTRINGUSERDATA)

    RWRETURN((userData.data)[index])

#
# \ingroup rpuserdata
# \ref RpUserDataArraySetInt is used to set the integer stored at entry
# index in the \ref RpUserDataArray object.
# The UserData plugin must be attached before using this function.
#
# \param userData pointer to the user data array object
# \param index the index in the data array to be stored
# \param value the integer value to be stored
#
# \see RpGeometryGetUserDataArray
# \see RpWorldSectorGetUserDataArray
# \see RwFrameGetUserDataArray
# \see RpUserDataArrayGetInt
# \see RpUserDataPluginAttach
void
def RpUserDataArraySetInt(userData, index, value):
    RWAPIFUNCTION(RWSTRING("RpUserDataArraySetInt"))

    RWASSERT(userData)
    RWASSERT(index < userData.numElements)
    RWASSERT(userData.format == rpINTUSERDATA)

    (userData.data)[index] = value

    RWRETURNVOID()

#
# \ingroup rpuserdata
# \ref RpUserDataArraySetReal is used to set the real stored at entry
# index in the \ref RpUserDataArray object.
# The UserData plugin must be attached before using this function.
#
# \param userData pointer to the user data array object
# \param index the index in the data array to be stored
# \param value the real value to be stored
#
# \see RpGeometryGetUserDataArray
# \see RpWorldSectorGetUserDataArray
# \see RwFrameGetUserDataArray
# \see RpUserDataArrayGetReal
# \see RpUserDataPluginAttach
void
def RpUserDataArraySetReal(userData, index, value):
    RWAPIFUNCTION(RWSTRING("RpUserDataArraySetReal"))

    RWASSERT(userData)
    RWASSERT(index < userData.numElements)
    RWASSERT(userData.format == rpREALUSERDATA)

    (userData.data)[index] = value

    RWRETURNVOID()

#
# \ingroup rpuserdata
# \ref RpUserDataArraySetString is used to set the string stored at entry
# index in the \ref RpUserDataArray object.
# The UserData plugin must be attached before using this function.
#
# \param userData pointer to the user data array object
# \param index the index in the data array to be stored
# \param value the string value to be stored
#
# \see RpGeometryGetUserDataArray
# \see RpWorldSectorGetUserDataArray
# \see RwFrameGetUserDataArray
# \see RpUserDataArrayGetReal
# \see RpUserDataPluginAttach
void
def RpUserDataArraySetString(userData, index, value):
    RWAPIFUNCTION(RWSTRING("RpUserDataArraySetString"))

    RWASSERT(userData)
    RWASSERT(index < userData.numElements)
    RWASSERT(userData.format == rpSTRINGUSERDATA)

    if (userData.data)[index]!=None:
        RwFree((userData.data)[index])

    if value == None:
        (userData.data)[index] = None
    else:
        rwstrdup((userData.data)[index], value)


    RWRETURNVOID()

#
# \ingroup rpuserdata
# \ref RpUserDataGetFormatSize is used get the size (in bytes) of a given
# UserData element format.
# The UserData plugin must be attached before using this function.
#
# \param format the user data array format
#
# \return size of the user data array format in bytes.
#
# \see RpUserDataPluginAttach
RwInt32
def RpUserDataGetFormatSize(format):
    RWAPIFUNCTION(RWSTRING("RpUserDataGetFormatSize"))

    match format:
        case rpINTUSERDATA:
            RWRETURN(len(RwInt32))
        break
        case rpREALUSERDATA:
            RWRETURN(len(RwReal))
        break
        case rpSTRINGUSERDATA:
            RWRETURN(len(RwChar *))
        break
        case _:
            RWRETURN(0)
        break

# Plugin API

#
# \ingroup rpuserdata
# \ref RpUserDataPluginAttach is used to attach the UserData plugin to the
# RenderWare system. The plugin must be attached between initializing the
# system with \ref RwEngineInit and opening it with \ref RwEngineOpen.
#
# Note that the include file rpusrdat.h is required and must be included by
# an application wishing to use this facility. The UserData library is
# contained in the file rpusrdat.lib.
#
# \return Returns TRUE if successful, FALSE otherwise
# an error.
#
# \see RpGeometryAddUserDataArray
# \see RpWorldSectorAddUserDataArray
# \see RwFrameAddUserDataArray
# \see RpGeometryRemoveUserDataArray
# \see RpWorldSectorRemoveUserDataArray
# \see RwFrameRemoveUserDataArray
# \see RpGeometryGetUserDataArray
# \see RpWorldSectorGetUserDataArray
# \see RwFrameGetUserDataArray
#
RwBool
def RpUserDataPluginAttach():
    offset: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpUserDataPluginAttach"))

    # Register Engine plugin
    offset =
    RwEngineRegisterPlugin(0, rwID_USERDATAPLUGIN, UserDataOpen, UserDataClose)
    if offset < 0:
        RWRETURN(False)

    # Register RpGeometry plugin
    userDataGeometryOffset =
    RpGeometryRegisterPlugin(len(RpUserDataList), rwID_USERDATAPLUGIN, UserDataObjectConstruct, UserDataObjectDestruct, UserDataObjectCopy)

    if userDataGeometryOffset < 0:
        RWRETURN(False)

    userDataGeometryStreamOffset =
    RpGeometryRegisterPluginStream(rwID_USERDATAPLUGIN, UserDataObjectStreamRead, UserDataObjectStreamWrite, UserDataObjectGetSize)

    if userDataGeometryStreamOffset < 0:
        RWRETURN(False)

    # Register RpWorldSector plugin
    userDataWorldSectorOffset =
    RpWorldSectorRegisterPlugin(len(RpUserDataList), rwID_USERDATAPLUGIN, UserDataObjectConstruct, UserDataObjectDestruct, UserDataObjectCopy)

    if userDataGeometryOffset < 0:
        RWRETURN(False)

    userDataWorldSectorStreamOffset =
    RpWorldSectorRegisterPluginStream(rwID_USERDATAPLUGIN, UserDataObjectStreamRead, UserDataObjectStreamWrite, UserDataObjectGetSize)

    if userDataGeometryStreamOffset < 0:
        RWRETURN(False)

    # Register RwFrame plugin
    userDataFrameOffset =
    RwFrameRegisterPlugin(len(RpUserDataList), rwID_USERDATAPLUGIN, UserDataObjectConstruct, UserDataObjectDestruct, UserDataObjectCopy)

    if userDataFrameOffset < 0:
        RWRETURN(False)

    userDataFrameStreamOffset =
    RwFrameRegisterPluginStream(rwID_USERDATAPLUGIN, UserDataObjectStreamRead, UserDataObjectStreamWrite, UserDataObjectGetSize)

    if userDataFrameStreamOffset < 0:
        RWRETURN(False)

    # Register RwCamera plugin
    userDataCameraOffset =
    RwCameraRegisterPlugin(len(RpUserDataList), rwID_USERDATAPLUGIN, UserDataObjectConstruct, UserDataObjectDestruct, UserDataObjectCopy)

    if userDataCameraOffset < 0:
        RWRETURN(False)

    userDataCameraStreamOffset =
    RwCameraRegisterPluginStream(rwID_USERDATAPLUGIN, UserDataObjectStreamRead, UserDataObjectStreamWrite, UserDataObjectGetSize)

    if userDataCameraStreamOffset < 0:
        RWRETURN(False)

    # Register RpLight plugin
    userDataLightOffset =
    RpLightRegisterPlugin(len(RpUserDataList), rwID_USERDATAPLUGIN, UserDataObjectConstruct, UserDataObjectDestruct, UserDataObjectCopy)

    if userDataLightOffset < 0:
        RWRETURN(False)

    userDataLightStreamOffset =
    RpLightRegisterPluginStream(rwID_USERDATAPLUGIN, UserDataObjectStreamRead, UserDataObjectStreamWrite, UserDataObjectGetSize)

    if userDataLightStreamOffset < 0:
        RWRETURN(False)

    # Register RpMaterial plugin
    userDataMaterialOffset =
    RpMaterialRegisterPlugin(len(RpUserDataList), rwID_USERDATAPLUGIN, UserDataObjectConstruct, UserDataObjectDestruct, UserDataObjectCopy)

    if userDataMaterialOffset < 0:
        RWRETURN(False)

    userDataMaterialStreamOffset =
    RpMaterialRegisterPluginStream(rwID_USERDATAPLUGIN, UserDataObjectStreamRead, UserDataObjectStreamWrite, UserDataObjectGetSize)

    if userDataMaterialStreamOffset < 0:
        RWRETURN(False)

    # Register RwTexture plugin
    userDataTextureOffset =
    RwTextureRegisterPlugin(len(RpUserDataList), rwID_USERDATAPLUGIN, UserDataObjectConstruct, UserDataObjectDestruct, UserDataObjectCopy)

    if userDataTextureOffset < 0:
        RWRETURN(False)

    userDataTextureStreamOffset =
    RwTextureRegisterPluginStream(rwID_USERDATAPLUGIN, UserDataObjectStreamRead, UserDataObjectStreamWrite, UserDataObjectGetSize)

    if userDataTextureStreamOffset < 0:
        RWRETURN(False)

    RWRETURN(True)
