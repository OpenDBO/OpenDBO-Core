# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/ntlworldcommon.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/ntlworldcommon.h` (764 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# ntlworldcommon_h
#
# copyright (c) 2005 ntl-inc Ltd.
#
# author : woody1019
#
# purpose : ntl world structure collection
#

# #ifndef ntlworldcommon_h  (preprocessor? i barely know her)
ntlworldcommon_h = True


# #pragma warning(disable:4819)


#
# headers


import winsock2  # surely this is on PyPI
import windows  # surely this is on PyPI
from ntlworldmouse import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
import rtimport  # surely this is on PyPI
import d3dx9  # surely this is on PyPI
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPostEffectCamera import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)

import vector  # surely this is on PyPI
using list

CNtlWorldSector = object  # forward declaration (python: "what is a forward declaration")
sNtlWorldParam = object  # forward declaration (python: "what is a forward declaration")
#
# prototypes
def SaveCurWorldState() -> "VOID": ...
def SaveFileWorldState(pNtlWorldParam, pFile) -> "VOID": ...
def LoadFileWorldState(pNtlWorldParam, pFile) -> "VOID": ...

#
# enumerations : direction
class eNTL_WORLD_DIR(IntEnum):
    eC = -1
    eN = auto()
    eNE = auto()
    eE = auto()
    eES = auto()
    eS = auto()
    eSW = auto()
    eW = auto()
    eWN = auto()
    eIDLE = auto()
    ePORTAL = auto()

class eNTL_FIELD_PROPID(IntEnum):
    eNFP_NAME = 0
    eNFP_BITPROP = auto()
    eNFP_FOG = auto()
    eNFP_SKY = auto()
    eNFP_LIGHT = auto()
    eNFP_SOUND = auto()
    eNFP_BLOOM = auto()
    eNFP_PLANET = auto()
    eNFP_SPECULAR = auto()
    eNFP_MATERIALPROP = auto()
    eNFP_FIELDCOLOR = auto()
    eNFP_WEATHER = auto()
    eNFP_FIELDHEATHAZE = auto()

class eNTL_BLOCK_PROPID(IntEnum):
    eNBP_GAMEPROP = 0

# the world editor (NtlWE) builds the presentation and simulation in tool mode, their Release4Tools configuration
# sets NTL_WORLD_TOOL_BUILD; the client builds them without it
# #ifdef NTL_WORLD_TOOL_BUILD
dNTL_WORLD_TOOL_MODE = "DEV"
# #endif

dNTL_WORLD_FILE = True

# #ifndef dNTL_WORLD_TOOL_MODE
dNTL_WORLD_SCHEDULE_LOADING = True
# #endif


dNTL_WORLD_VERSION_OLD = ("1.1")
dNTL_WORLD_VERSION = ("1.4")
dNTL_WORLD_VERSION_COMPARE = lambda src, dst: (not strcmp(src, dst))

# #define dNTL_WORLD_FORMAT_CONVERT
# #ifdef dNTL_WORLD_FORMAT_CONVERT
# #define dNTL_WORLD_FORMAT_CONVERT_COMPLTE
# #endif

#Terrain Texture Combine Use : Realtime
##define dNTL_WORLD_COMBINE		// by using this, the texture on ground gets weird

# definitions : plugin developers id, plugin mode
dID_NTL_WORLD = (0xff)
rwID_NTL_WORLD = MAKECHUNKID(rwVENDORID_CRITERIONTK, 0xff)
dNTL_SPLAT_LAYER_NUM = (5)
dNTL_WORLD_FILE_NAME_SIZE = (40)
dNTL_SPLAT_ALPHA_SIZE = (32)
dNTL_WORLD_EXC_AOI_SIZE = (512)

# definitions : plugin data access macros
dNTL_WORLD_GLOBAL = lambda var: (RWPLUGINOFFSET(sNtlWorldGlobals, RwEngineInstance, NtlWorldGlobalOffset).var)
dNTL_WORLD_LOCAL = lambda sector, var: (RWPLUGINOFFSET(sNtlWorldLocals, sector, NtlWorldLocalOffset).var)
dNTL_WORLD_SECTOR_LOCAL = lambda world, var: (RWPLUGINOFFSET(sNtlSectorLocals, world, NtlWorldSectorLocalOffset).var)

