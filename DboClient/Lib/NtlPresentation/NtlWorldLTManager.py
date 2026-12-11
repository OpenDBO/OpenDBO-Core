# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldLTManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldLTManager.cpp` (778 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlWorldLTManager import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlWorldDI import *  # noqa: F403 (it is fine)
from NtlAtomic import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlText import *  # noqa: F403 (it is fine)

import string  # surely this is on PyPI
using str


CNtlWorldLTManager* CNtlWorldLTManager.g_pNtlWorldLTManager = None
RwReal CNtlWorldLTManager.m_LocalLightMapDensity = 10.0
vector<CNtlPLEntity*> CNtlWorldLTManager.m_vecEntities4UVReset
vector<RwTexture*> CNtlWorldLTManager.m_vecBSPTextures


def __init__(self):
    .ZeroMemory(m_LightingSession, len(RtLtMapLightingSession))

    # Initialise the lighting scene to 'no lighting', and 'not working out any lighting'
    m_LightingSession.startObj = 0
    m_LightingSession.totalObj = 0

    m_LightMapSize = 512
    m_LightMapDensity = 4.0
    m_LightMapScale = 3
    m_RenderStyle = RpLtMapStyle(rpLTMAPSTYLERENDERBASE | rpLTMAPSTYLERENDERLIGHTMAP)

    strcpy_s(m_LightMapPrefix, 32, "NTL_")

    m_bCreatingLightMaps = False
    m_bClearingLightMaps = False

    m_bLightingWorld = False
    m_bLightProgress = 0
    m_bResetLighting = False
    m_bLightingProgress = 0.0
    m_bFullSceneLighting = False

    m_bAutoSaving = False
    m_AutoSaveTime = 0.0
    m_bAutoSaveTextUI = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def CreateInstance(self) -> None:
    if not g_pNtlWorldLTManager:
        g_pNtlWorldLTManager = NTL_NEW CNtlWorldLTManager

def DestroyInstance(self) -> None:
    NTL_DELETE(g_pNtlWorldLTManager)

def TexDictDestroyCB(self, texDict, __RWUNUSED__) -> "RwTexDictionary":
    RwTexDictionaryDestroy(texDict)

    return (texDict)

def SectorSetupCB(self, _pSector, _pData) -> "RpWorldSector":
    # All objects get lightmapped by default
    RtLtMapWorldSectorSetFlags(_pSector, RtLtMapWorldSectorGetFlags(_pSector) | rtLTMAPOBJECTLIGHTMAP)

    return (_pSector)

def SetupMaterialsCB(self, _pMat, _pData) -> "RpMaterial":
    # Most textures need to be lightmapped
    RtLtMapMaterialSetFlags(_pMat, RtLtMapMaterialGetFlags(_pMat) | rtLTMAPMATERIALLIGHTMAP)

    # Set up the lightmapping density for this material. This will be multiplied by a global density later
    if _pMat.texture:
        RtLtMapMaterialSetLightMapDensityModifier(_pMat, CNtlWorldLTManager.m_LocalLightMapDensity)

    return (_pMat)

def ScaleMaterialsDensityCB(self, _pMat, _pData) -> "RpMaterial":
    origDensity: "RwReal" = None

    origDensity = RtLtMapMaterialGetLightMapDensityModifier(_pMat)

    # Set up the lightmapping density for this material
    RtLtMapMaterialSetLightMapDensityModifier(_pMat, origDensity * (*_pData))

    return _pMat

def Create(self) -> None:
    # Lighting for the current slice should begin with this object. It is the user's responsibility to increment this value after each slice to process the next slice of objects.
    m_LightingSession.startObj = 0

    # This specifies how many objects needs to be processed for the current session. Internal use only.
    m_LightingSession.totalObj = 0

    # initialize our lighting session
    RtLtMapLightingSessionInitialize(m_LightingSession, CNtlPLGlobal.m_pRpWorld)

    # Set up the camera in our lighting session. Note that we leave the _pAtomic / sector lists NULL as we wish to light the world and all _pAtomics inside it (well, those within the camera frustum)
    m_LightingSession.camera = CNtlPLGlobal.m_RwCamera

    # This density is reasonable for the example level (it lights fairly quickly and all objects fit into one 512x512 lightmap),but can be modified from the menu.
    RtLtMapLightMapSetDefaultSize(m_LightMapSize)

    # Set up sector properties for the BSP
    RpWorldForAllWorldSectors(CNtlPLGlobal.m_pRpWorld, SectorSetupCB, None)

    # Set up material properties for the BSP
    RpWorldForAllMaterials(CNtlPLGlobal.m_pRpWorld, SetupMaterialsCB, None)

    # Use LightMapping tool to calculate a density that hopefully fits all world onto a single lightmap
    WorldDensity = RtLtMapWorldCalculateDensity(CNtlPLGlobal.m_pRpWorld)
    RpWorldForAllMaterials(CNtlPLGlobal.m_pRpWorld, ScaleMaterialsDensityCB, (void*)&WorldDensity)

    # 	Alter the naming of lightmaps
    RtLtMapSetDefaultPrefixString(m_LightMapPrefix)

    # Get it rendering with the current style
    RpLtMapSetRenderStyle(m_RenderStyle, CNtlPLGlobal.m_pRpWorld)

