# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldSector.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldSector.cpp` (1197 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ntlworldsector import *  # noqa: F403 (it is fine)
from NtlWorldSectorLOD import *  # noqa: F403 (it is fine)
from NtlTerrainShader import *  # noqa: F403 (it is fine)
from NtlWorldMaterialPlugin import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlOccluderManager import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlWorldShadow import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)
from NtlPLDecalVolume import *  # noqa: F403 (it is fine)
from NtlPLDecal import *  # noqa: F403 (it is fine)
from NtlPLPlant import *  # noqa: F403 (it is fine)
from NtlPLWorldLight_Base import *  # noqa: F403 (it is fine)
from NtlPLWorldLight_Sphere import *  # noqa: F403 (it is fine)
from NtlPLWorldLight_Box import *  # noqa: F403 (it is fine)
from NtlPLOccluder_Base import *  # noqa: F403 (it is fine)
from NtlPLOccluder_Quad import *  # noqa: F403 (it is fine)
from NtlPLHeatHaze import *  # noqa: F403 (it is fine)
from NtlPLLightObject import *  # noqa: F403 (it is fine)

from NtlWorldSectorPVS import *  # noqa: F403 (it is fine)
from FileMem import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)


# #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)

from NtlWorldSLManger import *  # noqa: F403 (it is fine)
from NtlWorldPathEngineManager import *  # noqa: F403 (it is fine)

# #endif


def __init__(self):
    m_LODAttr.MipMapLevel = 1  #dGET_SECTOR_LOD()->GetTotLvlCnt();
    m_LODAttr.TSectionLevel = m_LODAttr.MipMapLevel
    m_LODAttr.LSectionLevel = m_LODAttr.MipMapLevel
    m_LODAttr.RSectionLevel = m_LODAttr.MipMapLevel
    m_LODAttr.BSectionLevel = m_LODAttr.MipMapLevel

    m_pAtomic = None
    m_pWorldSector = None
    m_pWater = None
    m_pNtlWorldShadow = None
    m_pNtlWorldSectorPVS = NTL_NEW CNtlWorldSectorPVS

    # #ifdef dNTL_WORLD_TOOL_MODE

    m_pClrDiffusePalette = None
    m_pNtlWorldSL = None
    # #endif

    m_pNtlWorldPathEngineData = None

    m_bLoaded = False
    m_IsCulled = False
    m_bFullFogged = False
    m_bCullCheck = False
    #m_IsOccluded			= FALSE;
    m_IsTileTransparency = False

    m_pNtlPLEntityShoreLine = None

    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        m_pTextureAlpha[i] = None

def __del__(self):
    # be careful with this
    #m_pWorldSector = NULL;
    for i in range(0, int(m_vecNtlPLEntityLightObjectDummy.size())):
        GetSceneManager().DeleteEntity(m_vecNtlPLEntityLightObjectDummy[i])
    m_vecNtlPLEntityLightObjectDummy.clear()

    NTL_DELETE(m_pNtlWorldSectorPVS)

    # Momery 상의 남는 것이 있는지 확인해야 한다.
    DBO_ASSERT(m_pAtomic == None, "Sector Memory Leak.")
    DBO_ASSERT(m_pWater == None, "Sector Memory Leak.")
    DBO_ASSERT(m_vecPlantSet.size() == 0, "Sector Memory Leak.")
    DBO_ASSERT(m_vecNtlPLEntityOrnament.size() == 0, "Sector Memory Leak.")
    DBO_ASSERT(m_vecNtlPLEntityEffect.size() == 0, "Sector Memory Leak.")
    DBO_ASSERT(m_vecNtlPLEntitySound.size() == 0, "Sector Memory Leak.")
    DBO_ASSERT(m_vecNtlPLEntitySoundBGM.size() == 0, "Sector Memory Leak.")
    DBO_ASSERT(m_pNtlPLEntityShoreLine == None, "Sector Memory Leak.")
    DBO_ASSERT(m_vecNtlPLEntityDecal.size() == 0, "Sector Memory Leak.")
    DBO_ASSERT(m_vecNtlPLEntityWorldLight_Sphere.size() == 0, "Sector Memory Leak.")
    DBO_ASSERT(m_vecNtlPLEntityWorldLight_Box.size() == 0, "Sector Memory Leak.")
    DBO_ASSERT(m_vecNtlPLEntityOccluder_Quad.size() == 0, "Sector Memory Leak.")
    DBO_ASSERT(m_vecNtlPLEntityHeatHaze.size() == 0, "Sector Memory Leak.")
    DBO_ASSERT(m_vecNtlPLEntityLightObject.size() == 0, "Sector Memory Leak.")
    DBO_ASSERT(m_vecNtlPLEntityLightObjectDummy.size() == 0, "Sector Memory Leak.")
    DBO_ASSERT(m_vecNtlPLEntityGameProperty.size() == 0, "Sector Memory Leak.")
    DBO_ASSERT(m_vecNtlPLEntityDecalVolume.size() == 0, "Sector Memory Leak.")
    DBO_ASSERT(m_vecNtlPLEntityDojo.size() == 0, "Sector Memory Leak.")
    DBO_ASSERT(m_pNtlWorldShadow == None, "Sector Memory Leak.")
    DBO_ASSERT(m_pNtlWorldSectorPVS == None, "Sector Memory Leak.")

def Init(self) -> None:
    MaterialContructor()

def Free(self) -> None:
    MaterialDestructor()

