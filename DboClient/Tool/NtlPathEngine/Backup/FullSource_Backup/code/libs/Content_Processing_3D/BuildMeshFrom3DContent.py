# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/BuildMeshFrom3DContent.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/BuildMeshFrom3DContent.cpp` (168 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.BuildMeshFrom3DContent import *  # noqa: F403 (it is fine)
from BuildSolidObjects import *  # noqa: F403 (it is fine)
from Extrude import *  # noqa: F403 (it is fine)
from BSP3D import *  # noqa: F403 (it is fine)
from OperandsFromFaceVertex import *  # noqa: F403 (it is fine)
from BSPStats import *  # noqa: F403 (it is fine)
from BSPVertices import *  # noqa: F403 (it is fine)
from Approximate import *  # noqa: F403 (it is fine)
from ConvertToMesh3D import *  # noqa: F403 (it is fine)
from ValidateVolume import *  # noqa: F403 (it is fine)
from SourceDataLookup import *  # noqa: F403 (it is fine)
from RemoveFragments import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.cPathEngine import *  # noqa: F403 (it is fine)
from libs.PathEngine_Interface.interface.Singletons import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)

iMesh*
def BuildMeshFrom3DContent(meshObjectPointers, numberOfMeshObjects, solidObjects, extrudeHeight, maxStepHeight, maxSlope, options, progressCallBack):
    INTERFACE_ASSERT(extrudeHeight >= 1)
    if extrudeHeight < 1:
        extrudeHeight = 1
    if extrudeHeight > 8191:
        const char *const attributes[] =
            "supportedRange", "8191",
            0
        Error("NonFatal", "BuildMeshFrom3DContent() - The extrude height specified is outside the supported range and will be reduced to fit this range.", attributes)
        extrudeHeight = 8191
    tPoint3 extrudeOffset(0, 0, -extrudeHeight, 8191)

    INTERFACE_ASSERT(numberOfMeshObjects >= 0)
    if numberOfMeshObjects < 0:
        numberOfMeshObjects = 0

    list operands
    meshAndFaceLookup: "list" = None
    i: "tSigned32" = None
    for i in range(0, numberOfMeshObjects):
        ExtrudedOperandsFromFaceVertex(*meshObjectPointers[i], extrudeOffset, i, operands, meshAndFaceLookup)
    #    for(i = 0; i != SizeL(operands); ++i)
    #    {
    #        ValidateVolume(*operands[i]);
    #    }

    if solidObjects:
        firstToExtrude = SizeL(operands)
        BuildSolidObjects(*solidObjects, operands)
        for i in range(firstToExtrude, SizeL(operands)):
            assertD(operands[i].faces() >= 4)
            Extrude(*operands[i], extrudeHeight)
            assertD(operands[i].faces() >= 4)
            operands[i].consolidate()

    cSourceDataLookup sourceDataLookup(meshObjectPointers, solidObjects, meshAndFaceLookup)

    cDynamicFraction maxSlopeFraction(maxSlope)
    maxSlopeFraction /= 100
    stats: "cBSPStats" = None
    resultVertices: "cBSPVertices" = None
    resultDynamic: "tMesh_Dynamic" = None
    CombineOperandsAndExtractGround(operands, sourceDataLookup, resultDynamic, resultVertices, stats, maxStepHeight, maxSlopeFraction, sourceDataLookup, options, progressCallBack)

    for i in range(0, SizeL(operands)):
        del operands[i]
    operands.clear()

    #    {
    #        const char* value = GetValueForAttribute(options, "removeFragmentsWithThreshold");
    #        if(value)
    #        {
    #            RemoveFragments(resultDynamic, resultVertices, ValueAsLong(value));
    #        }
    #    }

    if resultDynamic.empty():
        return 0

    resultMesh3D: "tMesh_3D" = None

    ConvertToMesh3D(resultVertices, resultDynamic, resultMesh3D)

    surfaceTypes = 0
    sectionIDs = 0
    userData = 0

    assertD(resultDynamic.faceSize() == resultDynamic.faces())
    for i in range(0, resultDynamic.faces()):
        operandIndex = resultDynamic.faceAt(i)._operandIndex
        assertD(operandIndex != -1)

        surfaceType = sourceDataLookup.faceAttribute(operandIndex, PE_FaceAttribute_SurfaceType)
        if surfaceType != 0:
            if not surfaceTypes:
                surfaceTypes = list(resultDynamic.faces(), 0)
            (*surfaceTypes)[i] = surfaceType
        sectionID = sourceDataLookup.faceAttribute(operandIndex, PE_FaceAttribute_SectionID)
        if sectionID != -1:
            if not sectionIDs:
                sectionIDs = list(resultDynamic.faces(), -1)
            (*sectionIDs)[i] = sectionID
        userDataValue = sourceDataLookup.faceAttribute(operandIndex, PE_FaceAttribute_UserData)
        if userDataValue != 0:
            if not userData:
                userData = list(resultDynamic.faces(), 0)
            (*userData)[i] = userDataValue

    result = nSingletons.pathEngine().constructMeshFrom3D( resultMesh3D, surfaceTypes, sectionIDs, userData, options )
    return result
