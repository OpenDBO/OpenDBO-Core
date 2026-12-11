# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CWorldSectorEntity_RpWorldSector.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CWorldSectorEntity_RpWorldSector.cpp` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CWorldSectorEntity_RpWorldSector.cpp
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from StdAfx import *  # noqa: F403 (it is fine)

from CAtomicEntity import *  # noqa: F403 (it is fine)
from CSceneManager import *  # noqa: F403 (it is fine)

from CWorldSectorEntity import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Name			: RpWorldSectorExPlugInAttach
# Desc			:
# Privilege	:
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

# 우디
def RenderWorldSectorAtomic(self, pRenderer) -> "RwBool":
    pRpWorldSector = GetRpWorldSector()
    pRwCamera = RwCamera(pRenderer.GetRwInstance())
    pNodeCurrent: "RwLLLink" = None
    pNodeEnd: "RwLLLink" = None
    pRpAtomicTie: "RpTie" = None
    pRpAtomic: "RpAtomic" = None
    pBoundingSphere: "RwSphere" = None
    pRwInstanceEx: "SRwInstanceEx" = None
    pAtomicEntity: "CEntity" = None

    pNodeCurrent = rwLinkListGetFirstLLLink( pRpWorldSector.collAtomicsInWorldSector )
    pNodeEnd = rwLinkListGetTerminator( pRpWorldSector.collAtomicsInWorldSector )

    while pNodeCurrent != pNodeEnd:
        pRpAtomicTie = rwLLLinkGetData( pNodeCurrent, RpTie, lAtomicInWorldSector )
        pRpAtomic = pRpAtomicTie.apAtom

        if rwObjectTestFlags( pRpAtomic, rpATOMICRENDER ):
            if pRpAtomic.renderFrame != RWSRCGLOBAL(renderFrame):
                pBoundingSphere = RpAtomicGetWorldBoundingSphere( pRpAtomic )

                if RwCameraFrustumTestSphere( pRwCamera, pBoundingSphere ) != rwSPHEREOUTSIDE:
                    pRwInstanceEx = CAtomicEntity.GetPlugInDataFromRpAtomic( pRpAtomic )

                    pAtomicEntity = pRwInstanceEx.GetEntity()

                    if pAtomicEntity != None:
                        if pAtomicEntity.RenderFrame( pRenderer ) == False:
                            return False

                pRpAtomic.renderFrame = RWSRCGLOBAL( renderFrame )

        pNodeCurrent = rwLLLinkGetNext( pNodeCurrent )

    return True


#*****************************************************************************
#
# End of File : CWorldSectorEntity_RpWorldSector.cpp
#
#*****************************************************************************