def DeleteEntity(self, pNtlPLEntity, MenuIdx) -> None:
    NTL_FUNCTION("CNtlWorldSector::DeleteEntity")

    match MenuIdx:
        # doodads
        case 0:
            for i in range(0, int(m_vecNtlPLEntityOrnament.size())):
                if pNtlPLEntity == m_vecNtlPLEntityOrnament[i]:
                    m_vecNtlPLEntityOrnament.erase(m_vecNtlPLEntityOrnament.begin() + i)
                    NTL_RETURNVOID()
            #DBO_ASSERT((FALSE), "Exist Entity.");
        break
        # effects
        case 1:
            for i in range(0, int(m_vecNtlPLEntityEffect.size())):
                if pNtlPLEntity == m_vecNtlPLEntityEffect[i]:
                    m_vecNtlPLEntityEffect.erase(m_vecNtlPLEntityEffect.begin() + i)
                    NTL_RETURNVOID()
            #DBO_ASSERT((FALSE), "Exist Entity.");
        break
        # sound effects
        case 2:
            for i in range(0, int(m_vecNtlPLEntitySound.size())):
                if pNtlPLEntity == m_vecNtlPLEntitySound[i]:
                    m_vecNtlPLEntitySound.erase(m_vecNtlPLEntitySound.begin() + i)
                    NTL_RETURNVOID()
            for i in range(0, int(m_vecNtlPLEntitySoundBGM.size())):
                if pNtlPLEntity == m_vecNtlPLEntitySoundBGM[i]:
                    m_vecNtlPLEntitySoundBGM.erase(m_vecNtlPLEntitySoundBGM.begin() + i)
                    NTL_RETURNVOID()
            #DBO_ASSERT((FALSE), "Exist Entity.");
        break
        # CZ-SS
        # soft spot lights
        # 	case 3:
        # 		{
        # 			for(int i = 0; i < static_cast<int>(m_vecNtlPLEntitySS.size()); ++i)
        # 			{
        # 				if(pNtlPLEntity == m_vecNtlPLEntitySS[i])
        # 				{
        # 					m_vecNtlPLEntitySS.erase(m_vecNtlPLEntitySS.begin() + i);
        # 					NTL_RETURNVOID();
        # 				}
        # 			}
        # 		}
        # 		break;
        # decals
        case 4:
            for i in range(0, int(m_vecNtlPLEntityDecal.size())):
                if pNtlPLEntity == m_vecNtlPLEntityDecal[i]:
                    m_vecNtlPLEntityDecal.erase(m_vecNtlPLEntityDecal.begin() + i)
                    NTL_RETURNVOID()
            #DBO_ASSERT((FALSE), "Exist Entity.");
        break
        # world light
        case 5:
            pWorldLight = pNtlPLEntity

            if pWorldLight.GetWorldLightType() == EPLWORLDLIGHT_SPHERE:
                for i in range(0, int(m_vecNtlPLEntityWorldLight_Sphere.size())):
                    if pNtlPLEntity == m_vecNtlPLEntityWorldLight_Sphere[i]:
                        m_vecNtlPLEntityWorldLight_Sphere.erase(m_vecNtlPLEntityWorldLight_Sphere.begin() + i)
                        NTL_RETURNVOID()
            elif pWorldLight.GetWorldLightType() == EPLWORLDLIGHT_BOX:
                for i in range(0, int(m_vecNtlPLEntityWorldLight_Box.size())):
                    if pNtlPLEntity == m_vecNtlPLEntityWorldLight_Box[i]:
                        m_vecNtlPLEntityWorldLight_Box.erase(m_vecNtlPLEntityWorldLight_Box.begin() + i)
                        NTL_RETURNVOID()
            #DBO_ASSERT((FALSE), "Exist Entity.");
        break
        case 6:
            pOccluder = pNtlPLEntity

            if pOccluder.GetOccluderType() == EPLOCCLUDER_QUAD:
                for i in range(0, int(m_vecNtlPLEntityOccluder_Quad.size())):
                    if pNtlPLEntity == m_vecNtlPLEntityOccluder_Quad[i]:
                        m_vecNtlPLEntityOccluder_Quad.erase(m_vecNtlPLEntityOccluder_Quad.begin() + i)
                        NTL_RETURNVOID()
            #DBO_ASSERT((FALSE), "Exist Entity.");
        break
        case 7:
            for i in range(0, int(m_vecNtlPLEntityHeatHaze.size())):
                if pNtlPLEntity == m_vecNtlPLEntityHeatHaze[i]:
                    m_vecNtlPLEntityHeatHaze.erase(m_vecNtlPLEntityHeatHaze.begin() + i)
                    NTL_RETURNVOID()
            #DBO_ASSERT((FALSE), "Exist Entity.");
        break
        case 8:
            for i in range(0, int(m_vecNtlPLEntityLightObject.size())):
                if pNtlPLEntity == m_vecNtlPLEntityLightObject[i]:
                    m_vecNtlPLEntityLightObject.erase(m_vecNtlPLEntityLightObject.begin() + i)
                    NTL_RETURNVOID()
            for i in range(0, int(m_vecNtlPLEntityLightObjectDummy.size())):
                if pNtlPLEntity == m_vecNtlPLEntityLightObjectDummy[i]:
                    m_vecNtlPLEntityLightObjectDummy.erase(m_vecNtlPLEntityLightObjectDummy.begin() + i)
                    NTL_RETURNVOID()
            #DBO_ASSERT((FALSE), "Exist Entity.");
        break
        case 9:
            for i in range(0, int(m_vecNtlPLEntityGameProperty.size())):
                if pNtlPLEntity == m_vecNtlPLEntityGameProperty[i]:
                    m_vecNtlPLEntityGameProperty.erase(m_vecNtlPLEntityGameProperty.begin() + i)
                    NTL_RETURNVOID()
            #DBO_ASSERT((FALSE), "Exist Entity.");
        break
        case 10:
            for i in range(0, int(m_vecNtlPLEntityDecalVolume.size())):
                if pNtlPLEntity == m_vecNtlPLEntityDecalVolume[i]:
                    m_vecNtlPLEntityDecalVolume.erase(m_vecNtlPLEntityDecalVolume.begin() + i)
                    NTL_RETURNVOID()
            #DBO_ASSERT((FALSE), "Exist Entity.");
        break
        case 11:
            for i in range(0, int(m_vecNtlPLEntityDojo.size())):
                if pNtlPLEntity == m_vecNtlPLEntityDojo[i]:
                    m_vecNtlPLEntityDojo.erase(m_vecNtlPLEntityDojo.begin() + i)
                    NTL_RETURNVOID()
            #DBO_ASSERT((FALSE), "Exist Entity.");
        break

    NTL_RETURNVOID()

