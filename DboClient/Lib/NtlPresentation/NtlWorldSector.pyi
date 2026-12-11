# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldSector.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldSector.h` (297 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from ntlworldcommon import *  # noqa: F403 (it is fine)
from OccluderProxy import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI

using list


@dataclass  # was a struct
class sSECTOR_LOD_ATTR:
    self.MipMapLevel: "int" = None

    # to verify null neibors
    self.LSectionLevel: "int" = None
    self.RSectionLevel: "int" = None
    self.TSectionLevel: "int" = None
    self.BSectionLevel: "int" = None

# Field Properties
# #pragma pack(1)

@dataclass  # was a struct
class sSECTOR_WATER_ATTR:
    # public:  (we are all consenting adults here)
    def __init__(self):
        _pAtom = None
        _pDepthMap = None

    def __del__(self):
        if _pAtom:
            RpAtomicSetFrame(_pAtom, None)
            RpAtomicDestroy(_pAtom)
            _pAtom = None

        if _pDepthMap:
            RwTextureDestroy(_pDepthMap)

    # public:  (we are all consenting adults here)
    inline void operator = (sSECTOR_WATER_ATTR& Attr)
        _Height = Attr._Height
        _RGBA = Attr._RGBA
        _RenderstateSrc = Attr._RenderstateSrc
        _RenderstateDst = Attr._RenderstateDst
        _RotTrans = Attr._RotTrans
        _SclTrans = Attr._SclTrans
        _DepthMapSize = Attr._DepthMapSize
        _DepthMapHeightVariation[0] = Attr._DepthMapHeightVariation[0]
        _DepthMapHeightVariation[1] = Attr._DepthMapHeightVariation[1]
        _IdxSequence = Attr._IdxSequence

        # texture matrix
        UVWrap = _SclTrans
        Temp: "D3DXMATRIXA16" = None

        D3DXMatrixIdentity(_matTex[0])
        D3DXMatrixIdentity(_matTex[1])
        _matTex[1]._11 *= UVWrap
        _matTex[1]._22 *= UVWrap

        Error = 0.5 * UVWrap
        D3DXMatrixTranslation(Temp, -Error, -Error, 0)
        D3DXMatrixMultiply(_matTex[1], _matTex[1], Temp)
        D3DXMatrixRotationZ(Temp, _RotTrans)
        D3DXMatrixMultiply(_matTex[1], _matTex[1], Temp)
        D3DXMatrixTranslation(Temp, Error, Error, 0)
        D3DXMatrixMultiply(_matTex[1], _matTex[1], Temp)

        _matTex[1].m[2][0] = _matTex[1].m[3][0]
        _matTex[1].m[2][1] = _matTex[1].m[3][1]
        _matTex[1].m[3][0] = 0.0
        _matTex[1].m[3][1] = 0.0

    # public:  (we are all consenting adults here)
    self._Height: "RwReal" = None
    self._RGBA: "RwRGBA" = None
    self._RenderstateSrc: "DWORD" = None
    self._RenderstateDst: "DWORD" = None
    self._RotTrans: "RwReal" = None
    self._SclTrans: "RwReal" = None
    self._DepthMapSize: "RwInt32" = None
    self._DepthMapHeightVariation = [None] * 2  # was RwReal[2]
    self._IdxSequence: "RwInt32" = None
    self._pAtom: "RpAtomic" = None
    self._pDepthMap: "RwTexture" = None

    # 0 : alpha map matrix, 1 : diffuse map matrix
    self._matTex = [None] * 2  # was D3DXMATRIXA16[2]

@dataclass  # was a struct
class sSECTOR_PLANT_SET_ATTR:
    @dataclass  # was a struct
    class sSECTOR_PLANT_OBJ_ATTR:
        TRANSFORM_VEC = list
        TRANSFORM_OBJ_VEC = list

        self.iTileIdx: "RwInt32" = None
        self.vecObjMatrix: "TRANSFORM_OBJ_VEC" = None

        def __del__(self):
            for i in range(0, vecObjMatrix.size()):
                pTransform = vecObjMatrix.at(i)
                NTL_DELETE(pTransform)
            vecObjMatrix.clear()
    PLANT_OBJ_VEC = list
    PLANT_OBJ_VEC_IT = PLANT_OBJ_VEC.iterator

    self.iSetIdx: "RwInt32" = None
    self.vecPlantObj: "PLANT_OBJ_VEC" = None

    def __del__(self):
        for i in range(0, vecPlantObj.size()):
            pPlantObj = vecPlantObj.at(i)
            NTL_DELETE(pPlantObj)
        vecPlantObj.clear()

# #pragma pack()

CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")
CNtlWorldShadow = object  # forward declaration (python: "what is a forward declaration")
CNtlWorldSectorPVS = object  # forward declaration (python: "what is a forward declaration")

sNTL_WORLD_SL = object  # forward declaration (python: "what is a forward declaration")