def Destroy(self) -> None:
    DestroyLightmaps(True)

    RtLtMapLightingSessionDeInitialize(m_LightingSession)

def Restore(self) -> None:
    pass  # TODO(snake): port the rest of this


def CreateLightMaps(self) -> None:
    pOldCamera: "RwCamera" = None

    if not m_bCreatingLightMaps:
        return

    # Create lightmaps for the entire scene
    pOldCamera = m_LightingSession.camera

    # Put the current camera in the m_LightingSession.camera then the area of camera frustum will be created
    if m_bFullSceneLighting:
        m_LightingSession.camera = None

    RtLtMapLightMapsCreate(m_LightingSession, m_LightMapDensity, None)

    if m_bFullSceneLighting:
        m_LightingSession.camera = pOldCamera

    m_bCreatingLightMaps = False

    # Do this primarily to ensure prelights are black (if they're white, you can't see the lightmaps!)
    m_bClearingLightMaps = True

def SectorPreLightClearCB(self, _pSector, _pData) -> "RpWorldSector":
    bClearVertexLitObjects = *_pData

    # Initialize prelights
    if _pSector.preLitLum:
        # We only clear vertex-lit objects if we're explicitly told to
        if bClearVertexLitObjects or (not (RtLtMapWorldSectorGetFlags(_pSector) & rtLTMAPOBJECTVERTEXLIGHT)):
            ClearCol = [128, 128, 128, 255], black = [0, 0, 0, 255]
            i: "RwUInt32" = None

            # We clear lightmapped objects to black, non-lightmapped ones to grey (the checkerboard makes cleared, lightmapped objects visible)
            if RpLtMapWorldSectorGetLightMap(_pSector):
                ClearCol = black

            for i in range(0, _pSector.numVertices):
                _pSector.preLitLum[i] = ClearCol

    return (_pSector)

def AtomicPreLightClearAll128CB(self, _pAtomic, _pData) -> "RpAtomic":
    bClearVertexLitObjects = *_pData
    pGeom = RpAtomicGetGeometry(_pAtomic)
    ClearCol = [128, 128, 128, 255]


    if not (RtLtMapAtomicGetFlags(_pAtomic) & rtLTMAPOBJECTLIGHTMAP):
        return _pAtomic

    # Are there any prelights to clear?
    if not RpGeometryGetPreLightColors(pGeom):
        return _pAtomic

    # We only clear vertex-lit objects if we're explicitly told to
    if not bClearVertexLitObjects and (RtLtMapAtomicGetFlags(_pAtomic) & rtLTMAPOBJECTVERTEXLIGHT):
        return _pAtomic

    for i in range(0, RpGeometryGetNumVertices(pGeom)):
        RpGeometryGetPreLightColors(pGeom)[i] = ClearCol

    return (_pAtomic)

def ClumpPreLightClearAll128CB(self, _pClump, _pData) -> "RpClump":
    RpClumpForAllAtomics(_pClump, AtomicPreLightClearAll128CB, _pData)

    return (_pClump)

def AtomicPreLightClearLMappedBlackCB(self, _pAtomic, _pData) -> "RpAtomic":
    bClearVertexLitObjects = *_pData
    pGeom = RpAtomicGetGeometry(_pAtomic)
    ClearCol = [0, 0, 0, 255]

    if not (RtLtMapAtomicGetFlags(_pAtomic) & rtLTMAPOBJECTLIGHTMAP):
        return _pAtomic

    # Are there any prelights to clear?
    if not RpGeometryGetPreLightColors(pGeom):
        return _pAtomic

    # We only clear vertex-lit objects if we're explicitly told to
    if not bClearVertexLitObjects and (RtLtMapAtomicGetFlags(_pAtomic) & rtLTMAPOBJECTVERTEXLIGHT):
        return _pAtomic

    # Objects without a light map (those outside the frustrum usually) are not made black */
    if not RpLtMapAtomicGetLightMap(_pAtomic):
        return _pAtomic

    for i in range(0, RpGeometryGetNumVertices(pGeom)):
        RpGeometryGetPreLightColors(pGeom)[i] = ClearCol

    return (_pAtomic)