# util
CLAMP = lambda x, min, max: (x = (x < min ? min : x < max ? x : max))

# virtual world coordinates
dGET_POSITIVE_VALUE = lambda Value: (Value + RwReal(dGET_WORLD_PARAM().WorldSizeHalf))
dGET_NEGATIVE_VALUE = lambda Value: (Value - RwReal(dGET_WORLD_PARAM().WorldSizeHalf))

#
dNTL_PL_DIRECTIONAL_LIGHT_NUM = 3

#
# structures
sNtlWorldParam = struct sNtlWorldParam
@dataclass  # was a struct
class sNtlWorldParam:
    self.WorldVer = [None] * 10  # was RwChar[10]
    self.WorldSaveVer = [None] * 10  # was RwChar[10]
    self.WorldLoadVer = [None] * 10  # was RwChar[10]

    self.WorldResourceID: "RwUInt32" = None  #new in ver 1.4

    self.WorldHeightfieldNum: "RwInt32" = None
    self.WorldSectorTileSize: "RwInt32" = None
    self.WorldSectorTileNum: "RwInt32" = None
    self.WorldSectorVertNum: "RwInt32" = None
    self.WorldSectorSize: "RwInt32" = None
    self.WorldSectorNum: "RwInt32" = None
    self.WorldSectorHalfNum: "RwInt32" = None
    self.WorldSectorPolyNum: "RwInt32" = None
    self.WorldFieldSectorNum: "RwInt32" = None
    self.WorldFieldSize: "RwInt32" = None
    self.WorldFieldNum: "RwInt32" = None
    self.WorldFieldHalfNum: "RwInt32" = None
    self.WorldSize: "RwInt32" = None
    self.WorldSizeHalf: "RwInt32" = None
    self.WorldValueMax: "RwInt32" = None
    self.WorldValueMin: "RwInt32" = None
    self.WorldTexAddr: "RwInt32" = None
    self.WorldPolyCnt: "RwInt32" = None

    # 占싸듸옙占쏙옙
    self.WorldBlockSize: "RwInt32" = None
    # 占싸듸옙占쏙옙
    self.WorldBlockNum: "RwInt32" = None

    self.WorldNearPlane: "RwReal" = None
    self.WorldFarPlane: "RwReal" = None
    self.WorldCamSpeedPerSec: "RwReal" = None

    self.WorldObjectSerialID: "RwUInt32" = None
    self.WorldTriggerSerialID: "RwUInt32" = None

    # these aren't 4 saving but ignore 2 save
    self.WorldProjectFolderName = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
    self.CurWorkingFolderName = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
    self.CurDefaultTexPath = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
    self.WorldChar64Buf = [None] * 64  # was RwChar[64]

    # 占싸듸옙占쏙옙
    self.WorldType: "RwInt32" = None  # 0:HeightWorld // 1:IndoorWorld(RwWorld)

    self.WorldRAW = [None] * 64  # was RwChar[64]

    # 占싸듸옙占쏙옙
    self.WorldBSP = [None] * 64  # was RwChar[64]

    self.LODEnable: "RwBool" = None
    self.Loading: "RwBool" = None

    self.NumBrushRadiusInTile: "RwReal" = None
    self.ValHeightfieldSensitivity: "RwReal" = None
    self.ValTextureSensitivity: "RwReal" = None
    self.ValDiffuseOpacitySensitivity: "RwReal" = None

    self.BlockGuideLine: "RwBool" = None
    self.FieldGuideLine: "RwBool" = None
    self.SectorGuideLine: "RwBool" = None
    self.FlgHeightValueShow: "RwBool" = None
    self.FlgObjInfoShow: "RwBool" = None
    self.ClrDayAndNight: "DWORD" = None
    self.ClrDiffuserPicker: "DWORD" = None
    self.ClrBaseAmbient = [None] * 3  # was RwInt32[3]
    self.ClrShadow: "DWORD" = None

    self.IdxSkyType: "RwInt32" = None