def MaterialCopier(self, dstObject, srcObject) -> None:
    NTL_FUNCTION("CNtlWorldSector::MaterialCopier")

    i = 0
    pDestSectorSplat: "sRpNtlWorldSectorSplat" = None
    pSrcSectorSplat: "sRpNtlWorldSectorSplat" = None

    pDestSectorSplat = dGetNtlWorldSectorSplatInfo(dstObject, LocalOffset)
    pSrcSectorSplat = dGetNtlWorldSectorSplatInfoConst(srcObject, LocalOffset)

    if pSrcSectorSplat.pNtlWorldSector.m_pTextureBase:
        pDestSectorSplat.pNtlWorldSector.m_pTextureBase = pSrcSectorSplat.pNtlWorldSector.m_pTextureBase
        RwTextureAddRef(pDestSectorSplat.pNtlWorldSector.m_pTextureBase)

    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        if pSrcSectorSplat.pNtlWorldSector.m_pTextureSplat[i]:
            pDestSectorSplat.pNtlWorldSector.m_pTextureSplat[i] = pSrcSectorSplat.pNtlWorldSector.m_pTextureSplat[i]
            RwTextureAddRef(pDestSectorSplat.pNtlWorldSector.m_pTextureSplat[i])

        if pSrcSectorSplat.pNtlWorldSector.m_pTextureAlpha[i]:
            pDestSectorSplat.pNtlWorldSector.m_pTextureAlpha[i] = pSrcSectorSplat.pNtlWorldSector.m_pTextureAlpha[i]
            RwTextureAddRef(pDestSectorSplat.pNtlWorldSector.m_pTextureAlpha[i])

        pDestSectorSplat.pNtlWorldSector.m_TextureMat[i][0] = pSrcSectorSplat.pNtlWorldSector.m_TextureMat[i][0]
        pDestSectorSplat.pNtlWorldSector.m_TextureMat[i][1] = pSrcSectorSplat.pNtlWorldSector.m_TextureMat[i][1]

    if pSrcSectorSplat.pNtlWorldSector:
        pDestSectorSplat.pNtlWorldSector = pSrcSectorSplat.pNtlWorldSector

    NTL_RETURNVOID()