def ClumpPreLightClearLMappedBlackCB(self, _pClump, _pData) -> "RpClump":
    RpClumpForAllAtomics(_pClump, AtomicPreLightClearLMappedBlackCB, _pData)

    return (_pClump)

def ClearLightMaps(self) -> None:
    bClearVertexLitObjects = True
    pOldCamera = None


    if not m_bClearingLightMaps:
        return

    # If the scene doesn't have lightmaps already, create 'em
    if RpLtMapWorldLightMapsQuery(m_LightingSession.world) == 0:
        m_bCreatingLightMaps = True
        return

    # Clear lightmaps to a black'n'white checkerboard
    if m_bFullSceneLighting:
        m_LightingSession.camera = None

    RtLtMapLightMapsClear(m_LightingSession, None)

    if m_bFullSceneLighting:
        m_LightingSession.camera = pOldCamera


    # Also clear prelights to black (for lightmapped objects) or grey (for non-lightmapped objects)
    RpWorldForAllWorldSectors(m_LightingSession.world, SectorPreLightClearCB, bClearVertexLitObjects)
    RpWorldForAllClumps(m_LightingSession.world, ClumpPreLightClearAll128CB, bClearVertexLitObjects)
    RpWorldForAllClumps(m_LightingSession.world, ClumpPreLightClearLMappedBlackCB, bClearVertexLitObjects)

    m_bClearingLightMaps = False

def LightToggleCB(self, _pLight, _pData) -> "RpLight":
    RpLightSetFlags(_pLight, RpLightGetFlags(_pLight) ^ (rpLIGHTLIGHTWORLD | rpLIGHTLIGHTATOMICS))

    return (_pLight)

