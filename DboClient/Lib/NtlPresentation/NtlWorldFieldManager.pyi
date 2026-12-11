# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldFieldManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldFieldManager.h` (290 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldSectorManager import *  # noqa: F403 (it is fine)
from NtlWorldField import *  # noqa: F403 (it is fine)
from rpcollis import *  # noqa: F403 (it is fine)
from NtlWorldSector import *  # noqa: F403 (it is fine)
from NtlSharedType import *  # noqa: F403 (it is fine)
from FileMem import *  # noqa: F403 (it is fine)
from NtlPLSun import *  # noqa: F403 (it is fine)
from NtlSchedule import *  # noqa: F403 (it is fine)
from NtlWorldSchedule import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)

import vector  # surely this is on PyPI
using list

dFIELD_EFFECT_SWITCHING_TIME = (5.0)
dDEPTH_MAP_DIST_MAX = (30.0)


@dataclass  # was a struct
class sTARGET_VERT_INFO:
    self.pNtlWorldSector: "CNtlWorldSector" = None
    self.IdxVert: "RwInt32" = None
    self.ValHeight: "RwReal" = None
    self.ValHeight2Append: "RwBool" = None

@dataclass  # was a struct
class sTARGET_VERT_SL_INFO:
    self.pNtlWorldSector: "CNtlWorldSector" = None
    self.IdxVert: "RwInt32" = None


CNtlPLSky = object  # forward declaration (python: "what is a forward declaration")
CNtlPLFog = object  # forward declaration (python: "what is a forward declaration")
CNtlPLWater = object  # forward declaration (python: "what is a forward declaration")
CNtlPLLight = object  # forward declaration (python: "what is a forward declaration")
CNtlPLBloom = object  # forward declaration (python: "what is a forward declaration")
CNtlPLObject = object  # forward declaration (python: "what is a forward declaration")
CNtlPLPlant = object  # forward declaration (python: "what is a forward declaration")
CNtlPLWeather = object  # forward declaration (python: "what is a forward declaration")
C2DAABB = object  # forward declaration (python: "what is a forward declaration")
CNtlPLPlanetHandler = object  # forward declaration (python: "what is a forward declaration")
CNtlPLWeatherHandler = object  # forward declaration (python: "what is a forward declaration")