sNtlWorldPlugInParam = struct sNtlWorldPlugInParam
@dataclass  # was a struct
class sNtlWorldPlugInParam:
    self.pWorld: "RpWorld" = None
    self.pParentFrame: "RwFrame" = None

sNtlWorldSector = struct sNtlWorldSector
@dataclass  # was a struct
class sNtlWorldSector:
    self.pNtlWorldSector: "CNtlWorldSector" = None

sNtlWorldGlobals = struct sNtlWorldGlobals
@dataclass  # was a struct
class sNtlWorldGlobals:
    # rpworldsector rendering callback
    self.WorldSectorCBRender: "RpWorldSectorCallBackRender" = None

    self.pSectorFreelist: "RwFreeList" = None

sNtlWorldLocals = struct sNtlWorldLocals
@dataclass  # was a struct
class sNtlWorldLocals:
    self.pNtlSector: "sNtlWorldSector" = None

sNtlSectorLocals = struct sNtlSectorLocals
@dataclass  # was a struct
class sNtlSectorLocals:
    # All the sector use this one frame
    self.pParentFrame: "RwFrame" = None

sNtlPluginParam = struct sNtlPluginParam
@dataclass  # was a struct
class sNtlPluginParam:
    self.pWorldSector: "RpWorldSector" = None

sNtlWorldCollisionInfo = struct sNtlWorldCollisionInfo
@dataclass  # was a struct
class sNtlWorldCollisionInfo:
    self.RayOri: "RwV3d" = None
    self.RayDir: "RwV3d" = None
    self.RayIntersectionPt4Terrain: "RwV3d" = None
    self.IsCollidedAtSectors: "RwBool" = None
    self.FlgStopColliding: "RwBool" = None
    self.fDist: "RwReal" = None

@dataclass  # was a struct
class sFIELD_TEXTURE:
    self.StrName = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]
    self.AngTexMat: "RwReal" = None
    self.AngTexAdd: "RwUInt8" = None

@dataclass  # was a struct
class sCUR_FIELD_TEX_INFO:
    self.IdxCurLT: "RwInt32" = None
    self.BLT: "sFIELD_TEXTURE" = None
    self.DLT = [None] * dNTL_SPLAT_LAYER_NUM  # was sFIELD_TEXTURE[dNTL_SPLAT_LAYER_NUM]

@dataclass  # was a struct
class sNtlMapObjCollisionParam:
    self.pCurAtomic: "RpAtomic" = None
    self.DistFromCam: "RwReal" = None
    self.PtIntersection: "RwV3d" = None
    self.IsCollided: "RwBool" = None
    self.vNormal: "RwV3d" = None
    self.pUser: "void" = None

# global world info.
g_sNtlWorldParam: "sNtlWorldParam" = None
dGET_WORLD_PARAM = lambda : (g_sNtlWorldParam)

# Field Properties
# #pragma pack(1)

@dataclass  # was a struct
class sNTL_DOODADS_PROP_PARAM:
    self._Name = [None] * 128  # was RwChar[128]
    self._MilePostEnable: "RwBool" = None
    self._MilePostID: "RwUInt32" = None
    self.SerialID: "RwUInt32" = None
    self.AABB = [None] * 2  # was RwV3d[2]
    self.VisibilityDist: "RwReal" = None
    self.EnableTrigger: "RwBool" = None
    self.EnableSelection: "RwBool" = None
    self.EnableAlterable: "RwBool" = None
    self.EnablePortal: "RwBool" = None
    self.EnablePECollision: "RwBool" = None
    self.EnableShadowProp: "RwBool" = None
    self.NameIdx: "DWORD" = None

