# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldMergeManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldMergeManager.h` (561 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from ntlworldcommon import *  # noqa: F403 (it is fine)
from FileController import *  # noqa: F403 (it is fine)
from FileMem import *  # noqa: F403 (it is fine)
from NtlWorldFileMemAccessor import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

# #ifdef dNTL_WORLD_TOOL_MODE

CNtlWorldFieldManager = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class sMERGE_PARAM:
    #////////////////////////////////////////////////////////////////////////
    # Information
    #////////////////////////////////////////////////////////////////////////
    self.bMaterial: "RwBool" = None
    self.bHeightField: "RwBool" = None
    self.bDiffuse: "RwBool" = None
    self.bDoodads: "RwBool" = None
    self.bWater: "RwBool" = None
    self.bShadow: "RwBool" = None
    self.bEffects: "RwBool" = None
    self.bSE: "RwBool" = None
    # CZ-SS
    #RwBool	bSS;
    self.bSectorCull: "RwBool" = None
    self.bTileTransparency: "RwBool" = None
    self.bShoreline: "RwBool" = None
    self.bDecal: "RwBool" = None
    self.bPlant: "RwBool" = None
    self.bWorldLight: "RwBool" = None
    self.bOccluder: "RwBool" = None
    self.bHeatHazeObject: "RwBool" = None
    self.bLightObject: "RwBool" = None
    self.bDojo: "RwBool" = None

    #////////////////////////////////////////////////////////////////////////
    # World Property
    #////////////////////////////////////////////////////////////////////////
    self.bName: "RwBool" = None
    self.bBitProp: "RwBool" = None
    self.bFog: "RwBool" = None
    self.bSky: "RwBool" = None
    self.bRealLight: "RwBool" = None
    self.bBGM: "RwBool" = None
    self.bBloom: "RwBool" = None
    self.bPlanet: "RwBool" = None
    self.bSpecular: "RwBool" = None
    self.bWorldMaterial: "RwBool" = None
    self.bFieldColor: "RwBool" = None
    self.bWeather: "RwBool" = None
    self.bFieldHeatHaze: "RwBool" = None

    def __init__(self):
        # Information
        bMaterial = False
        bHeightField = False
        bDiffuse = False
        bDoodads = False
        bWater = False
        bShadow = False
        bEffects = False
        bSE = False
        # CZ-SS
        #bSS					= FALSE;
        bSectorCull = False
        bTileTransparency = False
        bShoreline = False
        bDecal = False
        bPlant = False
        bWorldLight = False
        bOccluder = False
        bHeatHazeObject = False
        bLightObject = False
        bDojo = False

        # World Property
        bName = False
        bBitProp = False
        bFog = False
        bSky = False
        bRealLight = False
        bBGM = False
        bBloom = False
        bPlanet = False
        bSpecular = False
        bWorldMaterial = False
        bFieldColor = False
        bWeather = False
        bFieldHeatHaze = False

    def IsInformationUpdate(self) -> "RwBool":
        return ( bMaterial or bHeightField or bDiffuse or bDoodads or bWater or bShadow or bEffects or bSE or bSectorCull or bTileTransparency or bShoreline or bDecal or bPlant or bWorldLight or bOccluder or bHeatHazeObject or bLightObject or bDojo )

    def IsWorldPropertyUpdate(self) -> "RwBool":
        return ( bName or bBitProp or bFog or bSky or bRealLight or bBGM or bBloom or bPlanet or bSpecular or bWorldMaterial or bFieldColor or bWeather or bFieldHeatHaze )
    def IsSwapDataUpdate(self) -> "RwBool":
        return ( bDiffuse or bShadow or bOccluder or bHeatHazeObject or bDoodads or bEffects )
    def IsWorldParamUpdate(self) -> "RwBool":
        return ( bDoodads )