class CNtlWorldFieldManager(CNtlWorldSectorManager):
    # protected:  (we are all consenting adults here)
    # friend class CNtlWorldMergeManager  (python has no friends)

    # protected:  (we are all consenting adults here)
    self.m_iCzTestCnt: "RwInt32" = None

    self.m_pRpWorld: "RpWorld" = None

    self.m_WorldScheduler: "CNtlWorldScheduler" = None

    self.m_pSkyEntity: "CNtlPLSky" = None
    self.m_pDragonSkyEntity: "CNtlPLSky" = None
    self.m_pFogEntity: "CNtlPLFog" = None
    self.m_pWaterEntity: "CNtlPLWater" = None
    self.m_pLightEntity: "CNtlPLLight" = None
    self.m_pBloomEntity: "CNtlPLBloom" = None
    self.m_pPlantEntity: "CNtlPLPlant" = None

    self.m_pPlanetHandler: "CNtlPLPlanetHandler" = None
    self.m_pWeatherHandler: "CNtlPLWeatherHandler" = None

    self.m_ActiveWorldType: "EActiveWorldType" = None

    # moved direction
    self.m_eMoved2: "eNTL_WORLD_DIR" = None

    # fields
    self.m_pFields: "CNtlWorldField" = None

    # datum index
    RwInt32 m_OldDatumIdx, m_NewDatumIdx

    # current picked field for texturing
    self.m_IdxCurField: "RwInt32" = None

    # Map Name Index
    self.m_CurMapNameIdx: "TBLIDX" = None

    self.m_FieldPropVariationStarting: "RwBool" = None
    self.m_FieldPropVariationRestTime: "RwReal" = None

    # public:  (we are all consenting adults here)
    RwInt32 m_Fields7x7[2][49]

    # protected:  (we are all consenting adults here)
    self.m_OldSectorIdx4PVS: "RwInt32" = None

    # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)

    # public:  (we are all consenting adults here)
    self.m_vecVisibleField: "vector<int>" = None

    # Field count * Line point count * sector count per field
    self.m_Buffer = [None] * (6 * 6) * ((64 * 2) * 2) * 4  # was sLINE3D[(6 * 6) * ((64 * 2) * 2) * 4]

    self.m_VertCount: "RwInt32" = None

    # #endif

    # protected:  (we are all consenting adults here)
    def CreateDragonSky(self) -> "RwBool": ...
    def CreateSky(self) -> "RwBool": ...
    def CreateFog(self) -> "RwBool": ...
    def CreateWater(self) -> "RwBool": ...
    def CreatePlant(self) -> "RwBool": ...

    def UpdateFieldMap(self, Pos) -> "RwBool": ...  # 占싸듸옙占쏙옙 : virtual 占쏙옙占쏙옙占쏙옙



    def UpdateDatumDir(self) -> None: ...
    def UpdateNeighborFields(self, Pos) -> None: ...
    def UpdateLODAttr(self, Pos) -> None: ...
    def UpdateLODAttrLvl(self, Pos) -> None: ...
    def UpdateDragonSky(self, pPosAvatar) -> None: ...
    def UpdateSky(self, pPosAvatar) -> None: ...
    def UpdateFog(self, pPosAvatar) -> None: ...
    def UpdateShoreLine(self, _ElapsedTime) -> None: ...
    def UpdateMsg(self, Pos) -> None: ...  # 占싸듸옙占쏙옙 : virtual 占쏙옙占쏙옙占쏙옙
    def UpdateSectors(self) -> None: ...
    def UpdateVisibleSectors(self) -> None: ...
    def UpdateCurMapName(self, Pos) -> "VOID": ...
    def UpdateEntityHandler(self, _ElapsedTime) -> "VOID": ...

    def IsFieldValid(self, Idx) -> "RwBool": ...
    def IsFieldValid(self, Pos) -> "RwBool": ...
    def IsThereNewRegion2Load(self) -> "RwBool": ...

    def LoadPVS(self) -> "VOID": ...  # 占싸듸옙占쏙옙 : virtual 占쏙옙占쏙옙占쏙옙
    def RefreshCurSectorPVS(self, _SectorIdx) -> "VOID": ...  # 占싸듸옙占쏙옙 : virtual 占쏙옙占쏙옙占쏙옙
    def RefreshOldSectorPVS(self, _SectorIdx) -> "VOID": ...  # 占싸듸옙占쏙옙 : virtual 占쏙옙占쏙옙占쏙옙

    # public:  (we are all consenting adults here)

    def __init__(self, pNtlWorld, SpawnPos, _ActiveWorldtype): ...
    def __del__(self): ...

    def Init(self, pNtlWorld, SpawnPos) -> None: ...  # 占싸듸옙占쏙옙 : virtual 占쏙옙占쏙옙占쏙옙
    def Free(self) -> None: ...  # 占싸듸옙占쏙옙 : virtual 占쏙옙占쏙옙占쏙옙

    def InitSingleInstance(self) -> None: ...
    def FreeSingleInstance(self) -> None: ...


    def GetWorld(self) -> "RpWorld":
        return m_pRpWorld

    # 占싸듸옙占쏙옙
    def CreateRpWorld(self) -> None: ...
    def DestroyRpWorld(self) -> None: ...

    def CreateBloom(self) -> "RwBool": ...
    def CreateLight(self) -> "RwBool": ...

    def CreateSectorMap(self, pNtlWorld) -> None: ...  # 占싸듸옙占쏙옙 virtual 占쏙옙占쏙옙占쏙옙

    def CreateFields(self, FieldIdx) -> "RwBool": ...  # 占싸듸옙占쏙옙 virtual 占쏙옙占쏙옙占쏙옙
    def CreateFieldInMemory(self, FieldIdx) -> "RwBool": ...  # 占싸듸옙占쏙옙 virtual 占쏙옙占쏙옙占쏙옙
    def CreateFieldFromFile(self, FieldIdx) -> "RwBool": ...  # 占싸듸옙占쏙옙 virtual 占쏙옙占쏙옙占쏙옙

    def Create(self, pNtlWorld) -> "RpWorld": ...  # 占쏙옙占쏙옙 占쌉쇽옙 占쏙옙占쏙옙占쏙옙.
    def DestroyDragoneSky(self) -> "VOID": ...
    def DestroyBloom(self) -> "VOID": ...
    def DestroySky(self) -> None: ...
    def DestroyFog(self) -> None: ...
    def DestroyWater(self) -> None: ...
    def DestroyLight(self) -> None: ...
    def DestroyPlant(self) -> None: ...

    def DeleteFiles4Field(self, FieldIdx) -> "VOID": ...  # 占싸듸옙占쏙옙 virtual 占쏙옙占쏙옙占쏙옙
    def DeleteFields(self, FieldIdx) -> "RwBool": ...  # 占싸듸옙占쏙옙 virtual 占쏙옙占쏙옙占쏙옙
    def DeleteFieldInMemory(self, FieldIdx, SaveSwapInToolMode=True) -> "RwBool": ...  # 占싸듸옙占쏙옙 virtual 占쏙옙占쏙옙占쏙옙
    def DeleteFieldIntoFile(self, FieldIdx) -> "RwBool": ...  # 占싸듸옙占쏙옙 virtual 占쏙옙占쏙옙占쏙옙
    def DeleteFieldThenCreateNew(self, FieldIdx) -> "RwBool": ...  # 占싸듸옙占쏙옙 virtual 占쏙옙占쏙옙占쏙옙

    def UpdateAnotherField(self) -> None: ...  # 占싸듸옙占쏙옙 virtual 占쏙옙占쏙옙占쏙옙
    def UpdateCurFieldTexLyr(self, IdxLyr, IdxMenu) -> None: ...
    def UpdateCurFieldTexMat(self, IdxLyr) -> None: ...
    def UpdateCurFieldTexAdd(self, IdxLyr) -> None: ...
    def Update(self, AvatarPos, _ElapsedTime) -> None: ...  # 占싸듸옙占쏙옙 virtual 占쏙옙占쏙옙占쏙옙
    def Render(self) -> None: ...
    def RenderWater(self, pNtlWorldSector, pInstancedData, pResEntryHeader) -> None: ...

    # could get interpolated height at _Pos. The value could be gotten from some memory or file
    def GetHeight(self, _Pos) -> "RwBool": ...
    def GetWorldReady(self) -> "RwBool": ...  # 占싸듸옙占쏙옙 : virtual 占쏙옙 占쏙옙占쏙옙占쏙옙
    def GetActiveWorldType(self) -> "EActiveWorldType":
        return m_ActiveWorldType
    def GetFieldSectorIndices(self, _FieldIdx, _FieldSectorIndices) -> "RwBool": ...
    def GetPlanetHandler(self) -> "CNtlPLPlanetHandler":
        return m_pPlanetHandler
    def GetWeatherHandler(self) -> "CNtlPLWeatherHandler":
        return m_pWeatherHandler
    def GetMonoFactor(self) -> "RwReal": ...
    def GetWorldFieldMoveDir(self) -> "eNTL_WORLD_DIR":
        return m_eMoved2

    # override func.
    def GetWorldSectorHeight(self, Pos) -> "RwReal": ...
    def GetMapTileProp(self, Pos) -> "DWORD": ...
    def GetMaterialTileProp(self, Pos) -> "BYTE": ...

    def GetWaterHeight(self, Pos) -> "RwReal": ...  # 占싸듸옙占쏙옙 : virtual 占쏙옙占쏙옙占쏙옙
    def GetCurField(self) -> "RwInt32":
        return m_IdxCurField
    def GetFields(self) -> "CNtlWorldField":
        return m_pFields
    def GetVertInMemory(self, DatumPt, Result) -> "RwBool": ...
    def GetVertFromFile(self, DatumPt, Result) -> "RwBool": ...
    def GetHeightFromFile(self, _PosSectorDatum, _PosTile) -> "RwBool": ...
    def GetFieldIdx(self, Pos) -> "RwInt32": ...
    def GetTexAttr(self) -> "sCUR_FIELD_TEX_INFO": ...
    def GetTexAttr(self, IdxField) -> "sCUR_FIELD_TEX_INFO": ...
    def GetAFieldProp(self, Pos, NtlFieldProp) -> "RwBool": ...  # 占싸듸옙占쏙옙 : virtual 占쏙옙占쏙옙占쏙옙

    def GetAtomic(self, Pos) -> "RpAtomic": ...

    def GetFieldPropVariationStarting(self) -> "RwBool": ...
    def GetNtlPLLight(self) -> "CNtlPLLight":
        return m_pLightEntity
    def GetNtlPLBloom(self) -> "CNtlPLBloom":
        return m_pBloomEntity
    def GetNtlPLWater(self) -> "CNtlPLWater":
        return m_pWaterEntity
    def GetPosVertList(self, PosCurVert, pPosVertList) -> "RwBool": ...
    def GetClrVertList(self, PosCurVert, pClrVertList) -> "RwBool": ...
    def GetNeighborFields(self, _IdxCurField, _vecNeighborFields) -> "RwBool": ...
    def GetVisible2DAABB(self, _2DAABB) -> "VOID": ...
    def GetWorldShadowColor(self, Pos, pOutColor) -> "RwBool": ...  # 占싸듸옙占쏙옙 : virtual 占쏙옙占쏙옙占쏙옙
    def GetWorldLightColor(self, Pos, pOutColor, bCalcShadow) -> "RwBool": ...  # 占싸듸옙占쏙옙 : virtual 占쏙옙占쏙옙占쏙옙
    def GetSelSectorIdxCntInField(self, _SectorIdx, _FieldIdx) -> "RwInt32": ...
    def SetClrVertList(self, PosCurVert, pClrVertList) -> "RwBool": ...
    def SetHeight(self, PosSectorDatum, PosTileDatum) -> "RwBool": ...
    def SetAFieldProp(self, Pos, NtlFieldProp, NtlFieldPropID) -> "RwBool": ...  # 占싸듸옙占쏙옙 : virtual 占쏙옙占쏙옙占쏙옙
    def SetAnotherField(self, ChangeStraightAway=False) -> None: ...  # 占싸듸옙占쏙옙 : virtual 占쏙옙占쏙옙占쏙옙
    def SetPortalPosition(self, Pos, _RUFInitFlag=True) -> "RwBool": ...
    def SetPVSActivation(self, _Flag) -> "VOID": ...

    def SetVisiblePlanet(self, bVisible) -> None: ...

    def GetFieldRelativeCoord(self, iSField, iEField) -> "RwV3d": ...

    def IsFieldLoaded(self, FieldIdx) -> "RwBool": ...  # 占싸듸옙占쏙옙 : virtual 占쏙옙占쏙옙占쏙옙
    def RefreshField(self, FieldIdx) -> "RwBool": ...
    def RefreshPVS(self) -> "RwBool": ...
    def RefreshFieldAll(self) -> "RwBool": ...
    def OnDragonSkyAppearence(self, _FlgAppeared) -> "RwBool": ...
    def PickEntity(self) -> "CNtlPLEntity": ...

    def Pick(self, ScreenPosX, ScreenPosY, IntersectionPt, pOutWorldCollsionInfo) -> "RwBool": ...
    def Pick(self, StartPos, EndPos, IntersectionPt, pOutWorldCollsionInfo) -> "RwBool": ...
    def PickTerrain(self, ScreenPosX, ScreenPosY, IntersectionPt) -> "RwBool": ...
    def PickTerrain(self, StartPos, EndPos, IntersectionPt) -> "RwBool": ...  # 占싸듸옙占쏙옙 : virtual 占쏙옙占쏙옙占쏙옙

    def SaveField(self, FieldIdx) -> "RwBool": ...
    def SaveCurFields(self) -> "RwBool": ...
    def SaveCurFieldsBeforeExit(self) -> "RwBool": ...  # 占싸듸옙占쏙옙 : virtual 占쏙옙占쏙옙占쏙옙
    def SaveSwapFile(self, FieldIdx) -> None: ...

    # 占싸듸옙占쏙옙
    def GetWorldDecal(self, vPosition, vSize, nPolyMaxCount, nRenderVertexCount, fUpdateVertextRadius, pVertices, OffsetY=0.1) -> "RwBool": ...

    # 占싸듸옙占쏙옙
    def GetSectopMap(self, pRpWorldSector, vecNtlWorldSector) -> None: ...

    # #ifdef dNTL_WORLD_TOOL_MODE

    def RenderSectorGuide(self) -> None: ...
    def RenderFieldGuide(self) -> None: ...
    def RenderFieldGuidePicked(self) -> None: ...
    def SetWorldSectorHeightInRectangle(self, PosS, PosZ, Height) -> None: ...
    def OnSetSlopeLighting(self, _IdxField) -> None: ...
    def OnSetSlopeLighting(self, vecTargetVertSLInfo) -> None: ...
    def OnSetSlopeLighting(self, IdxSector) -> None: ...


    def OnWaterProc(self, IdxMenu, IdxSector, SectorWaterAttr) -> None: ...

    # #endif

    # friend class CNtlWSEField  (python has no friends)
    # friend class CNtlSCDEField  (python has no friends)


g_vecVisibleSectors: "vector<int>" = None
def WorldIntersectionAtomicCB(pIntersection, pWorldSector, pAtomic, fDistance, pData) -> "RpAtomic": ...