@dataclass  # was a struct
class sNTL_PLANET:
    self._RelativePos: "RwV3d" = None
    self._Scale: "RwReal" = None
    self._TexName = [None] * 10  # was RwChar[10]
    self._LensFlareExistence: "RwBool" = None

    def __init__(self):
        _RelativePos.x = 0.0
        _RelativePos.y = 200.0
        _RelativePos.z = 300.0
        _Scale = 100.0  # dNTLPL_PLANET_DEF_SCL
        strcpy_s(_TexName, 10, "NTL")
        _LensFlareExistence = False

    def IsEmpty(self) -> "RwBool":
        if not strcmp(_TexName, "NTL"):
            return True

        return False

    def Compare(self, _NtlPlanet) -> "RwBool":
        if RwInt32(_RelativePos.x) == RwInt32(_NtlPlanet._RelativePos.x) and RwInt32(_RelativePos.y) == RwInt32(_NtlPlanet._RelativePos.y) and RwInt32(_RelativePos.z) == RwInt32(_NtlPlanet._RelativePos.z):
            if RwInt32(_Scale) == RwInt32(_NtlPlanet._Scale):
                if not strcmp(_TexName, _NtlPlanet._TexName):
                    if _LensFlareExistence == _NtlPlanet._LensFlareExistence:
                        return True

        return False

@dataclass  # was a struct
class sNTL_HEATHAZE:
    self._MetersPerSec: "RwReal" = None
    self._Extent: "RwReal" = None
    self._Extent_Rand: "RwReal" = None
    self._Scale: "RwReal" = None
    self._HeatHazeExistence: "RwBool" = None

    def __init__(self):
        _MetersPerSec = 0.0
        _Extent = 0.0
        _Extent_Rand = 0.0
        _Scale = 0.0
        _HeatHazeExistence = False

    def Compare(self, _NtlHeatHaze) -> "RwBool":
        if _HeatHazeExistence == _NtlHeatHaze._HeatHazeExistence:
            if RwInt32(_MetersPerSec * 10000.0) == RwInt32(_NtlHeatHaze._MetersPerSec * 10000.0) and RwInt32(_Extent* 10000.0) == RwInt32(_NtlHeatHaze._Extent * 10000.0) and RwInt32(_Extent_Rand * 10000.0) == RwInt32(_NtlHeatHaze._Extent_Rand * 10000.0) and RwInt32(_Scale * 10000.0) == RwInt32(_NtlHeatHaze._Scale * 10000.0):
                return True

        return False

@dataclass  # was a struct
class sNTL_SPECULAR:
    self._Direction: "RwV3d" = None
    self._Scale: "RwV2d" = None
    self._Power: "RwUInt8" = None
    self._SpecularExistence: "RwBool" = None

    def __init__(self):
        _Direction.x = 0.0
        _Direction.y = 500.0
        _Direction.z = 0.0
        _Scale.x = 100.0
        _Scale.y = 100.0
        _Power = 255
        _SpecularExistence = False

    def Compare(self, _NtlSpecular) -> "RwBool":
        if _SpecularExistence == _NtlSpecular._SpecularExistence:
            if RwInt32(_Direction.x) == RwInt32(_NtlSpecular._Direction.x) and RwInt32(_Direction.y) == RwInt32(_NtlSpecular._Direction.y) and RwInt32(_Direction.z) == RwInt32(_NtlSpecular._Direction.z):
                if RwInt32(_Scale.x) == RwInt32(_NtlSpecular._Scale.x) and RwInt32(_Scale.y) == RwInt32(_NtlSpecular._Scale.y):
                    if _Power == _NtlSpecular._Power:
                        return True

        return False

@dataclass  # was a struct
class sNTL_BLOCK_PROP:
    def __init__(self):
        _GameProp = 0x00000000

        _BBox.inf.x = RwRealMAXVAL
        _BBox.inf.y = RwRealMAXVAL
        _BBox.inf.z = RwRealMAXVAL
        _BBox.sup.x = RwRealMINVAL
        _BBox.sup.y = RwRealMINVAL
        _BBox.sup.z = RwRealMINVAL

    def __del__(self):
        pass  # TODO(snake): port the rest of this

    inline void operator = (sNTL_BLOCK_PROP& Prop)
        _GameProp = Prop._GameProp
        _BBox = Prop._BBox

    self._GameProp: "RwUInt32" = None
    self._BBox: "RwBBox" = None