class CNtlWorldMergeManager(CFileController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    self.m_NtlWorldParam2Merge: "sNtlWorldParam" = None
    self.m_pFieldMgr: "CNtlWorldFieldManager" = None
    self.m_FileMemSrc: "CFileMem" = None
    self.m_FileMemDst: "CFileMem" = None

    # private:  (we are all consenting adults here)
    def VerifyMergeWorld(self, _pPathName) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    def SetFieldManager(self, _pFieldMgr) -> "VOID":
        m_pFieldMgr = _pFieldMgr
    def Load(self, _pPathName) -> "RwBool": ...
    def LoadSpawnDst(self, _pFileName) -> "RwBool": ...
    def LoadSpawnSrc(self, _pFileName) -> "RwBool": ...

    def MergeSpawn(self, bBoxDst, bBoxSrc) -> "RwBool": ...

    # this func. works with only files, not memory
    def OnHeightfieldVariation(self, IdxField) -> "RwBool": ...

    # for exporting
    def OnExportPathEngineOutDoor(self, _pPathNameOfProject, uiWorldID, _pPathName4Exporting, _pWorldName, _pAgency, _iGroupFieldNum, _iOverlapSize) -> "RwBool": ...

    def OnExportPathEngineInDoor(self, _pPathNameOfProject, uiWorldID, _pPathName4Exporting, _pWorldName, _pAgency) -> "RwBool": ...

    def OnExportTriggerInfoOutdoor(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...
    def OnExportTriggerInfoIndoor(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...

    def OnExportHeightfield(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...
    def OnExportHeightfieldY(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...
    def OnExportMapObj(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...
    def OnExportMapProp(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...
    def OnExportMapName(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...
    def OnExportPECollision(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...

    def OnExportHeightfieldPE(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...
    def OnExportMapPropPE(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...

    def OnExportInvalidSectorLink(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...
    def OnProofsInvalidSectorLink(self, FieldIdx) -> "RwBool": ...

    def OnReindexingObjectSerialID(self) -> "RwBool": ...

    # for some other world file handling
    def OnObjVisibilityDistChange(self, FieldIdx, VisibilityDist, Min, Max) -> "RwBool": ...

    def GetInstance(self, arg1) -> "CNtlWorldMergeManager": ...
    def GetNtlWorldParam(self, arg1) -> "sNtlWorldParam":
        return &m_NtlWorldParam2Merge

    def Merge(self, sParam, IdxFieldSrc, IdxFieldDst) -> "RwBool": ...
    def IsFieldValid(self, IdxSField, IdxEField) -> "RwBool": ...

    # private:  (we are all consenting adults here)
    # New Merge
    def MergeInformation(self, sParam, IdxFieldSrc, IdxFieldDst) -> "RwBool": ...
    def MergeProperty(self, sParam, IdxFieldSrc, IdxFieldDst) -> "RwBool": ...
    def MergeSwapFile(self, sParam, IdxFieldSrc, IdxFieldDst) -> "RwBool": ...

    def RefreshField(self, IdxField) -> None: ...

# #endif

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

# #ifdef dNTL_WORLD_TOOL_MODE

CNtlWorldFieldManager = object  # forward declaration (python: "what is a forward declaration")

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
from SpawnMacro import *  # noqa: F403 (it is fine)

class CSpawnMergeContainer:
    SSpawn = object  # forward declaration (python: "what is a forward declaration")
    SParty = object  # forward declaration (python: "what is a forward declaration")

    MAP_PARTY = dict
    MAP_PARTY_IT = MAP_PARTY.iterator


    VEC_SPAWN = list
    VEC_SPAWN_IT = VEC_SPAWN.iterator

    @dataclass  # was a struct
    class SSpawn:
        self.dwMdlGUID: "DWORD" = None
        self.iNestRange: "RwInt32" = None
        self.iNestSpawnCnt: "RwInt32" = None
        self.iNestPathIndex: "RwInt32" = None

        self.iPartyIndex: "RwInt32" = None
        self.bPartyLeader: "RwBool" = None

        self.vFollowDist: "RwV3d" = None

        self.sSpawnMacro: "CSpawnMacro" = None

        self.iLenModelName: "RwInt32" = None
        self.acModelName = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]

        self.iLenDisplayName: "RwInt32" = None
        self.acDisplayName = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]

        self.fS: "RwReal" = None
        self.vR: "RwV3d" = None
        self.vT: "RwV3d" = None

        self.iGroupIdx: "DWORD" = None
        self.iPlayScriptIdx: "DWORD" = None
        self.iPlayScriptSceneIdx: "DWORD" = None

        self.iAIScriptIdx: "DWORD" = None
        self.iAIScriptSceneIdx: "DWORD" = None

    @dataclass  # was a struct
    class SParty:
        self.dwPartyIndex: "DWORD" = None
        self.rgbaPartyColor: "RwRGBA" = None
        self.bFollow: "RwBool" = None
        self.vecPartySpawn: "VEC_SPAWN" = None

        self.dwCurPartyIndex: "DWORD" = None  # (?)

    self.m_mapParty: "MAP_PARTY" = None
    self.m_vecSpawn: "VEC_SPAWN" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Load(self, pcFileName) -> "RwBool": ...
    def Save(self) -> "RwBool": ...

    def Destroy(self) -> None: ...

    def GetSpawnType(self) -> "RwInt32":
        return m_eSpawnType

    def DeleteSpawn(self, bBox) -> None: ...
    def InsertSpawn(self, pSpawnMergeContainer, bBoxSrc, bBoxDst) -> None: ...

    # protected:  (we are all consenting adults here)
    def LoadParty(self, pFile) -> None: ...
    def LoadSpawn(self, pFile) -> None: ...
    def SaveParty(self, pFile) -> None: ...
    def SaveSpawn(self, pFile) -> None: ...

    def LinkSpawnParty(self) -> None: ...
    def OptSpawnParty(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_strFilename: "str" = None

    self.m_eSpawnType: "RwInt32" = None
    self.m_iPartyIdx: "RwInt32" = None
    self.m_iPartyColorIdx: "RwInt32" = None

@dataclass  # was a struct
class sMERGE_PARAM:
    #////////////////////////////////////////////////////////////////////////
    # Information
    #////////////////////////////////////////////////////////////////////////
    self.bMaterial: "RwBool" = None
    self.bHeightField: "RwBool" = None
    self.bDiffuse: "RwBool" = None
    self.bDoodads: "RwBool" = None
    self.bWater: "RwBool" = None
    self.bShadow: "RwBool" = None
    self.bEffects: "RwBool" = None
    self.bSE: "RwBool" = None
    # CZ-SS
    #RwBool	bSS;
    self.bSectorCull: "RwBool" = None
    self.bTileTransparency: "RwBool" = None
    self.bShoreline: "RwBool" = None
    self.bDecal: "RwBool" = None
    self.bPlant: "RwBool" = None
    self.bWorldLight: "RwBool" = None
    self.bOccluder: "RwBool" = None
    self.bHeatHazeObject: "RwBool" = None
    self.bLightObject: "RwBool" = None
    self.bDojo: "RwBool" = None

    #////////////////////////////////////////////////////////////////////////
    # World Property
    #////////////////////////////////////////////////////////////////////////
    self.bName: "RwBool" = None
    self.bBitProp: "RwBool" = None
    self.bFog: "RwBool" = None
    self.bSky: "RwBool" = None
    self.bRealLight: "RwBool" = None
    self.bBGM: "RwBool" = None
    self.bBloom: "RwBool" = None
    self.bPlanet: "RwBool" = None
    self.bSpecular: "RwBool" = None
    self.bWorldMaterial: "RwBool" = None
    self.bFieldColor: "RwBool" = None
    self.bWeather: "RwBool" = None
    self.bFieldHeatHaze: "RwBool" = None

    def __init__(self):
        # Information
        bMaterial = False
        bHeightField = False
        bDiffuse = False
        bDoodads = False
        bWater = False
        bShadow = False
        bEffects = False
        bSE = False
        # CZ-SS
        #bSS					= FALSE;
        bSectorCull = False
        bTileTransparency = False
        bShoreline = False
        bDecal = False
        bPlant = False
        bWorldLight = False
        bOccluder = False
        bHeatHazeObject = False
        bLightObject = False
        bDojo = False

        # World Property
        bName = False
        bBitProp = False
        bFog = False
        bSky = False
        bRealLight = False
        bBGM = False
        bBloom = False
        bPlanet = False
        bSpecular = False
        bWorldMaterial = False
        bFieldColor = False
        bWeather = False
        bFieldHeatHaze = False

    def IsInformationUpdate(self) -> "RwBool":
        return ( bMaterial or bHeightField or bDiffuse or bDoodads or bWater or bShadow or bEffects or bSE or bSectorCull or bTileTransparency or bShoreline or bDecal or bPlant or bWorldLight or bOccluder or bHeatHazeObject or bLightObject or bDojo )

    def IsWorldPropertyUpdate(self) -> "RwBool":
        return ( bName or bBitProp or bFog or bSky or bRealLight or bBGM or bBloom or bPlanet or bSpecular or bWorldMaterial or bFieldColor or bWeather or bFieldHeatHaze )
    def IsSwapDataUpdate(self) -> "RwBool":
        return ( bDiffuse or bShadow or bOccluder or bHeatHazeObject or bDoodads or bEffects )
    def IsWorldParamUpdate(self) -> "RwBool":
        return ( bDoodads )

class CNtlWorldMergeManager(CFileController, CNtlWorldFileMemAccessor):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # private:  (we are all consenting adults here)
    self.m_NtlWorldParam2Merge: "sNtlWorldParam" = None
    self.m_pFieldMgr: "CNtlWorldFieldManager" = None
    self.m_FileMemSrc: "CFileMem" = None
    self.m_FileMemDst: "CFileMem" = None

    self.m_SpawnMergeContainerDst: "CSpawnMergeContainer" = None
    self.m_SpawnMergeContainerSrc: "CSpawnMergeContainer" = None

    # private:  (we are all consenting adults here)
    def VerifyMergeWorld(self, _pPathName) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    def SetFieldManager(self, _pFieldMgr) -> "VOID":
        m_pFieldMgr = _pFieldMgr
    def Load(self, _pPathName) -> "RwBool": ...
    def LoadSpawnDst(self, _pFileName) -> "RwBool": ...
    def LoadSpawnSrc(self, _pFileName) -> "RwBool": ...

    def MergeSpawn(self, bBoxDst, bBoxSrc) -> "RwBool": ...

    # this func. works with only files, not memory
    def OnHeightfieldVariation(self, IdxField) -> "RwBool": ...

    # for exporting
    def OnExportPathEngineOutDoor(self, _pPathNameOfProject, uiWorldID, _pPathName4Exporting, _pWorldName, _pAgency, _iGroupFieldNum, _iOverlapSize) -> "RwBool": ...

    def OnExportPathEngineInDoor(self, _pPathNameOfProject, uiWorldID, _pPathName4Exporting, _pWorldName, _pAgency) -> "RwBool": ...

    def OnExportTriggerInfoOutdoor(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...
    def OnExportTriggerInfoIndoor(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...

    def OnExportHeightfield(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...
    def OnExportHeightfieldY(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...
    def OnExportMapObj(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...
    def OnExportMapProp(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...
    def OnExportMapName(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...
    def OnExportPECollision(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...

    def OnExportHeightfieldPE(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...
    def OnExportMapPropPE(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...

    def OnExportInvalidSectorLink(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool": ...
    def OnProofsInvalidSectorLink(self, FieldIdx) -> "RwBool": ...

    def OnReindexingObjectSerialID(self) -> "RwBool": ...

    # for some other world file handling
    def OnObjVisibilityDistChange(self, FieldIdx, VisibilityDist, Min, Max) -> "RwBool": ...

    def GetInstance(self, arg1) -> "CNtlWorldMergeManager": ...
    def GetNtlWorldParam(self, arg1) -> "sNtlWorldParam":
        return &m_NtlWorldParam2Merge

    def Merge(self, sParam, IdxFieldSrc, IdxFieldDst) -> "RwBool": ...
    def IsFieldValid(self, IdxSField, IdxEField) -> "RwBool": ...

    # private:  (we are all consenting adults here)
    # New Merge
    def MergeInformation(self, sParam, IdxFieldSrc, IdxFieldDst) -> "RwBool": ...
    def MergeProperty(self, sParam, IdxFieldSrc, IdxFieldDst) -> "RwBool": ...
    def MergeSwapFile(self, sParam, IdxFieldSrc, IdxFieldDst) -> "RwBool": ...

    def RefreshField(self, IdxField) -> None: ...

# #endif

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
