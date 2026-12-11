# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWorldState.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWorldState.cpp` (282 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLWorldState import *  # noqa: F403 (it is fine)

from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager4RWWorld import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLOccluder_Base import *  # noqa: F403 (it is fine)
from NtlPLOccluder_Quad import *  # noqa: F403 (it is fine)

RwUInt32 CNtlPLWorldState.eActiveWorldType = AW_NONE
CNtlPLObject* CNtlPLWorldState.pActiveMiniIndoor = None
CNtlPLObject* CNtlPLWorldState.pActiveMiniIndoorNew = None

def Init(self) -> None:
    eActiveWorldType = AW_NONE

    pActiveMiniIndoor = None
    pActiveMiniIndoorNew = None

def Terminate(self) -> None:
    Init()

def Update(self, vPos) -> None:
    if not GetSceneManager().IsWorldReady():
        return

    UpdateSpace(vPos)

def InitSpace(self) -> None:
    pActiveMiniIndoor = None
    pActiveMiniIndoorNew = None

@dataclass  # was a struct
class SGetWorldSpace:
    self.pTestObject: "CNtlPLObject" = None

    self.fDistMiniIndoor: "RwReal" = None
    self.pNtlPLObjectMiniIndoor: "CNtlPLObject" = None
    self.vCollisionMiniIndoor: "RwV3d" = None

def GetWorldSpace(pIntersection, pCollTriangle, fDistance, pData) -> "RpCollisionTriangle":
    pGetWorldSpace = pData

    if pGetWorldSpace.fDistMiniIndoor > fDistance:
        pGetWorldSpace.pNtlPLObjectMiniIndoor = pGetWorldSpace.pTestObject
        pGetWorldSpace.fDistMiniIndoor = fDistance
        pGetWorldSpace.vCollisionMiniIndoor = pIntersection.t.line.start + ((pIntersection.t.line.end - pIntersection.t.line.start) * fDistance)

    return pCollTriangle

def GetWorldSpace(pIntersection, pWorldSector, pAtomic, fDistance, pData) -> "RpAtomic":
    pPLEntity = CNtlPLEntity(RpNtlAtomicGetData(pAtomic))
    if not pPLEntity:
        return None

    if pPLEntity.GetClassType() != PLENTITY_OBJECT:
        return pAtomic

    pPLObject = pPLEntity
    pGetWorldSpace = pData

    if pPLObject.GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN or pPLObject.GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE:
        intersection: "RpIntersection" = None
        intersection.type = rpINTERSECTLINE
        intersection.t.line.start = pIntersection.t.point
        intersection.t.line.start.y = pIntersection.t.point.y + 0.1
        intersection.t.line.end = pIntersection.t.point
        intersection.t.line.end.y = pIntersection.t.point.y - 768.0

        pGetWorldSpace.pTestObject = pPLObject
        RpAtomicForAllIntersections(pAtomic, intersection, GetWorldSpace, pData)

    return pAtomic

def GetNtlWorldSpace(pvPos, ppPLEntity, pfDist) -> "RwBool":
    if not GetSceneManager().IsWorldReady():
        return False

    intersection: "RpIntersection" = None
    #  	intersection.type		= rpINTERSECTPOINT;
    #  	intersection.t.point	= *pvPos;

    intersection.type = rpINTERSECTSPHERE
    intersection.t.sphere.center = *pvPos
    intersection.t.sphere.radius = 2.0

    sGetWorldSpace: "SGetWorldSpace" = None
    sGetWorldSpace.fDistMiniIndoor = RwRealMAXVAL
    sGetWorldSpace.pNtlPLObjectMiniIndoor = None

    RpWorldForAllAtomicIntersections(CNtlPLGlobal.m_pRpWorld, intersection, GetWorldSpace, sGetWorldSpace)

    if sGetWorldSpace.pNtlPLObjectMiniIndoor:
        fTerrainHeight = -999.0
        if (not (GetSceneManager().GetWorldAttribute(*pvPos) & dNMAP_TRANSPARENCY_TILE_FLAG)) and GetSceneManager().GetTerrainHeight(pvPos, fTerrainHeight):
            if fTerrainHeight < pvPos.y and fTerrainHeight > sGetWorldSpace.vCollisionMiniIndoor.y:
                return False

        if ppPLEntity:
            *ppPLEntity = CNtlPLEntity(sGetWorldSpace.pNtlPLObjectMiniIndoor)
        if pfDist:
            *pfDist = sGetWorldSpace.fDistMiniIndoor
        return True
    return False