def MaterialContructor(self) -> None:
    NTL_FUNCTION("CNtlWorldSector::MaterialContructor")

    vPos: "RwV3d" = None
    vPos.x = DatumPoint.x
    vPos.y = DatumPoint.y
    vPos.z = DatumPoint.z

    m_vecNtlPLEntityOrnament.clear()
    m_vecNtlPLEntityEffect.clear()
    m_vecNtlPLEntitySound.clear()
    m_vecNtlPLEntitySoundBGM.clear()
    # CZ-SS
    #m_vecNtlPLEntitySS.clear();
    m_vecNtlPLEntityDecal.clear()
    m_vecNtlPLEntityWorldLight_Sphere.clear()
    m_vecNtlPLEntityWorldLight_Box.clear()
    m_vecNtlPLEntityOccluder_Quad.clear()
    m_vecNtlPLEntityHeatHaze.clear()
    m_vecNtlPLEntityLightObject.clear()
    m_vecNtlPLEntityGameProperty.clear()
    m_vecNtlPLEntityDecalVolume.clear()
    m_vecNtlPLEntityDojo.clear()
    m_pNtlPLEntityShoreLine = None

    m_pAtomic = None
    m_pWater = None
    m_pTextureBase = None

    # #ifdef dNTL_WORLD_COMBINE
    m_pTextureCombine = None
    # #endif

    m_vecPlantSet.clear()

    # Initialize base, detail texture layers
    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        m_pTextureSplat[i] = None
        m_pTextureAlpha[i] = None

        D3DXMatrixIdentity(m_TextureMat[i][0])
        D3DXMatrixIdentity(m_TextureMat[i][1])

        m_TextureMatAng[i] = 0.0
        m_TextureMatAdd[i] = dGET_WORLD_PARAM().WorldTexAddr

    m_TextureMatAngBase = 0.0
    m_TextureMatAddBase = dGET_WORLD_PARAM().WorldTexAddr
    UVWrap = m_TextureMatAddBase
    Temp: "D3DXMATRIXA16" = None

    D3DXMatrixIdentity(m_TextureMatBase[0])
    m_TextureMatBase[0]._11 *= UVWrap
    m_TextureMatBase[0]._22 *= UVWrap
    m_TextureMatBase[1] = m_TextureMatBase[0]

    Error = 0.5 * UVWrap
    D3DXMatrixTranslation(Temp, -Error, -Error, 0)
    D3DXMatrixMultiply(m_TextureMatBase[1], m_TextureMatBase[1], Temp)
    D3DXMatrixRotationZ(Temp, m_TextureMatAngBase)
    D3DXMatrixMultiply(m_TextureMatBase[1], m_TextureMatBase[1], Temp)
    D3DXMatrixTranslation(Temp, Error, Error, 0)
    D3DXMatrixMultiply(m_TextureMatBase[1], m_TextureMatBase[1], Temp)

    m_TextureMatBase[1].m[2][0] = m_TextureMatBase[1].m[3][0]
    m_TextureMatBase[1].m[2][1] = m_TextureMatBase[1].m[3][1]
    m_TextureMatBase[1].m[3][0] = 0.0
    m_TextureMatBase[1].m[3][1] = 0.0

    # #ifdef dNTL_WORLD_COMBINE
    D3DXMatrixIdentity(m_TextureMatCombine)

    D3DXMatrixTranslation(Temp, -0.5, -0.5, 0)
    D3DXMatrixMultiply(m_TextureMatCombine, m_TextureMatCombine, Temp)
    D3DXMatrixTranslation(Temp, 0.5, 0.5, 0)
    D3DXMatrixMultiply(m_TextureMatCombine, m_TextureMatCombine, Temp)

    m_TextureMatCombine.m[2][0] = m_TextureMatCombine.m[3][0]
    m_TextureMatCombine.m[2][1] = m_TextureMatCombine.m[3][1]
    m_TextureMatCombine.m[3][0] = 0.0
    m_TextureMatCombine.m[3][1] = 0.0
    # #endif

    # shadow
    m_pNtlWorldShadow = NTL_NEW CNtlWorldShadow

    # #ifdef dNTL_WORLD_TOOL_MODE

    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("swap")

    XBasedOn0 = DatumPoint.x + dGET_WORLD_PARAM().WorldSizeHalf
    ZBasedOn0 = DatumPoint.z + dGET_WORLD_PARAM().WorldSizeHalf
    WidthNum = (XBasedOn0 / dGET_WORLD_PARAM().WorldSectorSize)
    DepthNum = (ZBasedOn0 / dGET_WORLD_PARAM().WorldSectorSize)
    RetIdx = WidthNum + (DepthNum * dGET_WORLD_PARAM().WorldSectorNum)
    NumVert = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum

    # diffuse
    chrRetIdx = [None] * 40  # was char[40]
    .sprintf_s(chrRetIdx, 40, "%d_sec.dif", RetIdx)

    pFile: "FILE" = None
    if .fopen_s(pFile, chrRetIdx, "rb"):
        m_pClrDiffusePalette = NTL_NEW DWORD [NumVert]
        for i in range(0, NumVert):
            m_pClrDiffusePalette[i] = (dGET_WORLD_PARAM().ClrBaseAmbient[0] << 16) |
            (dGET_WORLD_PARAM().ClrBaseAmbient[1] << 8) |
            (dGET_WORLD_PARAM().ClrBaseAmbient[2] << 0) |
            0xff000000
    else:
        m_pClrDiffusePalette = NTL_NEW DWORD [NumVert]
        .fread(m_pClrDiffusePalette, len(DWORD) * NumVert, 1, pFile)
        fclose(pFile)


    # Slope Lighting Property
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("swap")
    _chdir("sl")

    .sprintf_s(chrRetIdx, 40, "%d_sec.sl", RetIdx)

    if .fopen_s(pFile, chrRetIdx, "rb"):
        m_pNtlWorldSL = NTL_NEW sNTL_WORLD_SL
    else:
        m_pNtlWorldSL = NTL_NEW sNTL_WORLD_SL
        .fread(m_pNtlWorldSL, len(sNTL_WORLD_SL), 1, pFile)
        fclose(pFile)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    # projection shadow map
    m_pNtlWorldShadow.LoadSwapFile(RetIdx)

    # projection NtlPathEngine
    m_pNtlWorldPathEngineData = None
    if CNtlWorldPathEngineManager.GetInstance().GetPathEngineMode():
        iDataSize = (dGET_WORLD_PARAM().WorldSectorSize / CNtlWorldPathEngineManager.GetInstance().GetChunkSize())
        * (dGET_WORLD_PARAM().WorldSectorSize / CNtlWorldPathEngineManager.GetInstance().GetChunkSize())

        m_pNtlWorldPathEngineData = NTL_NEW RwReal [iDataSize]

        for i in range(0, iDataSize):
            m_pNtlWorldPathEngineData[i] = RwRealMAXVAL
    CNtlWorldPathEngineManager.GetInstance().LoadSwapFile(RetIdx, m_pNtlWorldPathEngineData)
    # #endif

    m_bLoaded = False

    NTL_RETURNVOID()