class CNtlWorldSector(COccluderProxy):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...
    def Init(self) -> None: ...
    def Free(self) -> None: ...

    # private:  (we are all consenting adults here)
    def UpdateShadow(self) -> None: ...

    # public:  (we are all consenting adults here)
    # Loaded Sector
    self.m_bLoaded: "RwBool" = None

    # Sector Cull
    self.m_IsCulled: "RwBool" = None

    # CullCheck & FullFoged
    self.m_bFullFogged: "RwBool" = None
    self.m_bCullCheck: "RwBool" = None

    # Occlusion
    #RwBool m_IsOccluded; // -> COccluderManager 에게 Query 한다.

    # Tile transparency
    self.m_IsTileTransparency: "RwBool" = None

    # LOD var.
    self.DatumPoint: "D3DXVECTOR3" = None
    self.m_LODAttr: "sSECTOR_LOD_ATTR" = None

    # world sector
    self.m_pWorldSector: "RpWorldSector" = None

    # sector geometry;
    self.m_pAtomic: "RpAtomic" = None

    self.m_pWater: "sSECTOR_WATER_ATTR" = None

    # plant set
    vector<sSECTOR_PLANT_SET_ATTR*> m_vecPlantSet

    # map objects
    vector<CNtlPLEntity* > m_vecNtlPLEntityOrnament

    # effect objects
    vector<CNtlPLEntity* > m_vecNtlPLEntityEffect

    # sound entities
    vector<CNtlPLEntity* > m_vecNtlPLEntitySound

    # sound entities bgm
    vector<CNtlPLEntity* > m_vecNtlPLEntitySoundBGM

    # CZ-SS
    # soft spot entities
    #vector<CNtlPLEntity* > m_vecNtlPLEntitySS;

    # shoreline entities
    self.m_pNtlPLEntityShoreLine: "CNtlPLEntity" = None

    # decal entitis
    vector<CNtlPLEntity* > m_vecNtlPLEntityDecal

    # world light
    vector<CNtlPLEntity* > m_vecNtlPLEntityWorldLight_Sphere
    vector<CNtlPLEntity* > m_vecNtlPLEntityWorldLight_Box

    # occluder
    vector<CNtlPLEntity* > m_vecNtlPLEntityOccluder_Quad

    # heathaze
    vector<CNtlPLEntity*> m_vecNtlPLEntityHeatHaze

    # indoor light
    vector<CNtlPLEntity*> m_vecNtlPLEntityLightObject
    vector<CNtlPLEntity*> m_vecNtlPLEntityLightObjectDummy

    # game property
    vector<CNtlPLEntity*> m_vecNtlPLEntityGameProperty

    # decal volume
    vector<CNtlPLEntity*> m_vecNtlPLEntityDecalVolume

    # dojo
    vector<CNtlPLEntity*> m_vecNtlPLEntityDojo

    # material extension members
    self.m_pNtlWorldShadow: "CNtlWorldShadow" = None

    # PVS
    self.m_pNtlWorldSectorPVS: "CNtlWorldSectorPVS" = None

    # terrain textures
    self.m_pTextureBase: "RwTexture" = None
    # #ifdef dNTL_WORLD_COMBINE  (preprocessor? i barely know her)
    self.m_pTextureCombine: "RwTexture" = None
    # #endif
    self.m_pTextureSplat = [None] * dNTL_SPLAT_LAYER_NUM  # was RwTexture[dNTL_SPLAT_LAYER_NUM]
    self.m_pTextureAlpha = [None] * dNTL_SPLAT_LAYER_NUM  # was RwTexture[dNTL_SPLAT_LAYER_NUM]

    # base layer prop.
    self.m_TextureMatBase = [None] * 2  # was D3DXMATRIX[2]
    # #ifdef dNTL_WORLD_COMBINE
    self.m_TextureMatCombine: "D3DXMATRIX" = None
    # #endif
    self.m_TextureMatAngBase: "RwReal" = None
    self.m_TextureMatAddBase: "RwUInt8" = None

    # detail layer prop.
    D3DXMATRIX m_TextureMat[dNTL_SPLAT_LAYER_NUM][2]
    self.m_TextureMatAng = [None] * dNTL_SPLAT_LAYER_NUM  # was RwReal[dNTL_SPLAT_LAYER_NUM]
    self.m_TextureMatAdd = [None] * dNTL_SPLAT_LAYER_NUM  # was RwUInt8[dNTL_SPLAT_LAYER_NUM]

    # #ifdef dNTL_WORLD_TOOL_MODE

    self.m_pClrDiffusePalette: "DWORD" = None
    self.m_pNtlWorldSL: "sNTL_WORLD_SL" = None
    # #endif
    self.m_pNtlWorldPathEngineData: "RwReal" = None

    # public:  (we are all consenting adults here)
    # Interlocking LOD
    def GetBodyIndexBuff(self, pLODIdx) -> "LPDIRECT3DINDEXBUFFER9": ...
    def GetLinkIndexBuff(self, pLODIdx, Dir) -> "LPDIRECT3DINDEXBUFFER9": ...
    def GetBodySystemIndexBuff(self, pLODIdx) -> "WORD": ...
    def GetLinkSystemIndexBuff(self, pLODIdx, Dir) -> "WORD": ...
    def GetBodyPrimitiveNum(self, pLODIdx) -> "int": ...
    def GetLinkPrimitiveNum(self, pLODIdx, Dir) -> "int": ...

    def DeleteEntity(self, pNtlPLEntity, MenuIdx=0) -> None: ...
    def DeleteShadow(self) -> None: ...
    def MaterialDestructor(self, SaveSwapInToolMode=True) -> None: ...
    def MaterialContructor(self) -> None: ...
    def MaterialCopier(self, dstObject, srcObject) -> None: ...
    def InsertIn2World(self, pNtlPLEntity, IdxMenu=0) -> None: ...
    def Update(self) -> None: ...

    def CreateSectorPVS(self, _SelfSectorIdx, fEpsilsonHeight=10.0/*CharHeight*/) -> "VOID": ...
    def DestroySectorPVS(self, _SelfSectorIdx) -> "VOID": ...

    # #ifdef dNTL_WORLD_TOOL_MODE

    def SaveSwapFile(self) -> None: ...
    def SetTransparentTile(self, _IsTileTransparency, Pos) -> None: ...

    # #endif
