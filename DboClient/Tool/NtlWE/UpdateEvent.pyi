# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/UpdateEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/UpdateEvent.h` (266 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from ceventhandler import *  # noqa: F403 (it is fine)
from gui_Staticbox import *  # noqa: F403 (it is fine)
from ShoreLineIOHandler import *  # noqa: F403 (it is fine)
from DecalIOHandler import *  # noqa: F403 (it is fine)
from PlanetIOHandler import *  # noqa: F403 (it is fine)

from NtlHistoryController import *  # noqa: F403 (it is fine)

import vector  # surely this is on PyPI
using list

from UpdateEventCompass import *  # noqa: F403 (it is fine)
from UpdateEventThumbnail import *  # noqa: F403 (it is fine)
from UpdateEventShortKey import *  # noqa: F403 (it is fine)
from UpdateEventTerrainPalette import *  # noqa: F403 (it is fine)

from UpdateEventDojoPalette import *  # noqa: F403 (it is fine)
from UpdateEventLightObjectPalette import *  # noqa: F403 (it is fine)

CStaticBox = object  # forward declaration (python: "what is a forward declaration")
CNtlWorldBrush = object  # forward declaration (python: "what is a forward declaration")
CFieldUIManager = object  # forward declaration (python: "what is a forward declaration")
CMergeUIManager = object  # forward declaration (python: "what is a forward declaration")
CNtlWorldEntityPreview = object  # forward declaration (python: "what is a forward declaration")
# CZ-SS
#class CNtlPLSpot;
CNtlPLOccluder_Base = object  # forward declaration (python: "what is a forward declaration")
CNtlPLHeatHazeObject = object  # forward declaration (python: "what is a forward declaration")
sNTL_WORLD_SHADOW_PARAM = object  # forward declaration (python: "what is a forward declaration")
sNTL_DOODADS_PROP_PARAM = object  # forward declaration (python: "what is a forward declaration")


dWATER_MOVE_HEIGHT_MPS = (0.5)
dWATER_MOVE_HEIGHT_TAB = (0.1)

class CWorldEditorEventHander(CUpdateEventCompass):
    public CUpdateEventThumbnail,
