# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/ntlworldinterface_c.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/ntlworldinterface.c` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# ntlworldinterface.h
#
# copyright (c) 2005 ntl-inc Ltd.
#
# author : woody1019
#
# purpose :
#


#
# headers
from ntlworldinterface import *  # noqa: F403 (it is fine)


#
# NtlWorldImportTerminationBuildCB : initialzie spatial algorithm related terminator
def NtlWorldImportTerminationBuildCB(pBuildSector, pBuildStatus, pData) -> "RwBool":
    if (pBuildSector.boundingBox.sup.x - pBuildSector.boundingBox.inf.x) == dGET_WORLD_PARAM().WorldSectorSize and (pBuildSector.boundingBox.sup.z - pBuildSector.boundingBox.inf.z) == dGET_WORLD_PARAM().WorldSectorSize:
        return True

    return False

#
# NtlWorldImportPartitionBuildCB : initialzie spatial algorithm related constructor
def NtlWorldImportPartitionBuildCB(pBuildSector, pBuildStatus, pPartition, pData) -> "RwReal":
    if (pBuildSector.boundingBox.sup.x - pBuildSector.boundingBox.inf.x) == (pBuildSector.boundingBox.sup.z - pBuildSector.boundingBox.inf.z):
        # this partition is square. therefore, we split it perp. to the x axis

        # Perp. to the X axis
        pPartition.type = 0

        pPartition.value = (pBuildSector.boundingBox.sup.x - pBuildSector.boundingBox.inf.x) / 2 + pBuildSector.boundingBox.inf.x
        RtWorldImportSetPartitionStatistics(pBuildSector, pPartition)
    else:
        # this partition is not square. therefore, we split it perp. to the z axis

        # perp. to the z axis
        pPartition.type = 8

        pPartition.value = (pBuildSector.boundingBox.sup.z - pBuildSector.boundingBox.inf.z) / 2 + pBuildSector.boundingBox.inf.z
        RtWorldImportSetPartitionStatistics(pBuildSector, pPartition)

    return 0.0
#
# RpWorld* RpNtlWorldCreateEmpty()
# {
# RpWorld *pWorld;
# RwBBox NtlWorldBBox = {{0.0f, 0.0f, 0.0f}, {0.0f, 0.0f, 0.0f}};
#
# pWorld = RpWorldCreate(&NtlWorldBBox);
#
# return pWorld;
# }

#
# RpGeoMipTileDestroy :
def RpNtlWorldCreate() -> "RpWorld":
    pWorld: "RpWorld" = None
    pWorldImport: "RtWorldImport" = None
    WorldImportParams: "RtWorldImportParameters" = None
    NtlWorldPlugInParam: "sNtlWorldPlugInParam" = None

    NtlWorldBBox = [ [dGET_WORLD_PARAM().WorldValueMax, 0.0, dGET_WORLD_PARAM().WorldValueMax],
    {dGET_WORLD_PARAM().WorldValueMin, 0.0, dGET_WORLD_PARAM().WorldValueMin}}

    # initialize rtworldimport toolkit
    pWorldImport = RtWorldImportCreate()
    if pWorldImport == None:
        return None

    # initialize rtworldimport parameter and we don't need any flags, as the bsp itself will have no geometry so flags = 0
    RtWorldImportParametersInit(WorldImportParams)
    WorldImportParams.flags = 0
    WorldImportParams.conditionGeometry = False
    WorldImportParams.calcNormals = False
    WorldImportParams.userSpecifiedBBox = True
    WorldImportParams.userBBox = NtlWorldBBox

    # set the bsp tree building callbacks (these will generate a quadtree-like structure of sectors which the geoMip tiles will fit exactly into).
    RtWorldImportSetBuildCallBacks(NtlWorldImportPartitionBuildCB, NtlWorldImportTerminationBuildCB)

    # create the bsp world from the worldImport.
    pWorld = RtWorldImportCreateWorld(pWorldImport, WorldImportParams)

    # now populate the bsp with the GeoMipTiles
    NtlWorldPlugInParam.pWorld = pWorld

    # for optimisation reasons, all tiles share one frame
    dNTL_WORLD_SECTOR_LOCAL(pWorld, pParentFrame) = RwFrameCreate()
    NtlWorldPlugInParam.pParentFrame = dNTL_WORLD_SECTOR_LOCAL(pWorld, pParentFrame)

    # set the world sector render callback to render tiled geometry
    RpWorldSetSectorRenderCallBack(pWorld, dNTL_WORLD_GLOBAL(WorldSectorCBRender))

    RtWorldImportDestroy(pWorldImport)

    return pWorld