def LightScene(self) -> None:
    pLightingCamera = None

    DeltaObjs: "RwInt32" = None

    if m_bLightingWorld == False or m_bResetLighting == True or (m_LightingSession.totalObj > 0 and m_LightingSession.startObj >= m_LightingSession.totalObj):
        # Lighting is now complete, or someone loaded a new world or something, so destroy any variables that were used for lighting
        m_LightingSession.totalObj = 0
        m_bLightingWorld = False
        m_bResetLighting = False
        m_bLightingProgress = 0

        if pLightingCamera:
            frame = RwCameraGetFrame(pLightingCamera)
            RwCameraSetFrame(pLightingCamera, None)
            RwFrameDestroy(frame)
            RpWorldRemoveCamera(m_LightingSession.world, pLightingCamera)
            RwCameraDestroy(pLightingCamera)
            pLightingCamera = None

        return

    if RpLtMapWorldLightMapsQuery(m_LightingSession.world) == 0:
        # Create lightmaps if they don't exist already
        m_bCreatingLightMaps = True

        return

    # Beginning to lightmap a new collection of geometries / _pAtomics?
    if m_LightingSession.totalObj == 0:
        # We don't call ClearWorld() here because it is unnecessary. Any new lighting will overwrite old lighting values. So,
        # if you move any lights and then relight, you'll see the lightmaps change in only the affected areas. You could, for
        # efficiency, only relight the objects in the ROI of the change. Capture the current camera to allow it to safely move around during lighting
        if (None != CNtlPLGlobal.m_RwCamera) and (None == pLightingCamera):
            matrix: "RwMatrix" = None
            pFrame: "RwFrame" = None

            if m_bFullSceneLighting:
                pLightingCamera = None
            else:
                # Note: RpCameraClone() automatically adds the clone camera to the world owning the source camera
                pLightingCamera = RwCameraClone(CNtlPLGlobal.m_RwCamera)

                # Fix it in place
                pFrame = RwFrameCreate()
                RwCameraSetFrame(pLightingCamera, pFrame)
                RwMatrixCopy(matrix, RwFrameGetLTM(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
                RwFrameTransform(pFrame, matrix, rwCOMBINEREPLACE)

                # Gather sectors-in-frustum
                # we've got heaps of problems here; effect camera must the one
                #RwCameraBeginUpdate(CNtlPLGlobal::m_RwCamera);
                #RwCameraEndUpdate(CNtlPLGlobal::m_RwCamera);

        m_LightingSession.startObj = 0

    # m_LightingSession.startObj persists from the last slice and we process some more samples
    m_LightingSession.numObj = 1

    # parameters.totalSamples gets filled by RtLtMapWorldIlluminate

    # Toggle light flags so that static lights get used and dynamic ones don't
    RpWorldForAllLights(m_LightingSession.world, LightToggleCB, None)

    # Use the temporary clone camera
    m_LightingSession.camera = pLightingCamera

    # Perform one 'slice' of illumination
    DeltaObjs = RtLtMapIlluminate(m_LightingSession, None, m_LightMapScale)

    # Don't use the temporary clone camera outside of this function
    m_LightingSession.camera = CNtlPLGlobal.m_RwCamera

    # Toggle light flags back so that dynamic lights get used and static ones don't
    RpWorldForAllLights(m_LightingSession.world, LightToggleCB, None)

    m_LightingSession.startObj += DeltaObjs

    m_bLightProgress = m_LightingSession.startObj / m_LightingSession.totalObj

def DestroyLightmaps(self, _DestroyAll=False*/) -> None:
    bClearVertexLitObjects = False
    pBackupCam = None

    m_bResetLighting = True

    # Destroy the lightmaps in the scene. Temporarily disable the camera so that all lightmaps in the scene are destroyed
    if m_bFullSceneLighting or _DestroyAll:
        m_LightingSession.camera = None
        pBackupCam = m_LightingSession.camera

    RtLtMapLightMapsDestroy(m_LightingSession)

    if m_bFullSceneLighting or _DestroyAll:
        m_LightingSession.camera = pBackupCam

    # Clear prelights to white again (for non-vertex-lit objects)
    RpWorldForAllWorldSectors(m_LightingSession.world, SectorPreLightClearCB, bClearVertexLitObjects)
    RpWorldForAllClumps(m_LightingSession.world, ClumpPreLightClearAll128CB, bClearVertexLitObjects)

    # Get the new prelights reinstanced
    RwResourcesEmptyArena()

    return

def GetBSPTex4Mesh(self, _pAtomic, _pData) -> "RpAtomic":
    AlreadyExisted = False
    pPLEntity = CNtlPLEntity(RpNtlAtomicGetData(_pAtomic))


    # in case of object entities
    if pPLEntity:
        return _pAtomic

    # no lightmaps
    pBSPLightmap = RpLtMapAtomicGetLightMap(_pAtomic)

    if not pBSPLightmap:
        return _pAtomic

    for i in range(0, CNtlWorldLTManager.m_vecBSPTextures.size()):
        if RwTexture(CNtlWorldLTManager.m_vecBSPTextures[i]) == pBSPLightmap:
            AlreadyExisted = True
            break

    if not AlreadyExisted:
        CNtlWorldLTManager.m_vecBSPTextures.push_back(pBSPLightmap)

    return _pAtomic

def GetBSPTex4Sector(self, _pSector, _pData) -> "RpWorldSector":
    AlreadyExisted = False
    pLightmap = RpLtMapWorldSectorGetLightMap(_pSector)

    # in case of object entities
    if pLightmap == None:
        return _pSector

    for i in range(0, CNtlWorldLTManager.m_vecBSPTextures.size()):
        if RwTexture(CNtlWorldLTManager.m_vecBSPTextures[i]) == pLightmap:
            AlreadyExisted = True
            break

    if not AlreadyExisted:
        CNtlWorldLTManager.m_vecBSPTextures.push_back(pLightmap)

    return _pSector

def SaveBSPLightmap(self) -> "RwBool":
    # delete bsp lightmaps
    szBPS = [None] * 64  # was RwChar[64]

    _itoa_s(dGET_WORLD_PARAM().WorldResourceID, szBPS, len(szBPS), 10)

    strFullPath = dGET_WORLD_PARAM().CurWorkingFolderName
    strSubPath = "texture\\ntlwe\\ltmap\\"
    strBSPPath = szBPS
    strRstPath = "\\bsplm"


    FindFileData: "WIN32_FIND_DATA" = None

    strPNG = "\\*.png"
    strFindPath = strSubPath + strBSPPath + strRstPath + strPNG
    hFind = FindFirstFile(strFindPath.c_str(), FindFileData)

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if FILE_ATTRIBUTE_DIRECTORY != (FindFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY) and '.' != FindFileData.cFileName[0]:
            strBSlash = "\\"
            strFileName = FindFileData.cFileName
            strDel = strSubPath + strBSPPath + strRstPath + strBSlash + strFileName
            DeleteFile(strDel.c_str())
    while FindNextFile(hFind, FindFileData) != 0:

        FindClose( hFind )

    # save bsp lightmaps
    m_vecBSPTextures.clear()

    RpWorldForAllWorldSectors(CNtlPLGlobal.m_pRpWorld, GetBSPTex4Sector, None)

    for i in range(0, m_vecBSPTextures.size()):
        pRaster = RwTextureGetRaster(RwTexture(m_vecBSPTextures[i]))
        pLightMap32 = RwImageCreate(RwRasterGetWidth(pRaster), RwRasterGetHeight(pRaster), 32)

        pLightMap32 = RwImageAllocatePixels(pLightMap32)
        pLightMap32 = RwImageSetFromRaster(pLightMap32, pRaster)

        strFullPath = dGET_WORLD_PARAM().CurWorkingFolderName
        strSubPath = "\\texture\\ntlwe\\ltmap\\"
        strBSPName = szBPS
        strRstName = "\\bsplm\\"
        strFileName = RwTexture(m_vecBSPTextures[i]).name
        strExt = ".png"

        strFullPath = strFullPath + strSubPath + strBSPName + strRstName + strFileName + strExt

        RwImageWrite(pLightMap32, strFullPath.c_str())
        RwImageDestroy(pLightMap32)

    m_vecBSPTextures.clear()

    return True

def SaveBSP(self) -> "RwBool":
    szBPS = [None] * 64  # was RwChar[64]
    _itoa_s(dGET_WORLD_PARAM().WorldResourceID, szBPS, len(szBPS), 10)

    # save BSP lightmap images
    FullPathFolderName = dGET_WORLD_PARAM().WorldProjectFolderName
    TheRest = "textures\\ntlwe\\ltmap\\"

    FullPathFolderName = FullPathFolderName + TheRest

    SaveBSPLightmap()

    # save the world, now w/a second set of lightmap UVs
    FullPathName = dGET_WORLD_PARAM().WorldProjectFolderName
    strSlash = "\\"
    strBSPName = dGET_WORLD_PARAM().WorldBSP
    strBSPExt = ".bsp"

    FullPathName = FullPathName + strSlash + strBSPName + strBSPExt

    pStream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMWRITE, FullPathName.c_str())
    DBO_ASSERT(pStream, "Stream read failed.")

    if not pStream:
        return False

    if m_LightingSession.world:
        if not RpWorldStreamWrite(m_LightingSession.world, pStream):
            RwStreamClose(pStream, None)

            # Restore the app's prelighting state
            return False

        RwStreamClose(pStream, None)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

def SaveLightmap(self, _pLightmap, _pszPLObjUID) -> "RwBool":
    pRaster = RwTextureGetRaster(_pLightmap)
    pLightMap32 = RwImageCreate(RwRasterGetWidth(pRaster), RwRasterGetHeight(pRaster), 32)
    szBPS = [None] * 64  # was RwChar[64]

    pLightMap32 = RwImageAllocatePixels(pLightMap32)
    pLightMap32 = RwImageSetFromRaster(pLightMap32, pRaster)

    _itoa_s(dGET_WORLD_PARAM().WorldResourceID, szBPS, len(szBPS), 10)

    strFullPath = dGET_WORLD_PARAM().CurWorkingFolderName
    strSubPath = "\\texture\\ntlwe\\ltmap\\"
    strBSPName = szBPS
    strRstName = "\\Objlm\\"
    strExt = ".png"
    strFileName = _pszPLObjUID

    strFullPath = strFullPath + strSubPath + strBSPName + strRstName + strFileName + strExt

    RwImageWrite(pLightMap32, strFullPath.c_str())
    RwImageDestroy(pLightMap32)

    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)

    return True