def MaterialDestructor(self, SaveSwapInToolMode=True*/) -> None:
    NtlTerrainShaderSectorRelease(self)  # SM3 terrain: the sector's slope map
    NTL_FUNCTION("CNtlWorldSector::MaterialDestructor")

    vPos: "RwV3d" = None
    vPos.x = DatumPoint.x
    vPos.y = DatumPoint.y
    vPos.z = DatumPoint.z


    if SaveSwapInToolMode:
        # #ifdef dNTL_WORLD_TOOL_MODE
        SaveSwapFile()
        # 		_chdir(dGET_WORLD_PARAM()->WorldProjectFolderName);
        # 		if(_chdir("swap") == -1)
        # 		{
        # 			// create folders
        # 			_mkdir("swap");
        # 			_chdir("swap");
        # 		}
        #
        # 		RwReal	XBasedOn0	= DatumPoint.x + dGET_WORLD_PARAM()->WorldSizeHalf;
        # 		RwReal	ZBasedOn0	= DatumPoint.z + dGET_WORLD_PARAM()->WorldSizeHalf;
        # 		RwInt32 WidthNum	= (int)(XBasedOn0 / (float)dGET_WORLD_PARAM()->WorldSectorSize);
        # 		RwInt32 DepthNum	= (int)(ZBasedOn0 / (float)dGET_WORLD_PARAM()->WorldSectorSize);
        # 		RwInt32 RetIdx		= WidthNum + (DepthNum * dGET_WORLD_PARAM()->WorldSectorNum);
        # 		RwInt32 NumVert		= dGET_WORLD_PARAM()->WorldSectorVertNum * dGET_WORLD_PARAM()->WorldSectorVertNum;
        #
        # 		char chrRetIdx[40];
        # 		::sprintf_s(chrRetIdx, 40, "%d_sec.dif", RetIdx);
        #
        # 		FILE* pFile;
        # 		if(::fopen_s(&pFile, chrRetIdx, "wb"))
        # 		{
        # 			DBO_TRACE(FALSE, "file open failed. (" << chrRetIdx << ")");
        # 		}
        # 		else
        # 		{
        # 			::fwrite(m_pClrDiffusePalette, sizeof(DWORD) * NumVert, 1, pFile);
        # 			fclose(pFile);
        # 		}
        #
        # 		// Slope Lighting Property
        # 		_chdir(dGET_WORLD_PARAM()->WorldProjectFolderName);
        # 		if(_chdir("swap") == -1)
        # 		{
        # 			// create folders
        # 			_mkdir("swap");
        # 			_chdir("swap");
        # 		}
        #
        # 		if(_chdir("sl") == -1)
        # 		{
        # 			// create folders
        # 			_mkdir("sl");
        # 			_chdir("sl");
        # 		}
        #
        # 		::sprintf_s(chrRetIdx, 40, "%d_sec.sl", RetIdx);
        #
        # 		if(::fopen_s(&pFile, chrRetIdx, "wb"))
        # 		{
        # 			DBO_TRACE(FALSE, "file open failed. (" << chrRetIdx << ")");
        # 		}
        # 		else
        # 		{
        # 			::fwrite(m_pNtlWorldSL, sizeof(sNTL_WORLD_SL), 1, pFile);
        # 			::fclose(pFile);
        # 		}
        #
        # 		_chdir(dGET_WORLD_PARAM()->CurWorkingFolderName);
        #
        # 		// projection shadow prop.
        # 		m_pNtlWorldShadow->SaveSwapFile(RetIdx);
        #
        # 		// occluder quad
        # 		CNtlPLOccluder_Quad::SaveSwapFile(DatumPoint.x, DatumPoint.y, DatumPoint.z);
        #
        # 		CNtlWorldPathEngineManager::GetInstance()->SaveSwapFile(RetIdx, m_pNtlWorldPathEngineData);
        #
        # 		CNtlPLHeatHazeObject::SaveSwapFile(DatumPoint.x, DatumPoint.y, DatumPoint.z);
        #
        # 		CNtlPLLightObject::SaveSwapFile(DatumPoint.x, DatumPoint.y, DatumPoint.z);
        #
        # 		CNtlPLObject::SaveSwapFile(DatumPoint.x, DatumPoint.y, DatumPoint.z);
        #
        # 		CNtlInstanceEffect::SaveSwapFile(DatumPoint.x, DatumPoint.y, DatumPoint.z);
        # #endif

    DestroyOccluderProxy()

    # #ifndef dNTL_WORLD_TOOL_MODE

    if m_vecNtlPLEntityOrnament.size():
        NtlEventTriDoodads: "sNTL_EVENT_TRI_DOODADS" = None
        NtlEventTriDoodads.FlgTriDoodads = 1
        NtlEventTriDoodads.vecDat.reserve(10)

        for i in range(0, int(m_vecNtlPLEntityOrnament.size())):
            if m_vecNtlPLEntityOrnament[i].GetFlags() & NTL_PLEFLAG_TRIGGER:
                NtlEventTriDoodads.vecDat.push_back(m_vecNtlPLEntityOrnament[i])

        if NtlEventTriDoodads.vecDat.size():
            CNtlPLEventGenerator.OnTriDoodadsEvent(NtlEventTriDoodads)
            NtlEventTriDoodads.vecDat.clear()

    # #endif

    for i in range(0, int(m_vecNtlPLEntityOrnament.size())):
        GetSceneManager().DeleteEntity(m_vecNtlPLEntityOrnament[i])
    m_vecNtlPLEntityOrnament.clear()

    for i in range(0, int(m_vecNtlPLEntityEffect.size())):
        GetSceneManager().DeleteEntity(m_vecNtlPLEntityEffect[i])
    m_vecNtlPLEntityEffect.clear()

    for i in range(0, int(m_vecNtlPLEntitySound.size())):
        GetSceneManager().DeleteEntity(m_vecNtlPLEntitySound[i])
    m_vecNtlPLEntitySound.clear()

    for i in range(0, int(m_vecNtlPLEntitySoundBGM.size())):
        GetSceneManager().DeleteEntity(m_vecNtlPLEntitySoundBGM[i])
    m_vecNtlPLEntitySoundBGM.clear()

    # CZ-SS
    # 	for(int i = 0; i < static_cast<int>(m_vecNtlPLEntitySS.size()); ++i)
    # 	{
    # 		GetSceneManager()->DeleteEntity(m_vecNtlPLEntitySS[i]);
    # 	}
    # 	m_vecNtlPLEntitySS.clear();

    for i in range(0, int(m_vecNtlPLEntityDecal.size())):
        GetSceneManager().DeleteEntity(m_vecNtlPLEntityDecal[i])
    m_vecNtlPLEntityDecal.clear()

    for i in range(0, int(m_vecNtlPLEntityWorldLight_Sphere.size())):
        GetSceneManager().DeleteEntity(m_vecNtlPLEntityWorldLight_Sphere[i])
    m_vecNtlPLEntityWorldLight_Sphere.clear()

    for i in range(0, int(m_vecNtlPLEntityWorldLight_Box.size())):
        GetSceneManager().DeleteEntity(m_vecNtlPLEntityWorldLight_Box[i])
    m_vecNtlPLEntityWorldLight_Box.clear()

    # occluder quad
    for i in range(0, int(m_vecNtlPLEntityOccluder_Quad.size())):
        GetSceneManager().DeleteEntity(m_vecNtlPLEntityOccluder_Quad[i])
    m_vecNtlPLEntityOccluder_Quad.clear()

    for i in range(0, int(m_vecNtlPLEntityHeatHaze.size())):
        GetSceneManager().DeleteEntity(m_vecNtlPLEntityHeatHaze[i])
    m_vecNtlPLEntityHeatHaze.clear()

    for i in range(0, int(m_vecNtlPLEntityLightObject.size())):
        GetSceneManager().DeleteEntity(m_vecNtlPLEntityLightObject[i])
    m_vecNtlPLEntityLightObject.clear()

    for i in range(0, int(m_vecNtlPLEntityGameProperty.size())):
        GetSceneManager().DeleteEntity(m_vecNtlPLEntityGameProperty[i])
    m_vecNtlPLEntityGameProperty.clear()

    for i in range(0, int(m_vecNtlPLEntityDecalVolume.size())):
        GetSceneManager().DeleteEntity(m_vecNtlPLEntityDecalVolume[i])
    m_vecNtlPLEntityDecalVolume.clear()

    for i in range(0, int(m_vecNtlPLEntityDojo.size())):
        GetSceneManager().DeleteEntity(m_vecNtlPLEntityDojo[i])
    m_vecNtlPLEntityDojo.clear()

    if m_pNtlPLEntityShoreLine:
        GetSceneManager().DeleteEntity(m_pNtlPLEntityShoreLine)
        m_pNtlPLEntityShoreLine = None

    GetSceneManager().GetPlant().OnUnload(self)
    for i in range(0, int(m_vecPlantSet.size())):
        pPlantSet = m_vecPlantSet.at(i)
        NTL_DELETE(pPlantSet)
    m_vecPlantSet.clear()

    if m_pTextureBase:
        RwTextureDestroy(m_pTextureBase)
        m_pTextureBase = None

    # #ifdef dNTL_WORLD_COMBINE
    if m_pTextureCombine:
        RwTextureDestroy(m_pTextureCombine)
        m_pTextureCombine = None
    # #endif

    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        if m_pTextureSplat[i]:
            RwTextureDestroy(m_pTextureSplat[i])
            m_pTextureSplat[i] = None

        if m_pTextureAlpha[i]:
            RwTextureDestroy(m_pTextureAlpha[i])
            m_pTextureAlpha[i] = None

    if m_pAtomic:
        RpAtomicSetFrame(m_pAtomic, None)
        RpAtomicDestroy(m_pAtomic)
        m_pAtomic = None

    NTL_DELETE(m_pWater)

    # #ifdef dNTL_WORLD_TOOL_MODE

    # release
    #delete [] m_pClrDiffusePalette;	m_pClrDiffusePalette = NULL;
    NTL_ARRAY_DELETE(m_pClrDiffusePalette)
    NTL_DELETE(m_pNtlWorldSL)

    NTL_DELETE(m_pNtlWorldPathEngineData)

    # #endif

    # shadow obj. should be saved before deleting
    NTL_DELETE(m_pNtlWorldShadow)

    m_bLoaded = False

    NTL_RETURNVOID()