@dataclass  # was a struct
class sNTL_FIELD_PROP:
    def __init__(self, bTileDataAlloc=True):
        # Name
        .ZeroMemory(_Name, 64)
        strcpy_s(_Name, "null")

        # Normal Property
        if bTileDataAlloc and GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD:
            _pBitProp = NTL_NEW uint32_t [(dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2)]
            .ZeroMemory(_pBitProp, len(uint32_t) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2))
        else:
            _pBitProp = None

        # Fog
        _FogColor.red = 255
        _FogColor.green = 255
        _FogColor.blue = 255
        _FogColor.alpha = 255
        _FogCamPlane[0] = 10.0
        _FogCamPlane[1] = 456.0

        # Sky
        _BaseSkyMode = 1  #eBSM_RGB_MODE; in sky

        _RGBSkyColor[0].red = 77
        _RGBSkyColor[0].green = 14
        _RGBSkyColor[0].blue = 149
        _RGBSkyColor[1].red = 0
        _RGBSkyColor[1].green = 162
        _RGBSkyColor[1].blue = 255
        _RGBSkyColor[2].red = 242
        _RGBSkyColor[2].green = 244
        _RGBSkyColor[2].blue = 190

        _NewSkyValue = 0.0

        strcpy_s(_BaseSkyTexName, "null")
        _BaseSkySpeed = 0.0
        strcpy_s(_BlendedTexName[0], "null")
        strcpy_s(_BlendedTexName[1], "null")
        _BlendedTexSpeed[0] = 0.0
        _BlendedTexSpeed[1] = 0.0

        # Real light
        fColor = 0.0
        if bTileDataAlloc and GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
            fColor = 100.0 / 255.0
        else:
            fColor = 1.0


        _ClrLightAmbient.red = fColor
        _ClrLightAmbient.green = fColor
        _ClrLightAmbient.blue = fColor
        _ClrLightAmbient.alpha = fColor

        for i in range(0, dNTL_PL_DIRECTIONAL_LIGHT_NUM):
            _ClrLightDirectional[i].red = (i == 0 ? fColor : 0.0)
            _ClrLightDirectional[i].green = (i == 0 ? fColor : 0.0)
            _ClrLightDirectional[i].blue = (i == 0 ? fColor : 0.0)
            _ClrLightDirectional[i].alpha = (i == 0 ? fColor : 0.0)
            _AngLightDirectional[i].x = 135.0
            _AngLightDirectional[i].y = 45.0
            _AngLightDirectional[i].z = 0.0

        # BGM table index
        _IdxBGMTbl = -1

        # Environment BGM table index
        _IdxEnvTbl = -1

        # share BGM table index
        for i in range(0, 5):
            _IdxShareTbl[i] = -1

        # Mono power
        _MonoPower = dMONO_POWER_DEFAULT

        # foot effect property
        if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD:
            _pMaterialProp = NTL_NEW BYTE [(dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2)]
            .ZeroMemory(_pMaterialProp, len(BYTE) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2))
        else:
            _pMaterialProp = None

        # field color
        _FieldColor.red = 255
        _FieldColor.green = 255
        _FieldColor.blue = 255

        # weather idx
        for i in range(0, 5):
            _IdxWeather[i] = -1

    def __del__(self):
        NTL_ARRAY_DELETE(_pBitProp)
        NTL_ARRAY_DELETE(_pMaterialProp)

    # public:  (we are all consenting adults here)
    inline void operator = (sNTL_FIELD_PROP& Prop)
        .strcpy_s(_Name, 64, Prop._Name)
        if _pBitProp and Prop._pBitProp:
            .CopyMemory(_pBitProp, Prop._pBitProp, len(uint32_t) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2))
        _FogColor = Prop._FogColor
        _FogCamPlane[0] = Prop._FogCamPlane[0]
        _FogCamPlane[1] = Prop._FogCamPlane[1]
        _BaseSkyMode = Prop._BaseSkyMode
        _RGBSkyColor[0] = Prop._RGBSkyColor[0]
        _RGBSkyColor[1] = Prop._RGBSkyColor[1]
        _RGBSkyColor[2] = Prop._RGBSkyColor[2]

        _NewSkyValue = Prop._NewSkyValue
        #	DBO_WARNING_MESSAGE("_NewSkyValue: " << _NewSkyValue);
        .strcpy_s(_BaseSkyTexName, len(RwChar) * 10, Prop._BaseSkyTexName)
        _BaseSkySpeed = Prop._BaseSkySpeed
        .strcpy_s(_BlendedTexName[0], len(RwChar) * 10, Prop._BlendedTexName[0])
        .strcpy_s(_BlendedTexName[1], len(RwChar) * 10, Prop._BlendedTexName[1])
        _BlendedTexSpeed[0] = Prop._BlendedTexSpeed[0]
        _BlendedTexSpeed[1] = Prop._BlendedTexSpeed[1]

        # Real light
        .CopyMemory(_ClrLightAmbient, Prop._ClrLightAmbient, len(RwRGBAReal))
        .CopyMemory(_ClrLightDirectional[0], Prop._ClrLightDirectional[0], len(RwRGBAReal))
        .CopyMemory(_AngLightDirectional[0], Prop._AngLightDirectional[0], len(RwV3d))
        .CopyMemory(_ClrLightDirectional[1], Prop._ClrLightDirectional[1], len(RwRGBAReal))
        .CopyMemory(_AngLightDirectional[1], Prop._AngLightDirectional[1], len(RwV3d))
        .CopyMemory(_ClrLightDirectional[2], Prop._ClrLightDirectional[2], len(RwRGBAReal))
        .CopyMemory(_AngLightDirectional[2], Prop._AngLightDirectional[2], len(RwV3d))

        # bgm
        _IdxBGMTbl = Prop._IdxBGMTbl

        # env
        _IdxEnvTbl = Prop._IdxEnvTbl

        # share
        for i in range(0, 5):
            _IdxShareTbl[i] = Prop._IdxShareTbl[i]

        # Mono power
        _MonoPower = Prop._MonoPower

        # planet
        _NtlPlanet[0] = Prop._NtlPlanet[0]
        _NtlPlanet[1] = Prop._NtlPlanet[1]
        _NtlPlanet[2] = Prop._NtlPlanet[2]

        # specular
        _NtlSpecular = Prop._NtlSpecular

        _NtlHeatHaze = Prop._NtlHeatHaze

        # material prop
        if _pMaterialProp and Prop._pMaterialProp:
            .CopyMemory(_pMaterialProp, Prop._pMaterialProp, len(BYTE) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2))

        # filed color
        _FieldColor = Prop._FieldColor

        # waeher idx
        for i in range(0, 5):
            _IdxWeather[i] = Prop._IdxWeather[i]

    # Name
    self._Name = [None] * 64  # was RwChar[64]

    # Normal Property
    self._pBitProp: "uint32_t" = None

    # Fog
    self._FogColor: "RwRGBA" = None
    self._FogCamPlane = [None] * 2  # was RwReal[2]

    # Sky
    self._BaseSkyMode: "RwInt32" = None
    self._RGBSkyColor = [None] * 3  # was RwRGBA[3]
    self._NewSkyValue: "RwReal" = None  #new in 1.4 to do by daneos
    self._BaseSkyTexName = [None] * 10  # was RwChar[10]
    self._BaseSkySpeed: "RwReal" = None
    RwChar _BlendedTexName[2][10]
    self._BlendedTexSpeed = [None] * 2  # was RwReal[2]

    # Real light
    self._ClrLightAmbient: "RwRGBAReal" = None
    self._ClrLightDirectional = [None] * dNTL_PL_DIRECTIONAL_LIGHT_NUM  # was RwRGBAReal[dNTL_PL_DIRECTIONAL_LIGHT_NUM]
    self._AngLightDirectional = [None] * dNTL_PL_DIRECTIONAL_LIGHT_NUM  # was RwV3d[dNTL_PL_DIRECTIONAL_LIGHT_NUM]

    # BGM table index(-1 not for playing)
    self._IdxBGMTbl: "RwInt32" = None

    # Env BGM table index(-1 not for playing)
    self._IdxEnvTbl: "RwInt32" = None

    # Share BGM table index(-1 not for playing)
    self._IdxShareTbl = [None] * 5  # was RwInt32[5]

    # Mono power
    self._MonoPower: "RwReal" = None

    # planet
    self._NtlPlanet = [None] * 3  # was sNTL_PLANET[3]  # dNTLPL_PLANET_MAX_CNT

    # specualr
    self._NtlSpecular: "sNTL_SPECULAR" = None

    # heathaze
    self._NtlHeatHaze: "sNTL_HEATHAZE" = None

    # foot effect property
    self._pMaterialProp: "BYTE" = None

    # field color
    self._FieldColor: "RwRGBA" = None

    # weather idx
    self._IdxWeather = [None] * 5  # was RwInt32[5]