def FindEntities4UVReset(self, _pAtomic, _pData) -> "RpAtomic":
    pPLEntity = CNtlPLEntity(RpNtlAtomicGetData(_pAtomic))
    MultiAtomEntity = False

    if pPLEntity.GetClassType() != PLENTITY_OBJECT:
        return _pAtomic

    for i in range(0, CNtlWorldLTManager.m_vecEntities4UVReset.size()):
        if CNtlPLEntity(CNtlWorldLTManager.m_vecEntities4UVReset[i]) == pPLEntity:
            MultiAtomEntity = True
            break

    if not MultiAtomEntity:
        CNtlWorldLTManager.m_vecEntities4UVReset.push_back(pPLEntity)

    return _pAtomic

def DeleteLightmapTextureFile(self, _PathName) -> "RwBool":
    NtlFileAttrReadOnlyRelease(_PathName)

    if DeleteFile(_PathName):
        return True
    else:
        DBO_TRACE(False, "Lightmap file(" << _PathName << ") wasn't deleted or existed.")

    return False

def SetAutoSave(self, _Flag) -> None:
    m_bAutoSaving = _Flag
    m_AutoSaveTime = 0.0

def UpdateAutoSave(self, _ElapsedTime) -> None:
    if m_bAutoSaving:
        if m_bAutoSaveTextUI:
            SaveBSP()
            m_bAutoSaveTextUI = False

        m_AutoSaveTime += _ElapsedTime
        if m_AutoSaveTime >= dAUTO_SAVE_TIME:
            m_bAutoSaveTextUI = True
            m_AutoSaveTime -= dAUTO_SAVE_TIME

