# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldFileMemAccessor.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldFileMemAccessor.cpp` (4065 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlWorldFileMemAccessor import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldField import *  # noqa: F403 (it is fine)
from NtlPLWorldDecal import *  # noqa: F403 (it is fine)
from NtlPLDecalVolume import *  # noqa: F403 (it is fine)
from NtlPLPlanet import *  # noqa: F403 (it is fine)
from NtlPLDojo import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifndef dNTL_WORLD_FILE  (preprocessor? i barely know her)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Skip_Sector(self, _pFileMem) -> "BYTE":
    _pFileMem = Skip_Material(_pFileMem)
    _pFileMem = Skip_Heightfield(_pFileMem)
    _pFileMem = Skip_Diffuse(_pFileMem)
    _pFileMem = Skip_Doodads(_pFileMem)
    _pFileMem = Skip_Water(_pFileMem)
    _pFileMem = Skip_Shadow(_pFileMem)
    _pFileMem = Skip_Effects(_pFileMem)
    _pFileMem = Skip_SE(_pFileMem)
    # CZ-SS
    #_pFileMem = Skip_SS(_pFileMem);
    _pFileMem = Skip_SectorCull(_pFileMem)
    _pFileMem = Skip_TileTransparency(_pFileMem)
    _pFileMem = Skip_Shoreline(_pFileMem)
    _pFileMem = Skip_Decal(_pFileMem)
    _pFileMem = Skip_Plant(_pFileMem)
    _pFileMem = Skip_WorldLight(_pFileMem)
    _pFileMem = Skip_Occluder(_pFileMem)
    _pFileMem = Skip_HeatHazeObject(_pFileMem)
    _pFileMem = Skip_LightObject(_pFileMem)
    _pFileMem = Skip_Dojo(_pFileMem)

    return _pFileMem

def Skip_SectorIndoor(self, _pFileMem) -> "BYTE":
    _pFileMem = Skip_DoodadsIndoor(_pFileMem)
    _pFileMem = Skip_Water(_pFileMem)
    _pFileMem = Skip_Shadow(_pFileMem)
    _pFileMem = Skip_Effects(_pFileMem)
    _pFileMem = Skip_SE(_pFileMem)
    # CZ-SS
    #_pFileMem = Skip_SS(_pFileMem);
    _pFileMem = Skip_SectorCull(_pFileMem)
    _pFileMem = Skip_TileTransparency(_pFileMem)
    _pFileMem = Skip_Shoreline(_pFileMem)
    _pFileMem = Skip_Decal(_pFileMem)
    _pFileMem = Skip_Plant(_pFileMem)
    _pFileMem = Skip_WorldLight(_pFileMem)
    _pFileMem = Skip_Occluder(_pFileMem)
    _pFileMem = Skip_HeatHazeObject(_pFileMem)
    _pFileMem = Skip_LightObject(_pFileMem)
    _pFileMem = Skip_DecalVolume(_pFileMem)
    _pFileMem = Skip_GameProperty(_pFileMem)
    _pFileMem = Skip_Dojo(_pFileMem)

    return _pFileMem

def Skip_Material(self, _pFileMem) -> "BYTE":
    PosMem = 0

    # base texture name, rotation, scaling matrices, factors
    PosMem = (len(BYTE) * rwTEXTUREBASENAMELENGTH) + (len(D3DXMATRIX) * 2) + len(RwReal) + len(RwUInt8)

    # detail texture things
    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        CopyMemory(m_TmpBool, _pFileMem[PosMem], len(RwBool))
        PosMem += len(RwBool)

        if m_TmpBool:
            PosMem += len(BYTE) * rwTEXTUREBASENAMELENGTH

            # layer registered?
            CopyMemory(m_TmpBool, _pFileMem[PosMem], len(RwBool))
            PosMem += len(RwBool)

            if m_TmpBool:
                PosMem += (len(BYTE) * rwTEXTUREBASENAMELENGTH) + (len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum)

            PosMem += (len(D3DXMATRIX) * 2) + len(RwReal) + len(RwUInt8)

    return &_pFileMem[PosMem]

def Skip_Heightfield(self, _pFileMem) -> "BYTE":
    return (_pFileMem + (len(RwV3d) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum))

def Skip_Diffuse(self, _pFileMem) -> "BYTE":
    return (_pFileMem + (len(RwRGBA) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum))