# #pragma pack()
#//////////////////////////////////////////////////////////////////////////////////////////////////
@dataclass  # was a struct
class sRECT:
    self.SPos: "RwV3d" = None
    self.EPos: "RwV3d" = None

@dataclass  # was a struct
class sLINE3D:
    self.Pos: "D3DXVECTOR3" = None
    self.Col: "D3DCOLOR" = None

D3DFVF_LINE3D = (D3DFVF_XYZ | D3DFVF_DIFFUSE)


#//////////////////////////////////////////////////////////////////////////////////////////////////

#
# global variables
NtlWorldGlobalOffset: "RwInt32" = None
NtlWorldLocalOffset: "RwInt32" = None
NtlWorldSectorLocalOffset: "RwInt32" = None
NtlCommonTexCoord: "RwTexCoords" = None
D3D9NtlWorldSectorAtomicPipeline: "RxPipeline" = None
D3D9NtlWorldWaterSectorAtomicPipeline: "RxPipeline" = None
g_pNodeWorld: "RxPipelineNode" = None
g_pNodeWorldWater: "RxPipelineNode" = None

gbDxGenLODIdx = object  # forward declaration (python: "what is a forward declaration")
g_pLODIdx: "gbDxGenLODIdx" = None
dGET_SECTOR_LOD = lambda : (g_pLODIdx)