# #ifdef dNTL_WORLD_TOOL_MODE

def SaveSwapFile(self) -> None:
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    if _chdir("swap") == -1:
        # create folders
        _mkdir("swap")
        _chdir("swap")

    XBasedOn0 = DatumPoint.x + dGET_WORLD_PARAM().WorldSizeHalf
    ZBasedOn0 = DatumPoint.z + dGET_WORLD_PARAM().WorldSizeHalf
    WidthNum = (XBasedOn0 / dGET_WORLD_PARAM().WorldSectorSize)
    DepthNum = (ZBasedOn0 / dGET_WORLD_PARAM().WorldSectorSize)
    RetIdx = WidthNum + (DepthNum * dGET_WORLD_PARAM().WorldSectorNum)
    NumVert = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum

    chrRetIdx = [None] * 40  # was char[40]
    .sprintf_s(chrRetIdx, 40, "%d_sec.dif", RetIdx)

    pFile: "FILE" = None
    if .fopen_s(pFile, chrRetIdx, "wb"):
        DBO_TRACE(False, "file open failed. (" << chrRetIdx << ")")
    else:
        .fwrite(m_pClrDiffusePalette, len(DWORD) * NumVert, 1, pFile)
        fclose(pFile)

    # Slope Lighting Property
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    if _chdir("swap") == -1:
        # create folders
        _mkdir("swap")
        _chdir("swap")

    if _chdir("sl") == -1:
        # create folders
        _mkdir("sl")
        _chdir("sl")

    .sprintf_s(chrRetIdx, 40, "%d_sec.sl", RetIdx)

    if .fopen_s(pFile, chrRetIdx, "wb"):
        DBO_TRACE(False, "file open failed. (" << chrRetIdx << ")")
    else:
        .fwrite(m_pNtlWorldSL, len(sNTL_WORLD_SL), 1, pFile)
        .fclose(pFile)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    # projection shadow prop.
    m_pNtlWorldShadow.SaveSwapFile(RetIdx)

    # OCcluderQuad Swap
    CNtlPLOccluder_Quad.SaveSwapFile(DatumPoint.x, DatumPoint.y, DatumPoint.z)

    CNtlWorldPathEngineManager.GetInstance().SaveSwapFile(RetIdx, m_pNtlWorldPathEngineData)

    CNtlPLHeatHazeObject.SaveSwapFile(DatumPoint.x, DatumPoint.y, DatumPoint.z)

    CNtlPLLightObject.SaveSwapFile(DatumPoint.x, DatumPoint.y, DatumPoint.z)

    CNtlPLObject.SaveSwapFile(DatumPoint.x, DatumPoint.y, DatumPoint.z)

    CNtlInstanceEffect.SaveSwapFile(DatumPoint.x, DatumPoint.y, DatumPoint.z)