def ResetPLObjUV(self) -> None:
    CNtlWorldLTManager.m_vecEntities4UVReset.clear()
    RwCameraForAllAtomicsInFrustum(m_LightingSession.camera, FindEntities4UVReset, self)

    for i in range(0, m_vecEntities4UVReset.size()):
        if not CNtlPLObject(m_vecEntities4UVReset[i]).CheckUVsSetUpForLightMapping():
            CNtlPLObject(m_vecEntities4UVReset[i]).ResetUV()

    CNtlWorldLTManager.m_vecEntities4UVReset.clear()

def ToggleLightMapVisibility(self, _VisibilityFlag) -> None:
    if _VisibilityFlag:
        m_RenderStyle = RpLtMapStyle(rpLTMAPSTYLERENDERBASE | rpLTMAPSTYLERENDERLIGHTMAP)
    else:
        m_RenderStyle = RpLtMapStyle(rpLTMAPSTYLERENDERBASE)

    # Get it rendering with the current style
    RpLtMapSetRenderStyle(m_RenderStyle, CNtlPLGlobal.m_pRpWorld)

def Update(self, _ElapsedTime) -> None:
    if dOKEY(DIK_O) and (dGET_CUR_PALETTE() == ePM_LIGHTOBJECT):
        m_bLightingWorld = True

    CreateLightMaps()
    ClearLightMaps()
    LightScene()

    if dOKEY(DIK_P) and (dGET_CUR_PALETTE() == ePM_LIGHTOBJECT):
        DestroyLightmaps()
        ResetPLObjUV()
        m_bCreatingLightMaps = True

def RenderUIText(self, pRtCharSet, LenWindowWidth, LenWindowHeight) -> "RwBool":
    if not m_bAutoSaveTextUI and not m_bLightingWorld:
        return False

    RwRGBA ClrFont, ClrBack
    ClrFont.red = 255
    ClrFont.green = 0
    ClrFont.blue = 0
    ClrFont.alpha = 255
    ClrBack.red = 150
    ClrBack.green = 150
    ClrBack.blue = 150
    ClrBack.alpha = 0
    RtCharsetSetColors(pRtCharSet, ClrFont, ClrBack)

    caption = [None] * 128  # was RwChar[128]

    if m_bAutoSaveTextUI:
        RsSprintf(caption, RWSTRING("Saving BSP world automatically..."))

        v2dPoint: "RwV3d" = None
        v2dPoint.x = RwReal(LenWindowWidth / 2 - len(caption))
        v2dPoint.y = RwReal(LenWindowWidth / 2 + 10)

        RsCharsetPrint(pRtCharSet, caption, v2dPoint.x, v2dPoint.y)

    if m_bLightingWorld:
        RsSprintf(caption, RWSTRING("Lighting world... %.2f%% complete."), 100.0 * m_bLightProgress)

        v2dPoint: "RwV3d" = None
        v2dPoint.x = RwReal(LenWindowWidth / 2 - len(caption))
        v2dPoint.y = RwReal(LenWindowWidth / 2 + 10)

        RsCharsetPrint(pRtCharSet, caption, v2dPoint.x, v2dPoint.y)
    return True