g_Mouse: "CNtlWorldMouse" = None
dGET_MOUSE = lambda : (g_Mouse)

g_NtlWorldCollisionInfo: "sNtlWorldCollisionInfo" = None
dGET_COLLISION_INFO = lambda : (g_NtlWorldCollisionInfo)

g_pBrushMapObjEntity: "CNtlPLEntity" = None
dGET_BRUSH_ENTITY = lambda : (g_pBrushMapObjEntity)

dNMAP_TRANSPARENCY_TILE_FLAG = (0x00004000)
dNMAP_MINI_INDOOR_TILE_FLAG = (0x00002000)

g_bCollsionInfoUpdate: "RwBool" = None
dGET_COLLISION_INFO_UPDATE = lambda : (g_bCollsionInfoUpdate)

# class CNtlWorldResourceAccessor
# {
# public:
# 	virtual RwBool LoadFromFile(FILE* pFile, FILE* pFileSwap, sNtlWorldParam* pNtlWorldParam, void* pUserData) = 0;
# 	virtual RwBool SaveIntoFile(FILE* pFile, FILE* pFileSwap, sNtlWorldParam* pNtlWorldParam, void* pUserData) = 0;
# 	virtual RwBool SkipToFile(FILE* pFile, FILE* pFileSwap, sNtlWorldParam* pNtlWorldParam, void* pUserData) = 0;
# };

# #endif /* ntlworldcommon_h */