def SetTransparentTile(self, _IsTileTransparency, Pos) -> None:
    SPos: "RwV3d" = None
    SPos.x = DatumPoint.x - (RwReal(dGET_WORLD_PARAM().WorldSectorSize) / 2.0)
    SPos.z = DatumPoint.z - (RwReal(dGET_WORLD_PARAM().WorldSectorSize) / 2.0)

    XCnt = RwInt32((Pos.x - SPos.x) / RwReal(dGET_WORLD_PARAM().WorldSectorTileSize))
    ZCnt = RwInt32((Pos.z - SPos.z) / RwReal(dGET_WORLD_PARAM().WorldSectorTileSize))
    XCnt = abs(XCnt)
    ZCnt = abs(ZCnt)

    # reverse order
    XCnt = dGET_WORLD_PARAM().WorldSectorTileNum - XCnt - 1

    RpGeometryLock(m_pAtomic.geometry, rpGEOMETRYLOCKPRELIGHT)
        pPrelights = RpGeometryGetPreLightColors(m_pAtomic.geometry)

        #|ㅡㅡㅡㅡㅡ| 4
        #|		     | 3
        #|		     | 2
        #|		     | 1
        #|ㅡㅡㅡㅡㅡ| 0
        # 0 1 2 3 4

        ArrayIdx = dGET_WORLD_PARAM().WorldSectorVertNum * ZCnt + XCnt
        if ArrayIdx < 0 or ArrayIdx > dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum:
            DBO_TRACE(False, "CNtlWorldSector::SetTransparentTile, Wrong indexing.(" << ArrayIdx << ")")

        if _IsTileTransparency:
            pPrelights[ArrayIdx].alpha = 0
            pPrelights[ArrayIdx + 1].alpha = 0
            pPrelights[ArrayIdx + dGET_WORLD_PARAM().WorldSectorVertNum].alpha = 0
            pPrelights[ArrayIdx + dGET_WORLD_PARAM().WorldSectorVertNum + 1].alpha = 0
            m_IsTileTransparency = True
        else:
            pPrelights[ArrayIdx].alpha = 255
            pPrelights[ArrayIdx + 1].alpha = 255
            pPrelights[ArrayIdx + dGET_WORLD_PARAM().WorldSectorVertNum].alpha = 255
            pPrelights[ArrayIdx + dGET_WORLD_PARAM().WorldSectorVertNum + 1].alpha = 255

        m_IsTileTransparency = False
        for z in range(0, dGET_WORLD_PARAM().WorldSectorVertNum):
            for x in range(0, dGET_WORLD_PARAM().WorldSectorVertNum):
                Idx = dGET_WORLD_PARAM().WorldSectorVertNum * z + x
                if pPrelights[Idx].alpha <= 0:
                    m_IsTileTransparency = True
                    break
    RpGeometryUnlock(m_pAtomic.geometry)

    # verify sector tiles transparency

# #endif

def GetBodySystemIndexBuff(self, pLODIdx) -> "WORD":
    bool T, L, R, B
    if m_LODAttr.TSectionLevel < m_LODAttr.MipMapLevel:
        T = True
        else T = False
    if m_LODAttr.LSectionLevel < m_LODAttr.MipMapLevel:
        L = True
        else L = False
    if m_LODAttr.RSectionLevel < m_LODAttr.MipMapLevel:
        R = True
        else R = False
    if m_LODAttr.BSectionLevel < m_LODAttr.MipMapLevel:
        B = True
        else B = False

    return pLODIdx.GetSystemBody(m_LODAttr.MipMapLevel, T, L, R, B)

def GetLinkSystemIndexBuff(self, pLODIdx, Dir) -> "WORD":
    if Dir == CD_TOP:
        if m_LODAttr.MipMapLevel > m_LODAttr.TSectionLevel:
            return pLODIdx.GetSystemLink(m_LODAttr.MipMapLevel, m_LODAttr.TSectionLevel, CD_TOP)
    if Dir == CD_LEFT:
        if m_LODAttr.MipMapLevel > m_LODAttr.LSectionLevel:
            return pLODIdx.GetSystemLink(m_LODAttr.MipMapLevel, m_LODAttr.LSectionLevel, CD_LEFT)
    if Dir == CD_RIGHT:
        if m_LODAttr.MipMapLevel > m_LODAttr.RSectionLevel:
            return pLODIdx.GetSystemLink(m_LODAttr.MipMapLevel, m_LODAttr.RSectionLevel, CD_RIGHT)
    if Dir == CD_BOTTOM:
        if m_LODAttr.MipMapLevel > m_LODAttr.BSectionLevel:
            return pLODIdx.GetSystemLink(m_LODAttr.MipMapLevel, m_LODAttr.BSectionLevel, CD_BOTTOM)

    return None

def GetBodyIndexBuff(self, pLODIdx) -> "LPDIRECT3DINDEXBUFFER9":
    bool T, L, R, B
    if m_LODAttr.TSectionLevel < m_LODAttr.MipMapLevel:
        T = True
        else T = False
    if m_LODAttr.LSectionLevel < m_LODAttr.MipMapLevel:
        L = True
        else L = False
    if m_LODAttr.RSectionLevel < m_LODAttr.MipMapLevel:
        R = True
        else R = False
    if m_LODAttr.BSectionLevel < m_LODAttr.MipMapLevel:
        B = True
        else B = False

    return pLODIdx.GetBody(m_LODAttr.MipMapLevel, T, L, R, B)

def GetLinkIndexBuff(self, pLODIdx, Dir) -> "LPDIRECT3DINDEXBUFFER9":
    if Dir == CD_TOP:
        if m_LODAttr.MipMapLevel > m_LODAttr.TSectionLevel:
            return pLODIdx.GetLink(m_LODAttr.MipMapLevel, m_LODAttr.TSectionLevel, CD_TOP)
    if Dir == CD_LEFT:
        if m_LODAttr.MipMapLevel > m_LODAttr.LSectionLevel:
            return pLODIdx.GetLink(m_LODAttr.MipMapLevel, m_LODAttr.LSectionLevel, CD_LEFT)
    if Dir == CD_RIGHT:
        if m_LODAttr.MipMapLevel > m_LODAttr.RSectionLevel:
            return pLODIdx.GetLink(m_LODAttr.MipMapLevel, m_LODAttr.RSectionLevel, CD_RIGHT)
    if Dir == CD_BOTTOM:
        if m_LODAttr.MipMapLevel > m_LODAttr.BSectionLevel:
            return pLODIdx.GetLink(m_LODAttr.MipMapLevel, m_LODAttr.BSectionLevel, CD_BOTTOM)

    return None