def Skip_Doodads(self, _pFileMem) -> "BYTE":
    # 	RwInt32 SizMemBlock =	(sizeof(RwChar) * 128) +	// Obj. Name
    # 							(sizeof(RwV3d) * 3) +		// Scaling, Rotation, Translation
    # 							(sizeof(RwUInt32)) +		// trigger obj serial id
    # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
    # 							(sizeof(RwUInt32)) +		// object serial id
    # #endif
    # 							(sizeof(DWORD)) +			// Obj. name index
    # 							(sizeof(RwReal)) +			// visibility distance
    # 							(sizeof(RwBool)) +			// enable trigger
    # 							(sizeof(RwBool)) +			// enable selection
    # 							(sizeof(RwBool)) +			// enable alterable
    # 							(sizeof(RwBool)) +			// enable portal
    # 							(sizeof(RwBool)) +			// enable path engine collision
    # 							(sizeof(RwBool));			// enable shadowprop

    # the number of doodads
    CopyMemory(m_TmpRwInt32, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)

    for i in range(0, m_TmpRwInt32):
        #_pFileMem += SizMemBlock;

        _pFileMem += (len(RwChar) * 128)  # Obj. Name
        _pFileMem += (len(RwV3d) * 3)  # Scaling, Rotation, Translation

        uiObjectType: "RwUInt32" = None
        CopyMemory(uiObjectType, _pFileMem, len(RwUInt32))
        _pFileMem += len(RwUInt32)

        if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
            # Object Propperty Range
            iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
            (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
            len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
            (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

            _pFileMem += iPropertyRange

        _pFileMem += (len(RwUInt32))  # trigger obj serial id
        # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
        _pFileMem += (len(RwUInt32))  # object serial id
        # #endif
        _pFileMem += (len(DWORD))  # Obj. name index
        _pFileMem += (len(RwReal))  # visibility distance
        _pFileMem += (len(RwBool))  # enable trigger
        _pFileMem += (len(RwBool))  # enable selection
        _pFileMem += (len(RwBool))  # enable alterable
        _pFileMem += (len(RwBool))  # enable portal
        _pFileMem += (len(RwBool))  # enable path engine collision
        _pFileMem += (len(RwBool))  # enable shadowprop

        # PS Map Size
        PSAtomicCnt = 0
        CopyMemory(PSAtomicCnt, _pFileMem, len(RwInt32))
        _pFileMem += len(RwInt32)

        for j in range(0, PSAtomicCnt):
            # Map name
            _pFileMem += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

            # Frustum view window extent
            _pFileMem += (len(RwReal))

            # Light matrices
            _pFileMem += (len(RwMatrix))

            # Map size
            Size = 0
            CopyMemory(Size, _pFileMem, len(RwInt32))
            _pFileMem += (len(RwInt32))

            # Map
            _pFileMem += (len(DWORD) * Size * Size)

        # milepost
        EnableFlg: "RwBool" = None
        CopyMemory(EnableFlg, _pFileMem, len(RwBool))
        _pFileMem += len(RwBool)

        if EnableFlg:
            _pFileMem += len(RwUInt32)

        # attach light object skip
        iLightObjectNum: "RwInt32" = None
        CopyMemory(iLightObjectNum, _pFileMem, len(RwInt32))
        _pFileMem += len(RwInt32)

        for j in range(0, iLightObjectNum):
            _pFileMem += len(RwChar) * MAX_ATTR_BONE_NAME

            _pFileMem += len(RpLightType)
            _pFileMem += len(RwBool)

            _pFileMem += len(RwV3d)

            _pFileMem += len(RwV3d)
            _pFileMem += len(RwRGBAReal)
            _pFileMem += len(RwReal)
            _pFileMem += len(RwReal)

            _pFileMem += len(RwBool)
            _pFileMem += len(RwBool)

    return _pFileMem

def Skip_DoodadsIndoor(self, _pFileMem) -> "BYTE":
    # 	RwInt32 SizMemBlock =	(sizeof(RwChar) * 128) +	// Obj. Name
    # 		(sizeof(RwV3d) * 3) +		// Scaling, Rotation, Translation
    # 		(sizeof(RwUInt32)) +		// trigger obj serial id
    # 		(sizeof(RwUInt32)) +		// object serial id
    # 		(sizeof(DWORD)) +			// Obj. name index
    # 		(sizeof(RwReal)) +			// visibility distance
    # 		(sizeof(RwBool)) +			// enable trigger
    # 		(sizeof(RwBool)) +			// enable selection
    # 		(sizeof(RwBool)) +			// enable alterable
    # 		(sizeof(RwBool)) +			// enable portal
    # 		(sizeof(RwBool)) +			// enable path engine collision
    # 		(sizeof(RwBool));			// enable shadowprop

    # the number of doodads
    CopyMemory(m_TmpRwInt32, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)

    for i in range(0, m_TmpRwInt32):
        #_pFileMem += SizMemBlock;
        _pFileMem += (len(RwChar) * 128)  # Obj. Name
        _pFileMem += (len(RwV3d) * 3)  # Scaling, Rotation, Translation

        uiObjectType: "RwUInt32" = None
        CopyMemory(uiObjectType, _pFileMem, len(RwUInt32))
        _pFileMem += len(RwUInt32)

        if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
            # Object Propperty Range
            iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
            (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
            len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
            (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

            _pFileMem += iPropertyRange

        _pFileMem += (len(RwUInt32))  # trigger obj serial id
        _pFileMem += (len(RwUInt32))  # object serial id
        _pFileMem += (len(DWORD))  # Obj. name index
        _pFileMem += (len(RwReal))  # visibility distance
        _pFileMem += (len(RwBool))  # enable trigger
        _pFileMem += (len(RwBool))  # enable selection
        _pFileMem += (len(RwBool))  # enable alterable
        _pFileMem += (len(RwBool))  # enable portal
        _pFileMem += (len(RwBool))  # enable path engine collision
        _pFileMem += (len(RwBool))  # enable shadowprop


        # PS Map Size
        PSAtomicCnt = 0
        CopyMemory(PSAtomicCnt, _pFileMem, len(RwInt32))
        _pFileMem += len(RwInt32)

        for j in range(0, PSAtomicCnt):
            # Map name
            _pFileMem += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

            # Frustum view window extent
            _pFileMem += (len(RwReal))

            # Light matrices
            _pFileMem += (len(RwMatrix))

            # Map size
            Size = 0
            CopyMemory(Size, _pFileMem, len(RwInt32))
            _pFileMem += (len(RwInt32))

            # Map
            _pFileMem += (len(DWORD) * Size * Size)

        # milepost
        EnableFlg: "RwBool" = None
        CopyMemory(EnableFlg, _pFileMem, len(RwBool))
        _pFileMem += len(RwBool)

        if EnableFlg:
            _pFileMem += len(RwUInt32)

        # attach light object skip
        iLightObjectNum: "RwInt32" = None
        CopyMemory(iLightObjectNum, _pFileMem, len(RwInt32))
        _pFileMem += len(RwInt32)

        for j in range(0, iLightObjectNum):
            _pFileMem += len(RwChar) * MAX_ATTR_BONE_NAME

            _pFileMem += len(RpLightType)
            _pFileMem += len(RwBool)

            _pFileMem += len(RwV3d)

            _pFileMem += len(RwV3d)
            _pFileMem += len(RwRGBAReal)
            _pFileMem += len(RwReal)
            _pFileMem += len(RwReal)

            _pFileMem += len(RwBool)
            _pFileMem += len(RwBool)

        # lightmap
        uiLtMapObjectFlags: "RwUInt32" = None
        uiLtMapMaterialFlags: "RwUInt32" = None

        CopyMemory(uiLtMapObjectFlags, _pFileMem, len(RwUInt32))
        _pFileMem += len(RwUInt32)

        CopyMemory(uiLtMapMaterialFlags, _pFileMem, len(RwUInt32))
        _pFileMem += len(RwUInt32)

        iAtomicCnt: "RwInt32" = None
        CopyMemory(iAtomicCnt, _pFileMem, len(RwInt32))
        _pFileMem += len(RwInt32)

        for i in range(0, iAtomicCnt):
            bLitmapExisted: "RwBool" = None
            CopyMemory(bLitmapExisted, _pFileMem, len(RwBool))
            _pFileMem += len(RwBool)

            if bLitmapExisted:
                _pFileMem += len(RwChar) * 64
                _pFileMem += len(RwChar) * 64

                iUVCnt: "RwInt32" = None
                CopyMemory(iUVCnt, _pFileMem, len(RwInt32))
                _pFileMem += len(RwInt32)
                _pFileMem += len(RwTexCoords) * iUVCnt

    return _pFileMem

def Skip_Water(self, _pFileMem) -> "BYTE":
    SizMemBlock: "RwInt32" = None
    Size: "RwInt32" = None

    # water existence
    CopyMemory(m_TmpBool, _pFileMem, len(RwBool))
    _pFileMem += len(RwBool)

    if m_TmpBool:
        SizMemBlock = len(RwReal) +  # height
        len(RwRGBA) +  # RGBA
        (len(DWORD) * 2) +  # renderstate source, dst
        (len(RwReal) * 2)  # rotate, scale

        _pFileMem += SizMemBlock

        # depth map size
        CopyMemory(Size, _pFileMem, len(RwInt32))
        _pFileMem += len(RwInt32)

        # depth map height variation, texture squence index
        _pFileMem += (len(RwReal) * 2) + len(RwInt32)

        # depth map existence
        CopyMemory(m_TmpBool, _pFileMem, len(RwBool))
        _pFileMem += len(RwBool)

        if m_TmpBool:
            # depth map alpha bits
            _pFileMem += (len(BYTE) * Size * Size)

    return _pFileMem

def Skip_Shadow(self, _pFileMem) -> "BYTE":
    # shadow existence
    CopyMemory(m_TmpBool, _pFileMem, len(RwBool))
    _pFileMem += len(RwBool)

    if m_TmpBool:
        _pFileMem += (len(RwRGBA))

        # camera view window x, light direction matrix
        _pFileMem += (len(RwReal) + len(RwMatrix))

        # render2texture size
        CopyMemory(m_TmpRwInt32, _pFileMem, len(RwInt32))
        _pFileMem += len(RwInt32)

        # argb bits
        _pFileMem += (len(DWORD) * m_TmpRwInt32 * m_TmpRwInt32)

    return _pFileMem

def Skip_WorldLight(self, _pFileMem) -> "BYTE":
    # WorldLight_Sphere
    iNumWLShpere: "RwInt32" = None
    CopyMemory(iNumWLShpere, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)

    for i in range(0, iNumWLShpere):
        _pFileMem += len(RwV3d) + len(RwRGBA) + len(RwReal)

    # WorldLight_Box
    iNumWLBox: "RwInt32" = None
    CopyMemory(iNumWLBox, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)

    for i in range(0, iNumWLBox):
        _pFileMem += len(RwV3d) + len(RwRGBA) + len(RwV3d) + len(RwV3d)

    return _pFileMem

def Skip_Effects(self, _pFileMem) -> "BYTE":
    SizMemBlock: "RwInt32" = None

    # The number of Effects.
    CopyMemory(m_TmpRwInt32, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)

    for i in range(0, m_TmpRwInt32):
        SizMemBlock = (len(RwChar) * 128) +  # Obj. Name
        (len(RwV3d) * 3) +  # Scaling, Rotation, Traslation
        (len(RwReal))  # visibility distance

        _pFileMem += SizMemBlock

    return _pFileMem

def Skip_SE(self, _pFileMem) -> "BYTE":
    SizMemBlock: "RwInt32" = None

    # The number of SE.
    CopyMemory(m_TmpRwInt32, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)

    for i in range(0, m_TmpRwInt32):
        SizMemBlock = (len(RwChar) * 32) +  # Obj. Name
        (len(RwReal) * 3) +  # Vol, Radius Min, Max
        (len(RwV3d))  # Translation

        _pFileMem += SizMemBlock

    # The number of SE BGM
    # CZ-BGM
    CopyMemory(m_TmpRwInt32, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)

    for i in range(0, m_TmpRwInt32):
        SizMemBlock = (len(RwChar) * 32) +  # Obj. Name
        #(sizeof(RwReal)) +					// Vol
        (len(RwReal)) +  # Radius
        (len(RwV3d))  # Translation

        _pFileMem += SizMemBlock

    return _pFileMem

# CZ-SS
# BYTE* CNtlWorldFileMemAccessor::Skip_SS(BYTE* _pFileMem)
# {
# 	RwInt32 SizMemBlock;
#
# 	// The number of SS.
# 	CopyMemory(&m_TmpRwInt32, _pFileMem, sizeof(RwInt32));
# 	_pFileMem += sizeof(RwInt32);
#
# 	for(int i = 0; i < m_TmpRwInt32; ++i)
# 	{
# 		SizMemBlock =	sizeof(RwV3d) +			// Position
# 						sizeof(RwV3d) +			// Rotation
# 						sizeof(RwRGBAReal) +	// Color
# 						sizeof(RwReal) +		// Angle
# 						sizeof(RwReal);			// Radius
#
# 		_pFileMem += SizMemBlock;
# 	}
#
# 	return _pFileMem;
# }

def Skip_SectorCull(self, _pFileMem) -> "BYTE":
    return (_pFileMem + (len(RwBool)))

def Skip_Shoreline(self, _pFileMem) -> "BYTE":
    IsShoreline: "RwBool" = None
    CopyMemory(IsShoreline, _pFileMem, len(RwBool))
    _pFileMem += len(RwBool)

    if IsShoreline:
        VertNum: "RwInt32" = None
        CopyMemory(VertNum, _pFileMem, len(RwInt32))
        _pFileMem += len(RwInt32)

        _pFileMem += len(RwInt32)
        _pFileMem += (len(RwChar) * 32)
        _pFileMem += (len(RwIm3DVertex) * VertNum)

    return _pFileMem

def Skip_TileTransparency(self, _pFileMem) -> "BYTE":
    return (_pFileMem + (len(RwBool)))

def Skip_Decal(self, _pFileMem) -> "BYTE":
    # The number of declas
    CopyMemory(m_TmpRwInt32, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)

    for i in range(0, m_TmpRwInt32):
        _pFileMem += len(sDECAL_PROP_PARAM)

    return _pFileMem


def Skip_Plant(self, _pFileMem) -> "BYTE":
    iPlantSetNum: "RwInt32" = None
    CopyMemory(iPlantSetNum, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)

    for i in range(0, iPlantSetNum):
        iPlantObjNum: "RwInt32" = None

        # skip plant set id
        _pFileMem += len(RwInt32)

        # copy plant obj num
        CopyMemory(iPlantObjNum, _pFileMem, len(RwInt32))
        _pFileMem += len(RwInt32)
        _pFileMem += len(RwInt32) * iPlantObjNum

    return _pFileMem

def Skip_Occluder(self, _pFileMem) -> "BYTE":
    # Occluder_Quad
    iNumOccluder_Quad: "RwInt32" = None
    CopyMemory(iNumOccluder_Quad, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)

    for i in range(0, iNumOccluder_Quad):
        _pFileMem += len(RwUInt32) + len(RwV3d) + len(RwInt32) + (len(RwChar) * 128) + len(RwV3d) + len(RwV3d) + len(RwV3d) + len(RwV3d)

    return _pFileMem

def Skip_HeatHazeObject(self, _pFileMem) -> "BYTE":
    iNumHeatHaze: "RwInt32" = None
    CopyMemory(iNumHeatHaze, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)

    for i in range(0, iNumHeatHaze):
        _pFileMem += len(RwV3d) + len(RwV3d) + len(RwV3d) + len(RwV3d) + len(RwReal) + len(sNTL_HEATHAZE)

    return _pFileMem

def Skip_Dojo(self, _pFileMem) -> "BYTE":
    iNumDojo: "RwInt32" = None
    CopyMemory(iNumDojo, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)

    for i in range(0, iNumDojo):
        _pFileMem += len(RwV3d) + len(RwV3d) + len(RwV3d) + len(RwInt32) + len(RwReal) + len(RwReal)

        for j in range(0, dPL_DOJO_MAX_LEVEL):
            _pFileMem += len(RwChar) * dPL_DOJO_RES_NAME_LEN
            _pFileMem += len(RwChar) * dPL_DOJO_RES_NAME_LEN
            _pFileMem += len(RwChar) * dPL_DOJO_RES_NAME_LEN

    return _pFileMem

def Skip_LightObject(self, _pFileMem) -> "BYTE":
    iLightObjectNum: "RwInt32" = None
    CopyMemory(iLightObjectNum, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)

    for i in range(0, iLightObjectNum):
        _pFileMem += len(RpLightType) + len(RwBool) + len(RwV3d) + len(RwV3d) + len(RwRGBAReal) + len(RwReal) + len(RwReal) + len(RwBool) + len(RwBool)

    return _pFileMem

def Skip_DecalVolume(self, _pFileMem) -> "BYTE":
    iDecalVolumeNum: "RwInt32" = None
    CopyMemory(iDecalVolumeNum, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)

    for i in range(0, iDecalVolumeNum):
        _pFileMem += (len(RwChar) * 128) + len(RwV3d) + len(RwV3d) + len(RwV3d) + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwUInt32)

    return _pFileMem

def Skip_GameProperty(self, _pFileMem) -> "BYTE":
    iGamePropertyNum: "RwInt32" = None
    CopyMemory(iGamePropertyNum, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)

    for i in range(0, iGamePropertyNum):
        _pFileMem += len(RwUInt32) + len(RwV3d) + len(RwV3d) + len(RwUInt32)

    return _pFileMem

def GetSPosOfMaterial(self, _pFileMem) -> "BYTE":
    return &_pFileMem[0]

def GetSPosOfHeightfield(self, _pFileMem) -> "BYTE":
    return Skip_Material(_pFileMem)

def GetSPosOfDoodad(self, _pFileMem) -> "BYTE":
    return None

def GetSPosOfWater(self, _pFileMem) -> "BYTE":
    return None

def GetSPosOfShadow(self, _pFileMem) -> "BYTE":
    return None

def GetSPosOfEffect(self, _pFileMem) -> "BYTE":
    return None

def GetSPosOfSE(self, _pFileMem) -> "BYTE":
    return None

def OnSM_SplatTexMaxBlend(self, _pFileMem, _pFile, _StartIdx2Del) -> "BYTE":
    # texture base layer
    LenCopy = (len(RwChar) * rwTEXTUREBASENAMELENGTH) +
    (len(D3DXMATRIX) * 2) +
    (len(RwReal)) +
    (len(RwUInt8))

    fwrite(_pFileMem, LenCopy, 1, _pFile)
    _pFileMem += LenCopy

    # temporary variables
    SplatTexExists = False
    SplatTexName = [0,]
    SplatATexExists = False
    SplatATexName = [0,]
    pSplatAlphaTex = NTL_NEW BYTE [dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum]
    SplatTexMat = [None] * 2  # was D3DXMATRIX[2]
    SplatAng: "RwReal" = None
    SplatAdd: "RwUInt8" = None

    # texture detail layer
    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        CopyMemory(SplatTexExists, _pFileMem, len(RwBool))
        _pFileMem += len(RwBool)

        if SplatTexExists:
            CopyMemory(SplatTexName, _pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH)
            _pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

            CopyMemory(SplatATexExists, _pFileMem, len(RwBool))
            _pFileMem += len(RwBool)

            if SplatATexExists:
                CopyMemory(SplatATexName, _pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH)
                _pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

                CopyMemory(pSplatAlphaTex, _pFileMem, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum)
                _pFileMem += len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum

            CopyMemory(SplatTexMat[0], _pFileMem, len(D3DXMATRIX))
            _pFileMem += len(D3DXMATRIX)

            CopyMemory(SplatTexMat[1], _pFileMem, len(D3DXMATRIX))
            _pFileMem += len(D3DXMATRIX)

            CopyMemory(SplatAng, _pFileMem, len(RwReal))
            _pFileMem += len(RwReal)

            CopyMemory(SplatAdd, _pFileMem, len(RwUInt8))
            _pFileMem += len(RwUInt8)

        if i <= _StartIdx2Del:
            fwrite(SplatTexExists, len(RwBool), 1, _pFile)
            if SplatTexExists:
                fwrite(SplatTexName, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, _pFile)

                m_TmpBool = False
                fwrite(m_TmpBool, len(RwBool), 1, _pFile)

                fwrite(SplatTexMat[0], len(D3DXMATRIX), 1, _pFile)
                fwrite(SplatTexMat[1], len(D3DXMATRIX), 1, _pFile)
                fwrite(SplatAng, len(RwReal), 1, _pFile)
                fwrite(SplatAdd, len(RwUInt8), 1, _pFile)
        else:
            fwrite(SplatTexExists, len(RwBool), 1, _pFile)

            if SplatTexExists:
                fwrite(SplatTexName, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, _pFile)
                fwrite(SplatATexExists, len(RwBool), 1, _pFile)

                if SplatATexExists:
                    fwrite(SplatATexName, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, _pFile)
                    fwrite(pSplatAlphaTex, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum, 1, _pFile)

                fwrite(SplatTexMat[0], len(D3DXMATRIX), 1, _pFile)
                fwrite(SplatTexMat[1], len(D3DXMATRIX), 1, _pFile)
                fwrite(SplatAng, len(RwReal), 1, _pFile)
                fwrite(SplatAdd, len(RwUInt8), 1, _pFile)

    NTL_ARRAY_DELETE(pSplatAlphaTex)

    return _pFileMem

def OnSM_SplatTexMinBlend(self, _pFileMem, _pFile, _Indices2Del) -> "BYTE":
    # texture base layer
    LenCopy = (len(RwChar) * rwTEXTUREBASENAMELENGTH) +
    (len(D3DXMATRIX) * 2) +
    (len(RwReal)) +
    (len(RwUInt8))

    fwrite(_pFileMem, LenCopy, 1, _pFile)
    _pFileMem += LenCopy

    # temporary variables
    SplatTexExists = False
    SplatTexName = [0,]
    SplatATexExists = False
    SplatATexName = [0,]
    pSplatAlphaTex = NTL_NEW BYTE [dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum]
    SplatTexMat = [None] * 2  # was D3DXMATRIX[2]
    SplatAng: "RwReal" = None
    SplatAdd: "RwUInt8" = None

    # texture detail layer
    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        CopyMemory(SplatTexExists, _pFileMem, len(RwBool))
        _pFileMem += len(RwBool)

        if SplatTexExists:
            CopyMemory(SplatTexName, _pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH)
            _pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

            CopyMemory(SplatATexExists, _pFileMem, len(RwBool))
            _pFileMem += len(RwBool)

            if SplatATexExists:
                CopyMemory(SplatATexName, _pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH)
                _pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

                CopyMemory(pSplatAlphaTex, _pFileMem, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum)
                _pFileMem += len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum

            CopyMemory(SplatTexMat[0], _pFileMem, len(D3DXMATRIX))
            _pFileMem += len(D3DXMATRIX)

            CopyMemory(SplatTexMat[1], _pFileMem, len(D3DXMATRIX))
            _pFileMem += len(D3DXMATRIX)

            CopyMemory(SplatAng, _pFileMem, len(RwReal))
            _pFileMem += len(RwReal)

            CopyMemory(SplatAdd, _pFileMem, len(RwUInt8))
            _pFileMem += len(RwUInt8)

        if _Indices2Del[i]:
            fwrite(SplatTexExists, len(RwBool), 1, _pFile)

            if SplatTexExists:
                fwrite(SplatTexName, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, _pFile)

                m_TmpBool = False
                fwrite(m_TmpBool, len(RwBool), 1, _pFile)

                fwrite(SplatTexMat[0], len(D3DXMATRIX), 1, _pFile)
                fwrite(SplatTexMat[1], len(D3DXMATRIX), 1, _pFile)
                fwrite(SplatAng, len(RwReal), 1, _pFile)
                fwrite(SplatAdd, len(RwUInt8), 1, _pFile)
        else:
            fwrite(SplatTexExists, len(RwBool), 1, _pFile)

            if SplatTexExists:
                fwrite(SplatTexName, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, _pFile)
                fwrite(SplatATexExists, len(RwBool), 1, _pFile)

                if SplatATexExists:
                    fwrite(SplatATexName, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, _pFile)
                    fwrite(pSplatAlphaTex, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum, 1, _pFile)

                fwrite(SplatTexMat[0], len(D3DXMATRIX), 1, _pFile)
                fwrite(SplatTexMat[1], len(D3DXMATRIX), 1, _pFile)
                fwrite(SplatAng, len(RwReal), 1, _pFile)
                fwrite(SplatAdd, len(RwUInt8), 1, _pFile)

    NTL_ARRAY_DELETE(pSplatAlphaTex)

    return _pFileMem

def Save_Sector(self, _pFileMem, _pFile) -> "BYTE":
    _pFileMem = Save_Material(_pFileMem, _pFile)
    _pFileMem = Save_Heightfield(_pFileMem, _pFile)
    _pFileMem = Save_Diffuse(_pFileMem, _pFile)
    _pFileMem = Save_Doodads(_pFileMem, _pFile)
    _pFileMem = Save_Water(_pFileMem, _pFile)
    _pFileMem = Save_Shadow(_pFileMem, _pFile)
    _pFileMem = Save_Effects(_pFileMem, _pFile)
    _pFileMem = Save_SE(_pFileMem, _pFile)
    # CZ-SS
    #_pFileMem = Save_SS(_pFileMem, _pFile);
    _pFileMem = Save_SectorCull(_pFileMem, _pFile)
    _pFileMem = Save_TileTransparency(_pFileMem, _pFile)
    _pFileMem = Save_Shoreline(_pFileMem, _pFile)
    _pFileMem = Save_Decal(_pFileMem, _pFile)
    _pFileMem = Save_Plant(_pFileMem, _pFile)
    _pFileMem = Save_WorldLight(_pFileMem, _pFile)
    _pFileMem = Save_Occluder(_pFileMem, _pFile)
    _pFileMem = Save_HeatHazeObject(_pFileMem, _pFile)
    _pFileMem = Save_LightObject(_pFileMem, _pFile)
    _pFileMem = Save_Dojo(_pFileMem, _pFile)

    return _pFileMem

def Save_SectorIndoor(self, _pFileMem, _pFile) -> "BYTE":
    _pFileMem = Save_DoodadsIndoor(_pFileMem, _pFile)
    _pFileMem = Save_Water(_pFileMem, _pFile)
    _pFileMem = Save_Shadow(_pFileMem, _pFile)
    _pFileMem = Save_Effects(_pFileMem, _pFile)
    _pFileMem = Save_SE(_pFileMem, _pFile)
    # CZ-SS
    #_pFileMem = Save_SS(_pFileMem, _pFile);
    _pFileMem = Save_SectorCull(_pFileMem, _pFile)
    _pFileMem = Save_TileTransparency(_pFileMem, _pFile)
    _pFileMem = Save_Shoreline(_pFileMem, _pFile)
    _pFileMem = Save_Decal(_pFileMem, _pFile)
    _pFileMem = Save_Plant(_pFileMem, _pFile)
    _pFileMem = Save_WorldLight(_pFileMem, _pFile)
    _pFileMem = Save_Occluder(_pFileMem, _pFile)
    _pFileMem = Save_HeatHazeObject(_pFileMem, _pFile)
    _pFileMem = Save_LightObject(_pFileMem, _pFile)
    _pFileMem = Save_DecalVolume(_pFileMem, _pFile)
    _pFileMem = Save_GameProperty(_pFileMem, _pFile)
    _pFileMem = Save_Dojo(_pFileMem, _pFile)

    return _pFileMem

def Save_TileTransparency(self, _pFileMem, _pFile) -> "BYTE":
    fwrite(_pFileMem, len(RwBool), 1, _pFile)
    return (_pFileMem + (len(RwBool)))

def Save_SectorCull(self, _pFileMem, _pFile) -> "BYTE":
    fwrite(_pFileMem, len(RwBool), 1, _pFile)
    return (_pFileMem + (len(RwBool)))

def Save_Material(self, _pFileMem, _pFile) -> "BYTE":
    # texture base layer
    LenCopy = (len(RwChar) * rwTEXTUREBASENAMELENGTH) +
    (len(D3DXMATRIX) * 2) +
    (len(RwReal)) +
    (len(RwUInt8))

    fwrite(_pFileMem, LenCopy, 1, _pFile)
    _pFileMem += LenCopy

    # texture detail layer
    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        CopyMemory(m_TmpBool, _pFileMem, len(RwBool))
        fwrite(m_TmpBool, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        if m_TmpBool:
            fwrite(_pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, _pFile)
            _pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

            CopyMemory(m_TmpBool, _pFileMem, len(RwBool))
            fwrite(m_TmpBool, len(RwBool), 1, _pFile)
            _pFileMem += len(RwBool)

            if m_TmpBool:
                fwrite(_pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, _pFile)
                _pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

                fwrite(_pFileMem, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum, 1, _pFile)
                _pFileMem += len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum

            LenCopy = (len(D3DXMATRIX) * 2) + len(RwReal) + len(RwUInt8)
            fwrite(_pFileMem, LenCopy, 1, _pFile)
            _pFileMem += LenCopy

    return _pFileMem

def Save_Heightfield(self, _pFileMem, _pFile) -> "BYTE":
    LenHeightfieldFileSize = (len(RwV3d) * dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum)

    fwrite(_pFileMem, LenHeightfieldFileSize, 1, _pFile)
    _pFileMem += LenHeightfieldFileSize

    return _pFileMem

def Save_Heightfield(self, _pFileMemSrc, _pFileMemDst, _pFile) -> "VOID":
    NumVert = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum
    RwV3d PosDst, PosSrc
    pBufVert = NTL_NEW RwV3d [NumVert]

    for i in range(0, NumVert):
        CopyMemory(PosSrc, _pFileMemSrc, len(RwV3d))
        CopyMemory(PosDst, _pFileMemDst, len(RwV3d))
        _pFileMemSrc += len(RwV3d)
        _pFileMemDst += len(RwV3d)

        PosDst.y = PosSrc.y
        CopyMemory(pBufVert[i], PosDst, len(RwV3d))

    fwrite(pBufVert, len(RwV3d) * NumVert, 1, _pFile)

    NTL_ARRAY_DELETE(pBufVert)

def Save_Diffuse(self, _pFileMem, _pFile) -> "BYTE":
    NumVert = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum

    fwrite(_pFileMem, len(RwRGBA) * NumVert, 1, _pFile)

    return (_pFileMem + (len(RwRGBA) * NumVert))

def Save_Doodads_Num_PEC(self, _pFileMem, _pFile) -> "VOID":
    NumPECollision = 0

    # the number of doodads
    CopyMemory(m_TmpRwInt32, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)

    for i in range(0, m_TmpRwInt32):
        StrName = [None] * 128  # was RwChar[128]
        PosScaling: "RwV3d" = None
        PosRotation: "RwV3d" = None
        PosTranslation: "RwV3d" = None

        CopyMemory(StrName, _pFileMem, (len(RwChar) * 128)); _pFileMem += (len(RwChar) * 128)
        CopyMemory(PosScaling, _pFileMem, len(RwV3d)); _pFileMem += len(RwV3d)
        CopyMemory(PosRotation, _pFileMem, len(RwV3d)); _pFileMem += len(RwV3d)
        CopyMemory(PosTranslation, _pFileMem, len(RwV3d)); _pFileMem += len(RwV3d)

        uiObjectType: "RwUInt32" = None
        CopyMemory(uiObjectType, _pFileMem, len(RwUInt32))
        _pFileMem += len(RwUInt32)

        if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
            # Object Propperty Range
            iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
            (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
            len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
            (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + + (len(RwInt32) * 5)

            _pFileMem += iPropertyRange

        _pFileMem += (len(RwUInt32))  # trigger obj serial id
        # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
        _pFileMem += (len(RwUInt32))  # object serial id
        # #endif
        _pFileMem += (len(DWORD))  # Obj. name index
        _pFileMem += (len(RwReal))  # visibility distance
        _pFileMem += (len(RwBool))  # enable trigger
        _pFileMem += (len(RwBool))  # enable selection
        _pFileMem += (len(RwBool))  # enable alterable
        _pFileMem += (len(RwBool))  # enable portal

        FlgEnablePECollision: "RwBool" = None
        CopyMemory(FlgEnablePECollision, _pFileMem, len(RwBool)); _pFileMem += len(RwBool)  # enable path engine collision

        _pFileMem += (len(RwBool))  # enable shadowprop

        if FlgEnablePECollision:
            NumPECollision += 1

        # PS Map Size
        PSAtomicCnt = 0
        CopyMemory(PSAtomicCnt, _pFileMem, len(RwInt32))
        _pFileMem += len(RwInt32)

        for j in range(0, PSAtomicCnt):
            # Map name
            _pFileMem += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

            # Frustum view window extent
            _pFileMem += (len(RwReal))

            # Light matrices
            _pFileMem += (len(RwMatrix))

            # Map size
            Size = 0
            CopyMemory(Size, _pFileMem, len(RwInt32))
            _pFileMem += (len(RwInt32))

            # Map
            _pFileMem += (len(DWORD) * Size * Size)

        # milepost
        EnableFlg: "RwBool" = None
        CopyMemory(EnableFlg, _pFileMem, len(RwBool))
        _pFileMem += len(RwBool)

        if EnableFlg:
            _pFileMem += len(RwUInt32)

        # attach light object skip
        iLightObjectNum: "RwInt32" = None
        CopyMemory(iLightObjectNum, _pFileMem, len(RwInt32))
        _pFileMem += len(RwInt32)

        for j in range(0, iLightObjectNum):
            _pFileMem += len(RwChar) * MAX_ATTR_BONE_NAME

            _pFileMem += len(RpLightType)
            _pFileMem += len(RwBool)

            _pFileMem += len(RwV3d)

            _pFileMem += len(RwV3d)
            _pFileMem += len(RwRGBAReal)
            _pFileMem += len(RwReal)
            _pFileMem += len(RwReal)

            _pFileMem += len(RwBool)
            _pFileMem += len(RwBool)

    fwrite(NumPECollision, len(RwInt32), 1, _pFile)

def Save_Doodads_Num(self, _pPosSrcMem, _pPosDstMem, _pFile) -> "VOID":
    NumTriObjDst = 0
    NumNonTriObjSrc = 0
    NumResult: "RwInt32" = None

    # src
    CopyMemory(m_TmpRwInt32, _pPosSrcMem, len(RwInt32))
    _pPosSrcMem += len(RwInt32)

    for i in range(0, m_TmpRwInt32):
        _pPosSrcMem += (len(RwChar) * 128)  # Obj. Name
        _pPosSrcMem += (len(RwV3d) * 3)  # Scaling, Rotation, Translation

        uiObjectType: "RwUInt32" = None
        CopyMemory(uiObjectType, _pPosSrcMem, len(RwUInt32))
        _pPosSrcMem += len(RwUInt32)

        if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
            # Object Propperty Range
            iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
            (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
            len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
            (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

            _pPosSrcMem += iPropertyRange

        _pPosSrcMem += (len(RwUInt32))  # trigger obj serial id
        # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
        _pPosSrcMem += (len(RwUInt32))  # object serial id
        # #endif
        _pPosSrcMem += (len(DWORD))  # Obj. name index
        _pPosSrcMem += (len(RwReal))  # visibility distance

        FlgEnableTrigger: "RwBool" = None
        CopyMemory(FlgEnableTrigger, _pPosSrcMem, len(RwBool))
        _pPosSrcMem += (len(RwBool))  # enable trigger

        _pPosSrcMem += (len(RwBool))  # enable selection
        _pPosSrcMem += (len(RwBool))  # enable alterable
        _pPosSrcMem += (len(RwBool))  # enable portal
        _pPosSrcMem += (len(RwBool))  # enable path engine collision
        _pPosSrcMem += (len(RwBool))  # enable shadowprop

        if not FlgEnableTrigger:
            NumNonTriObjSrc += 1

        # PS Map Size
        PSAtomicCnt = 0
        CopyMemory(PSAtomicCnt, _pPosSrcMem, len(RwInt32))
        _pPosSrcMem += len(RwInt32)

        for j in range(0, PSAtomicCnt):
            # Map name
            _pPosSrcMem += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

            # Frustum view window extent
            _pPosSrcMem += (len(RwReal))

            # Light matrices
            _pPosSrcMem += (len(RwMatrix))

            # Map size
            Size = 0
            CopyMemory(Size, _pPosSrcMem, len(RwInt32))
            _pPosSrcMem += (len(RwInt32))

            # Map
            _pPosSrcMem += (len(DWORD) * Size * Size)

        # milepost
        EnableFlg: "RwBool" = None
        CopyMemory(EnableFlg, _pPosSrcMem, len(RwBool))
        _pPosSrcMem += len(RwBool)

        if EnableFlg:
            _pPosSrcMem += len(RwUInt32)

        # attach light object skip
        iLightObjectNum: "RwInt32" = None
        CopyMemory(iLightObjectNum, _pPosSrcMem, len(RwInt32))
        _pPosSrcMem += len(RwInt32)

        for j in range(0, iLightObjectNum):
            _pPosSrcMem += len(RwChar) * MAX_ATTR_BONE_NAME

            _pPosSrcMem += len(RpLightType)
            _pPosSrcMem += len(RwBool)

            _pPosSrcMem += len(RwV3d)

            _pPosSrcMem += len(RwV3d)
            _pPosSrcMem += len(RwRGBAReal)
            _pPosSrcMem += len(RwReal)
            _pPosSrcMem += len(RwReal)

            _pPosSrcMem += len(RwBool)
            _pPosSrcMem += len(RwBool)

    # dst.
    CopyMemory(m_TmpRwInt32, _pPosDstMem, len(RwInt32))
    _pPosDstMem += len(RwInt32)

    for i in range(0, m_TmpRwInt32):
        _pPosDstMem += (len(RwChar) * 128)  # Obj. Name
        _pPosDstMem += (len(RwV3d) * 3)  # Scaling, Rotation, Translation

        uiObjectType: "RwUInt32" = None
        CopyMemory(uiObjectType, _pPosDstMem, len(RwUInt32))
        _pPosDstMem += len(RwUInt32)

        if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
            # Object Propperty Range
            iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
            (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
            len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
            (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

            _pPosDstMem += iPropertyRange

        _pPosDstMem += (len(RwUInt32))  # trigger obj serial id
        # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
        _pPosDstMem += (len(RwUInt32))  # object serial id
        # #endif
        _pPosDstMem += (len(DWORD))  # Obj. name index
        _pPosDstMem += (len(RwReal))  # visibility distance

        FlgEnableTrigger: "RwBool" = None
        CopyMemory(FlgEnableTrigger, _pPosDstMem, len(RwBool))
        _pPosDstMem += (len(RwBool))  # enable trigger

        _pPosDstMem += (len(RwBool))  # enable selection
        _pPosDstMem += (len(RwBool))  # enable alterable
        _pPosDstMem += (len(RwBool))  # enable portal
        _pPosDstMem += (len(RwBool))  # enable path engine collision
        _pPosDstMem += (len(RwBool))  # enable shadowprop

        if FlgEnableTrigger:
            NumTriObjDst += 1

        # PS Map Size
        PSAtomicCnt = 0
        CopyMemory(PSAtomicCnt, _pPosDstMem, len(RwInt32))
        _pPosDstMem += len(RwInt32)

        for j in range(0, PSAtomicCnt):
            # Map name
            _pPosDstMem += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

            # Frustum view window extent
            _pPosDstMem += (len(RwReal))

            # Light matrices
            _pPosDstMem += (len(RwMatrix))

            # Map size
            Size = 0
            CopyMemory(Size, _pPosDstMem, len(RwInt32))
            _pPosDstMem += (len(RwInt32))

            # Map
            _pPosDstMem += (len(DWORD) * Size * Size)

        # milepost
        EnableFlg: "RwBool" = None
        CopyMemory(EnableFlg, _pPosDstMem, len(RwBool))
        _pPosDstMem += len(RwBool)

        if EnableFlg:
            _pPosDstMem += len(RwUInt32)

        # attach light object skip
        iLightObjectNum: "RwInt32" = None
        CopyMemory(iLightObjectNum, _pPosDstMem, len(RwInt32))
        _pPosDstMem += len(RwInt32)

        for j in range(0, iLightObjectNum):
            _pPosDstMem += len(RwChar) * MAX_ATTR_BONE_NAME

            _pPosDstMem += len(RpLightType)
            _pPosDstMem += len(RwBool)

            _pPosDstMem += len(RwV3d)

            _pPosDstMem += len(RwV3d)
            _pPosDstMem += len(RwRGBAReal)
            _pPosDstMem += len(RwReal)
            _pPosDstMem += len(RwReal)

            _pPosDstMem += len(RwBool)
            _pPosDstMem += len(RwBool)

    NumResult = NumTriObjDst + NumNonTriObjSrc
    fwrite(NumResult, len(RwInt32), 1, _pFile)

def Save_Doodads_PEC(self, _pFileMem, _pFile) -> "VOID":
    # the number of doodads
    CopyMemory(m_TmpRwInt32, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)

    for i in range(0, m_TmpRwInt32):
        StrName = [None] * 128  # was RwChar[128]
        PosScaling: "RwV3d" = None
        PosRotation: "RwV3d" = None
        PosTranslation: "RwV3d" = None

        CopyMemory(StrName, _pFileMem, (len(RwChar) * 128)); _pFileMem += (len(RwChar) * 128)
        CopyMemory(PosScaling, _pFileMem, len(RwV3d)); _pFileMem += len(RwV3d)
        CopyMemory(PosRotation, _pFileMem, len(RwV3d)); _pFileMem += len(RwV3d)
        CopyMemory(PosTranslation, _pFileMem, len(RwV3d)); _pFileMem += len(RwV3d)

        uiObjectType: "RwUInt32" = None
        CopyMemory(uiObjectType, _pFileMem, len(RwUInt32))
        _pFileMem += len(RwUInt32)

        if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
            # Object Propperty Range
            iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
            (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
            len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
            (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

            _pFileMem += iPropertyRange

        _pFileMem += (len(RwUInt32))  # trigger obj serial id
        # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
        _pFileMem += (len(RwUInt32))  # object serial id
        # #endif
        _pFileMem += (len(DWORD))  # Obj. name index
        _pFileMem += (len(RwReal))  # visibility distance
        _pFileMem += (len(RwBool))  # enable trigger
        _pFileMem += (len(RwBool))  # enable selection
        _pFileMem += (len(RwBool))  # enable alterable
        _pFileMem += (len(RwBool))  # enable portal

        FlgEnablePECollision: "RwBool" = None
        CopyMemory(FlgEnablePECollision, _pFileMem, len(RwBool)); _pFileMem += len(RwBool)  # enable path engine collision

        _pFileMem += (len(RwBool))  # enable shadowprop

        if FlgEnablePECollision:
            fwrite(StrName, (len(RwChar) * 128), 1, _pFile)
            fwrite(PosScaling, len(RwV3d), 1, _pFile)
            fwrite(PosRotation, len(RwV3d), 1, _pFile)
            fwrite(PosTranslation, len(RwV3d), 1, _pFile)

        # PS Map Size
        PSAtomicCnt = 0
        CopyMemory(PSAtomicCnt, _pFileMem, len(RwInt32))
        _pFileMem += len(RwInt32)

        for j in range(0, PSAtomicCnt):
            # Map name
            _pFileMem += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

            # Frustum view window extent
            _pFileMem += (len(RwReal))

            # Light matrices
            _pFileMem += (len(RwMatrix))

            # Map size
            Size = 0
            CopyMemory(Size, _pFileMem, len(RwInt32))
            _pFileMem += (len(RwInt32))

            # Map
            _pFileMem += (len(DWORD) * Size * Size)

        # milepost
        EnableFlg: "RwBool" = None
        CopyMemory(EnableFlg, _pFileMem, len(RwBool))
        _pFileMem += len(RwBool)

        if EnableFlg:
            _pFileMem += len(RwUInt32)

        # attach light object skip
        iLightObjectNum: "RwInt32" = None
        CopyMemory(iLightObjectNum, _pFileMem, len(RwInt32))
        _pFileMem += len(RwInt32)

        for j in range(0, iLightObjectNum):
            _pFileMem += len(RwChar) * MAX_ATTR_BONE_NAME

            _pFileMem += len(RpLightType)
            _pFileMem += len(RwBool)

            _pFileMem += len(RwV3d)

            _pFileMem += len(RwV3d)
            _pFileMem += len(RwRGBAReal)
            _pFileMem += len(RwReal)
            _pFileMem += len(RwReal)

            _pFileMem += len(RwBool)
            _pFileMem += len(RwBool)

def Save_Doodads_NonTrigger(self, _pFileMem, _pFile, IdxSrcField=-1*/, IdxDstField=-1*/, pFieldMgr=None*/) -> "VOID":
    StrName = [None] * 128  # was RwChar[128]
    PosScaling: "RwV3d" = None
    PosRotation: "RwV3d" = None
    PosTranslation: "RwV3d" = None
    # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
    ValObjectID: "RwUInt32" = None
    # #endif
    ValTriggerObjID: "RwUInt32" = None
    LenVisibility: "RwReal" = None
    FlgEnableTrigger: "RwBool" = None
    FlgEnableSelection: "RwBool" = None
    FlgEnableAlterable: "RwBool" = None
    FlgEnablePortal: "RwBool" = None
    FlgEnablePECollision: "RwBool" = None
    FlgEnableShadowProp: "RwBool" = None
    EnableFlg: "RwBool" = None
    RwV3d PosSrcLocal, PosDstWorld
    ObjNameIdx: "DWORD" = None

    # Object Propperty Range
    iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
    (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
    len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
    (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

    uiObjectType: "RwUInt32" = None
    pbyObjectProperty = NTL_NEW BYTE [iPropertyRange]

    # the number of doodads
    CopyMemory(m_TmpRwInt32, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)

    for i in range(0, m_TmpRwInt32):
        CopyMemory(StrName, _pFileMem, (len(RwChar) * 128)); _pFileMem += (len(RwChar) * 128)
        CopyMemory(PosScaling, _pFileMem, len(RwV3d)); _pFileMem += len(RwV3d)
        CopyMemory(PosRotation, _pFileMem, len(RwV3d)); _pFileMem += len(RwV3d)
        CopyMemory(PosTranslation, _pFileMem, len(RwV3d)); _pFileMem += len(RwV3d)

        CopyMemory(uiObjectType, _pFileMem, len(RwUInt32)); _pFileMem += len(RwUInt32)
        if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
            # Object Propperty Range
            CopyMemory(pbyObjectProperty, _pFileMem, iPropertyRange); _pFileMem += iPropertyRange

        CopyMemory(ValTriggerObjID, _pFileMem, len(RwUInt32)); _pFileMem += len(RwUInt32)
        # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
        CopyMemory(ValObjectID, _pFileMem, len(RwUInt32)); _pFileMem += len(RwUInt32)
        # #endif
        CopyMemory(ObjNameIdx, _pFileMem, len(DWORD)); _pFileMem += len(DWORD)
        CopyMemory(LenVisibility, _pFileMem, len(RwReal)); _pFileMem += len(RwReal)
        CopyMemory(FlgEnableTrigger, _pFileMem, len(RwBool)); _pFileMem += len(RwBool)
        CopyMemory(FlgEnableSelection, _pFileMem, len(RwBool)); _pFileMem += len(RwBool)
        CopyMemory(FlgEnableAlterable, _pFileMem, len(RwBool)); _pFileMem += len(RwBool)
        CopyMemory(FlgEnablePortal, _pFileMem, len(RwBool)); _pFileMem += len(RwBool)
        CopyMemory(FlgEnablePECollision, _pFileMem, len(RwBool)); _pFileMem += len(RwBool)
        CopyMemory(FlgEnableShadowProp, _pFileMem, len(RwBool)); _pFileMem += len(RwBool)

        if not FlgEnableTrigger:
            fwrite(StrName, (len(RwChar) * 128), 1, _pFile)
            fwrite(PosScaling, len(RwV3d), 1, _pFile)
            fwrite(PosRotation, len(RwV3d), 1, _pFile)

            # relative coordinates
            if pFieldMgr:
                pFields = CNtlWorldField(pFieldMgr.GetFields())
                PosSrc = pFields[IdxSrcField].GetSPos()
                PosDst = pFields[IdxDstField].GetSPos()

                PosSrcLocal.x = PosTranslation.x - PosSrc.x
                PosSrcLocal.y = PosTranslation.y
                PosSrcLocal.z = PosTranslation.z - PosSrc.z
                PosSrcLocal.x = fabs(PosSrcLocal.x)
                PosSrcLocal.z = fabs(PosSrcLocal.z)

                PosDstWorld.x = PosSrcLocal.x + PosDst.x
                PosDstWorld.z = PosSrcLocal.z + PosDst.z
                PosDstWorld.y = PosTranslation.y

                CopyMemory(PosTranslation, PosDstWorld, len(RwV3d))

            fwrite(PosTranslation, len(RwV3d), 1, _pFile)

            fwrite(uiObjectType, len(RwUInt32), 1, _pFile)
            if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                fwrite(pbyObjectProperty, iPropertyRange, 1, _pFile)

            fwrite(ValTriggerObjID, len(RwUInt32), 1, _pFile)

            # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
            ValObjectID = dGET_WORLD_PARAM().WorldObjectSerialID
            dGET_WORLD_PARAM += 1().WorldObjectSerialID
            fwrite(ValObjectID, len(RwUInt32), 1, _pFile)
            # #endif

            fwrite(ObjNameIdx, len(DWORD), 1, _pFile)
            fwrite(LenVisibility, len(RwReal), 1, _pFile)
            fwrite(FlgEnableTrigger, len(RwBool), 1, _pFile)
            fwrite(FlgEnableSelection, len(RwBool), 1, _pFile)
            fwrite(FlgEnableAlterable, len(RwBool), 1, _pFile)
            fwrite(FlgEnablePortal, len(RwBool), 1, _pFile)
            fwrite(FlgEnablePECollision, len(RwBool), 1, _pFile)
            fwrite(FlgEnableShadowProp, len(RwBool), 1, _pFile)

            # object PS map
            PSAtomicCnt = 0
            CopyMemory(PSAtomicCnt, _pFileMem, len(RwInt32))

            .fwrite(PSAtomicCnt, len(RwInt32), 1, _pFile)
            _pFileMem += len(RwInt32)

            for j in range(0, PSAtomicCnt):
                # Map name
                fwrite(_pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, _pFile)
                _pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

                # Frustum view window extent
                fwrite(_pFileMem, len(RwReal), 1, _pFile)
                _pFileMem += len(RwReal)

                # Light matrices
                fwrite(_pFileMem, len(RwMatrix), 1, _pFile)
                _pFileMem += (len(RwMatrix))

                # Map size
                Size = 0
                CopyMemory(Size, _pFileMem, len(RwInt32))
                fwrite(Size, len(RwInt32), 1, _pFile)
                _pFileMem += (len(RwInt32))

                # Map
                fwrite(_pFileMem, len(DWORD) * Size * Size, 1, _pFile)
                _pFileMem += (len(DWORD) * Size * Size)

            # milepost
            CopyMemory(EnableFlg, _pFileMem, len(RwBool))
            fwrite(EnableFlg, len(RwBool), 1, _pFile)
            _pFileMem += (len(RwBool))

            if EnableFlg:
                fwrite(_pFileMem, len(RwUInt32), 1, _pFile)
                _pFileMem += (len(RwUInt32))

            # attach light object skip
            iLightObjectNum: "RwInt32" = None
            CopyMemory(iLightObjectNum, _pFileMem, len(RwInt32))
            _pFileMem += len(RwInt32)
            fwrite(iLightObjectNum, len(RwInt32), 1, _pFile)

            for j in range(0, iLightObjectNum):
                fwrite(_pFileMem, len(RwChar) * MAX_ATTR_BONE_NAME, 1, _pFile)
                _pFileMem += len(RwChar) * MAX_ATTR_BONE_NAME

                fwrite(_pFileMem, len(RpLightType), 1, _pFile)
                _pFileMem += len(RpLightType)
                fwrite(_pFileMem, len(RwBool), 1, _pFile)
                _pFileMem += len(RwBool)

                fwrite(_pFileMem, len(RwV3d), 1, _pFile)
                _pFileMem += len(RwV3d)

                fwrite(_pFileMem, len(RwV3d), 1, _pFile)
                _pFileMem += len(RwV3d)
                fwrite(_pFileMem, len(RwRGBAReal), 1, _pFile)
                _pFileMem += len(RwRGBAReal)
                fwrite(_pFileMem, len(RwReal), 1, _pFile)
                _pFileMem += len(RwReal)
                fwrite(_pFileMem, len(RwReal), 1, _pFile)
                _pFileMem += len(RwReal)

                fwrite(_pFileMem, len(RwBool), 1, _pFile)
                _pFileMem += len(RwBool)
                fwrite(_pFileMem, len(RwBool), 1, _pFile)
                _pFileMem += len(RwBool)
        else:
            # PS Map Size
            PSAtomicCnt = 0
            CopyMemory(PSAtomicCnt, _pFileMem, len(RwInt32))
            _pFileMem += len(RwInt32)

            for j in range(0, PSAtomicCnt):
                # Map name
                _pFileMem += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

                # Frustum view window extent
                _pFileMem += (len(RwReal))

                # Light matrices
                _pFileMem += (len(RwMatrix))

                # Map size
                Size = 0
                CopyMemory(Size, _pFileMem, len(RwInt32))
                _pFileMem += (len(RwInt32))

                # Map
                _pFileMem += (len(DWORD) * Size * Size)

            # milepost
            CopyMemory(EnableFlg, _pFileMem, len(RwBool))
            _pFileMem += len(RwBool)

            if EnableFlg:
                _pFileMem += len(RwUInt32)

            # attach light object skip
            iLightObjectNum: "RwInt32" = None
            CopyMemory(iLightObjectNum, _pFileMem, len(RwInt32))
            _pFileMem += len(RwInt32)

            for j in range(0, iLightObjectNum):
                _pFileMem += len(RwChar) * MAX_ATTR_BONE_NAME

                _pFileMem += len(RpLightType)
                _pFileMem += len(RwBool)

                _pFileMem += len(RwV3d)

                _pFileMem += len(RwV3d)
                _pFileMem += len(RwRGBAReal)
                _pFileMem += len(RwReal)
                _pFileMem += len(RwReal)

                _pFileMem += len(RwBool)
                _pFileMem += len(RwBool)

    NTL_ARRAY_DELETE(pbyObjectProperty)

def Save_Doodads_Trigger(self, _pFileMem, _pFile, IdxSrcField=-1*/, IdxDstField=-1*/, pFieldMgr=None*/) -> "VOID":
    StrName = [None] * 128  # was RwChar[128]
    PosScaling: "RwV3d" = None
    PosRotation: "RwV3d" = None
    PosTranslation: "RwV3d" = None
    # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
    ValObjectID: "RwUInt32" = None
    # #endif
    ValTriggerObjID: "RwUInt32" = None
    LenVisibility: "RwReal" = None
    FlgEnableTrigger: "RwBool" = None
    FlgEnableSelection: "RwBool" = None
    FlgEnableAlterable: "RwBool" = None
    FlgEnablePortal: "RwBool" = None
    FlgEnablePECollision: "RwBool" = None
    FlgEnableShadowProp: "RwBool" = None
    EnableFlg: "RwBool" = None
    #	RwV3d		PosSrcLocal, PosDstWorld;
    ObjNameIdx: "DWORD" = None

    # Object Propperty Range
    iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
    (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
    len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
    (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

    uiObjectType: "RwUInt32" = None
    pbyObjectProperty = NTL_NEW BYTE [iPropertyRange]

    # the number of doodads
    CopyMemory(m_TmpRwInt32, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)

    for i in range(0, m_TmpRwInt32):
        CopyMemory(StrName, _pFileMem, (len(RwChar) * 128)); _pFileMem += (len(RwChar) * 128)
        CopyMemory(PosScaling, _pFileMem, len(RwV3d)); _pFileMem += len(RwV3d)
        CopyMemory(PosRotation, _pFileMem, len(RwV3d)); _pFileMem += len(RwV3d)
        CopyMemory(PosTranslation, _pFileMem, len(RwV3d)); _pFileMem += len(RwV3d)

        CopyMemory(uiObjectType, _pFileMem, len(RwUInt32)); _pFileMem += len(RwUInt32)
        if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
            # Object Propperty Range
            CopyMemory(pbyObjectProperty, _pFileMem, iPropertyRange); _pFileMem += iPropertyRange

        CopyMemory(ValTriggerObjID, _pFileMem, len(RwUInt32)); _pFileMem += len(RwUInt32)
        # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
        CopyMemory(ValObjectID, _pFileMem, len(RwUInt32)); _pFileMem += len(RwUInt32)
        # #endif
        CopyMemory(ObjNameIdx, _pFileMem, len(DWORD)); _pFileMem += len(DWORD)
        CopyMemory(LenVisibility, _pFileMem, len(RwReal)); _pFileMem += len(RwReal)
        CopyMemory(FlgEnableTrigger, _pFileMem, len(RwBool)); _pFileMem += len(RwBool)
        CopyMemory(FlgEnableSelection, _pFileMem, len(RwBool)); _pFileMem += len(RwBool)
        CopyMemory(FlgEnableAlterable, _pFileMem, len(RwBool)); _pFileMem += len(RwBool)
        CopyMemory(FlgEnablePortal, _pFileMem, len(RwBool)); _pFileMem += len(RwBool)
        CopyMemory(FlgEnablePECollision, _pFileMem, len(RwBool)); _pFileMem += len(RwBool)
        CopyMemory(FlgEnableShadowProp, _pFileMem, len(RwBool)); _pFileMem += len(RwBool)

        if FlgEnableTrigger:
            fwrite(StrName, (len(RwChar) * 128), 1, _pFile)
            fwrite(PosScaling, len(RwV3d), 1, _pFile)
            fwrite(PosRotation, len(RwV3d), 1, _pFile)

            # relative coordinates : Dest 저장일 경우는 Position이 이동 되면 안된다.
            # 			if(pFieldMgr)
            # 			{
            # 				CNtlWorldField*	pFields	= const_cast<CNtlWorldField*>(pFieldMgr->GetFields());
            # 				RwV3d PosSrc = pFields[IdxSrcField].GetSPos();
            # 				RwV3d PosDst = pFields[IdxDstField].GetSPos();
            #
            # 				PosSrcLocal.x = PosTranslation.x - PosSrc.x;
            # 				PosSrcLocal.y = PosTranslation.y;
            # 				PosSrcLocal.z = PosTranslation.z - PosSrc.z;
            # 				PosSrcLocal.x = fabs(PosSrcLocal.x);
            # 				PosSrcLocal.z = fabs(PosSrcLocal.z);
            #
            # 				PosDstWorld.x = PosSrcLocal.x + PosDst.x;
            # 				PosDstWorld.z = PosSrcLocal.z + PosDst.z;
            # 				PosDstWorld.y = PosTranslation.y;
            #
            # 				CopyMemory(&PosTranslation, &PosDstWorld, sizeof(RwV3d));
            # 			}

            fwrite(PosTranslation, len(RwV3d), 1, _pFile)

            fwrite(uiObjectType, len(RwUInt32), 1, _pFile)
            if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                fwrite(pbyObjectProperty, iPropertyRange, 1, _pFile)

            fwrite(ValTriggerObjID, len(RwUInt32), 1, _pFile)

            # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
            ValObjectID = dGET_WORLD_PARAM().WorldObjectSerialID
            dGET_WORLD_PARAM += 1().WorldObjectSerialID
            fwrite(ValObjectID, len(RwUInt32), 1, _pFile)
            # #endif

            fwrite(ObjNameIdx, len(DWORD), 1, _pFile)
            fwrite(LenVisibility, len(RwReal), 1, _pFile)
            fwrite(FlgEnableTrigger, len(RwBool), 1, _pFile)
            fwrite(FlgEnableSelection, len(RwBool), 1, _pFile)
            fwrite(FlgEnableAlterable, len(RwBool), 1, _pFile)
            fwrite(FlgEnablePortal, len(RwBool), 1, _pFile)
            fwrite(FlgEnablePECollision, len(RwBool), 1, _pFile)
            fwrite(FlgEnableShadowProp, len(RwBool), 1, _pFile)

            # object PS map
            PSAtomicCnt = 0
            CopyMemory(PSAtomicCnt, _pFileMem, len(RwInt32))

            .fwrite(PSAtomicCnt, len(RwInt32), 1, _pFile)
            _pFileMem += len(RwInt32)

            for j in range(0, PSAtomicCnt):
                # Map name
                fwrite(_pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, _pFile)
                _pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

                # Frustum view window extent
                fwrite(_pFileMem, len(RwReal), 1, _pFile)
                _pFileMem += len(RwReal)

                # Light matrices
                fwrite(_pFileMem, len(RwMatrix), 1, _pFile)
                _pFileMem += (len(RwMatrix))

                # Map size
                Size = 0
                CopyMemory(Size, _pFileMem, len(RwInt32))
                fwrite(Size, len(RwInt32), 1, _pFile)
                _pFileMem += (len(RwInt32))

                # Map
                fwrite(_pFileMem, len(DWORD) * Size * Size, 1, _pFile)
                _pFileMem += (len(DWORD) * Size * Size)

            # milepost
            CopyMemory(EnableFlg, _pFileMem, len(RwBool))
            fwrite(EnableFlg, len(RwBool), 1, _pFile)
            _pFileMem += (len(RwBool))

            if EnableFlg:
                fwrite(_pFileMem, len(RwUInt32), 1, _pFile)
                _pFileMem += (len(RwUInt32))

            # attach light object skip
            iLightObjectNum: "RwInt32" = None
            CopyMemory(iLightObjectNum, _pFileMem, len(RwInt32))
            _pFileMem += len(RwInt32)
            fwrite(iLightObjectNum, len(RwInt32), 1, _pFile)

            for j in range(0, iLightObjectNum):
                fwrite(_pFileMem, len(RwChar) * MAX_ATTR_BONE_NAME, 1, _pFile)
                _pFileMem += len(RwChar) * MAX_ATTR_BONE_NAME

                fwrite(_pFileMem, len(RpLightType), 1, _pFile)
                _pFileMem += len(RpLightType)
                fwrite(_pFileMem, len(RwBool), 1, _pFile)
                _pFileMem += len(RwBool)

                fwrite(_pFileMem, len(RwV3d), 1, _pFile)
                _pFileMem += len(RwV3d)

                fwrite(_pFileMem, len(RwV3d), 1, _pFile)
                _pFileMem += len(RwV3d)
                fwrite(_pFileMem, len(RwRGBAReal), 1, _pFile)
                _pFileMem += len(RwRGBAReal)
                fwrite(_pFileMem, len(RwReal), 1, _pFile)
                _pFileMem += len(RwReal)
                fwrite(_pFileMem, len(RwReal), 1, _pFile)
                _pFileMem += len(RwReal)

                fwrite(_pFileMem, len(RwBool), 1, _pFile)
                _pFileMem += len(RwBool)
                fwrite(_pFileMem, len(RwBool), 1, _pFile)
                _pFileMem += len(RwBool)
        else:
            # PS Map Size
            PSAtomicCnt = 0
            CopyMemory(PSAtomicCnt, _pFileMem, len(RwInt32))
            _pFileMem += len(RwInt32)

            for j in range(0, PSAtomicCnt):
                # Map name
                _pFileMem += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

                # Frustum view window extent
                _pFileMem += (len(RwReal))

                # Light matrices
                _pFileMem += (len(RwMatrix))

                # Map size
                Size = 0
                CopyMemory(Size, _pFileMem, len(RwInt32))
                _pFileMem += (len(RwInt32))

                # Map
                _pFileMem += (len(DWORD) * Size * Size)

            # milepost
            CopyMemory(EnableFlg, _pFileMem, len(RwBool))
            _pFileMem += len(RwBool)

            if EnableFlg:
                _pFileMem += len(RwUInt32)

            # attach light object skip
            iLightObjectNum: "RwInt32" = None
            CopyMemory(iLightObjectNum, _pFileMem, len(RwInt32))
            _pFileMem += len(RwInt32)

            for j in range(0, iLightObjectNum):
                _pFileMem += len(RwChar) * MAX_ATTR_BONE_NAME

                _pFileMem += len(RpLightType)
                _pFileMem += len(RwBool)

                _pFileMem += len(RwV3d)

                _pFileMem += len(RwV3d)
                _pFileMem += len(RwRGBAReal)
                _pFileMem += len(RwReal)
                _pFileMem += len(RwReal)

                _pFileMem += len(RwBool)
                _pFileMem += len(RwBool)

    NTL_ARRAY_DELETE(pbyObjectProperty)

def Save_Doodads_VisibilityDist(self, _pFileMem, _pFile, VisibilityDist, Min, Max) -> "BYTE":
    # the number of doodads
    CopyMemory(m_TmpRwInt32, _pFileMem, len(RwInt32))
    .fwrite(m_TmpRwInt32, len(RwInt32), 1, _pFile)
    _pFileMem += len(RwInt32)

    for i in range(0, m_TmpRwInt32):
        # Obj. name
        .fwrite(_pFileMem, len(RwChar) * 128, 1, _pFile)
        _pFileMem += len(RwChar) * 128

        # Scaling, Rotation, Translation
        .fwrite(_pFileMem, len(RwV3d) * 3, 1, _pFile)
        _pFileMem += len(RwV3d) * 3

        uiObjectType: "RwUInt32" = None
        CopyMemory(uiObjectType, _pFileMem, len(RwUInt32))
        .fwrite(uiObjectType, len(RwUInt32), 1, _pFile)
        _pFileMem += len(RwUInt32)

        if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
            # Object Propperty Range
            iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
            (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
            len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
            (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

            .fwrite(_pFileMem, iPropertyRange, 1, _pFile)
            _pFileMem += iPropertyRange

        # trigger obj serial id
        .fwrite(_pFileMem, len(RwUInt32), 1, _pFile)
        _pFileMem += len(RwUInt32)

        # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
        # object serial id
        .fwrite(_pFileMem, len(RwUInt32), 1, _pFile)
        _pFileMem += len(RwUInt32)
        # #endif

        # trigger obj object name index
        .fwrite(_pFileMem, len(DWORD), 1, _pFile)
        _pFileMem += len(DWORD)

        # visibility distance
        CLAMP(VisibilityDist, 70, 600)
        CLAMP(Min, 70, 600)
        CLAMP(Max, 70, 600)

        CurDist: "RwReal" = None
        CopyMemory(CurDist, _pFileMem, len(RwReal))
        if CurDist > Min and CurDist < Max:
            .fwrite(VisibilityDist, len(RwReal), 1, _pFile)
        else:
            .fwrite(CurDist, len(RwReal), 1, _pFile)
        _pFileMem += len(RwReal)

        # enable trigger
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # enable selection
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # enable alterable
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # enable portal
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # enable path engine collision
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # enable ShadowProp
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # doodads psm
        PSAtomicCnt = 0
        CopyMemory(PSAtomicCnt, _pFileMem, len(RwInt32))

        .fwrite(PSAtomicCnt, len(RwInt32), 1, _pFile)
        _pFileMem += len(RwInt32)

        for j in range(0, PSAtomicCnt):
            # Map name
            fwrite(_pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, _pFile)
            _pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

            # Frustum view window extent
            fwrite(_pFileMem, len(RwReal), 1, _pFile)
            _pFileMem += len(RwReal)

            # Light matrices
            fwrite(_pFileMem, len(RwMatrix), 1, _pFile)
            _pFileMem += (len(RwMatrix))

            # Map size
            Size = 0
            CopyMemory(Size, _pFileMem, len(RwInt32))
            fwrite(Size, len(RwInt32), 1, _pFile)
            _pFileMem += (len(RwInt32))

            # Map
            fwrite(_pFileMem, len(DWORD) * Size * Size, 1, _pFile)
            _pFileMem += (len(DWORD) * Size * Size)

        # milepost
        EnableFlg: "RwBool" = None
        CopyMemory(EnableFlg, _pFileMem, len(RwBool))
        fwrite(EnableFlg, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        if EnableFlg:
            fwrite(_pFileMem, len(RwUInt32), 1, _pFile)
            _pFileMem += len(RwUInt32)

        # attach light object skip
        iLightObjectNum: "RwInt32" = None
        CopyMemory(iLightObjectNum, _pFileMem, len(RwInt32))
        _pFileMem += len(RwInt32)
        fwrite(iLightObjectNum, len(RwInt32), 1, _pFile)

        for j in range(0, iLightObjectNum):
            fwrite(_pFileMem, len(RwChar) * MAX_ATTR_BONE_NAME, 1, _pFile)
            _pFileMem += len(RwChar) * MAX_ATTR_BONE_NAME

            fwrite(_pFileMem, len(RpLightType), 1, _pFile)
            _pFileMem += len(RpLightType)
            fwrite(_pFileMem, len(RwBool), 1, _pFile)
            _pFileMem += len(RwBool)

            fwrite(_pFileMem, len(RwV3d), 1, _pFile)
            _pFileMem += len(RwV3d)

            fwrite(_pFileMem, len(RwV3d), 1, _pFile)
            _pFileMem += len(RwV3d)
            fwrite(_pFileMem, len(RwRGBAReal), 1, _pFile)
            _pFileMem += len(RwRGBAReal)
            fwrite(_pFileMem, len(RwReal), 1, _pFile)
            _pFileMem += len(RwReal)
            fwrite(_pFileMem, len(RwReal), 1, _pFile)
            _pFileMem += len(RwReal)

            fwrite(_pFileMem, len(RwBool), 1, _pFile)
            _pFileMem += len(RwBool)
            fwrite(_pFileMem, len(RwBool), 1, _pFile)
            _pFileMem += len(RwBool)

    return _pFileMem

def Save_Doodads_ProofsInvalidSectorLink(self, _pFileMem, _pFile, iFieldIdx, iSectorCnt) -> "BYTE":
    bboxSector: "RwBBox" = None
    bboxSector.inf.x = RwReal((iFieldIdx % dGET_WORLD_PARAM().WorldFieldNum) * dGET_WORLD_PARAM().WorldFieldSize) - dGET_WORLD_PARAM().WorldSizeHalf
    bboxSector.inf.z = RwReal((iFieldIdx / dGET_WORLD_PARAM().WorldFieldNum) * dGET_WORLD_PARAM().WorldFieldSize) - dGET_WORLD_PARAM().WorldSizeHalf

    if iSectorCnt & 1:
        bboxSector.inf.x += RwReal(dGET_WORLD_PARAM().WorldSectorSize)
    if iSectorCnt & 2:
        bboxSector.inf.z += RwReal(dGET_WORLD_PARAM().WorldSectorSize)

    bboxSector.sup.x = bboxSector.inf.x + RwReal(dGET_WORLD_PARAM().WorldSectorSize)
    bboxSector.sup.z = bboxSector.inf.z + RwReal(dGET_WORLD_PARAM().WorldSectorSize)

    # the number of doodads
    CopyMemory(m_TmpRwInt32, _pFileMem, len(RwInt32))
    .fwrite(m_TmpRwInt32, len(RwInt32), 1, _pFile)
    _pFileMem += len(RwInt32)

    for i in range(0, m_TmpRwInt32):
        # Obj. name
        acName = [None] * 128  # was RwChar[128]
        CopyMemory(acName, _pFileMem, len(RwChar) * 128)
        .fwrite(_pFileMem, len(RwChar) * 128, 1, _pFile)
        _pFileMem += len(RwChar) * 128

        # Scaling, Rotation, Translation
        .fwrite(_pFileMem, len(RwV3d), 1, _pFile)
        _pFileMem += len(RwV3d)

        .fwrite(_pFileMem, len(RwV3d), 1, _pFile)
        _pFileMem += len(RwV3d)

        vPos: "RwV3d" = None
        CopyMemory(vPos, _pFileMem, len(RwV3d))
        _pFileMem += len(RwV3d)

        if not (vPos.x >= bboxSector.inf.x and vPos.z >= bboxSector.inf.z and vPos.x < bboxSector.sup.x and vPos.z < bboxSector.sup.z):
            vPos.x = bboxSector.inf.x + (dGET_WORLD_PARAM().WorldSectorSize / 2)
            vPos.z = bboxSector.inf.z + (dGET_WORLD_PARAM().WorldSectorSize / 2)

            DBO_TRACE((False), "ProofsInvalidSectorLink : " << acName << "(" << vPos.x << "," << vPos.y << "," << vPos.z << ")")
        .fwrite(vPos, len(RwV3d), 1, _pFile)

        uiObjectType: "RwUInt32" = None
        CopyMemory(uiObjectType, _pFileMem, len(RwUInt32))
        .fwrite(uiObjectType, len(RwUInt32), 1, _pFile)
        _pFileMem += len(RwUInt32)

        if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
            # Object Propperty Range
            iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
            (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
            len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
            (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

            .fwrite(_pFileMem, iPropertyRange, 1, _pFile)
            _pFileMem += iPropertyRange

        # trigger obj serial id
        .fwrite(_pFileMem, len(RwUInt32), 1, _pFile)
        _pFileMem += len(RwUInt32)

        # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
        # object serial id
        .fwrite(_pFileMem, len(RwUInt32), 1, _pFile)
        _pFileMem += len(RwUInt32)
        # #endif

        # trigger obj object name index
        .fwrite(_pFileMem, len(DWORD), 1, _pFile)
        _pFileMem += len(DWORD)

        # visibility distance
        .fwrite(_pFileMem, len(RwReal), 1, _pFile)
        _pFileMem += len(RwReal)

        # enable trigger
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # enable selection
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # enable alterable
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # enable portal
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # enable path engine collision
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # enable ShadowProp
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # doodads psm
        PSAtomicCnt = 0
        CopyMemory(PSAtomicCnt, _pFileMem, len(RwInt32))

        .fwrite(PSAtomicCnt, len(RwInt32), 1, _pFile)
        _pFileMem += len(RwInt32)

        for j in range(0, PSAtomicCnt):
            # Map name
            fwrite(_pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, _pFile)
            _pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

            # Frustum view window extent
            fwrite(_pFileMem, len(RwReal), 1, _pFile)
            _pFileMem += len(RwReal)

            # Light matrices
            fwrite(_pFileMem, len(RwMatrix), 1, _pFile)
            _pFileMem += (len(RwMatrix))

            # Map size
            Size = 0
            CopyMemory(Size, _pFileMem, len(RwInt32))
            fwrite(Size, len(RwInt32), 1, _pFile)
            _pFileMem += (len(RwInt32))

            # Map
            fwrite(_pFileMem, len(DWORD) * Size * Size, 1, _pFile)
            _pFileMem += (len(DWORD) * Size * Size)

        # milepost
        EnableFlg: "RwBool" = None
        CopyMemory(EnableFlg, _pFileMem, len(RwBool))
        fwrite(EnableFlg, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        if EnableFlg:
            fwrite(_pFileMem, len(RwUInt32), 1, _pFile)
            _pFileMem += len(RwUInt32)

        # attach light object skip
        iLightObjectNum: "RwInt32" = None
        CopyMemory(iLightObjectNum, _pFileMem, len(RwInt32))
        _pFileMem += len(RwInt32)
        fwrite(iLightObjectNum, len(RwInt32), 1, _pFile)

        for j in range(0, iLightObjectNum):
            fwrite(_pFileMem, len(RwChar) * MAX_ATTR_BONE_NAME, 1, _pFile)
            _pFileMem += len(RwChar) * MAX_ATTR_BONE_NAME

            fwrite(_pFileMem, len(RpLightType), 1, _pFile)
            _pFileMem += len(RpLightType)
            fwrite(_pFileMem, len(RwBool), 1, _pFile)
            _pFileMem += len(RwBool)

            fwrite(_pFileMem, len(RwV3d), 1, _pFile)
            _pFileMem += len(RwV3d)

            fwrite(_pFileMem, len(RwV3d), 1, _pFile)
            _pFileMem += len(RwV3d)
            fwrite(_pFileMem, len(RwRGBAReal), 1, _pFile)
            _pFileMem += len(RwRGBAReal)
            fwrite(_pFileMem, len(RwReal), 1, _pFile)
            _pFileMem += len(RwReal)
            fwrite(_pFileMem, len(RwReal), 1, _pFile)
            _pFileMem += len(RwReal)

            fwrite(_pFileMem, len(RwBool), 1, _pFile)
            _pFileMem += len(RwBool)
            fwrite(_pFileMem, len(RwBool), 1, _pFile)
            _pFileMem += len(RwBool)

    return _pFileMem

def Save_Doodads(self, _pFileMem, _pFile) -> "BYTE":
    # 	RwInt32 SizMemBlock =	(sizeof(RwChar) * 128) +	// Obj. Name
    # 							(sizeof(RwV3d) * 3) +		// Scaling, Rotation, Translation
    # 							(sizeof(RwUInt32)) +		// trigger obj serial id
    # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
    # 							(sizeof(RwUInt32)) +		// object serial id
    # #endif
    # 							(sizeof(DWORD)) +			// trigger obj name index
    # 							(sizeof(RwReal)) +			// visibility distance
    # 							(sizeof(RwBool)) +			// enable trigger
    # 							(sizeof(RwBool)) +			// enable selection
    # 							(sizeof(RwBool)) +			// enable alterable
    # 							(sizeof(RwBool)) +			// enable portal
    # 							(sizeof(RwBool)) +			// enable path engine collision
    # 							(sizeof(RwBool));			// enable shadowprop

    # the number of doodads
    CopyMemory(m_TmpRwInt32, _pFileMem, len(RwInt32))
    .fwrite(m_TmpRwInt32, len(RwInt32), 1, _pFile)
    _pFileMem += len(RwInt32)

    for i in range(0, m_TmpRwInt32):
        # 		::fwrite(_pFileMem, SizMemBlock, 1, _pFile);
        # 		_pFileMem += SizMemBlock;

        # Obj. name
        .fwrite(_pFileMem, len(RwChar) * 128, 1, _pFile)
        _pFileMem += len(RwChar) * 128

        # Scaling, Rotation, Translation
        .fwrite(_pFileMem, len(RwV3d) * 3, 1, _pFile)
        _pFileMem += len(RwV3d) * 3

        uiObjectType: "RwUInt32" = None
        CopyMemory(uiObjectType, _pFileMem, len(RwUInt32))
        .fwrite(uiObjectType, len(RwUInt32), 1, _pFile)
        _pFileMem += len(RwUInt32)

        if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
            # Object Propperty Range
            iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
            (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
            len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
            (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

            .fwrite(_pFileMem, iPropertyRange, 1, _pFile)
            _pFileMem += iPropertyRange

        # trigger obj serial id
        .fwrite(_pFileMem, len(RwUInt32), 1, _pFile)
        _pFileMem += len(RwUInt32)

        # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
        # object serial id
        .fwrite(_pFileMem, len(RwUInt32), 1, _pFile)
        _pFileMem += len(RwUInt32)
        # #endif

        # trigger obj object name index
        .fwrite(_pFileMem, len(DWORD), 1, _pFile)
        _pFileMem += len(DWORD)

        # visibility distance
        .fwrite(_pFileMem, len(RwReal), 1, _pFile)
        _pFileMem += len(RwReal)

        # enable trigger
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # enable selection
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # enable alterable
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # enable portal
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # enable path engine collision
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # enable ShadowProp
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        PSAtomicCnt = 0
        CopyMemory(PSAtomicCnt, _pFileMem, len(RwInt32))

        .fwrite(PSAtomicCnt, len(RwInt32), 1, _pFile)
        _pFileMem += len(RwInt32)

        for j in range(0, PSAtomicCnt):
            # Map name
            fwrite(_pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, _pFile)
            _pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

            # Frustum view window extent
            fwrite(_pFileMem, len(RwReal), 1, _pFile)
            _pFileMem += len(RwReal)

            # Light matrices
            fwrite(_pFileMem, len(RwMatrix), 1, _pFile)
            _pFileMem += (len(RwMatrix))

            # Map size
            Size = 0
            CopyMemory(Size, _pFileMem, len(RwInt32))
            fwrite(Size, len(RwInt32), 1, _pFile)
            _pFileMem += (len(RwInt32))

            # Map
            fwrite(_pFileMem, len(DWORD) * Size * Size, 1, _pFile)
            _pFileMem += (len(DWORD) * Size * Size)

        # milepost
        EnableFlg: "RwBool" = None
        CopyMemory(EnableFlg, _pFileMem, len(RwBool))
        fwrite(EnableFlg, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)
        if EnableFlg:
            fwrite(_pFileMem, len(RwUInt32), 1, _pFile)
            _pFileMem += len(RwUInt32)

        # attach light object skip
        iLightObjectNum: "RwInt32" = None
        CopyMemory(iLightObjectNum, _pFileMem, len(RwInt32))
        _pFileMem += len(RwInt32)
        fwrite(iLightObjectNum, len(RwInt32), 1, _pFile)

        for j in range(0, iLightObjectNum):
            fwrite(_pFileMem, len(RwChar) * MAX_ATTR_BONE_NAME, 1, _pFile)
            _pFileMem += len(RwChar) * MAX_ATTR_BONE_NAME

            fwrite(_pFileMem, len(RpLightType), 1, _pFile)
            _pFileMem += len(RpLightType)
            fwrite(_pFileMem, len(RwBool), 1, _pFile)
            _pFileMem += len(RwBool)

            fwrite(_pFileMem, len(RwV3d), 1, _pFile)
            _pFileMem += len(RwV3d)

            fwrite(_pFileMem, len(RwV3d), 1, _pFile)
            _pFileMem += len(RwV3d)
            fwrite(_pFileMem, len(RwRGBAReal), 1, _pFile)
            _pFileMem += len(RwRGBAReal)
            fwrite(_pFileMem, len(RwReal), 1, _pFile)
            _pFileMem += len(RwReal)
            fwrite(_pFileMem, len(RwReal), 1, _pFile)
            _pFileMem += len(RwReal)

            fwrite(_pFileMem, len(RwBool), 1, _pFile)
            _pFileMem += len(RwBool)
            fwrite(_pFileMem, len(RwBool), 1, _pFile)
            _pFileMem += len(RwBool)

    return _pFileMem

def Save_DoodadsIndoor(self, _pFileMem, _pFile) -> "BYTE":
    # 	RwInt32 SizMemBlock =	(sizeof(RwChar) * 128) +	// Obj. Name
    # 		(sizeof(RwV3d) * 3) +		// Scaling, Rotation, Translation
    # 		(sizeof(RwUInt32)) +		// trigger obj serial id
    # 		(sizeof(RwUInt32)) +		// object serial id
    # 		(sizeof(DWORD)) +			// trigger obj name index
    # 		(sizeof(RwReal)) +			// visibility distance
    # 		(sizeof(RwBool)) +			// enable trigger
    # 		(sizeof(RwBool)) +			// enable selection
    # 		(sizeof(RwBool)) +			// enable alterable
    # 		(sizeof(RwBool)) +			// enable portal
    # 		(sizeof(RwBool)) +			// enable path engine collision
    # 		(sizeof(RwBool));			// enable shadowprop

    # the number of doodads
    CopyMemory(m_TmpRwInt32, _pFileMem, len(RwInt32))
    .fwrite(m_TmpRwInt32, len(RwInt32), 1, _pFile)
    _pFileMem += len(RwInt32)

    for i in range(0, m_TmpRwInt32):
        # 		::fwrite(_pFileMem, SizMemBlock, 1, _pFile);
        # 		_pFileMem += SizMemBlock;

        # Obj. name
        .fwrite(_pFileMem, len(RwChar) * 128, 1, _pFile)
        _pFileMem += len(RwChar) * 128

        # Scaling, Rotation, Translation
        .fwrite(_pFileMem, len(RwV3d) * 3, 1, _pFile)
        _pFileMem += len(RwV3d) * 3

        uiObjectType: "RwUInt32" = None
        CopyMemory(uiObjectType, _pFileMem, len(RwUInt32))
        .fwrite(uiObjectType, len(RwUInt32), 1, _pFile)
        _pFileMem += len(RwUInt32)

        if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
            # Object Propperty Range
            iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
            (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
            len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
            (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

            .fwrite(_pFileMem, iPropertyRange, 1, _pFile)
            _pFileMem += iPropertyRange

        # trigger obj serial id
        .fwrite(_pFileMem, len(RwUInt32), 1, _pFile)
        _pFileMem += len(RwUInt32)

        # object serial id
        .fwrite(_pFileMem, len(RwUInt32), 1, _pFile)
        _pFileMem += len(RwUInt32)

        # trigger obj object name index
        .fwrite(_pFileMem, len(DWORD), 1, _pFile)
        _pFileMem += len(DWORD)

        # visibility distance
        .fwrite(_pFileMem, len(RwReal), 1, _pFile)
        _pFileMem += len(RwReal)

        # enable trigger
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # enable selection
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # enable alterable
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # enable portal
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # enable path engine collision
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        # enable ShadowProp
        .fwrite(_pFileMem, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        PSAtomicCnt = 0
        CopyMemory(PSAtomicCnt, _pFileMem, len(RwInt32))

        .fwrite(PSAtomicCnt, len(RwInt32), 1, _pFile)
        _pFileMem += len(RwInt32)

        for j in range(0, PSAtomicCnt):
            # Map name
            fwrite(_pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, _pFile)
            _pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

            # Frustum view window extent
            fwrite(_pFileMem, len(RwReal), 1, _pFile)
            _pFileMem += len(RwReal)

            # Light matrices
            fwrite(_pFileMem, len(RwMatrix), 1, _pFile)
            _pFileMem += (len(RwMatrix))

            # Map size
            Size = 0
            CopyMemory(Size, _pFileMem, len(RwInt32))
            fwrite(Size, len(RwInt32), 1, _pFile)
            _pFileMem += (len(RwInt32))

            # Map
            fwrite(_pFileMem, len(DWORD) * Size * Size, 1, _pFile)
            _pFileMem += (len(DWORD) * Size * Size)

        # milepost
        EnableFlg: "RwBool" = None
        CopyMemory(EnableFlg, _pFileMem, len(RwBool))
        fwrite(EnableFlg, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)
        if EnableFlg:
            fwrite(_pFileMem, len(RwUInt32), 1, _pFile)
            _pFileMem += len(RwUInt32)

        # attach light object skip
        iLightObjectNum: "RwInt32" = None
        CopyMemory(iLightObjectNum, _pFileMem, len(RwInt32))
        _pFileMem += len(RwInt32)
        fwrite(iLightObjectNum, len(RwInt32), 1, _pFile)

        for j in range(0, iLightObjectNum):
            fwrite(_pFileMem, len(RwChar) * MAX_ATTR_BONE_NAME, 1, _pFile)
            _pFileMem += len(RwChar) * MAX_ATTR_BONE_NAME

            fwrite(_pFileMem, len(RpLightType), 1, _pFile)
            _pFileMem += len(RpLightType)
            fwrite(_pFileMem, len(RwBool), 1, _pFile)
            _pFileMem += len(RwBool)

            fwrite(_pFileMem, len(RwV3d), 1, _pFile)
            _pFileMem += len(RwV3d)

            fwrite(_pFileMem, len(RwV3d), 1, _pFile)
            _pFileMem += len(RwV3d)
            fwrite(_pFileMem, len(RwRGBAReal), 1, _pFile)
            _pFileMem += len(RwRGBAReal)
            fwrite(_pFileMem, len(RwReal), 1, _pFile)
            _pFileMem += len(RwReal)
            fwrite(_pFileMem, len(RwReal), 1, _pFile)
            _pFileMem += len(RwReal)

            fwrite(_pFileMem, len(RwBool), 1, _pFile)
            _pFileMem += len(RwBool)
            fwrite(_pFileMem, len(RwBool), 1, _pFile)
            _pFileMem += len(RwBool)

        # light map
        uiLtMapObjectFlags: "RwUInt32" = None
        CopyMemory(uiLtMapObjectFlags, _pFileMem, len(RwUInt32))
        fwrite(uiLtMapObjectFlags, len(RwUInt32), 1, _pFile)
        _pFileMem += len(RwUInt32)

        uiLtMapMaterialFlags: "RwUInt32" = None
        CopyMemory(uiLtMapMaterialFlags, _pFileMem, len(RwUInt32))
        fwrite(uiLtMapMaterialFlags, len(RwUInt32), 1, _pFile)
        _pFileMem += len(RwUInt32)

        iAtomicCnt: "RwInt32" = None
        CopyMemory(iAtomicCnt, _pFileMem, len(RwInt32))
        fwrite(iAtomicCnt, len(RwInt32), 1, _pFile)
        _pFileMem += len(RwInt32)

        while True:  # was: for(int j = 0; i < iAtomicCnt; ++j)  TODO(snake): figure out what this loop does
            bLitmapExisted: "RwBool" = None
            CopyMemory(bLitmapExisted, _pFileMem, len(RwBool))
            fwrite(bLitmapExisted, len(RwBool), 1, _pFile)
            _pFileMem += len(RwBool)

            if bLitmapExisted:
                szAtomName = [None] * 64  # was RwChar[64]
                CopyMemory(szAtomName, _pFileMem, len(RwChar) * 64)
                fwrite(szAtomName, len(RwChar) * 64, 1, _pFile)
                _pFileMem += len(RwChar) * 64

                szTexName = [None] * 64  # was RwChar[64]
                CopyMemory(szTexName, _pFileMem, len(RwChar) * 64)
                fwrite(szTexName, len(RwChar) * 64, 1, _pFile)
                _pFileMem += len(RwChar) * 64

                iUVCnt: "RwInt32" = None
                CopyMemory(iUVCnt, _pFileMem, len(RwInt32))
                fwrite(iUVCnt, len(RwInt32), 1, _pFile)
                _pFileMem += len(RwInt32)

                pTexCoords = NTL_NEW RwTexCoords [ iUVCnt ]
                CopyMemory(pTexCoords, _pFileMem, len(RwTexCoords) * iUVCnt)
                fwrite(pTexCoords, len(RwTexCoords) * iUVCnt, 1, _pFile)
                _pFileMem += len(RwTexCoords) * iUVCnt

    return _pFileMem


def Save_Water(self, _pFileMem, _pFile) -> "BYTE":
    SizMemBlock: "RwInt32" = None
    Size: "RwInt32" = None

    # water existence
    CopyMemory(m_TmpBool, _pFileMem, len(RwBool))
    .fwrite(m_TmpBool, len(RwBool), 1, _pFile)
    _pFileMem += len(RwBool)

    if m_TmpBool:
        SizMemBlock = len(RwReal) +  # height
        len(RwRGBA) +  # RGBA
        (len(DWORD) * 2) +  # renderstate source, dst
        (len(RwReal) * 2)  # rotate, scale

        .fwrite(_pFileMem, SizMemBlock, 1, _pFile)
        _pFileMem += SizMemBlock

        # depth map size
        CopyMemory(Size, _pFileMem, len(RwInt32))
        .fwrite(Size, len(RwInt32), 1, _pFile)
        _pFileMem += len(RwInt32)

        # depth map height variation, texture squence index
        .fwrite(_pFileMem, (len(RwReal) * 2) + len(RwInt32), 1, _pFile)
        _pFileMem += (len(RwReal) * 2) + len(RwInt32)

        # depth map existence
        CopyMemory(m_TmpBool, _pFileMem, len(RwBool))
        .fwrite(m_TmpBool, len(RwBool), 1, _pFile)
        _pFileMem += len(RwBool)

        if m_TmpBool:
            # depth map alpha bits
            .fwrite(_pFileMem, (len(BYTE) * Size * Size), 1, _pFile)
            _pFileMem += (len(BYTE) * Size * Size)

    return _pFileMem

def Save_Shadow(self, _pFileMem, _pFile) -> "BYTE":
    # shadow existence
    CopyMemory(m_TmpBool, _pFileMem, len(RwBool))
    .fwrite(m_TmpBool, len(RwBool), 1, _pFile)
    _pFileMem += len(RwBool)

    if m_TmpBool:
        fwrite(_pFileMem, len(RwRGBA), 1, _pFile)
        _pFileMem += len(RwRGBA)

        # camera view window x
        .fwrite(_pFileMem, len(RwReal), 1, _pFile)
        _pFileMem += len(RwReal)

        .fwrite(_pFileMem, len(RwMatrix), 1, _pFile)
        _pFileMem += len(RwMatrix)

        # render2texture size
        CopyMemory(m_TmpRwInt32, _pFileMem, len(RwInt32))
        .fwrite(m_TmpRwInt32, len(RwInt32), 1, _pFile)
        _pFileMem += len(RwInt32)

        # argb bits
        .fwrite(_pFileMem, (len(DWORD) * m_TmpRwInt32 * m_TmpRwInt32), 1, _pFile)
        _pFileMem += (len(DWORD) * m_TmpRwInt32 * m_TmpRwInt32)

    return _pFileMem

def Save_Effects(self, _pFileMem, _pFile, IdxSrcField=-1*/, IdxDstField=-1*/, pFieldMgr=None*/) -> "BYTE":
    SizMemBlock: "RwInt32" = None
    StrObjName = [None] * 128  # was RwChar[128]
    PosScaling: "RwV3d" = None
    PosRotation: "RwV3d" = None
    PosTranslation: "RwV3d" = None
    LenVisibility: "RwReal" = None
    PosSrcLocal: "RwV3d" = None
    PosDstWorld: "RwV3d" = None


    # The number of Effects.
    CopyMemory(m_TmpRwInt32, _pFileMem, len(RwInt32))
    fwrite(m_TmpRwInt32, len(RwInt32), 1, _pFile)
    _pFileMem += len(RwInt32)

    SizMemBlock = (len(RwChar) * 128) +  # Obj. Name
    (len(RwV3d) * 3) +  # Scaling, Rotation, Traslation
    (len(RwReal))  # visibility distance

    for i in range(0, m_TmpRwInt32):
        if not pFieldMgr:
            fwrite(_pFileMem, SizMemBlock, 1, _pFile)
            _pFileMem += SizMemBlock
        else:
            CopyMemory(StrObjName, _pFileMem, (len(RwChar) * 128)); _pFileMem += (len(RwChar) * 128)
            CopyMemory(PosScaling, _pFileMem, len(RwV3d)); _pFileMem += len(RwV3d)
            CopyMemory(PosRotation, _pFileMem, len(RwV3d)); _pFileMem += len(RwV3d)
            CopyMemory(PosTranslation, _pFileMem, len(RwV3d)); _pFileMem += len(RwV3d)
            CopyMemory(LenVisibility, _pFileMem, len(RwReal)); _pFileMem += len(RwReal)

            fwrite(StrObjName, (len(RwChar) * 128), 1, _pFile)
            fwrite(PosScaling, len(RwV3d), 1, _pFile)
            fwrite(PosRotation, len(RwV3d), 1, _pFile)

            # relative coordinates
            pFields = CNtlWorldField(pFieldMgr.GetFields())
            PosSrc = pFields[IdxSrcField].GetSPos()
            PosDst = pFields[IdxDstField].GetSPos()

            PosSrcLocal.x = PosTranslation.x - PosSrc.x
            PosSrcLocal.y = PosTranslation.y
            PosSrcLocal.z = PosTranslation.z - PosSrc.z
            PosSrcLocal.x = fabs(PosSrcLocal.x)
            PosSrcLocal.z = fabs(PosSrcLocal.z)

            PosDstWorld.x = PosSrcLocal.x + PosDst.x
            PosDstWorld.z = PosSrcLocal.z + PosDst.z
            PosDstWorld.y = PosTranslation.y

            fwrite(PosDstWorld, len(RwV3d), 1, _pFile)
            fwrite(LenVisibility, len(RwReal), 1, _pFile)

    return _pFileMem

def Save_SE(self, _pFileMem, _pFile, IdxSrcField=-1*/, IdxDstField=-1*/, pFieldMgr=None*/) -> "BYTE":
    SizMemBlock: "RwInt32" = None
    StrObjName = [None] * 32  # was RwChar[32]
    ValVol: "RwReal" = None
    Radius: "RwReal" = None
    MinRadius: "RwReal" = None
    MaxRadius: "RwReal" = None
    Translation: "RwV3d" = None

    PosSrcLocal: "RwV3d" = None
    PosDstWorld: "RwV3d" = None


    # The number of SE.
    CopyMemory(m_TmpRwInt32, _pFileMem, len(RwInt32))
    fwrite(m_TmpRwInt32, len(RwInt32), 1, _pFile)
    _pFileMem += len(RwInt32)

    SizMemBlock = (len(RwChar) * 32) +  # Obj. Name
    (len(RwReal) * 3) +  # Vol, Radius Min, Max
    (len(RwV3d))  # Translation

    for i in range(0, m_TmpRwInt32):
        if not pFieldMgr:
            fwrite(_pFileMem, SizMemBlock, 1, _pFile)
            _pFileMem += SizMemBlock
        else:
            CopyMemory(StrObjName, _pFileMem, (len(RwChar) * 32)); _pFileMem += (len(RwChar) * 32)
            CopyMemory(ValVol, _pFileMem, len(RwReal)); _pFileMem += len(RwReal)
            CopyMemory(MinRadius, _pFileMem, len(RwReal)); _pFileMem += len(RwReal)
            CopyMemory(MaxRadius, _pFileMem, len(RwReal)); _pFileMem += len(RwReal)
            CopyMemory(Translation, _pFileMem, len(RwV3d)); _pFileMem += len(RwV3d)

            fwrite(StrObjName, (len(RwChar) * 32), 1, _pFile)
            fwrite(ValVol, len(RwReal), 1, _pFile)
            fwrite(MinRadius, len(RwReal), 1, _pFile)
            fwrite(MaxRadius, len(RwReal), 1, _pFile)

            # relative coordinates
            pFields = CNtlWorldField(pFieldMgr.GetFields())
            PosSrc = pFields[IdxSrcField].GetSPos()
            PosDst = pFields[IdxDstField].GetSPos()

            PosSrcLocal.x = Translation.x - PosSrc.x
            PosSrcLocal.y = Translation.y
            PosSrcLocal.z = Translation.z - PosSrc.z
            PosSrcLocal.x = fabs(PosSrcLocal.x)
            PosSrcLocal.z = fabs(PosSrcLocal.z)

            PosDstWorld.x = PosSrcLocal.x + PosDst.x
            PosDstWorld.z = PosSrcLocal.z + PosDst.z
            PosDstWorld.y = Translation.y

            fwrite(PosDstWorld, len(RwV3d), 1, _pFile)

    # The number of SE BGM.
    # CZ-BGM
    CopyMemory(m_TmpRwInt32, _pFileMem, len(RwInt32))
    fwrite(m_TmpRwInt32, len(RwInt32), 1, _pFile)
    _pFileMem += len(RwInt32)

    SizMemBlock = (len(RwChar) * 32) +  # Obj. Name
    #(sizeof(RwReal)) +		// Vol
    (len(RwReal)) +  # Radius
    (len(RwV3d))  # Translation

    for i in range(0, m_TmpRwInt32):
        if not pFieldMgr:
            fwrite(_pFileMem, SizMemBlock, 1, _pFile)
            _pFileMem += SizMemBlock
        else:
            CopyMemory(StrObjName, _pFileMem, (len(RwChar) * 32)); _pFileMem += (len(RwChar) * 32)
            #CopyMemory(&ValVol, _pFileMem, sizeof(RwReal));				_pFileMem += sizeof(RwReal);
            CopyMemory(Radius, _pFileMem, len(RwReal)); _pFileMem += len(RwReal)
            CopyMemory(Translation, _pFileMem, len(RwV3d)); _pFileMem += len(RwV3d)

            fwrite(StrObjName, (len(RwChar) * 32), 1, _pFile)
            #fwrite(&ValVol, sizeof(RwReal), 1, _pFile);
            fwrite(Radius, len(RwReal), 1, _pFile)

            # relative coordinates
            pFields = CNtlWorldField(pFieldMgr.GetFields())
            PosSrc = pFields[IdxSrcField].GetSPos()
            PosDst = pFields[IdxDstField].GetSPos()

            PosSrcLocal.x = Translation.x - PosSrc.x
            PosSrcLocal.y = Translation.y
            PosSrcLocal.z = Translation.z - PosSrc.z
            PosSrcLocal.x = fabs(PosSrcLocal.x)
            PosSrcLocal.z = fabs(PosSrcLocal.z)

            PosDstWorld.x = PosSrcLocal.x + PosDst.x
            PosDstWorld.z = PosSrcLocal.z + PosDst.z
            PosDstWorld.y = Translation.y

            fwrite(PosDstWorld, len(RwV3d), 1, _pFile)

    return _pFileMem

def Save_Shoreline(self, _pFileMem, _pFile, IdxSrcField=-1*/, IdxDstField=-1*/, pFieldMgr=None*/) -> "BYTE":
    # the number of shoreline polygons
    IsShoreline: "RwBool" = None
    VertNum: "RwInt32" = None
    PosSrcLocal: "RwV3d" = None

    CopyMemory(IsShoreline, _pFileMem, len(RwBool))
    fwrite(IsShoreline, len(RwBool), 1, _pFile)
    _pFileMem += len(RwBool)

    if IsShoreline:
        CopyMemory(VertNum, _pFileMem, len(RwInt32))
        fwrite(VertNum, len(RwInt32), 1, _pFile)
        _pFileMem += len(RwInt32)

        # script type
        fwrite(_pFileMem, len(RwInt32), 1, _pFile)
        _pFileMem += len(RwInt32)

        # script name
        fwrite(_pFileMem, (len(RwChar) * 32), 1, _pFile)
        _pFileMem += (len(RwChar) * 32)

        for i in range(0, VertNum):
            if not pFieldMgr:
                fwrite(_pFileMem, len(RwIm3DVertex), 1, _pFile)
                _pFileMem += (len(RwIm3DVertex))
            else:
                # relative coordinates
                pFields = CNtlWorldField(pFieldMgr.GetFields())
                PosSrc = pFields[IdxSrcField].GetSPos()
                PosDst = pFields[IdxDstField].GetSPos()
                Translation: "RwIm3DVertex" = None
                TranslationDst: "RwIm3DVertex" = None

                CopyMemory(Translation, _pFileMem, len(RwIm3DVertex))
                CopyMemory(TranslationDst, Translation, len(RwIm3DVertex))
                _pFileMem += len(RwIm3DVertex)

                PosSrcLocal.x = Translation.objVertex.x - PosSrc.x
                PosSrcLocal.y = Translation.objVertex.y
                PosSrcLocal.z = Translation.objVertex.z - PosSrc.z
                #PosSrcLocal.x = fabs(PosSrcLocal.x);
                #PosSrcLocal.z = fabs(PosSrcLocal.z);

                TranslationDst.objVertex.x = PosSrcLocal.x + PosDst.x
                TranslationDst.objVertex.z = PosSrcLocal.z + PosDst.z
                TranslationDst.objVertex.y = Translation.objVertex.y

                fwrite(TranslationDst, len(RwIm3DVertex), 1, _pFile)

    return _pFileMem

# CZ-SS
# BYTE* CNtlWorldFileMemAccessor::Save_SS(BYTE* _pFileMem, FILE* _pFile, RwInt32 IdxSrcField /*= -1*/, RwInt32 IdxDstField /*= -1*/, CNtlWorldFieldManager* pFieldMgr /*= NULL*/)
# {
# 	RwInt32		SizMemBlock;
# 	RwRGBAReal	Clr;
# 	RwReal		Ang;
# 	RwReal		Rad;
# 	RwV3d		Position, Rotation;
# 	RwV3d		PosSrcLocal;
# 	RwV3d		PosDstWorld;
#
#
# 	// The number of SS.
# 	CopyMemory(&m_TmpRwInt32, _pFileMem, sizeof(RwInt32));
# 	fwrite(&m_TmpRwInt32, sizeof(RwInt32), 1, _pFile);
# 	_pFileMem += sizeof(RwInt32);
#
# 	SizMemBlock =	sizeof(RwV3d) +			// Position
# 					sizeof(RwV3d) +			// Rotation
# 					sizeof(RwRGBAReal) +	// Color
# 					sizeof(RwReal) +		// Angle
# 					sizeof(RwReal);			// Radius
#
# 	for(int i = 0; i < m_TmpRwInt32; ++i)
# 	{
# 		if(!pFieldMgr)
# 		{
# 			fwrite(_pFileMem, SizMemBlock, 1, _pFile);
# 			_pFileMem += SizMemBlock;
# 		}
# 		else
# 		{
# 			CopyMemory(&Position, _pFileMem, sizeof(RwV3d));	_pFileMem += sizeof(RwV3d);
# 			CopyMemory(&Rotation, _pFileMem, sizeof(RwV3d));	_pFileMem += sizeof(RwV3d);
# 			CopyMemory(&Clr, _pFileMem, sizeof(RwRGBAReal));	_pFileMem += sizeof(RwRGBAReal);
# 			CopyMemory(&Ang, _pFileMem, sizeof(RwReal));		_pFileMem += sizeof(RwReal);
# 			CopyMemory(&Rad, _pFileMem, sizeof(RwReal));		_pFileMem += sizeof(RwReal);
#
# 			// relative coordinates
# 			CNtlWorldField*	pFields	= const_cast<CNtlWorldField*>(pFieldMgr->GetFields());
# 			RwV3d PosSrc = pFields[IdxSrcField].GetSPos();
# 			RwV3d PosDst = pFields[IdxDstField].GetSPos();
#
# 			PosSrcLocal.x = Position.x - PosSrc.x;
# 			PosSrcLocal.y = Position.y;
# 			PosSrcLocal.z = Position.z - PosSrc.z;
# 			PosSrcLocal.x = fabs(PosSrcLocal.x);
# 			PosSrcLocal.z = fabs(PosSrcLocal.z);
#
# 			PosDstWorld.x = PosSrcLocal.x + PosDst.x;
# 			PosDstWorld.z = PosSrcLocal.z + PosDst.z;
# 			PosDstWorld.y = Position.y;
#
# 			fwrite(&PosDstWorld, sizeof(RwV3d), 1, _pFile);
# 			fwrite(&Rotation, sizeof(RwV3d), 1, _pFile);
# 			fwrite(&Clr, sizeof(RwRGBAReal), 1, _pFile);
# 			fwrite(&Ang, sizeof(RwReal), 1, _pFile);
# 			fwrite(&Rad, sizeof(RwReal), 1, _pFile);
# 		}
# 	}
#
# 	return _pFileMem;
# }

def Save_Decal(self, _pFileMem, _pFile, IdxSrcField=-1*/, IdxDstField=-1*/, pFieldMgr=None*/) -> "BYTE":
    PosSrcLocal: "RwV3d" = None
    PosDstWorld: "RwV3d" = None
    PosTranslation: "RwV3d" = None
    MemSizeExceptPos = (len(RwChar) * 128) +  # TexName[128];
    (len(RwReal) * 7) +  # TexAngle, TexScale, SizeX, SizeZ, VisibilityDist, UVAniSpeed, UVAniOffset
    (len(RwInt32)) +  # UVAniPatternIdx
    (len(RwBool)) +  # UVAniCheck
    (len(RwInt32)) +  # DecalMode
    (len(RwRGBA))  # RGBA

    # The number of decals.
    CopyMemory(m_TmpRwInt32, _pFileMem, len(RwInt32))
    fwrite(m_TmpRwInt32, len(RwInt32), 1, _pFile)
    _pFileMem += len(RwInt32)

    for i in range(0, m_TmpRwInt32):
        if not pFieldMgr:
            fwrite(_pFileMem, len(sDECAL_PROP_PARAM), 1, _pFile)
            _pFileMem += len(sDECAL_PROP_PARAM)
        else:
            fwrite(_pFileMem, MemSizeExceptPos, 1, _pFile)
            _pFileMem += MemSizeExceptPos

            CopyMemory(PosTranslation, _pFileMem, len(RwV3d))
            _pFileMem += len(RwV3d)

            # relative coordinates
            pFields = CNtlWorldField(pFieldMgr.GetFields())
            PosSrc = pFields[IdxSrcField].GetSPos()
            PosDst = pFields[IdxDstField].GetSPos()

            PosSrcLocal.x = PosTranslation.x - PosSrc.x
            PosSrcLocal.y = PosTranslation.y
            PosSrcLocal.z = PosTranslation.z - PosSrc.z
            PosSrcLocal.x = fabs(PosSrcLocal.x)
            PosSrcLocal.z = fabs(PosSrcLocal.z)

            PosDstWorld.x = PosSrcLocal.x + PosDst.x
            PosDstWorld.z = PosSrcLocal.z + PosDst.z
            PosDstWorld.y = PosTranslation.y

            fwrite(PosDstWorld, len(RwV3d), 1, _pFile)

    return _pFileMem

def Save_Plant(self, _pFileMem, _pFile) -> "BYTE":
    iPlantSetNum: "RwInt32" = None
    CopyMemory(iPlantSetNum, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)
    fwrite(iPlantSetNum, len(RwInt32), 1, _pFile)

    for i in range(0, iPlantSetNum):
        iPlnatSet: "RwInt32" = None
        CopyMemory(iPlnatSet, _pFileMem, len(RwInt32))
        _pFileMem += len(RwInt32)
        fwrite(iPlnatSet, len(RwInt32), 1, _pFile)

        iPlantObjNum: "RwInt32" = None
        CopyMemory(iPlantObjNum, _pFileMem, len(RwInt32))
        _pFileMem += len(RwInt32)
        fwrite(iPlantObjNum, len(RwInt32), 1, _pFile)

        for j in range(0, iPlantObjNum):
            iTileIdx: "RwInt32" = None
            CopyMemory(iTileIdx, _pFileMem, len(RwInt32))
            _pFileMem += len(RwInt32)
            fwrite(iTileIdx, len(RwInt32), 1, _pFile)

    return _pFileMem

def Save_WorldLight(self, _pFileMem, _pFile, IdxSrcField, IdxDstField, pFieldMgr) -> "BYTE":
    # WorldLight_Sphere
    iNumWLShpere: "RwInt32" = None
    CopyMemory(iNumWLShpere, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)
    fwrite(iNumWLShpere, len(RwInt32), 1, _pFile)

    for i in range(0, iNumWLShpere):
        vPos: "RwV3d" = None
        clr: "RwRGBA" = None
        fRadius: "RwReal" = None

        CopyMemory(vPos, _pFileMem, len(RwV3d))
        _pFileMem += len(RwV3d)
        if pFieldMgr:
            PosSrcLocal: "RwV3d" = None
            PosDstWorld: "RwV3d" = None
            PosTranslation = vPos

            # relative coordinates
            pFields = CNtlWorldField(pFieldMgr.GetFields())
            PosSrc = pFields[IdxSrcField].GetSPos()
            PosDst = pFields[IdxDstField].GetSPos()

            PosSrcLocal.x = PosTranslation.x - PosSrc.x
            PosSrcLocal.y = PosTranslation.y
            PosSrcLocal.z = PosTranslation.z - PosSrc.z
            PosSrcLocal.x = fabs(PosSrcLocal.x)
            PosSrcLocal.z = fabs(PosSrcLocal.z)

            PosDstWorld.x = PosSrcLocal.x + PosDst.x
            PosDstWorld.z = PosSrcLocal.z + PosDst.z
            PosDstWorld.y = PosTranslation.y

            fwrite(PosDstWorld, len(RwV3d), 1, _pFile)
        else:
            fwrite(vPos, len(RwV3d), 1, _pFile)

        CopyMemory(clr, _pFileMem, len(RwRGBA))
        _pFileMem += len(RwRGBA)
        fwrite(clr, len(RwRGBA), 1, _pFile)

        CopyMemory(fRadius, _pFileMem, len(RwReal))
        _pFileMem += len(RwReal)
        fwrite(fRadius, len(RwReal), 1, _pFile)

    # WorldLight_Box
    iNumWLBox: "RwInt32" = None
    CopyMemory(iNumWLBox, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)
    fwrite(iNumWLBox, len(RwInt32), 1, _pFile)

    for i in range(0, iNumWLBox):
        vPos: "RwV3d" = None
        clr: "RwRGBA" = None
        vRot: "RwV3d" = None
        vScale: "RwV3d" = None

        CopyMemory(vPos, _pFileMem, len(RwV3d))
        _pFileMem += len(RwV3d)
        if pFieldMgr:
            PosSrcLocal: "RwV3d" = None
            PosDstWorld: "RwV3d" = None
            PosTranslation = vPos

            # relative coordinates
            pFields = CNtlWorldField(pFieldMgr.GetFields())
            PosSrc = pFields[IdxSrcField].GetSPos()
            PosDst = pFields[IdxDstField].GetSPos()

            PosSrcLocal.x = PosTranslation.x - PosSrc.x
            PosSrcLocal.y = PosTranslation.y
            PosSrcLocal.z = PosTranslation.z - PosSrc.z
            PosSrcLocal.x = fabs(PosSrcLocal.x)
            PosSrcLocal.z = fabs(PosSrcLocal.z)

            PosDstWorld.x = PosSrcLocal.x + PosDst.x
            PosDstWorld.z = PosSrcLocal.z + PosDst.z
            PosDstWorld.y = PosTranslation.y

            fwrite(PosDstWorld, len(RwV3d), 1, _pFile)
        else:
            fwrite(vPos, len(RwV3d), 1, _pFile)

        CopyMemory(clr, _pFileMem, len(RwRGBA))
        _pFileMem += len(RwRGBA)
        fwrite(clr, len(RwRGBA), 1, _pFile)

        CopyMemory(vRot, _pFileMem, len(RwV3d))
        _pFileMem += len(RwV3d)
        fwrite(vRot, len(RwV3d), 1, _pFile)

        CopyMemory(vScale, _pFileMem, len(RwV3d))
        _pFileMem += len(RwV3d)
        fwrite(vScale, len(RwV3d), 1, _pFile)

    return _pFileMem

def Save_Occluder(self, _pFileMem, _pFile, IdxSrcField, IdxDstField, pFieldMgr) -> "BYTE":
    # Occluder_Quad
    iNumOccluder_Quad: "RwInt32" = None
    CopyMemory(iNumOccluder_Quad, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)
    .fwrite(iNumOccluder_Quad, len(RwInt32), 1, _pFile)

    for i in range(0, iNumOccluder_Quad):
        eFuncFlag: "RwUInt32" = None
        vTemp: "RwV3d" = None
        iPlaneType: "RwInt32" = None

        CopyMemory(eFuncFlag, _pFileMem, len(RwUInt32))
        _pFileMem += len(RwUInt32)
        .fwrite(eFuncFlag, len(RwUInt32), 1, _pFile)

        CopyMemory(vTemp, _pFileMem, len(RwV3d))  # vPos
        _pFileMem += len(RwV3d)
        if pFieldMgr:
            PosSrcLocal: "RwV3d" = None
            PosDstWorld: "RwV3d" = None
            PosTranslation = vTemp

            # relative coordinates
            pFields = CNtlWorldField(pFieldMgr.GetFields())
            PosSrc = pFields[IdxSrcField].GetSPos()
            PosDst = pFields[IdxDstField].GetSPos()

            PosSrcLocal.x = PosTranslation.x - PosSrc.x
            PosSrcLocal.y = PosTranslation.y
            PosSrcLocal.z = PosTranslation.z - PosSrc.z
            PosSrcLocal.x = fabs(PosSrcLocal.x)
            PosSrcLocal.z = fabs(PosSrcLocal.z)

            PosDstWorld.x = PosSrcLocal.x + PosDst.x
            PosDstWorld.z = PosSrcLocal.z + PosDst.z
            PosDstWorld.y = PosTranslation.y

            fwrite(PosDstWorld, len(RwV3d), 1, _pFile)
        else:
            fwrite(vTemp, len(RwV3d), 1, _pFile)

        CopyMemory(iPlaneType, _pFileMem, len(RwInt32))  # iPlaneType
        _pFileMem += len(RwInt32)
        .fwrite(iPlaneType, len(RwInt32), 1, _pFile)

        acTemp = [None] * 128  # was RwChar[128]
        CopyMemory(acTemp, _pFileMem, len(RwChar) * 128)
        _pFileMem += len(RwChar) * 128
        .fwrite(acTemp, len(RwChar) * 128, 1, _pFile)

        for i in range(0, 4):
            CopyMemory(vTemp, _pFileMem, len(RwV3d))  # vVertex
            _pFileMem += len(RwV3d)
            .fwrite(vTemp, len(RwV3d), 1, _pFile)

    return _pFileMem

def Save_HeatHazeObject(self, _pFileMem, _pFile, IdxSrcField, IdxDstField, pFieldMgr) -> "BYTE":
    iNumHeatHaze: "RwInt32" = None
    CopyMemory(iNumHeatHaze, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)
    .fwrite(iNumHeatHaze, len(RwInt32), 1, _pFile)

    for i in range(0, iNumHeatHaze):
        vVertex: "RwV3d" = None
        fDistance: "RwReal" = None
        HeatHaze: "sNTL_HEATHAZE" = None

        for i in range(0, 4):
            CopyMemory(vVertex, _pFileMem, len(RwV3d))
            _pFileMem += len(RwV3d)
            if pFieldMgr:
                PosSrcLocal: "RwV3d" = None
                PosDstWorld: "RwV3d" = None
                PosTranslation = vVertex

                # relative coordinates
                pFields = CNtlWorldField(pFieldMgr.GetFields())
                PosSrc = pFields[IdxSrcField].GetSPos()
                PosDst = pFields[IdxDstField].GetSPos()

                PosSrcLocal.x = PosTranslation.x - PosSrc.x
                PosSrcLocal.y = PosTranslation.y
                PosSrcLocal.z = PosTranslation.z - PosSrc.z
                PosSrcLocal.x = fabs(PosSrcLocal.x)
                PosSrcLocal.z = fabs(PosSrcLocal.z)

                PosDstWorld.x = PosSrcLocal.x + PosDst.x
                PosDstWorld.z = PosSrcLocal.z + PosDst.z
                PosDstWorld.y = PosTranslation.y

                fwrite(PosDstWorld, len(RwV3d), 1, _pFile)
            else:
                fwrite(vVertex, len(RwV3d), 1, _pFile)

        CopyMemory(fDistance, _pFileMem, len(RwReal))
        _pFileMem += len(RwReal)
        .fwrite(fDistance, len(RwReal), 1, _pFile)

        CopyMemory(HeatHaze, _pFileMem, len(sNTL_HEATHAZE))
        _pFileMem += len(sNTL_HEATHAZE)
        .fwrite(HeatHaze, len(sNTL_HEATHAZE), 1, _pFile)

    return _pFileMem

def Save_Dojo(self, _pFileMem, _pFile, IdxSrcField, IdxDstField, pFieldMgr) -> "BYTE":
    iNumDojo: "RwInt32" = None
    CopyMemory(iNumDojo, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)
    .fwrite(iNumDojo, len(RwInt32), 1, _pFile)

    for i in range(0, iNumDojo):
        vScale: "RwV3d" = None
        vRot: "RwV3d" = None

        CopyMemory(vScale, _pFileMem, len(RwV3d))
        _pFileMem += len(RwV3d)
        .fwrite(vScale, len(RwV3d), 1, _pFile)

        CopyMemory(vRot, _pFileMem, len(RwV3d))
        _pFileMem += len(RwV3d)
        .fwrite(vRot, len(RwV3d), 1, _pFile)

        vTemp: "RwV3d" = None
        CopyMemory(vTemp, _pFileMem, len(RwV3d))  # Pos
        _pFileMem += len(RwV3d)
        if pFieldMgr:
            PosSrcLocal: "RwV3d" = None
            PosDstWorld: "RwV3d" = None
            PosTranslation = vTemp

            # relative coordinates
            pFields = CNtlWorldField(pFieldMgr.GetFields())
            PosSrc = pFields[IdxSrcField].GetSPos()
            PosDst = pFields[IdxDstField].GetSPos()

            PosSrcLocal.x = PosTranslation.x - PosSrc.x
            PosSrcLocal.y = PosTranslation.y
            PosSrcLocal.z = PosTranslation.z - PosSrc.z
            PosSrcLocal.x = fabs(PosSrcLocal.x)
            PosSrcLocal.z = fabs(PosSrcLocal.z)

            PosDstWorld.x = PosSrcLocal.x + PosDst.x
            PosDstWorld.z = PosSrcLocal.z + PosDst.z
            PosDstWorld.y = PosTranslation.y

            .fwrite(PosDstWorld, len(RwV3d), 1, _pFile)
        else:
            .fwrite(vTemp, len(RwV3d), 1, _pFile)

        iDojoID: "RwInt32" = None
        CopyMemory(iDojoID, _pFileMem, len(RwInt32))
        _pFileMem += len(RwInt32)
        .fwrite(iDojoID, len(RwInt32), 1, _pFile)

        fFade: "RwReal" = None
        CopyMemory(fFade, _pFileMem, len(RwReal))
        _pFileMem += len(RwReal)
        .fwrite(fFade, len(RwReal), 1, _pFile)

        CopyMemory(fFade, _pFileMem, len(RwReal))
        _pFileMem += len(RwReal)
        .fwrite(fFade, len(RwReal), 1, _pFile)

        acTemp = [None] * dPL_DOJO_RES_NAME_LEN  # was RwChar[dPL_DOJO_RES_NAME_LEN]
        for i in range(0, dPL_DOJO_MAX_LEVEL):
            # object name
            CopyMemory(acTemp, _pFileMem, len(RwChar) * dPL_DOJO_RES_NAME_LEN)
            _pFileMem += len(RwChar) * dPL_DOJO_RES_NAME_LEN
            .fwrite(acTemp, len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, _pFile)

            # upgrade effect name
            CopyMemory(acTemp, _pFileMem, len(RwChar) * dPL_DOJO_RES_NAME_LEN)
            _pFileMem += len(RwChar) * dPL_DOJO_RES_NAME_LEN
            .fwrite(acTemp, len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, _pFile)

            # downgrade effect name
            CopyMemory(acTemp, _pFileMem, len(RwChar) * dPL_DOJO_RES_NAME_LEN)
            _pFileMem += len(RwChar) * dPL_DOJO_RES_NAME_LEN
            .fwrite(acTemp, len(RwChar) * dPL_DOJO_RES_NAME_LEN, 1, _pFile)

    return _pFileMem

def Save_LightObject(self, _pFileMem, _pFile, IdxSrcField, IdxDstField, pFieldMgr) -> "BYTE":
    iLightObjectNum: "RwInt32" = None
    CopyMemory(iLightObjectNum, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)
    .fwrite(iLightObjectNum, len(RwInt32), 1, _pFile)

    for i in range(0, iLightObjectNum):
        eType: "RpLightType" = None
        CopyMemory(eType, _pFileMem, len(RpLightType))
        _pFileMem += len(RpLightType)
        .fwrite(eType, len(RpLightType), 1, _pFile)

        bTemp: "RwBool" = None
        CopyMemory(bTemp, _pFileMem, len(RwBool))
        _pFileMem += len(RwBool)
        .fwrite(bTemp, len(RwBool), 1, _pFile)

        vTemp: "RwV3d" = None
        CopyMemory(vTemp, _pFileMem, len(RwV3d))
        _pFileMem += len(RwV3d)
        if pFieldMgr:
            PosSrcLocal: "RwV3d" = None
            PosDstWorld: "RwV3d" = None
            PosTranslation = vTemp

            # relative coordinates
            pFields = CNtlWorldField(pFieldMgr.GetFields())
            PosSrc = pFields[IdxSrcField].GetSPos()
            PosDst = pFields[IdxDstField].GetSPos()

            PosSrcLocal.x = PosTranslation.x - PosSrc.x
            PosSrcLocal.y = PosTranslation.y
            PosSrcLocal.z = PosTranslation.z - PosSrc.z
            PosSrcLocal.x = fabs(PosSrcLocal.x)
            PosSrcLocal.z = fabs(PosSrcLocal.z)

            PosDstWorld.x = PosSrcLocal.x + PosDst.x
            PosDstWorld.z = PosSrcLocal.z + PosDst.z
            PosDstWorld.y = PosTranslation.y

            fwrite(PosDstWorld, len(RwV3d), 1, _pFile)
        else:
            .fwrite(vTemp, len(RwV3d), 1, _pFile)

        CopyMemory(vTemp, _pFileMem, len(RwV3d))
        _pFileMem += len(RwV3d)
        .fwrite(vTemp, len(RwV3d), 1, _pFile)

        rgbafTemp: "RwRGBAReal" = None
        CopyMemory(rgbafTemp, _pFileMem, len(RwRGBAReal))
        _pFileMem += len(RwRGBAReal)
        .fwrite(rgbafTemp, len(RwRGBAReal), 1, _pFile)

        fTemp: "RwReal" = None
        CopyMemory(fTemp, _pFileMem, len(RwReal))
        _pFileMem += len(RwReal)
        .fwrite(fTemp, len(RwReal), 1, _pFile)

        CopyMemory(fTemp, _pFileMem, len(RwReal))
        _pFileMem += len(RwReal)
        .fwrite(fTemp, len(RwReal), 1, _pFile)

        CopyMemory(bTemp, _pFileMem, len(RwBool))
        _pFileMem += len(RwBool)
        .fwrite(bTemp, len(RwBool), 1, _pFile)

        CopyMemory(bTemp, _pFileMem, len(RwBool))
        _pFileMem += len(RwBool)
        .fwrite(bTemp, len(RwBool), 1, _pFile)

    return _pFileMem

def Save_DecalVolume(self, _pFileMem, _pFile, IdxSrcField, IdxDstField, pFieldMgr) -> "BYTE":
    iDecalVolumeNum: "RwInt32" = None
    CopyMemory(iDecalVolumeNum, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)
    .fwrite(iDecalVolumeNum, len(RwInt32), 1, _pFile)

    for i in range(0, iDecalVolumeNum):
        acTextureName = [None] * 128  # was RwChar[128]
        CopyMemory(acTextureName, _pFileMem, len(RwChar) * 128)
        _pFileMem += len(RwChar) * 128
        .fwrite(acTextureName, len(RwChar) * 128, 1, _pFile)

        vTemp: "RwV3d" = None
        CopyMemory(vTemp, _pFileMem, len(RwV3d))
        _pFileMem += len(RwV3d)
        if pFieldMgr:
            PosSrcLocal: "RwV3d" = None
            PosDstWorld: "RwV3d" = None
            PosTranslation = vTemp

            # relative coordinates
            pFields = CNtlWorldField(pFieldMgr.GetFields())
            PosSrc = pFields[IdxSrcField].GetSPos()
            PosDst = pFields[IdxDstField].GetSPos()

            PosSrcLocal.x = PosTranslation.x - PosSrc.x
            PosSrcLocal.y = PosTranslation.y
            PosSrcLocal.z = PosTranslation.z - PosSrc.z
            PosSrcLocal.x = fabs(PosSrcLocal.x)
            PosSrcLocal.z = fabs(PosSrcLocal.z)

            PosDstWorld.x = PosSrcLocal.x + PosDst.x
            PosDstWorld.z = PosSrcLocal.z + PosDst.z
            PosDstWorld.y = PosTranslation.y

            fwrite(PosDstWorld, len(RwV3d), 1, _pFile)
        else:
            .fwrite(vTemp, len(RwV3d), 1, _pFile)

        CopyMemory(vTemp, _pFileMem, len(RwV3d))
        _pFileMem += len(RwV3d)
        .fwrite(vTemp, len(RwV3d), 1, _pFile)

        CopyMemory(vTemp, _pFileMem, len(RwV3d))
        _pFileMem += len(RwV3d)
        .fwrite(vTemp, len(RwV3d), 1, _pFile)

        clrTemp: "RwRGBA" = None
        CopyMemory(clrTemp, _pFileMem, len(RwRGBA))
        _pFileMem += len(RwRGBA)
        .fwrite(clrTemp, len(RwRGBA), 1, _pFile)

        fTemp: "RwReal" = None
        CopyMemory(fTemp, _pFileMem, len(RwReal))
        _pFileMem += len(RwReal)
        .fwrite(fTemp, len(RwReal), 1, _pFile)

        CopyMemory(fTemp, _pFileMem, len(RwReal))
        _pFileMem += len(RwReal)
        .fwrite(fTemp, len(RwReal), 1, _pFile)

        uiTemp: "RwUInt32" = None
        CopyMemory(uiTemp, _pFileMem, len(RwUInt32))
        _pFileMem += len(RwUInt32)
        .fwrite(uiTemp, len(RwUInt32), 1, _pFile)

    return _pFileMem

def Save_GameProperty(self, _pFileMem, _pFile, IdxSrcField, IdxDstField, pFieldMgr) -> "BYTE":
    iGamePropertyNum: "RwInt32" = None
    CopyMemory(iGamePropertyNum, _pFileMem, len(RwInt32))
    _pFileMem += len(RwInt32)
    .fwrite(iGamePropertyNum, len(RwInt32), 1, _pFile)

    for i in range(0, iGamePropertyNum):
        uiTemp: "RwUInt32" = None
        CopyMemory(uiTemp, _pFileMem, len(RwUInt32))
        _pFileMem += len(RwUInt32)
        .fwrite(uiTemp, len(RwUInt32), 1, _pFile)

        vTemp: "RwV3d" = None
        CopyMemory(vTemp, _pFileMem, len(RwV3d))
        _pFileMem += len(RwV3d)
        if pFieldMgr:
            PosSrcLocal: "RwV3d" = None
            PosDstWorld: "RwV3d" = None
            PosTranslation = vTemp

            # relative coordinates
            pFields = CNtlWorldField(pFieldMgr.GetFields())
            PosSrc = pFields[IdxSrcField].GetSPos()
            PosDst = pFields[IdxDstField].GetSPos()

            PosSrcLocal.x = PosTranslation.x - PosSrc.x
            PosSrcLocal.y = PosTranslation.y
            PosSrcLocal.z = PosTranslation.z - PosSrc.z
            PosSrcLocal.x = fabs(PosSrcLocal.x)
            PosSrcLocal.z = fabs(PosSrcLocal.z)

            PosDstWorld.x = PosSrcLocal.x + PosDst.x
            PosDstWorld.z = PosSrcLocal.z + PosDst.z
            PosDstWorld.y = PosTranslation.y

            fwrite(PosDstWorld, len(RwV3d), 1, _pFile)
        else:
            .fwrite(vTemp, len(RwV3d), 1, _pFile)

        CopyMemory(vTemp, _pFileMem, len(RwV3d))
        _pFileMem += len(RwV3d)
        .fwrite(vTemp, len(RwV3d), 1, _pFile)

        CopyMemory(uiTemp, _pFileMem, len(RwUInt32))
        _pFileMem += len(RwUInt32)
        .fwrite(uiTemp, len(RwUInt32), 1, _pFile)

    return _pFileMem

def Skip_Name(self, _pFileMem) -> "BYTE":
    return (_pFileMem + 64)

def Skip_BitProp(self, _pFileMem) -> "BYTE":
    return (_pFileMem + (len(DWORD) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2)))

def Skip_Fog(self, _pFileMem) -> "BYTE":
    return (_pFileMem + len(RwRGBA) + (len(RwReal) * 2))

def Skip_Sky(self, _pFileMem) -> "BYTE":
    SizMemBlock = len(RwInt32) +  # base sky mode
    (len(RwRGBA) * 3) +  # rgb sky color
    (len(RwChar) * 10) +  # base sky texture name
    len(RwReal) +  # base sky speed
    (len(RwChar) * 10 * 2) +  # blended tex name
    len(RwReal) * 2  # blended tex speed

    return (_pFileMem + SizMemBlock)

def Skip_RealLight(self, _pFileMem) -> "BYTE":
    return (_pFileMem + len(RwRGBAReal) + len(RwRGBAReal) + len(RwV3d) + len(RwRGBAReal) + len(RwV3d) + len(RwRGBAReal) + len(RwV3d))

def Skip_BGM(self, _pFileMem) -> "BYTE":
    return (_pFileMem + len(RwInt32) + len(RwInt32) + (len(RwInt32) * 5))

def Skip_FieldColor(self, _pFileMem) -> "BYTE":
    return (_pFileMem + len(RwRGBA))

def Skip_Weather(self, _pFileMem) -> "BYTE":
    return (_pFileMem + len(RwInt32) * 5)

def Skip_FieldHeatHaze(self, _pFileMem) -> "BYTE":
    return (_pFileMem + len(sNTL_HEATHAZE))

def Skip_BlockGameProperty(self, _pFileMem) -> "BYTE":
    return (_pFileMem + len(RwUInt32))

def Skip_Bloom(self, _pFileMem) -> "BYTE":
    return (_pFileMem + len(RwReal))

def Skip_Planet(self, _pFileMem) -> "BYTE":
    return (_pFileMem + len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT)

def Skip_Specular(self, _pFileMem) -> "BYTE":
    return (_pFileMem + len(sNTL_SPECULAR))

def Skip_WorldMaterial(self, _pFileMem) -> "BYTE":
    return (_pFileMem + (len(BYTE) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2)))

def Save_Name(self, _pFileMem, _pFile) -> "BYTE":
    fwrite(_pFileMem, len(RwChar) * 64, 1, _pFile)
    _pFileMem += len(RwChar) * 64

    return _pFileMem

def Save_BitProp(self, _pFileMem, _pFile) -> "BYTE":
    SizMemBlock = len(DWORD) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2)

    fwrite(_pFileMem, SizMemBlock, 1, _pFile)
    _pFileMem += SizMemBlock

    return _pFileMem

def Save_Fog(self, _pFileMem, _pFile) -> "BYTE":
    SizMemBlock = len(RwRGBA) +  # fog color
    (len(RwReal) * 2)  # fog cam plane; near, far

    fwrite(_pFileMem, SizMemBlock, 1, _pFile)
    _pFileMem += SizMemBlock

    return _pFileMem

def Save_Sky(self, _pFileMem, _pFile) -> "BYTE":
    SizMemBlock = len(RwInt32) +  # base sky mode
    (len(RwRGBA) * 3) +  # rgb sky color
    (len(RwChar) * 10) +  # base sky texture name
    len(RwReal) +  # base sky speed
    (len(RwChar) * 10 * 2) +  # blended tex name
    len(RwReal) * 2  # blended tex speed

    fwrite(_pFileMem, SizMemBlock, 1, _pFile)
    _pFileMem += SizMemBlock

    return _pFileMem

def Save_RealLight(self, _pFileMem, _pFile) -> "BYTE":
    SizMemBlock = len(RwRGBAReal) +  # light ambient
    len(RwRGBAReal) +  # light directional
    len(RwV3d) +  # light directional angle
    len(RwRGBAReal) +  # light directional
    len(RwV3d) +  # light directional angle
    len(RwRGBAReal) +  # light directional
    len(RwV3d)  # light directional angle

    fwrite(_pFileMem, SizMemBlock, 1, _pFile)
    _pFileMem += SizMemBlock

    return _pFileMem

def Save_BGM(self, _pFileMem, _pFile) -> "BYTE":
    # Bgm
    fwrite(_pFileMem, len(RwInt32), 1, _pFile)
    _pFileMem += len(RwInt32)

    # Env
    fwrite(_pFileMem, len(RwInt32), 1, _pFile)
    _pFileMem += len(RwInt32)

    # Share
    for i in range(0, 5):
        fwrite(_pFileMem, len(RwInt32), 1, _pFile)
        _pFileMem += len(RwInt32)

    return _pFileMem

def Save_Bloom(self, _pFileMem, _pFile) -> "BYTE":
    fwrite(_pFileMem, len(RwReal), 1, _pFile)
    _pFileMem += len(RwReal)

    return _pFileMem

def Save_FieldColor(self, _pFileMem, _pFile) -> "BYTE":
    fwrite(_pFileMem, len(RwRGBA), 1, _pFile)
    _pFileMem += len(RwRGBA)

    return _pFileMem

def Save_Weather(self, _pFileMem, _pFile) -> "BYTE":
    fwrite(_pFileMem, len(RwInt32) * 5, 1, _pFile)
    _pFileMem += len(RwInt32) * 5

    return _pFileMem

def Save_FieldHeatHaze(self, _pFileMem, _pFile) -> "BYTE":
    fwrite(_pFileMem, len(sNTL_HEATHAZE), 1, _pFile)
    _pFileMem += len(sNTL_HEATHAZE)

    return _pFileMem

def Save_BlockGameProperty(self, _pFileMem, _pFile) -> "BYTE":
    fwrite(_pFileMem, len(RwUInt32), 1, _pFile)
    _pFileMem += len(RwUInt32)

    return _pFileMem

def Save_Planet(self, _pFileMem, _pFile) -> "BYTE":
    fwrite(_pFileMem, len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT, 1, _pFile)
    _pFileMem += len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT

    return _pFileMem

def Save_Specular(self, _pFileMem, _pFile) -> "BYTE":
    fwrite(_pFileMem, len(sNTL_SPECULAR), 1, _pFile)
    _pFileMem += len(sNTL_SPECULAR)

    return _pFileMem

def Save_WorldMaterial(self, _pFileMem, _pFile) -> "BYTE":
    SizMemBlock = len(BYTE) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2)

    fwrite(_pFileMem, SizMemBlock, 1, _pFile)
    _pFileMem += SizMemBlock

    return _pFileMem

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