def UpdateSpace(self, vPos) -> None:
    fDist = RwRealMAXVAL

    pPLEntity = None
    if GetNtlWorldSpace(vPos, pPLEntity, fDist):
        pActiveMiniIndoorNew = CNtlPLObject(pPLEntity)
    else:
        pActiveMiniIndoorNew = None

    if pActiveMiniIndoor != pActiveMiniIndoorNew:
        pNtlWorldFieldManager = GetSceneManager().GetWorld().GetWorldFieldMgr()
        iSectorIdx = pNtlWorldFieldManager.GetSectorIdx(vPos)
        vecSectorIdx: "list" = None
        if iSectorIdx != -1:
            pNtlWorldFieldManager.GetNeighborSectors(iSectorIdx, vecSectorIdx)
            vecSectorIdx.push_back(iSectorIdx)

        # Occluder Portal Trigger.
        for j in range(0, vecSectorIdx.size()):
            if vecSectorIdx.at(j) == -1:
                continue

            pSectors = pNtlWorldFieldManager.m_pSectors

            for i in range(0, pSectors[vecSectorIdx.at(j)].m_vecNtlPLEntityOccluder_Quad.size()):
                pOccluder = pSectors[vecSectorIdx.at(j)].m_vecNtlPLEntityOccluder_Quad.at(i)
                pOccluder.RunableTrigger((pActiveMiniIndoorNew ? pActiveMiniIndoorNew.GetName() : None))

        if pActiveMiniIndoorNew:
            if pActiveMiniIndoor:
                pass  # TODO(snake): port the rest of this
                # 占쏙옙占쏙옙 -> 占쏙옙占쏙옙
            else:
                pass  # TODO(snake): port the rest of this
                # 占쌤븝옙 -> 占쏙옙占쏙옙
        else:
            # 占쏙옙占쏙옙 -> 占쌤븝옙
            pNtlWorldFieldManager.SetAnotherField()

        pActiveMiniIndoor = pActiveMiniIndoorNew

def CheckEventsWorldEffectChanged(Msg) -> "RwBool":
    if Msg.Id == NPEI_IS_ANOTHER_FIELD_CHANGED or Msg.Id == NPEI_IS_ANOTHER_BLOCK_CHANGED:
        if CNtlPLWorldState.GetActiveMiniIndoor():
            if CNtlPLWorldState.GetActiveMiniIndoor().GetObjectTypePtr() and CNtlPLWorldState.GetActiveMiniIndoor().GetObjectTypePtr().GetFuncFlags() & EPL_OBJECT_FUNC_FLAG_PROPERTY:
                return False
        return True
    elif Msg.Id == NPEI_IS_ANOTHER_OBJECT_CHANGED:
        if not CNtlPLWorldState.GetActiveMiniIndoor():
            return False

        if not CNtlPLWorldState.GetActiveMiniIndoor().GetObjectTypePtr() or not (CNtlPLWorldState.GetActiveMiniIndoor().GetObjectTypePtr().GetFuncFlags() & EPL_OBJECT_FUNC_FLAG_PROPERTY):
            return False
        return True
    return False

def CheckEventsWorldEffectChangedWithOutDelay(Msg) -> "RwBool":
    if Msg.Id == NPEI_IS_ANOTHER_FIELD_CHANGED_WITHOUT_DELAY or Msg.Id == NPEI_IS_ANOTHER_BLOCK_CHANGED_WITHOUT_DELAY:
        if CNtlPLWorldState.GetActiveMiniIndoor():
            if CNtlPLWorldState.GetActiveMiniIndoor().GetObjectTypePtr() and CNtlPLWorldState.GetActiveMiniIndoor().GetObjectTypePtr().GetFuncFlags() & EPL_OBJECT_FUNC_FLAG_PROPERTY:
                return False
        return True
    elif Msg.Id == NPEI_IS_ANOTHER_OBJECT_CHANGED_WITHOUT_DELAY:
        if not CNtlPLWorldState.GetActiveMiniIndoor():
            return False

        if not CNtlPLWorldState.GetActiveMiniIndoor().GetObjectTypePtr() or not (CNtlPLWorldState.GetActiveMiniIndoor().GetObjectTypePtr().GetFuncFlags() & EPL_OBJECT_FUNC_FLAG_PROPERTY):
            return False
        return True
    return False

def GetActiveMiniIndoor(self) -> "CNtlPLObject":
    # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)
    if CNtlPLGlobal.m_IsMinimapRendering:
        return None
    # #endif
    return pActiveMiniIndoor