public CUpdateEventShortKey,
public CUpdateEventTerrainPalette,
public CUpdateEventLightObjectPalette,
public CUpdateEventDojoPalette,
public RWS.CEventHandler
    # private:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sBRUSHCB_PARAM:
        self.pThis: "CWorldEditorEventHander" = None
        self.CurIdx: "int" = None

    # public:  (we are all consenting adults here)
    def __init__(self, WindowWith, WindowHeight): ...
    def __del__(self): ...
    def Create(self) -> None: ...

    # public:  (we are all consenting adults here)
    self.m_pBrushSelector: "CNtlWorldBrush" = None
    self.m_pBrushSelectorFrsutum: "CNtlWorldBrush" = None
    self.m_pBrushSelectorPE: "CNtlWorldBrush" = None

    # private:  (we are all consenting adults here)
    self.m_MultipleSelect: "bool" = None
    self.m_IsSomeCaptured: "bool" = None

    vector<CNtlPLEntity*> m_vecSelectedObj
    vector<CNtlPLEntity*> m_vecAnimatibleDoodadDummy
    self.m_pBrushSelection: "CNtlWorldBrush" = None
    self.m_pBrushSelectionSub: "CNtlWorldBrush" = None
    self.m_pBrush2D: "CNtlWorldBrush" = None

    # diffuse brush timing & Activation
    self.m_vOldPos: "RwV3d" = None

    # Effects
    vector<CNtlPLEntity*> m_vecSelectedEffect

    # World Light
    vector<CNtlPLEntity*> m_vecSelectedWorldLight

    # Light Indoor
    vector<CNtlPLEntity*> m_vecSelectedLightObject

    vector<CNtlPLEntity*> m_vecSelectedDecalVolume

    # Water Atomic
    vector<CNtlPLEntity*> m_vecSelectedWaterObj
    self.m_IdxCopyWater: "RwInt32" = None
    self.m_bboxSelectWater: "RwBBox" = None

    # Shadow Atomic
    vector<CNtlPLEntity*> m_vecSelectedShadowObj
    self.m_IdxCopyShadow: "RwInt32" = None

    # normal map property
    self.m_VB = [None] * 4  # was RwIm3DVertex[4]
    self.m_pTileAttr: "RwTexture" = None
    self.m_pTileAttrSelector: "RwTexture" = None
    self.m_pFieldAttrGeom: "RwIm3DVertex" = None

    # Effects
    vector<CNtlPLEntity*> m_vecSelectedSE
    self.m_pNtlPLSE2RenderUI: "CNtlPLEntity" = None

    # public:  (we are all consenting adults here)
    self.m_ShoreLineIOHandler: "CShoreLineIOHandler" = None
    self.m_DecalIOHandler: "CDecalIOHandler" = None
    self.m_PlanetIOHandler: "CPlanetIOHandler" = None

    # Naming
    self.m_pFieldName: "gui.CStaticBox" = None

    # CZ-SS
    # Soft edged spot light
    #CNtlPLSpot* m_SelectedSS;

    # Occluder
    self.m_pSelectedOccluder: "CNtlPLOccluder_Base" = None

    # HeatHaze
    self.m_pSelectedHeatHaze: "CNtlPLHeatHazeObject" = None

    # normal map property
    self.m_vecTileAttr: "vector<RwInt32>" = None

    # preview
    self.m_pPreview: "CNtlWorldEntityPreview" = None

    # Display doodad, effect, water entities
    self.m_CntDoodad = [None] * 2  # was RwInt32[2]
    self.m_CntEffect = [None] * 2  # was RwInt32[2]
    self.m_CntWater = [None] * 2  # was RwInt32[2]

    # Sector Cull
    vector<CNtlPLEntity*> m_vecSelectedSectorCullObj

    self.m_pFieldUIManager: "CFieldUIManager" = None
    self.m_pMergeUIManager: "CMergeUIManager" = None

    # object editing var.
    self.m_fObjMovementSensitivity: "float" = None
    self.m_ScalingValue: "RwReal" = None
    self.m_RotationTabValue: "RwReal" = None

    # effect editing var; scaling, rotation, translation
    self.m_EffectTransform = [None] * 3  # was RwReal[3]

    # object bone attach
    self.m_pAttachBoneObject: "CNtlPLObject" = None
    self.m_iAttachBoneIdx: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def HandleEvents(self, pMsg) -> None: ...

    # private:  (we are all consenting adults here)
    # SE Circle brushes
    def SECircleUIDrawAllClumpCB(self, _pClump, _pData) -> "RpClump": ...
    def SECircleUIDrawAllClumpIndoorCB(self, _pClump, _pData) -> "RpClump": ...
    def SECircleUIDrawAllAtomicCB(self, _pAtomic, _pData) -> "RpAtomic": ...

    # doodads capture methods
    def VerifyObjCaptured(self) -> None: ...
    def VerifyObjCaptured(self, PosObjMid) -> "bool": ...
    def VerifyObjCaptured(self, pNtlPLEntity) -> "bool": ...
    def UpdateObjCaptured(self, pNtlPLEntity=None) -> None: ...

    def RefreshPerformanceTextInfo(self) -> "VOID": ...

    def AreThereObjPSMapSet(self, _pSector) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    def IntersectionWaterTriCB(self, _pIntersection, _pCollTriangle, _Distance, _pData) -> "RpCollisionTriangle": ...
    def AtomicBrushRenderCB(self, atomic, data) -> "RpAtomic": ...
    def AtomicBrushRenderIndoorCB(self, atomic, data) -> "RpAtomic": ...

    def DeleteAllPaletteDummies(self) -> None: ...

    # 0 : Create water, 1 : Modify water, 2 : Delete water, 3 : Build Depth map, 4 : delete Depth map, 5 : modify height
    def OnWaterProc(self, Menu) -> None: ...

    # 0 : Create shadow, 1 : Delete shadow
    def OnShadowProc(self, _MenuIdx, _NtlWorldShadowParam) -> None: ...

    # 0 : Cull sectors, 1 : not cull sectors
    def OnSectorCullProc(self, _Menu) -> None: ...

    def GetDecalIOHandler(self) -> "CDecalIOHandler":
        return m_DecalIOHandler
    def GetTextureViewHWnd(self) -> "HWND": ...
    def GetCapturedDoodadsNum(self) -> "RwInt32":
        return RwInt32(m_vecSelectedObj.size())
    def GetCapturedShadowSectorsNum(self) -> "RwInt32":
        return RwInt32(m_vecSelectedShadowObj.size())
    def GetCapturedWaterSectorsNum(self) -> "RwInt32":
        return RwInt32(m_vecSelectedWaterObj.size())

    def GetCurDoodad(self) -> "CNtlPLObject": ...
    def GetCurDoodadsPropParam(self) -> "sNTL_DOODADS_PROP_PARAM": ...

    def ApplyObjectProperty(self, pNtlFieldProp, eNtlFieldPropID) -> None: ...

    # CZ-SS
    #RwBool					IsValidSoftSpot(RwV3d& _Pos, RwBool _MovingFlag = FALSE);

    def GetCurEffect(self) -> "CNtlInstanceEffect": ...

    def SetDoodadsVision(self, Flag) -> "VOID": ...
    def SetEffectsVision(self, Flag) -> "VOID": ...
    def SetSEVision(self, _Flag) -> "VOID": ...
    def SetWLVision(self, _Flag) -> "VOID": ...
    def SetAnimatibleDoodadsDummyVision(self, _Flag) -> "VOID": ...
    def SetScaling(self, MenuIdx=0) -> "VOID": ...
    def SetEffectsDummy(self, _Flag) -> "VOID": ...
    def SetScaleCurDoodad(self, _X, _Y, _Z) -> "VOID": ...
    def SetTransparentTiles(self, _IsTileTransparency) -> "VOID": ...
    def SetWaterBrushRadius(self, _Radius) -> "VOID": ...

    def SaveAll(self) -> "RwBool": ...
    def SaveConfig(self) -> "RwBool": ...
    def LoadConfig(self) -> "RwBool": ...
    def Restore(self) -> None: ...

    def UpdatePathEngineMode(self) -> None: ...
    def UpdatePathEngineBrushLimit(self) -> None: ...

    def Update(self) -> None: ...
    def UpdateBrushElement(self) -> None: ...

    def UpdateSE(self) -> None: ...
    def UpdateWater(self) -> None: ...
    def UpdateDepthMap(self) -> None: ...
    def UpdateDepthMapAlpha(self) -> "VOID": ...
    def UpdateShadow(self) -> None: ...
    def UpdateFieldUI(self) -> None: ...
    def UpdateEffect(self) -> None: ...
    def UpdateNMProp(self) -> None: ...
    def UpdateNMPropBrushLimit(self) -> None: ...
    def UpdateNMPropTile(self) -> None: ...
    def UpdatePlant(self) -> None: ...
    def UpdateWorldLight(self) -> None: ...
    #void UpdateLightObject();
    def UpdateLightMode(self) -> None: ...
    def UpdateHeatHaze(self) -> None: ...
    # CZ-SS
    #void UpdateSoftSpot();
    def UpdatePerformaceSectorCull(self) -> None: ...
    def UpdatePerformaceOcclusion(self) -> None: ...
    def UpdatePerformacePVS(self) -> None: ...
    def UpdatePerformaceImposter(self) -> None: ...
    def UpdateGameProperty(self) -> None: ...
    def UpdateSkyFloating(self) -> None: ...
    def UpdateDecalVolume(self) -> None: ...

    def Render(self) -> None: ...
    def RenderBrush(self) -> None: ...
    def RenderDisplayInfo(self, pRtCharSet, LenWindowWidth, LenWindowHeight) -> None: ...

    def RenderTriggerUI(self) -> None: ...

    def AddSelectedObject(self, pEntity) -> None: ...
    def AddSelectedEffect(self, pEntity) -> None: ...
    def AddSelectedSE(self, pEntity) -> None: ...
    def AddSelectedWorldLight(self, pEntity) -> None: ...

    self.m_NtlHistoryController: "CNtlHistoryController" = None
    self.m_pNtlHistoryAction: "CNtlHistoryAction" = None