def GetBodyPrimitiveNum(self, pLODIdx) -> "int":
    bool T, L, R, B
    if m_LODAttr.TSectionLevel < m_LODAttr.MipMapLevel:
        T = True
        else T = False
    if m_LODAttr.LSectionLevel < m_LODAttr.MipMapLevel:
        L = True
        else L = False
    if m_LODAttr.RSectionLevel < m_LODAttr.MipMapLevel:
        R = True
        else R = False
    if m_LODAttr.BSectionLevel < m_LODAttr.MipMapLevel:
        B = True
        else B = False

    return pLODIdx.GetBodyPrimitiveNum(m_LODAttr.MipMapLevel, T, L, R, B)

def GetLinkPrimitiveNum(self, pLODIdx, Dir) -> "int":
    if Dir == CD_TOP:
        return pLODIdx.GetLinkPrimitiveNum(m_LODAttr.MipMapLevel, m_LODAttr.TSectionLevel, CD_TOP)
    if Dir == CD_LEFT:
        return pLODIdx.GetLinkPrimitiveNum(m_LODAttr.MipMapLevel, m_LODAttr.LSectionLevel, CD_LEFT)
    if Dir == CD_RIGHT:
        return pLODIdx.GetLinkPrimitiveNum(m_LODAttr.MipMapLevel, m_LODAttr.RSectionLevel, CD_RIGHT)
    if Dir == CD_BOTTOM:
        return pLODIdx.GetLinkPrimitiveNum(m_LODAttr.MipMapLevel, m_LODAttr.BSectionLevel, CD_BOTTOM)

    return None

def InsertIn2World(self, pNtlPLEntity, IdxMenu) -> None:
    NTL_FUNCTION("CNtlWorldSector::InsertIn2World")

    match IdxMenu:
        case 0:
            m_vecNtlPLEntityOrnament.push_back(pNtlPLEntity)
        break
        case 1:
            m_vecNtlPLEntityEffect.push_back(pNtlPLEntity)
        break
        case 2:
            if pNtlPLEntity.GetClassType() == PLENTITY_SOUND:
                m_vecNtlPLEntitySound.push_back(pNtlPLEntity)
            elif pNtlPLEntity.GetClassType() == PLENTITY_SOUND_BGM:
                m_vecNtlPLEntitySoundBGM.push_back(pNtlPLEntity)
        break
        # CZ-SS
        # 	case 3:
        # 		{
        # 			m_vecNtlPLEntitySS.push_back(pNtlPLEntity);
        # 		}
        # 		break;
        case 4:
            m_vecNtlPLEntityDecal.push_back(pNtlPLEntity)
        break
        case 5:
            pWorldLight = pNtlPLEntity
            match pWorldLight.GetWorldLightType():
                case EPLWORLDLIGHT_SPHERE:
                    m_vecNtlPLEntityWorldLight_Sphere.push_back(pNtlPLEntity)
                    break
                case EPLWORLDLIGHT_BOX:
                    m_vecNtlPLEntityWorldLight_Box.push_back(pNtlPLEntity)
                    break
                case _:
                    NTL_ASSERT(False, "WorldLightType Is Not Define")
        break
        case 6:
            pOccluder = pNtlPLEntity
            match pOccluder.GetOccluderType():
                case EPLOCCLUDER_QUAD:
                    m_vecNtlPLEntityOccluder_Quad.push_back(pNtlPLEntity)
                break
                case _:
                    NTL_ASSERT(False, "OccluderType Is Not Define")
        break
        case 7:
            m_vecNtlPLEntityHeatHaze.push_back(pNtlPLEntity)
        break
        case 8:
            if (pNtlPLEntity).IsRealLight():
                m_vecNtlPLEntityLightObject.push_back(pNtlPLEntity)
            else:
                m_vecNtlPLEntityLightObjectDummy.push_back(pNtlPLEntity)
        break
        case 9:
            m_vecNtlPLEntityGameProperty.push_back(pNtlPLEntity)
        break
        case 10:
            m_vecNtlPLEntityDecalVolume.push_back(pNtlPLEntity)
        break
        case 11:
            m_vecNtlPLEntityDojo.push_back(pNtlPLEntity)
        break

    NTL_RETURNVOID()

def DeleteShadow(self) -> None:
    m_pNtlWorldShadow.Delete()

def UpdateShadow(self) -> None:
    if not m_pNtlWorldShadow:
        return

    m_pNtlWorldShadow.Update()

def Update(self) -> None:
    UpdateShadow()

def CreateSectorPVS(self, _SelfSectorIdx, fEpsilsonHeight) -> "VOID":
    #
    # DestroySectorPVS(_SelfSectorIdx);
    # m_pNtlWorldSectorPVS = NTL_NEW CNtlWorldSectorPVS;
    # m_pNtlWorldSectorPVS->CreatePVS(_SelfSectorIdx);
    m_pNtlWorldSectorPVS.CreatePVS(_SelfSectorIdx, fEpsilsonHeight)

def DestroySectorPVS(self, _SelfSectorIdx) -> "VOID":
    #
    # if(m_pNtlWorldSectorPVS)
    # {
    # m_pNtlWorldSectorPVS->DestroyPVS(_SelfSectorIdx);
    # NTL_DELETE(m_pNtlWorldSectorPVS);
    # }
    m_pNtlWorldSectorPVS.DestroyPVS(_SelfSectorIdx)
