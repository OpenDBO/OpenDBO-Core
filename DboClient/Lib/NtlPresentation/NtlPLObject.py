# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLObject.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLObject.cpp` (8917 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLEntityFreeList import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlProfiler import *  # noqa: F403 (it is fine)
from NtlPLResource import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLObjectProperty import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLEntityRenderHelpers import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlSoundMessage import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)
from NtlEffectApi import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLMaterialExtWrapper import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)
from NtlAtomic import *  # noqa: F403 (it is fine)
from NtlWorldShadow import *  # noqa: F403 (it is fine)
from NtlPLEntityBlend import *  # noqa: F403 (it is fine)
from NtlPLWorldState import *  # noqa: F403 (it is fine)
from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)
from NtlPLFog import *  # noqa: F403 (it is fine)
from NtlWorldInterface import *  # noqa: F403 (it is fine)
from NtlPLOccluder_Base import *  # noqa: F403 (it is fine)
from NtlPLOptionManager import *  # noqa: F403 (it is fine)
from rtltmap import *  # noqa: F403 (it is fine)
from NtlWorldLTManager import *  # noqa: F403 (it is fine)
from NtlPLEmblemMaker import *  # noqa: F403 (it is fine)
from NtlPLLightObject import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager4RWWorld import *  # noqa: F403 (it is fine)

from NtlPLCullingScheduling import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

def __init__(self):
    m_pProperty = None
    m_pClumpResource = None
    m_pUVAnim = None
    m_pBaseHierarchy = None
    m_pAnimResource = None
    m_bAnimPlay = False
    m_bHaveAnim = False

    m_fAnimSpeed = 1.

    ZeroMemory( m_vWorldPosition, len( RwV3d ) )
    ZeroMemory( m_vModelAngle, len( RwV3d ) )

    m_vModelScale.x = m_vModelScale.y = m_vModelScale.z = 1.0

    SetLayer(PLENTITY_LAYER_RWWORLD)
    SetMinimapLayer(NTL_PLEFLAG_MINIMAP_LAYER_ONE)
    SetClassType(PLENTITY_OBJECT)
    SetFlags(NTL_PLEFLAG_ATTACH | NTL_PLEFLAG_NOTUPDATE | NTL_PLEFLAG_FADE | NTL_PLEFLAG_COLLISION)

    m_sColor.red = 255
    m_sColor.green = 255
    m_sColor.blue = 255
    m_sColor.alpha = 255

    m_sAddColor.red = 0
    m_sAddColor.green = 0
    m_sAddColor.blue = 0
    m_sAddColor.alpha = 255

    m_eFadeState = FADE_VISIBLE
    m_fFadeTime = 0.0

    m_bActiveUpdate = False
    m_bLoadMap = True

    m_pAnimLayer = None
    m_pInstanceAnimTable = None
    m_uiCurAnimKey = INVALID_DWORD

    m_uiMilepostTextID = None
    m_pFadeBlend = None
    m_pToonData = None

    m_uiObjectSerialID = None

    m_pSchedulingLMProp = None

    m_pDojoEntity = None

    m_pObjectType = None

    ZeroMemory(m_bbox, len(RwBBox))

    m_vecNtlWorldShadow.clear()
    m_vecNtlWorldShadow.reserve(4)

    # #ifndef dNTL_WORLD_CULLING_NEW
    GetNtlPLCullingScheduler().AddCulling(self)
    # #endif

def __del__(self):
    # #ifndef dNTL_WORLD_CULLING_NEW
    GetNtlPLCullingScheduler().RemoveCulling(GetClassType(), self)
    # #endif

    m_vecNtlWorldShadow.clear()

    FreeSchedulingLTProp()

def new(size) -> "void* CNtlPLObject.operator":
    NTL_FUNCTION("CNtlPLObject::operator new")

    NTL_RETURN(CNtlPLEntityFreeList.Alloc(PLENTITY_OBJECT))

def delete(pObj) -> "void CNtlPLObject.operator":
    CNtlPLEntityFreeList.Free(PLENTITY_OBJECT, pObj)

def CreateScheduling(self, pParam) -> "RwBool":
    NTL_FUNCTION("CNtlPLObject::CreateScheduling")

    DBO_ASSERT(pParam != None, "null create param")
    if pParam:
        pObjectParam = pParam
        m_bLoadMap = pObjectParam.bLoadMap
        RwV3dAssign(m_vWorldPosition, pParam.pPos)

    strDff = CNtlPLObjectProperty.m_strMeshPath + m_pProperty.m_strDffFile
    if m_pProperty.m_strDffFile.c_str() != None and rwstrlen( m_pProperty.m_strDffFile.c_str() ) > 0:
        CNtlPLResourceManager.GetInstance().LoadSchedulingClump( strDff.c_str(), CNtlPLObjectProperty.m_strTexPath.c_str(), self )

    NTL_RETURN( True )

def CreateThreadSafe(self) -> "RwBool":
    NTL_SPROFILE("CNtlPLObject::CreateThreadSafe")

    Helper_SetClumpAllAtomics(GetClump(), m_vecAtomicList)
    Helper_GetBoneList(GetClump(), m_mapFrame)  # Bone List占쏙옙 占쏙옙占쏙옙占쏙옙 占싻댐옙.

    # Anim占쏙옙 占쏙옙占쏙옙占싼댐옙
    if m_pProperty.m_strAnimFileName.size() > 0:
        SetAnimation(m_pProperty.m_strAnimFileName.c_str())

    # Ʈ���� �ִϸ��̼��� ����Ȱ� ������ �����Ѵ�.
    m_sScheduleInfo.bLoadComplete = True
    if m_sScheduleInfo.uiAnimKey > 0:
        SetTriggerAnimation(m_sScheduleInfo.uiAnimKey, m_sScheduleInfo.fAnimStartTime, m_sScheduleInfo.bAnimLoop)


    # UVAnim占쏙옙 Clump占쏙옙 占쏙옙占쏙옙占싼댐옙.
    if m_pUVAnim:
        m_pUVAnim.SetClump(GetClump())
        m_pUVAnim.SetUVAnimSpeed(m_pProperty.GetUVAnimSpeed())

        m_bHaveAnim = True
        m_bAnimPlay = True

    # bbox Update
    m_bbox = GetTriggerAABBInfo()

    if m_pProperty.GetCollision():
        SetFlags(GetFlags() | NTL_PLEFLAG_PECOLLISION)

    if m_pProperty.GetEnableShadow():
        SetFlags(GetFlags() | NTL_PLEFLAG_SHADOW)

    # clump占쏙옙 占쏙옙占쏙옙 atomic
    if GetClump() != None:
        # Toon
        CheckToonData()

        for i in range(0, m_vecAtomicList.size()):
            pAtomic = m_vecAtomicList[i].pData
            RpNtlAtomicSetRenderCallBack( pAtomic, RpAtomicGetRenderCallBack(pAtomic) )
            RpAtomicSetRenderCallBack(pAtomic, CNtlPLObject.RenderCallBack)
            RpNtlAtomicSetData(pAtomic, self)

            # ����ó�� UV�ִϸ� ���� ������Ʈ�� FX����������, ȯ����� ������ �־ FX������������ ������ ������
            # 占쌔울옙 if(!RpMaterialUVAnimExists(pMaterial))占쏙옙占쏙옙 占쏙옙占싼뱄옙 체크占싹므뤄옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쌍쇽옙처占쏙옙占쌌니댐옙.
            # ȯ���, UV�ִϵ��� ���� ������Ʈ�� ������ ����ٸ� �̺κ��� �ٽ� �ѹ� ������ �Ǿ� �մϴ�.
            # �ּ��� Ǯ�� �Ǹ� UV�� ȯ����� ���� ������Ʈ�� �����ҽ� ������������ Ʋ���Ƿ� addcolor���� �ʽ��ϴ�.
            # - 占쏙옙占쏙옙
            #if(pAtomic->pipeline == NULL && m_pUVAnim == NULL)
            if pAtomic.pipeline == None:
                pGeom = RpAtomicGetGeometry(pAtomic)
                if pGeom != None:
                    nNumMat = RpGeometryGetNumMaterials(pGeom)
                    for i in range(0, nNumMat):
                        pMaterial = RpGeometryGetMaterial(pGeom, i)
                        if pMaterial != None:
                            if not RpMaterialUVAnimExists(pMaterial):
                                NtlMatExtSetPipeline(pAtomic)


        RwMatrixSetIdentity(RwFrameGetMatrix(RpClumpGetFrame(GetClump())))

        RpNtlClumpSetData( GetClump(), self )

        SetTransform()

        # BBox Update
        m_bbox = GetTriggerAABBInfo()

        CalcBoundingSphere()

    if GetNtlResourceManager().IsLoadScheduling():
        if GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
            LoadLightmap(None)

        AttachLightObject()

    # 占쏙옙占쏙옙占쏙옙 占쏙옙체占쏙옙 占쏙옙占쏙옙占싹곤옙 占쏙옙占쏙옙트占쏙옙 占쌩곤옙占싼댐옙.
    m_pFadeBlend = GetAlphaBlendController().AddAlpha(1.0)

    # Link Effect占쏙옙 占쏙옙占쏙옙占싼댐옙.
    for i in range(0, m_pProperty.m_vLinkEffect.size()):
        pEventLinkEffect = m_pProperty.m_vLinkEffect[i]
        m_LinkEffectInstance.AttachLinkEffect(self, pEventLinkEffect)
    if not m_pProperty.m_vLinkEffect.empty():
        Update(0.0)  # ��ũ����Ʈ�� ������ ���ʿ� ������Ʈ�� �ѹ� ����� �Ѵ�. (Effect�� Object���� Updateȣ���� ������ ����)

    # Sound�� ����Ѵ�.
    if strlen(m_pProperty.GetSoundProp().chSoundName) > 0:
        tSoundParam: "sNtlSoundPlayParameta" = None
        tSoundParam.iChannelGroup = CHANNEL_GROUP_OBJECT_MUSIC
        tSoundParam.pcFileName = m_pProperty.GetSoundProp().chSoundName
        tSoundParam.bLoop = True
        tSoundParam.fVolume = m_pProperty.GetSoundProp().fSoundVolume * 0.01
        tSoundParam.fPitch = m_pProperty.GetSoundProp().fSoundPitchMin
        tSoundParam.fXPos = m_vWorldPosition.x
        tSoundParam.fYPos = m_vWorldPosition.y
        tSoundParam.fZPos = m_vWorldPosition.z
        tSoundParam.fMinDistance = m_pProperty.GetSoundProp().fSoundDist
        tSoundParam.fMaxDistance = m_pProperty.GetSoundProp().fSoundDecayDist

        GetSoundManager().Play(tSoundParam)

        AddLoopSound(tSoundParam.hHandle)

    # 처占쏙옙 占십울옙 占쏙옙占쌉시울옙 占쏙옙타占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙트占쏙옙占쏙옙 Fade 효占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占십는댐옙.
    if m_bLoadMap or (not GetSceneManager().GetDistanceFilterEnable()):
        m_eFadeState = FADE_VISIBLE
    else:
        m_eFadeState = FADE_NOT_VISIBLE
        m_pFadeBlend.SetWeight(0.0)
        SetWeightAlpha(0.0)

    CreateOccluderProxy()

    UpdateRpSectorOBBCheck()

    m_bActiveUpdate = True

    NTL_RPROFILE(True)
    #return TRUE;

def CreateOccluderProxy(self) -> "RwBool":
    # #ifdef dNTL_WORLD_CULLING_NEW
    # +1 == Bounding Sphere Check�� ���ؼ� ����Ѵ�.
    return COccluderProxy.CreateOccluderProxy(0.5, m_vecAtomicList.size() + 1)
    # #else
    if m_bHaveAnim:
        return COccluderProxy.CreateOccluderProxy(0.5, m_vecAtomicList.size())
    else:  # Animetion 占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙 Entity Bounding Sphere占쏙옙 처占쏙옙占싼댐옙.
        return COccluderProxy.CreateOccluderProxy(0.5, 1)
    # #endif


def SaveLightmap(self, pFile) -> "RwBool":
    pCurAtomic: "RpAtomic" = None
    pCurTexture: "RwTexture" = None
    UVCnt: "RwInt32" = None
    pTexCoords4Second: "RwTexCoords" = None
    szAtomName = [0,]
    szLMTexName = [0,]
    TotAtomicCnt = m_vecAtomicList.size()
    LitmapExisted: "RwBool" = None

    uiLtMapObjectFlags = GetLightMapObjectFlags()
    uiLtMapMaterialFlags = GetLightMapMaterialFlags()

    fwrite(uiLtMapObjectFlags, len(RwUInt32), 1, pFile)
    fwrite(uiLtMapMaterialFlags, len(RwUInt32), 1, pFile)

    fwrite(TotAtomicCnt, len(RwInt32), 1, pFile)
    for i in range(0, TotAtomicCnt):
        pCurAtomic = m_vecAtomicList[i].pData
        pCurTexture = RpLtMapAtomicGetLightMap(pCurAtomic)

        if pCurTexture:
            LitmapExisted = True
        else:
            LitmapExisted = False

        fwrite(LitmapExisted, len(RwBool), 1, pFile)

        if LitmapExisted:
            if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION):
                uiLength = 0
                strcpy_s(szAtomName, 64, Helper_AtomicName(pCurAtomic))
                uiLength = strlen(szAtomName)

                fwrite(uiLength, len(RwUInt32), 1, pFile)
                fwrite(szAtomName, len(RwChar) * uiLength, 1, pFile)

                sprintf_s(szLMTexName, "%u%s", m_uiObjectSerialID, szAtomName)
                uiLength = strlen(szLMTexName)

                CNtlWorldLTManager.GetInstance().SaveLightmap(pCurTexture, szLMTexName)

                fwrite(uiLength, len(RwUInt32), 1, pFile)
                fwrite(szLMTexName, len(RwChar) * uiLength, 1, pFile)

            UVCnt = pCurAtomic.geometry.numVertices
            fwrite(UVCnt, len(RwInt32), 1, pFile)

            pTexCoords4Second = pCurAtomic.geometry.texCoords[1]
            fwrite(pTexCoords4Second, len(RwTexCoords) * UVCnt, 1, pFile)

    return True

def LoadSchedulingLightmapProp(self, pFile) -> "RwBool":
    AllocSchedulingLTProp()

    fread(m_pSchedulingLMProp._uiLtMapObjectFlags, len(RwUInt32), 1, pFile)
    fread(m_pSchedulingLMProp._uiLtMapMaterialFlags, len(RwUInt32), 1, pFile)

    TotAtomicCnt: "RwInt32" = None
    fread(TotAtomicCnt, len(RwInt32), 1, pFile)

    for i in range(0, TotAtomicCnt):
        LitmapExisted: "RwBool" = None
        fread(LitmapExisted, len(RwBool), 1, pFile)

        if LitmapExisted:
            psSchedulingLMAtomProp = NTL_NEW sSCHEDULING_LM_ATOM_PROP


                uiLength = 0

                fread(uiLength, len(RwUInt32), 1, pFile)
                fread(psSchedulingLMAtomProp._szAtomName, len(RwChar) * uiLength, 1, pFile)
                psSchedulingLMAtomProp._szAtomName[uiLength] = '\0'

                uiLength = 0

                fread(uiLength, len(RwUInt32), 1, pFile)
                fread(psSchedulingLMAtomProp._szTexName, len(RwChar) * uiLength, 1, pFile)
                psSchedulingLMAtomProp._szTexName[uiLength] = '\0'

            fread(psSchedulingLMAtomProp._UVCnt, len(RwInt32), 1, pFile)
            psSchedulingLMAtomProp._pTexCoords = NTL_NEW RwTexCoords [psSchedulingLMAtomProp._UVCnt]
            fread(psSchedulingLMAtomProp._pTexCoords, len(RwTexCoords) * psSchedulingLMAtomProp._UVCnt, 1, pFile)

            m_pSchedulingLMProp._vecSchedulingLMAtomProp.push_back(psSchedulingLMAtomProp)

    return True

def LoadLightmap(self, pFile) -> "RwBool":
    szTexName = [0,]
    UVCnt = 0
    szAtomName = [0,]
    TotAtomicCnt: "RwInt32" = None
    LitmapExisted = False
    pOldAtomicName = None
    pUVDat = None
    pCurAtomic = None
    pCurLitmap = None
    szFullPathName = [None] * 256  # was RwChar[256]
    szBPS = [None] * 64  # was RwChar[64]

    if GetNtlResourceManager().IsLoadScheduling():
        if not m_pSchedulingLMProp:
            return True

        SetLightMapObjectFlags(m_pSchedulingLMProp._uiLtMapObjectFlags)
        SetLightMapMaterialFlags(m_pSchedulingLMProp._uiLtMapMaterialFlags)

        for i in range(0, m_pSchedulingLMProp._vecSchedulingLMAtomProp.size()):
            pThe = m_pSchedulingLMProp._vecSchedulingLMAtomProp[i]

            for k in range(0, m_vecAtomicList.size()):
                pOldAtomicName = Helper_AtomicName(m_vecAtomicList[i].pData)
                if not strcmp(pOldAtomicName, pThe._szAtomName):
                    pCurAtomic = m_vecAtomicList[i].pData
                    break
                else:
                    pCurAtomic = None

            if pCurAtomic:
                _itoa_s(dGET_WORLD_PARAM().WorldResourceID, szBPS, len(szBPS), 10)

                strcpy_s(szFullPathName, 256, ".\\Texture\\ntlwe\\ltmap\\")
                strcat_s(szFullPathName, 256, szBPS)
                strcat_s(szFullPathName, 256, "\\Objlm\\")

                pCurLitmap = GetNtlResourceManager().LoadTexture(pThe._szTexName, szFullPathName)
                DBO_ASSERT(pCurLitmap, "Texture load failed.")
                if pCurLitmap:
                    RwTextureSetFilterMode(pCurLitmap, rwFILTERLINEAR)

                    RpLtMapAtomicSetLightMap(pCurAtomic, pCurLitmap)
                    RpAtomicSetPipeline(pCurAtomic, RpLtMapGetPlatformAtomicPipeline())

                    RpGeometryLock(pCurAtomic.geometry, rpGEOMETRYLOCKTEXCOORDS2)
                    CopyMemory(pCurAtomic.geometry.texCoords[1], pThe._pTexCoords, len(RwTexCoords) * pThe._UVCnt)
                    RpGeometryUnlock(pCurAtomic.geometry)
        FreeSchedulingLTProp()
    else:
        uiLtMapObjectFlags: "RwUInt32" = None
        uiLtMapMaterialFlags: "RwUInt32" = None

        fread(uiLtMapObjectFlags, len(RwUInt32), 1, pFile)
        fread(uiLtMapMaterialFlags, len(RwUInt32), 1, pFile)

        SetLightMapObjectFlags(uiLtMapObjectFlags)
        SetLightMapMaterialFlags(uiLtMapMaterialFlags)

        fread(TotAtomicCnt, len(RwInt32), 1, pFile)

        for i in range(0, TotAtomicCnt):
            fread(LitmapExisted, len(RwBool), 1, pFile)
            if LitmapExisted:
                    uiLength = 0

                    fread(uiLength, len(RwUInt32), 1, pFile)
                    fread(szAtomName, len(RwChar) * uiLength, 1, pFile)
                    szAtomName[uiLength] = '\0'

                for i in range(0, m_vecAtomicList.size()):
                    pOldAtomicName = Helper_AtomicName(m_vecAtomicList[i].pData)
                    if not strcmp(pOldAtomicName, szAtomName):
                        pCurAtomic = m_vecAtomicList[i].pData
                        break
                    else:
                        pCurAtomic = None

                NTL_ASSERT(pCurAtomic, "not exist lightmap atomic.")
                if pCurAtomic:
                    #if (sub_417810(v81, (int)a2, v81) & 0x2000 || !(sub_1048890(v81) & 9))
                    #	goto LABEL_52;

                    if True:  # scoped block (python does not have those, so here is an if)
                        uiLength = 0
                        fread(uiLength, len(RwUInt32), 1, pFile)
                        fread(szTexName, len(RwChar) * uiLength, 1, pFile)
                        szTexName[uiLength] = '\0'

                    _itoa_s(dGET_WORLD_PARAM().WorldResourceID, szBPS, len(szBPS), 10)

                    strcpy_s(szFullPathName, 256, ".\\Texture\\ntlwe\\ltmap\\")
                    strcat_s(szFullPathName, 256, szBPS)
                    strcat_s(szFullPathName, 256, "\\Objlm\\")

                    #		DBO_WARNING_MESSAGE("RAW: " << dGET_WORLD_PARAM()->WorldRAW << ", : " << dGET_WORLD_PARAM()->WorldBSP << ", : " << dGET_WORLD_PARAM()->WorldProjectFolderName << ", : " << dGET_WORLD_PARAM()->CurWorkingFolderName << ", : " << dGET_WORLD_PARAM()->CurDefaultTexPath << ", : " << dGET_WORLD_PARAM()->WorldChar64Buf);

                    pCurLitmap = GetNtlResourceManager().LoadTexture(szTexName, szFullPathName)
                    DBO_ASSERT(pCurLitmap, "Texture load failed.")
                    RwTextureSetFilterMode(pCurLitmap, rwFILTERLINEAR)

                    RpLtMapAtomicSetLightMap(pCurAtomic, pCurLitmap)
                    RpAtomicSetPipeline(pCurAtomic, RpLtMapGetPlatformAtomicPipeline())

                    fread(UVCnt, len(RwInt32), 1, pFile)

                    RpGeometryLock(pCurAtomic.geometry, rpGEOMETRYLOCKTEXCOORDS2)
                    fread(pCurAtomic.geometry.texCoords[1], len(RwTexCoords) * UVCnt, 1, pFile)
                    RpGeometryUnlock(pCurAtomic.geometry)
                else:
                    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION_OLD):
                        fseek(pFile, len(RwChar) * 64, SEEK_CUR)
                    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
                        uiLength = 0

                        fread(uiLength, len(RwUInt32), 1, pFile)
                        fseek(pFile, len(RwChar) * uiLength, SEEK_CUR)
                    fread(UVCnt, len(RwInt32), 1, pFile)
                    fseek(pFile, len(RwTexCoords) * UVCnt, SEEK_CUR)

    return True

def Create(self, pParam) -> "RwBool":
    return CreateScheduling(pParam)

def DeleteLightmapFile(self) -> None:
    if GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
        strFullPath = dGET_WORLD_PARAM().CurWorkingFolderName
        strSubPath = "\\texture\\ntlwe\\indoor\\lightmap\\"
        strFileName: "string" = None
        strExt = ".png"
        szAtomName = [None] * 64  # was RwChar[64]

        for i in range(0, m_vecAtomicList.size()):
            strcpy_s(szAtomName, 64, Helper_AtomicName(m_vecAtomicList[i].pData))

            strFullPath = dGET_WORLD_PARAM().CurWorkingFolderName

            szIdxTmp = [None] * 64  # was RwChar[64]
            sprintf_s(szIdxTmp, "%u%s", m_uiObjectSerialID, szAtomName)
            strFileName = szIdxTmp
            strFullPath = strFullPath + strSubPath + strFileName + strExt

            if (_access(strFullPath.c_str(), 0)) != -1:
                # The file exists, force it to do write permission
                SetFileAttributes(strFullPath.c_str(), FILE_ATTRIBUTE_ARCHIVE)
                .DeleteFile(strFullPath.c_str())

def CheckLightmapFlags(self) -> None:
    if GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
        for i in range(0, m_vecAtomicList.size()):
            if not (RpNtlAtomicGetFlag(m_vecAtomicList.at(i).pData) & NTL_NOT_VISIBLE):
                return
        SetLightMapObjectFlags(rtLTMAPOBJECTNOSHADOW)

def LoadLightObjectAttachData(self, pFile) -> "RwBool":
    iLightObjectNum = 0
    fread(iLightObjectNum, len(RwInt32), 1, pFile)

    for i in range(0, iLightObjectNum):
        pLightObjectAttachData = NTL_NEW SLightObjectAttachData
        pLightObjectAttachData.pPLLightObjectCreateParam = NTL_NEW SPLLightObjectCreateParam

        pCreateParam = pLightObjectAttachData.pPLLightObjectCreateParam

            uiLength = 0
            fread(uiLength, len(RwUInt32), 1, pFile)

            fread(pLightObjectAttachData.chBoneName, len(RwChar) * uiLength, 1, pFile)
            pLightObjectAttachData.chBoneName[uiLength] = '\0'


        fread(pCreateParam.rpLightType, len(RpLightType), 1, pFile)

        fread(pCreateParam.bRealLight, len(RwBool), 1, pFile)

        fread(pLightObjectAttachData.vPos, len(RwV3d), 1, pFile)
        pCreateParam.pPos = pLightObjectAttachData.vPos

        fread(pCreateParam.vRotate, len(RwV3d), 1, pFile)

            rgba: "RwRGBA" = None
            fread(rgba, len(RwRGBA), 1, pFile)
            RwRGBARealFromRwRGBA(pCreateParam.rgbafColor, rgba)

        fread(pCreateParam.fRadius, len(RwReal), 1, pFile)

        fread(pCreateParam.fAngle, len(RwReal), 1, pFile)

        # CZ-LO
        fread(pCreateParam.bDecal, len(RwBool), 1, pFile)

        fread(pCreateParam.bWorldLight, len(RwBool), 1, pFile)

        m_vecAttachLightParam.push_back(pLightObjectAttachData)

    if not GetNtlResourceManager().IsLoadScheduling():
        AttachLightObject()

    return True

def AttachLightObject(self) -> None:
    for i in range(0, m_vecAttachLightParam.size()):
        pLightObjectAttachData = m_vecAttachLightParam.at(i)

        pNtlPLLightObject = CNtlPLLightObject(GetSceneManager().CreateEntity(PLENTITY_LIGHT_OBJECT, "NULL", pLightObjectAttachData.pPLLightObjectCreateParam))
        DBO_ASSERT(pNtlPLLightObject, "Entity create failed.")

        bReturn = AttachBone(pNtlPLLightObject, pLightObjectAttachData.chBoneName)
        NTL_ASSERT(bReturn, "Attach Bone Failed.")
        if not bReturn:
            # #ifndef dNTL_WORLD_TOOL_MODE
            GetSceneManager().DeleteEntity(pNtlPLLightObject)
            # #endif

        NTL_DELETE(pLightObjectAttachData.pPLLightObjectCreateParam)
        NTL_DELETE(pLightObjectAttachData)
    m_vecAttachLightParam.clear()

def SaveLightObjectAttachData(self, pFile) -> "RwBool":
    iLightObjectNum = 0
    for each(SPLAttachAttr* pPLAttachAttr in m_listAttachAttr)
        if not pPLAttachAttr.pPLEntity:
            continue

        if pPLAttachAttr.pPLEntity.GetClassType() == PLENTITY_LIGHT_OBJECT:
            iLightObjectNum += 1
    fwrite(iLightObjectNum, len(RwInt32), 1, pFile)

    for each(SPLAttachAttr* pPLAttachAttr in m_listAttachAttr)
        if not pPLAttachAttr.pPLEntity:
            continue

        if pPLAttachAttr.pPLEntity.GetClassType() == PLENTITY_LIGHT_OBJECT:
            pLightObject = pPLAttachAttr.pPLEntity

            if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION_OLD):
                fwrite(pPLAttachAttr.chBoneName, len(RwChar) * MAX_ATTR_BONE_NAME, 1, pFile)
            elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION):
                uiLength = strlen(pPLAttachAttr.chBoneName)
                fwrite(uiLength, len(RwUInt32), 1, pFile)
                fwrite(pPLAttachAttr.chBoneName, len(RwChar) * uiLength, 1, pFile)

            eType: "RpLightType" = None
            eType = pLightObject.GetLightType()
            fwrite(eType, len(RpLightType), 1, pFile)

            bTemp: "RwBool" = None
            bTemp = pLightObject.IsRealLight()
            fwrite(bTemp, len(RwBool), 1, pFile)

            vTemp: "RwV3d" = None
            vTemp = pLightObject.GetPosition()
            fwrite(vTemp, len(RwV3d), 1, pFile)

            vTemp = *pLightObject.GetRotate()
            fwrite(vTemp, len(RwV3d), 1, pFile)

            rgbafTemp: "RwRGBAReal" = None
            rgbafTemp = pLightObject.GetColor()
            if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION_OLD):
                fwrite(rgbafTemp, len(RwRGBAReal), 1, pFile)
            elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION):
                rgba: "RwRGBA" = None
                RwRGBAFromRwRGBAReal(rgba, rgbafTemp)
                fwrite(rgba, len(RwRGBA), 1, pFile)

            fTemp: "RwReal" = None
            fTemp = pLightObject.GetRadius()
            fwrite(fTemp, len(RwReal), 1, pFile)

            fTemp = pLightObject.GetAngle()
            fwrite(fTemp, len(RwReal), 1, pFile)

            bTemp = pLightObject.IsEnabledDecal()
            fwrite(bTemp, len(RwBool), 1, pFile)

            bTemp = pLightObject.IsEnabledWorldLight()
            fwrite(bTemp, len(RwBool), 1, pFile)
    return True

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLObject::Destroy")

    if CNtlPLWorldState.GetActiveMiniIndoor() == self:
        CNtlPLWorldState.InitSpace()

    if m_pObjectType:
        m_pObjectType.Destroy()
        NTL_DELETE(m_pObjectType)

    # delete lightobject
    for each(SPLAttachAttr* pPLAttachAttr in m_listAttachAttr)
        if not pPLAttachAttr.pPLEntity:
            continue

        if pPLAttachAttr.pPLEntity.GetClassType() == PLENTITY_LIGHT_OBJECT:
            pPLAttachAttr.pPLEntity.SetAttachParent(None)
            GetSceneManager().DeleteEntity(pPLAttachAttr.pPLEntity)
            pPLAttachAttr.pPLEntity = None

    for i in range(0, m_vecAttachLightParam.size()):
        pLightObjectAttachData = m_vecAttachLightParam.at(i)

        NTL_DELETE(pLightObjectAttachData.pPLLightObjectCreateParam)
        NTL_DELETE(pLightObjectAttachData)
    m_vecAttachLightParam.clear()

    # remove PS map before destroying clumps
    if GetEnableGenShadowMap():
        _pEAV = GetAtomicList()
        _The = _pEAV.begin()

        while _The != _pEAV.end():
            pUserDat = CNtlWorldShadow(RpNtlAtomicGetUserDat(RpAtomic((*_The).pData)))
            NTL_DELETE(pUserDat)
            RpNtlAtomicSetUserDat(RpAtomic((*_The).pData), None)
            _The += 1

    # remove PS map before destroying clumps
    DestroyEmblemMap()

    m_vecNtlWorldShadow.clear()

    ClearLoopEffect()
    ClearLoopSound()

    NTL_DELETE(m_pUVAnim)

    if m_pAnimResource:
        CNtlPLResourceManager.GetInstance().UnLoad(m_pAnimResource)
        m_pAnimResource = None

    if m_pBaseHierarchy:
        RpHAnimHierarchyDestroy(m_pBaseHierarchy)
        m_pBaseHierarchy = None

    # Toon
    if m_pToonData:
        RpToonPaintDestroy(m_pToonData.pToonPaint)
        RpToonInkDestroy(m_pToonData.pToonInk)
        CNtlPLResourceManager.GetInstance().UnLoadTexture(m_pToonData.pTexture)
        NTL_DELETE(m_pToonData)
        m_pToonData = None

    if m_pClumpResource != None:
        Helper_DestroyAllAtomics(m_vecAtomicList)
        RemoveWorld()

    # 占쏙옙占썩서占쏙옙 m_pClumpResource占쏙옙 null pointer占쏙옙 占싯삼옙占쏙옙占쏙옙 占십는댐옙(占쏙옙占쏙옙)
    CNtlPLResourceManager.GetInstance().UnLoadScheduling(self, m_pClumpResource )
    m_pClumpResource = None

    if m_pInstanceAnimTable:
        m_pInstanceAnimTable.Destroy()
        NTL_DELETE(m_pInstanceAnimTable)

    if m_pAnimLayer:
        m_pAnimLayer.Destroy()
        NTL_DELETE(m_pAnimLayer)

    DestroyOccluderProxy()

    NTL_RETURNVOID()

def CheckUVsSetUpForLightMapping(self) -> "RwBool":
    axes = [None] * 3  # was RwUInt32[3]
    outOfRange = False
    unEqual = False

    for j in range(0, m_vecAtomicList.size()):
        geom = m_vecAtomicList[j].pData.geometry

        if RpGeometryGetNumTexCoordSets(geom) > 1:
            texCoords = RpGeometryGetVertexTexCoords(geom, (RwTextureCoordinateIndex)2)
            triangles = RpGeometryGetTriangles(geom)

            for k in range(0, RpGeometryGetNumTriangles(geom)):
                for n in range(0, 3):
                    axes[n] = RwFastRealToUInt32(10.0001 * texCoords[triangles[k].vertIndex[n]].u)
                    if axes[n] > 5:
                        outOfRange = True

                # Make sure UVs are the same for all vertices in a triangle
                if (axes[0] != axes[1]) or (axes[1] != axes[2]):
                    unEqual = True

    if outOfRange or unEqual:
        return False

    return True

def ResetUV(self) -> None:
    for j in range(0, m_vecAtomicList.size()):
        geom = m_vecAtomicList[j].pData.geometry

        RpGeometryLock(geom, rpGEOMETRYLOCKTEXCOORDS)
        texCoords = RpGeometryGetVertexTexCoords(geom, (RwTextureCoordinateIndex)2)

        for k in range(0, RpGeometryGetNumVertices(geom)):
            intUVs: "LtMapIntUV_" = None

            # NOTE: we use a union as when calculating the UVs
            # (see comment there for why)
            intUVs.uv = texCoords[k]

            intUVs.uv.u = 0.1 * (intUVs.intUV[0] & 0x7)
            intUVs.uv.v = 0.1 * (intUVs.intUV[1] & 0x7)
            texCoords[k] = intUVs.uv

        RpGeometryUnlock(geom)

def Update(self, fElapsed) -> "RwBool":
    NTL_SPROFILE("CNtlPLObject::Update")

    if m_pObjectType:
        m_pObjectType.Update(fElapsed)

    # Ʈ���� �ִϸ��̼��� ���õǸ�, �����ɶ����� Time�� �����Ų��.
    if not IsSchedulingLoadingComplete():
        if m_sScheduleInfo.uiAnimKey > 0:
            m_sScheduleInfo.fAnimStartTime += fElapsed

        NTL_RPROFILE(True)

    if not m_bActiveUpdate:
        NTL_RPROFILE(True)

    if m_pUVAnim:
        m_pUVAnim.Update(fElapsed)

    # #ifdef dNTL_WORLD_TOOL_MODE
    if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_OBJECT_ANIMATION):
        pass  # TODO(snake): port the rest of this
        # #endif
    if True:  # scoped block (python does not have those, so here is an if)
        if m_bAnimPlay and m_pBaseHierarchy:
            if m_pAnimLayer:
                m_pAnimLayer.Update(fElapsed * m_fAnimSpeed)
                RpHAnimHierarchyUpdateMatrices(m_pBaseHierarchy)
            else:
                RpHAnimHierarchyAddAnimTime(m_pBaseHierarchy, fElapsed * m_fAnimSpeed)
                RpHAnimHierarchyUpdateMatrices(m_pBaseHierarchy)

    if m_eFadeState != FADE_NOT_VISIBLE and m_eFadeState != FADE_VISIBLE:
        UpdateFading(fElapsed)

    CNtlPLAttach.Update(fElapsed)

    NTL_RPROFILE(True)


def SetThreadSafeProperty(self, pData) -> "RwBool":
    NTL_FUNCTION("CNtlPLObject::SetThreadSafeProperty")

    m_pProperty = CNtlPLObjectProperty(CNtlPLProperty(pData))

    if m_pProperty.m_strAnimFileName.size() > 0:
        m_bHaveAnim = True
        if GetFlags() & NTL_PLEFLAG_NOTUPDATE:
            SetFlags(GetFlags() & ~NTL_PLEFLAG_NOTUPDATE)

    if m_pProperty.m_strUVAnimFileName.size() > 0:
        m_bHaveAnim = True
        if GetFlags() & NTL_PLEFLAG_NOTUPDATE:
            SetFlags(GetFlags() & ~NTL_PLEFLAG_NOTUPDATE)

    if m_pProperty.m_vLinkEffect.size() > 0:
        m_bHaveAnim = True
        if GetFlags() & NTL_PLEFLAG_NOTUPDATE:
            SetFlags(GetFlags() & ~NTL_PLEFLAG_NOTUPDATE)

    #  트占쏙옙占쏙옙 占쌍니몌옙占싱쇽옙占쏙옙 占쏙옙占쏙옙占쏙옙 Update Flag占쏙옙 占쌀댐옙
    if m_pProperty.GetAnimTable().GetTypeAnimMap().size() > 0:
        m_bHaveAnim = True
        if GetFlags() & NTL_PLEFLAG_NOTUPDATE:
            SetFlags(GetFlags() & ~NTL_PLEFLAG_NOTUPDATE)

    m_bbox = GetTriggerAABBInfo()

    # Anim Table
    m_pInstanceAnimTable = NTL_NEW CNtlInstanceAnimTable()
    m_pInstanceAnimTable.Create(m_pProperty.GetAnimTable())

    NTL_RETURN(True)

def SetProperty(self, pData) -> "RwBool":
    return SetThreadSafeProperty(pData)


def AddWorld(self) -> None:
    if CNtlPLGlobal.m_pRpWorld == None:
        return

    pClump = GetClump()
    if pClump != None:
        if RpClumpGetWorld(pClump) == None:
            RpWorldAddClump( CNtlPLGlobal.m_pRpWorld, pClump )

def RemoveWorld(self) -> None:
    if CNtlPLGlobal.m_pRpWorld == None:
        return

    pClump = GetClump()
    if pClump != None:
        if RpClumpGetWorld(pClump) != None:
            RpWorldRemoveClump( CNtlPLGlobal.m_pRpWorld,pClump )

def CallPreSchedulingResource(self) -> None:
    # Applied if there is a set UVAnim (must be loaded before Clump is loaded)
    if m_pProperty.m_strUVAnimFileName.size():
        SetUVAnim(m_pProperty.m_strUVAnimFileName.c_str())

def CallSchedulingResource(self, pResource) -> None:
    NTL_FUNCTION("CNtlPLObject::CallSchedulingResource")

    m_pClumpResource = pResource
    if m_pClumpResource == None:
        NTL_RETURNVOID()

    AddWorld()

    CreateThreadSafe()

    SetTransform()
    SetAlpha(m_sColor.alpha)

    # �ε��� �Ϸ�Ǿ����� �̺�Ʈ�� ���.
    CNtlPLEventGenerator.CreateEventThreadLoading(GetSerialID())

    NTL_RETURNVOID()

def CallSchedulingResourceOnly(self) -> None:
    if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD:
        SetAtomicPSMap()

def SetPosition(self, pPos) -> None:
    m_vWorldPosition = *pPos
    if m_pClumpResource == None:
        return

    pFrame = RpClumpGetFrame( GetClump() )

    pMat = RwFrameGetMatrix( pFrame )
    pOriPos = RwMatrixGetPos ( pMat )
    RwV3dAssign(pOriPos, pPos)
    RwFrameTranslate(pFrame, CNtlPLGlobal.m_vZeroV3, rwCOMBINEPOSTCONCAT)

    # BBox Update
    m_bbox = GetTriggerAABBInfo()

    UpdateLoopSoundPos()

    CalcBoundingSphere()

    UpdateRpSectorOBBCheck()

def SetRotate(self, fXAngle, fYAngle, fZAngle) -> None:
    m_vModelAngle.x = fXAngle
    m_vModelAngle.y = fYAngle
    m_vModelAngle.z = fZAngle

    if m_pClumpResource == None:
        return

    SetTransform()

    # BBox Update
    m_bbox = GetTriggerAABBInfo()

    UpdateRpSectorOBBCheck()

def GetPosition(self) -> "RwV3d":
    if m_pClumpResource == None:
        return m_vWorldPosition

    pFrame = RpClumpGetFrame( GetClump() )
    return *RwMatrixGetPos(RwFrameGetMatrix(pFrame))


def SetScale(self, pScale) -> None:
    memcpy( m_vModelScale, pScale, len( RwV3d ) )

    if m_pClumpResource == None:
        return

    SetTransform()

    # BBox Update
    m_bbox = GetTriggerAABBInfo()

    CalcBoundingSphere()

    UpdateRpSectorOBBCheck()


def GetScale(self) -> "RwV3d":
    return &m_vModelScale

def GetRotate(self) -> "RwV3d":
    return &m_vModelAngle

def GetEnableShadow(self) -> "RwBool":
    return (GetFlags() & NTL_PLEFLAG_SHADOW)

def DeleteDoodadShadow(self) -> "VOID":
    if m_vecAtomicList.size() == 0:
        return

    for i in range(0, m_vecAtomicList.size()):
        pAtomic = m_vecAtomicList[i].pData
        if pAtomic != None:
            pNtlWorldShadow = CNtlWorldShadow(RpNtlAtomicGetUserDat(pAtomic))
            NTL_DELETE(pNtlWorldShadow)
            RpNtlAtomicSetUserDat(pAtomic, None)

def AreThereObjPSMap(self) -> "RwBool":
    if m_vecAtomicList.size() == 0:
        return False

    for i in range(0, m_vecAtomicList.size()):
        pAtomic = m_vecAtomicList[i].pData
        if pAtomic != None:
            pUserDat = CNtlWorldShadow(RpNtlAtomicGetUserDat(pAtomic))
            if pUserDat and pUserDat.m_pTexShadow:
                return True

    return False

def GetEnableGenShadowMap(self) -> "RwBool":
    if m_vecAtomicList.size() == 0:
        return False

    for i in range(0, m_vecAtomicList.size()):
        pAtomic = m_vecAtomicList[i].pData
        if pAtomic != None:
            if RpNtlAtomicGetFlag(pAtomic) & NTL_SHADOW_MAP:
                return True

    return False

def GetEmblemMarkEnabled(self) -> "RwBool":
    if m_vecAtomicList.size() == 0:
        return False

    for i in range(0, m_vecAtomicList.size()):
        pAtomic = m_vecAtomicList[i].pData
        if pAtomic != None:
            if (RpNtlAtomicGetFlag(pAtomic) & NTL_EMBLEM_MARK) and RpNtlAtomicGetUserDat4RwTex(pAtomic):
                return True

    return False

def GetAtomicList(self) -> "ENTITY_ATOMIC_VEC":
    return &m_vecAtomicList

def SetAtomicEmblemMap(self, _pEmblemMap) -> "RwBool":
    DBO_ASSERT(_pEmblemMap, "CNtlPLObject::SetAtomicEmblemMap(RwTexture* _pEmblemMap), _pEmblemMap is NULL")

    for i in range(0, m_vecAtomicList.size()):
        if RpNtlAtomicGetFlag(m_vecAtomicList[i].pData) & NTL_EMBLEM_MARK:
            pEmblemMarkTex = RpNtlAtomicGetUserDat4RwTex(m_vecAtomicList[i].pData)
            if pEmblemMarkTex:
                GetEmblemMaker().DestoyEmblem(pEmblemMarkTex)

            RpNtlAtomicSetUserDat4RwTex(m_vecAtomicList[i].pData, _pEmblemMap)

    return True

def DestroyEmblemMap(self) -> None:
    if GetEmblemMarkEnabled():
        _pEAV = GetAtomicList()
        _The = _pEAV.begin()

        while _The != _pEAV.end():
            pUserDat = RwTexture(RpNtlAtomicGetUserDat(RpAtomic((*_The).pData)))
            if pUserDat:
                GetEmblemMaker().DestoyEmblem(pUserDat)
                RpNtlAtomicSetUserDat(RpAtomic((*_The).pData), None)

            _The += 1

def SetAtomicPSMap(self) -> "VOID":
    for k in range(0, m_vecNtlWorldShadow.size()):
        for i in range(0, m_vecAtomicList.size()):
            if not strcmp(Helper_AtomicName(m_vecAtomicList[i].pData), m_vecNtlWorldShadow[k].m_pTexShadow.name):
                RpNtlAtomicSetUserDat(m_vecAtomicList[i].pData, m_vecNtlWorldShadow[k])
                break

    m_vecNtlWorldShadow.clear()

def SetTransform(self) -> None:
    NTL_FUNCTION("CNtlPLObject::SetTransform")

    pFrame = RpClumpGetFrame( GetClump() )
    pMatrix = RwFrameGetMatrix( pFrame )

    Matrix: "RwMatrix" = None
    RwV3d Front, Left, Up

    RwMatrixRotate( Matrix, CNtlPLGlobal.m_vYAxisV3, m_vModelAngle.y, rwCOMBINEREPLACE )

    RwV3dTransformVector( Front, CNtlPLGlobal.m_vZAxisV3, Matrix )
    RwV3dTransformVector( Left, CNtlPLGlobal.m_vXAxisV3, Matrix )

    RwMatrixRotate( Matrix, Left, m_vModelAngle.x, rwCOMBINEREPLACE )

    RwV3dTransformVector( Front, Front, Matrix )
    RwV3dTransformVector( Up, CNtlPLGlobal.m_vYAxisV3, Matrix )

    RwMatrixScale( pMatrix, m_vModelScale, rwCOMBINEREPLACE )
    RwMatrixRotate( pMatrix, CNtlPLGlobal.m_vYAxisV3, m_vModelAngle.y, rwCOMBINEPOSTCONCAT )
    RwMatrixRotate( pMatrix, Left, m_vModelAngle.x, rwCOMBINEPOSTCONCAT )
    RwMatrixRotate( pMatrix, Front, m_vModelAngle.z, rwCOMBINEPOSTCONCAT )
    RwMatrixTranslate( pMatrix, m_vWorldPosition, rwCOMBINEPOSTCONCAT )

    RwFrameUpdateObjects( pFrame )

    NTL_RETURNVOID()

def GetFrame(self) -> "RwFrame":
    if GetClump() == None:
        return None

    return RpClumpGetFrame( GetClump() )

def SetMatrix(self, matWorld) -> None:
    pFrame = GetFrame()

    if pFrame == None:
        return

    if RwFrameGetMatrix( pFrame ) == None:
        return

    RwMatrixCopy( RwFrameGetMatrix( pFrame ), matWorld )

    # 占쏙옙치占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙.
    m_vWorldPosition = *RwMatrixGetPos(matWorld)

    RwFrameUpdateObjects( pFrame )

    UpdateLoopSoundPos()

    return


def GetMatrix(self) -> "RwMatrix":
    pFrame = GetFrame()

    if pFrame == None:
        return CNtlPLEntity.GetMatrix()

    return *RwFrameGetMatrix( pFrame )


def SetUVAnim(self, szUVAnimFileName) -> "RwBool":
    if not szUVAnimFileName:
        return False

    if not m_pUVAnim:
        m_pUVAnim = NTL_NEW CNtlPLUVAnim()

    # NOTE: UVAnim�� Clump�� Load �Ǳ����� ȣ��Ǿ�߸� ����ȴ�.
    return m_pUVAnim.Create(szUVAnimFileName)

#
# 占쌍니몌옙占싱쇽옙 占쏙옙占쌀쏙옙占쏙옙 占쏙옙체占쏙옙 占쏙옙占쏙옙占싹곤옙, 占쏙옙占쏙옙占쏙옙트占쏙옙 占쏙옙占쏙옙占싼댐옙.
# \param szAnimFileName 占쏙옙占쏙옙占쏙옙 AnimFileName (*.anm)
# return 占쏙옙占쏙옙 占쏙옙占쏙옙
def SetAnimation(self, szAnimFileName) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not GetClump():
        NTL_RETURN(False)

    if m_pAnimResource == None:
        if not CreateAnim():
            NTL_RETURN(False)
    else:
        # 占싸듸옙占쏙옙 Anim占쏙옙 占쌨모리울옙占쏙옙 占쏙옙占쏙옙占싼댐옙.
        CNtlPLResourceManager.GetInstance().UnLoad(m_pAnimResource)
        m_pAnimResource = None

    if szAnimFileName == None:
        RpHAnimHierarchyDetach(m_pBaseHierarchy)
        m_bAnimPlay = False
    else:
        m_pAnimResource = CNtlPLResourceManager.GetInstance().LoadAnimation(szAnimFileName)
        if not m_pAnimResource:
            return False

        RpHAnimHierarchySetCurrentAnim(m_pBaseHierarchy, m_pAnimResource.GetAnimation())
        m_bAnimPlay = True

        RpHAnimUpdateHierarchyMatrices(m_pBaseHierarchy)

    NTL_RETURN(True)

def SetTriggerAnimation(self, uiAnimKey, fStartTime=0.0 */, bLoop=True */) -> "RwBool":
    if m_uiCurAnimKey == uiAnimKey:
        return False

    m_uiCurAnimKey = uiAnimKey

    if not IsSchedulingLoadingComplete():
        m_sScheduleInfo.uiAnimKey = uiAnimKey
        m_sScheduleInfo.fAnimStartTime = fStartTime
        m_sScheduleInfo.bAnimLoop = bLoop

        return False

    # Create an AnimTable if it is not already created.
    if not m_pInstanceAnimTable:
        m_pInstanceAnimTable = NTL_NEW CNtlInstanceAnimTable()
        m_pInstanceAnimTable.Create(m_pProperty.GetAnimTable())

    pInstanceAnimData = m_pInstanceAnimTable.Get(uiAnimKey)
    if not pInstanceAnimData:
        DBO_WARNING_MESSAGE("pInstanceAnimData == NULL uiAnimKey: " << uiAnimKey)
        NTL_RETURN(False)

    # Instance Anim Table 占쏙옙占쏙옙
    if not m_pAnimLayer:
        CreateAnim()

        # AnimLayer ��ü�� ����� ���ؼ��� �켱 �ִϸ��̼��� ����Ǿ� �־�� �Ѵ�.
        RpHAnimHierarchySetCurrentAnim(m_pBaseHierarchy, pInstanceAnimData.pResource.GetAnimation())
        RpHAnimUpdateHierarchyMatrices(m_pBaseHierarchy)

        m_pAnimLayer = NTL_NEW CNtlAnimLayer()
        if not m_pAnimLayer.Create(m_pBaseHierarchy):
            NTL_RETURN(False)

        m_pAnimLayer.SetCallBack(self, CNtlPLObject.CallBackBaseAnim)

    m_bAnimPlay = True

    ClearLoopEffect()
    ClearLoopSound()


    # Play time占쏙옙 0 ~ 1 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙
    fPlayTime = fStartTime
    fPlayTime = (FLT_MAX == fPlayTime ? 0. : fPlayTime)
    fPlayTime = fabs(fPlayTime)

    if fPlayTime > 0.0:
        fPlayTime = fPlayTime / m_pAnimLayer.GetDurationAnimTime()
        fPlayTime -= floor(fPlayTime)

    return m_pAnimLayer.SetAnimation(pInstanceAnimData, fPlayTime, bLoop, False)

def CreateAnim(self) -> "RwBool":
    m_pBaseHierarchy = Helper_GetHierarchyClump(GetClump())
    if not m_pBaseHierarchy:
        return False

    Helper_SetHierarchyClumpSkin(GetClump(), m_pBaseHierarchy)

    RpHAnimHierarchySetFlags( m_pBaseHierarchy, (RpHAnimHierarchyGetFlags(m_pBaseHierarchy) | rpHANIMHIERARCHYUPDATELTMS | rpHANIMHIERARCHYUPDATEMODELLINGMATRICES))

    RpHAnimHierarchyAttach(m_pBaseHierarchy)

    return True

def GetBoundingSphere(self) -> "RwSphere":
    m_BSphereCur.center = GetPosition() + m_BSphere.center
    m_BSphereCur.radius = m_BSphere.radius

    return &m_BSphereCur

def CalcBoundingSphere(self) -> None:
    m_BSphere.center = GetPosition()
    m_BSphere.radius = 0.0

    for iAtomicCnt in range(0, m_vecAtomicList.size()):
        pAtomic = m_vecAtomicList.at(iAtomicCnt).pData
        pCurSphere = RwSphere(RpAtomicGetWorldBoundingSphere(pAtomic))

        m_BSphere.center = (m_BSphere.center + pCurSphere.center) * 0.5
        m_BSphere.radius = RwV3dLength(&((m_BSphere.center - pCurSphere.center) * 0.5)) + (m_BSphere.radius < pCurSphere.radius ? pCurSphere.radius : m_BSphere.radius)

    m_BSphere.center = m_BSphere.center - GetPosition()

# GetPosition占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙트占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙.
# ������ �� ��� �ٽ� �����Ѵ�.
# RwSphere* CNtlPLObject::GetBoundingSphere()
# {
# 	return &m_BSphere;
# }
#
# void CNtlPLObject::CalcBoundingSphere()
# {
# 	if (GetClump()
# 	if(m_pClumpResource == NULL)
# 		return;
#
# 	RwSphere*	pCurSphere;
# 	RpClump*	pClump			= GetClump();
# 	RwLLLink*	pCur;
# 	RwLLLink*	pEnd;
# 	RwLLLink*	pNext;
# 	RpAtomic*	pCurAtomic;
# 	RwInt32		NumSphere = 0;
# 	RpAtomic*	pAtomicOfMaxRadius;
# 	RwReal		LenMaxRadius;
#
# 	m_BSphere.center.x	= 0.0f;
# 	m_BSphere.center.y	= 0.0f;
# 	m_BSphere.center.z	= 0.0f;
# 	m_BSphere.radius	= 0.0f;
#
# 	pCur = rwLinkListGetFirstLLLink(&pClump->atomicList);
# 	pEnd = rwLinkListGetTerminator(&pClump->atomicList);
#
# 	while(pCur != pEnd)
# 	{
# 		pCurAtomic	= rwLLLinkGetData(pCur, RpAtomic, inClumpLink);
# 		pCurSphere	= const_cast<RwSphere*>(RpAtomicGetWorldBoundingSphere(pCurAtomic));
#
# 		if(!NumSphere)
# 		{
# 			LenMaxRadius		= pCurSphere->radius;
# 			pAtomicOfMaxRadius	= pCurAtomic;
#
# 			CNtlMath::MathRwV3dAssign(&m_BSphere.center, pCurSphere->center.x, pCurSphere->center.y, pCurSphere->center.z);
# 		}
# 		else
# 		{
# 			if(LenMaxRadius < pCurSphere->radius)
# 			{
# 				LenMaxRadius		= pCurSphere->radius;
# 				pAtomicOfMaxRadius	= pCurAtomic;
# 			}
#
# 			m_BSphere.center.x += pCurSphere->center.x;
# 			m_BSphere.center.y += pCurSphere->center.y;
# 			m_BSphere.center.z += pCurSphere->center.z;
# 		}
#
# 		pNext	= rwLLLinkGetNext(pCur);
# 		pCur	= pNext;
#
# 		NumSphere++;
# 	}
#
# 	m_BSphere.center.x /= NumSphere;
# 	m_BSphere.center.y /= NumSphere;
# 	m_BSphere.center.z /= NumSphere;
# 	m_BSphere.radius	= LenMaxRadius + sqrtf((m_BSphere.center.x - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius)->center.x) * (m_BSphere.center.x - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius)->center.x) + (m_BSphere.center.y - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius)->center.y) * (m_BSphere.center.y - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius)->center.y) + (m_BSphere.center.z - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius)->center.z) * (m_BSphere.center.z - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius)->center.z));
# }

def RenderToTexture(self) -> "RwBool":
    if m_pClumpResource == None:
        return True

    pClump = GetClump()
    # atomicList is now a direct RpAtomic* circular list after the x64 struct refactor
    pCurAtomicInClump: "RpAtomic" = None
    pNext: "RpAtomic" = None





    BeginFogState(False)

    if pClump.atomicList:
        pCurAtomicInClump = pClump.atomicList
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            pNext = pCurAtomicInClump.next

            uiRenderFlags = RpNtlAtomicGetFlag(pCurAtomicInClump)
            if (uiRenderFlags & NTL_ALPHATEST) or (uiRenderFlags & NTL_ALPHA):
                if uiRenderFlags & NTL_ALPHATEST:
                    BeginNtlAotmicAlphaTestStateShadow()
                if uiRenderFlags & NTL_TWOSIDE:
                    BeginNtlAtomicTwoSideState()

                pCurAtomicInClump.renderCallBack(pCurAtomicInClump)

                if uiRenderFlags & NTL_TWOSIDE:
                    EndNtlAtomicTwoSideState()
                if uiRenderFlags & NTL_ALPHATEST:
                    EndNtlAtomicAlphaTestState()
            else:
                pCurAtomicInClump.renderCallBack(pCurAtomicInClump)

            pCurAtomicInClump = pNext
        if not (pCurAtomicInClump != pClump.atomicList): break  # end of do-while

    CNtlPLAttach.RenderToTexture()

    EndFogState()

    return True

def Render(self) -> "RwBool":
    NTL_SPROFILE("CNtlPLObject::Render")

    if m_pClumpResource == None:
        NTL_RPROFILE(True)

    if not GetEnableShadow() or not self.IsVisible():
        NTL_RPROFILE(False)

    pClump = GetClump()
    # atomicList is now a direct RpAtomic* circular list after the x64 struct refactor
    pCurAtomicInClump: "RpAtomic" = None
    pNext: "RpAtomic" = None





    if pClump.atomicList:
        pCurAtomicInClump = pClump.atomicList
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            pNext = pCurAtomicInClump.next

            uiRenderFlags = RpNtlAtomicGetFlag(pCurAtomicInClump)

            if not (uiRenderFlags & NTL_NOT_VISIBLE):
                if (uiRenderFlags & NTL_ALPHATEST) or (uiRenderFlags & NTL_ALPHA):
                    if uiRenderFlags & NTL_ALPHATEST:
                        BeginNtlAotmicAlphaTestStateShadow()
                    if uiRenderFlags & NTL_TWOSIDE:
                        BeginNtlAtomicTwoSideState()

                    pCurAtomicInClump.renderCallBack(pCurAtomicInClump)

                    if uiRenderFlags & NTL_TWOSIDE:
                        EndNtlAtomicTwoSideState()
                    if uiRenderFlags & NTL_ALPHATEST:
                        EndNtlAtomicAlphaTestState()
                else:
                    pCurAtomicInClump.renderCallBack(pCurAtomicInClump)

            pCurAtomicInClump = pNext
        if not (pCurAtomicInClump != pClump.atomicList): break  # end of do-while

    NTL_RPROFILE(True)

def AttachLinkEffect(self, pEventLinkEffect) -> "CNtlInstanceEffect":
    if not pEventLinkEffect:
        return False

    return m_LinkEffectInstance.AttachLinkEffect(self, pEventLinkEffect)

def DetachLinkEffect(self, pLinkEffect) -> "RwBool":
    if not pLinkEffect:
        return False

    return m_LinkEffectInstance.DetachLinkEffect(self, pLinkEffect)



def SetColor(self, byRed, byGreen, byBlue) -> None:
    m_sColor.red = byRed
    m_sColor.green = byGreen
    m_sColor.blue = byBlue

def SetAddColor(self, byRed, byGreen, byBlue) -> None:
    m_sAddColor.red = byRed
    m_sAddColor.green = byGreen
    m_sAddColor.blue = byBlue

def SetPlayAnimTime(self, fStartAnimTime) -> "RwBool":
    if m_pClumpResource == None:
        return True

    if not m_pBaseHierarchy:
        return False

    if not m_pBaseHierarchy.currentAnim:
        return False

    if fStartAnimTime < 0. or fStartAnimTime > 1.:
        return False

    fDurationTime = m_pBaseHierarchy.currentAnim.pCurrentAnim.duration
    RpHAnimHierarchySetCurrentAnimTime(m_pBaseHierarchy, fDurationTime * fStartAnimTime)

    return True

def SetPlayAnimSpeed(self, fAnimSpeed) -> "RwBool":
    if fAnimSpeed < 0.:
        return False
    m_fAnimSpeed = fAnimSpeed

    return True


def GetTriggerAABBInfo(self) -> "RwBBox":
    return GetTriggerAABBInfo(GetPosition(), *GetRotate(), *GetScale())

def GetDefaultAABB(self) -> "RwBBox":
    bbox: "RwBBox" = None
    if m_pProperty.GetBBox():
        bbox = *m_pProperty.GetBBox()
    else:
        bbox = CreateDefaultAABB()
    return bbox

def GetTriggerAABBInfo(self, vPos, vRotate, vScale) -> "RwBBox":
    bboxOut: "RwBBox" = None
    ZeroMemory(bboxOut, len(RwBBox))

    pBBox = m_pProperty.GetBBox()
    if not pBBox:
        return bboxOut

    # ������Ƽ�� ������ �ٿ�� �ڽ��� ������ ����ؼ� �����Ѵ�.
    if RwV3dLength(&(pBBox.sup)) == 0:
        m_pProperty.SetBBox(CreateDefaultAABB())
        pBBox = m_pProperty.GetBBox()
        #return bboxOut;

    RwV3d vertsIn[8], vertsOut[8]

    vertsIn[0] = pBBox.inf
    vertsIn[1] = pBBox.inf
    vertsIn[1].z = pBBox.sup.z
    vertsIn[2] = vertsIn[1]
    vertsIn[2].x = pBBox.sup.x
    vertsIn[3] = pBBox.inf
    vertsIn[3].x = pBBox.sup .x

    for i in range(4, 8):
        vertsIn[i] = vertsIn[i - 4]
        vertsIn[i].y = pBBox.sup.y

    matLtm: "RwMatrix" = None
    RwMatrixSetIdentity(matLtm)
    RwMatrixScale(matLtm, vScale, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(matLtm, XAxis, vRotate.x, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(matLtm, YAxis, vRotate.y, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(matLtm, ZAxis, vRotate.z, rwCOMBINEPOSTCONCAT)
    RwMatrixTranslate(matLtm, vPos, rwCOMBINEPOSTCONCAT)

    RwV3dTransformPoints(vertsOut, vertsIn, 8, matLtm)

    RwBBoxCalculate(bboxOut, vertsOut, 8)

    return bboxOut

def GetAABB(pAtomic, data) -> "RpAtomic":
    pBBox = data

    pGeom = RpAtomicGetGeometry(pAtomic)
    numVerts = RpGeometryGetNumVertices(pGeom)

    vertIn = RpMorphTargetGetVertices(RpGeometryGetMorphTarget(pGeom, 0))

    for i in range(0, numVerts):
        RwBBoxAddPoint(pBBox, vertIn[i])

    return pAtomic

def CreateDefaultAABB(self) -> "RwBBox":
    bBox: "RwBBox" = None

    if GetClump() == None:
        memset(bBox, 0, len(RwBBox))
        return bBox

    bBox.sup.x = bBox.sup.y = bBox.sup.z = RwRealMINVAL
    bBox.inf.x = bBox.inf.y = bBox.inf.z = RwRealMAXVAL

    RpClumpForAllAtomics(GetClump(), GetAABB, (void*)&bBox)

    return bBox

def UpdateFadeSystem(self) -> "RwBool":
    if not CNtlPLGlobal.m_RwCamera:
        return False

    if not (GetFlags() & NTL_PLEFLAG_FADE):
        return False

    if m_eFadeState == FADE_NOT_VISIBLE or m_eFadeState == FADE_VISIBLE:
        # ī�޶���� �Ÿ��� üũ�Ѵ�. (���̴� üũ���� �ʴ´�)
        pFrame = RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)
        vPosCamera = *RwMatrixGetPos(RwFrameGetMatrix(pFrame))
        vPosObject = GetPosition()
        vPosCamera.y = vPosObject.y = 0.0
        vDistCamera = vPosCamera - vPosObject
        fDistCamera = RwV3dLength(vDistCamera)

        # Fade Out
        if m_eFadeState == FADE_VISIBLE and fDistCamera >= GetVisibleCullingDistance():
            m_eFadeState = FADE_OUT_OBJECT  # ��������� object���� ������� (����Ʈ�� �����ִ�)
            m_fFadeTime = 0.0

            for i in range(0, m_vecAtomicList.size()):
                uiRenderFlag = RpNtlAtomicGetFlag(m_vecAtomicList[i].pData)
                RpNtlAtomicSetFlag(m_vecAtomicList[i].pData, uiRenderFlag | NTL_RUNTIME_ALPHA)

            AddSceneUpdate()

            # 	 		if(!m_bAnimPlay)            // �ִϸ��̼��� ����ȵ� ������Ʈ�� update�� ȣ����� �ʱ⶧���� Update�� ȣ���Ҽ��ֵ��� �߰��Ѵ�.
            #   			{
            #   				GetSceneManager()->AddUpdate(this);
            # 	  		}
        # Fade In
        elif m_eFadeState == FADE_NOT_VISIBLE and fDistCamera <= GetVisibleCullingDistance():
            #m_eFadeState = FADE_IN_EFFECT;             // 占쏙옙타占쏙옙占쏙옙占쏙옙 Effect占쏙옙占쏙옙 占쏙옙타占쏙옙占쏙옙 (占쏙옙占쏙옙占쏙옙트占쏙옙 占쏙옙占식울옙 占쏙옙타占쏙옙占쏙옙)
            #/ -- Fade In �ɶ��� ������Ʈ�� ����Ʈ�� ���� ��Ÿ���� (2007.7.31 by agebreak - �μ��� �䱸����)
            m_eFadeState = FADE_IN_OBJECT
            m_fFadeTime = 0.0

            SetEffectVisible(True)

            for i in range(0, m_vecAtomicList.size()):
                uiRenderFlag = RpNtlAtomicGetFlag(m_vecAtomicList[i].pData)
                RpNtlAtomicSetFlag(m_vecAtomicList[i].pData, uiRenderFlag | NTL_RUNTIME_ALPHA)

            AddSceneUpdate()

            # 			if(!m_bAnimPlay)
            # 			{
            # 				GetSceneManager()->AddUpdate(this);
            # 			}

        m_fPrevCameraDistance = fDistCamera
    return True

def UpdateFading(self, fElapsedTime) -> "RwBool":
    NTL_SPROFILE("CNtlPLObject::UpdateFading")

    m_fFadeTime += fElapsedTime

    match m_eFadeState:
        case FADE_IN_EFFECT:
            if m_fFadeTime >= FADE_EFFECT_GAP_TIME:
                m_eFadeState = FADE_IN_OBJECT
                m_fFadeTime = 0.0
        break
        case FADE_IN_OBJECT:
            if m_fFadeTime >= CNtlPLGlobal.m_fDistFiterObjFrequency:
                m_eFadeState = FADE_VISIBLE
                m_fFadeTime = 0.0
                m_pFadeBlend.SetWeight(1.0)

                for i in range(0, m_vecAtomicList.size()):
                    uiRenderFlag = RpNtlAtomicGetFlag(m_vecAtomicList[i].pData)
                    RpNtlAtomicSetFlag(m_vecAtomicList[i].pData, uiRenderFlag &(~NTL_RUNTIME_ALPHA))

                RemoveSceneUpdate()

                # 			if(!m_bAnimPlay)
                # 			{
                # 				GetSceneManager()->RemoveUpdate(this);
                # 			}
        else:
            # Alpha占쏙옙 0%->100%占쏙옙 占쏙옙화占쏙옙킨占쏙옙.
            m_pFadeBlend.SetWeight(m_fFadeTime / CNtlPLGlobal.m_fDistFiterObjFrequency)
        break
        case FADE_OUT_EFFECT:
            if m_fFadeTime >= FADE_EFFECT_GAP_TIME:
                SetEffectVisible(False)
                m_eFadeState = FADE_NOT_VISIBLE
                m_fFadeTime = 0.0

                RemoveSceneUpdate()

                # 			if(!m_bAnimPlay)
                # 			{
                # 				GetSceneManager()->RemoveUpdate(this);
                # 			}
        break
        case FADE_OUT_OBJECT:
            if m_fFadeTime >= CNtlPLGlobal.m_fDistFiterObjFrequency:
                m_pFadeBlend.SetWeight(0.0)
                m_eFadeState = FADE_OUT_EFFECT
                m_fFadeTime = 0.0
        else:
            # Alpha占쏙옙 100%->0%占쏙옙 占쏙옙환占쏙옙칸占쏙옙.
            m_pFadeBlend.SetWeight((CNtlPLGlobal.m_fDistFiterObjFrequency - m_fFadeTime) / CNtlPLGlobal.m_fDistFiterObjFrequency)
        break

    NTL_RPROFILE(True)

def SetVisible(self, bVisible) -> None:
    CNtlPLAttach.SetVisible(bVisible)
    SetEffectVisible(bVisible)

def SetEffectVisible(self, bVisible) -> None:
    m_LinkEffectInstance.SetVisible(bVisible)
    if not bVisible:
        ClearLoopEffect()
        ClearLoopSound()

RENDER_MAX_COLOR_TEMP = 50
g_sColorTemp = [None] * RENDER_MAX_COLOR_TEMP  # was RwRGBA[RENDER_MAX_COLOR_TEMP]
def RenderCallBack(self, pAtomic) -> "RpAtomic":
    NTL_SPROFILE("CNtlPLObject::RenderCallBack")

    pEntity = RpNtlAtomicGetData(pAtomic)
    if pEntity:
        if pEntity.GetClassType() == PLENTITY_OBJECT:
            pObjEntity = pEntity

            sColorRatioReal: "RwRGBAReal" = None
            RwRGBARealFromRwRGBA(sColorRatioReal, pObjEntity.GetColor())

            sColor: "RwRGBA" = None
            pGeom = RpAtomicGetGeometry(pAtomic)

            bSetMaterialColor = False
            if pGeom:
                uFlags = RpGeometryGetFlags(pGeom)
                if not (uFlags & rpGEOMETRYMODULATEMATERIALCOLOR):
                    bSetMaterialColor = True
                    uFlags |= rpGEOMETRYMODULATEMATERIALCOLOR
                    RpGeometrySetFlags(pGeom, uFlags)

                nMatCount = RpGeometryGetNumMaterials(pGeom)

                if nMatCount > RENDER_MAX_COLOR_TEMP:
                    def DBO_WARNING(nMatCount=RENDER_MAX_COLOR_TEMP and nMatCount >= 0, range):
                        nMatCount = RENDER_MAX_COLOR_TEMP

                # Atomic占쏙옙 占쏙옙占쏙옙占쏙옙 Alpha 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙
                sColorRatioReal.alpha *= RpNtlAtomicGetAlpha(pAtomic) / 255.0

                # Fade占쏙옙 占쏙옙占쏙옙 Weight Alpha占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙
                # #ifdef dNTL_WORLD_TOOL_MODE	// 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 Fade Alpha 占쏙옙占쏙옙
                sColorRatioReal.alpha *= pEntity.GetWeightAlpha()
                # #else
                if not (pEntity.GetFlags() & NTL_PLEFLAG_OBJECT_FORCE_VISIBLE):  # 占시뤄옙占쌓곤옙 占쏙옙占쏙옙占쌍다몌옙, Fade alpha占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占십는댐옙.
                    sColorRatioReal.alpha *= pEntity.GetWeightAlpha()
                # #endif

                if sColorRatioReal.alpha == 0.0:  # 占쏙옙占식곤옙 0.0占싱몌옙 占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙 占십는댐옙.
                    NTL_RPROFILE(pAtomic)

                # Alpha Test ATomic�� Alpha ���� ����( Alpha Test�� ��� 208 �̻��� ��� ����� �����)
                if RpNtlAtomicGetFlag(pAtomic) & NTL_ALPHATEST and RpNtlAtomicGetFlag(pAtomic) & NTL_RUNTIME_ALPHA:
                    sColorRatioReal.alpha = sColorRatioReal.alpha * 0.18823 + 0.81176

                for i in range(0, nMatCount):
                    pMaterial = RpGeometryGetMaterial(pGeom, i)

                    # get through the proper renderpipe
                    if pObjEntity.GetToonData():
                        # Toon�� ����Ǿ� �ִ� ��쿡�� Material Render CallBack�� ������. �ȵǾ������� �ȳ��´�. (by agebreak)
                        RpNtlMaterialSetRenderCB(pMaterial, CNtlPLCharacter.fpRenderCB)

                    pMatColor = RpMaterialGetColor(pMaterial)

                    g_sColorTemp[i].red = pMatColor.red
                    g_sColorTemp[i].green = pMatColor.green
                    g_sColorTemp[i].blue = pMatColor.green
                    g_sColorTemp[i].alpha = pMatColor.alpha


                    sColor.red = RwUInt8(g_sColorTemp[i].red * sColorRatioReal.red)
                    sColor.green = RwUInt8(g_sColorTemp[i].green * sColorRatioReal.green)
                    sColor.blue = RwUInt8(g_sColorTemp[i].blue * sColorRatioReal.blue)
                    sColor.alpha = RwUInt8(g_sColorTemp[i].alpha * sColorRatioReal.alpha)

                    RpMaterialSetColor(pMaterial, sColor)
                    RpNtlMaterialExtSetAddColor(pMaterial, pObjEntity.GetAddColor())

            # Toon
            pToonData = pObjEntity.GetToonData()
            if pToonData:
                Helper_SetToonAtomicRender(pAtomic, pToonData)

            if RpNtlAtomicGetRenderCallBack(pAtomic) != None:
                # #ifdef dNTL_WORLD_TOOL_MODE
                if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_WIRE_OBJECT):
                    API_PL_RenderWireMesh(pAtomic, None)
                else:
                    # #endif
                    RpNtlAtomicGetRenderCallBack(pAtomic)
                    # #ifdef dNTL_WORLD_TOOL_MODE
                # #endif


            if pGeom:
                if bSetMaterialColor:
                    uiFlags = RpGeometryGetFlags(pGeom)
                    uiFlags = uiFlags & (~rpGEOMETRYMODULATEMATERIALCOLOR)
                    RpGeometrySetFlags(pGeom, uiFlags)

                nMatCount = RpGeometryGetNumMaterials(pGeom)

                for i in range(0, nMatCount):
                    pMaterial = RpGeometryGetMaterial(pGeom, i)
                    RpMaterialSetColor(pMaterial, g_sColorTemp[i])
        else:
            if RpNtlAtomicGetRenderCallBack(pAtomic) != None:
                RpNtlAtomicGetRenderCallBack(pAtomic)
    NTL_RPROFILE(pAtomic)


def GetClump(self) -> "RpClump":
    if m_pClumpResource != None:
        return m_pClumpResource.GetData()
    else:
        return None

#
# Fade 효占쏙옙 占쏙옙占승몌옙 占쏙옙占쏙옙占싼댐옙.
# \param bEnable Fade 효占쏙옙 占쏙옙占쏙옙
# return
def SetFadeEnable(self, bEnable) -> None:
    uiFlags = GetFlags()
    if bEnable:
        SetFlags(uiFlags | NTL_PLEFLAG_FADE)

        if m_eFadeState == FADE_NOT_VISIBLE:
            m_pFadeBlend.SetWeight(0.0)
        elif m_eFadeState == FADE_VISIBLE:
            m_pFadeBlend.SetWeight(1.0)
        else:
            AddSceneUpdate()

        # 		else if(!m_bAnimPlay)
        # 		{
        # 			GetSceneManager()->AddUpdate(this);
        # 		}
    else:
        SetFlags(uiFlags & (~NTL_PLEFLAG_FADE))

        # Visual Manager占쏙옙 Update List占쏙옙 占쏙옙占쌉되억옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙
        if m_eFadeState != FADE_VISIBLE and m_eFadeState != FADE_NOT_VISIBLE and not m_bHaveAnim:
            RemoveSceneUpdate()
            #GetSceneManager()->RemoveUpdate(this);

        # ������Ʈ�� ȭ�鿡 ǥ���Ѵ�.
        m_eFadeState = FADE_VISIBLE
        m_pFadeBlend.SetWeight(1.0)
        SetWeightAlpha(1.0)

def GetBaseDurationAnimTime(self) -> "RwReal":
    if not m_pAnimLayer:
        return 0.0

    return m_pAnimLayer.GetDurationAnimTime()

def GetBaseCurrentAnimTime(self) -> "RwReal":
    return m_pAnimLayer.GetCurrentAnimTime()
def SetBaseCurrentAnimTime(self, fCurrTime) -> None:
    return m_pAnimLayer.SetCurrentAnimTime(fCurrTime)

def CallBackBaseAnim(self, pEventData) -> "int":
    pEventAnim = pEventData

    match pEventAnim.eEventID:
        case EVENT_ANIM_END:
            OnEventAnimEnd(pEventData)
        break
        case EVENT_ANIM_VISUAL_EFFECT:
            OnEventVisualEffect(pEventData)
        break
        case EVENT_ANIM_VISUAL_SOUND:
            OnEventVisualSound(pEventData)
        break
        case EVENT_ANIM_ALPHA:
            OnEventAlphaFade(pEventData)
        break
        case EVENT_ANIM_TMQ:
            OnEventTMQ(pEventData)
        break
        case EVENT_ANIM_EXPLOSION:
            OnEventExplosion(pEventData)
        break

    return True

def OnEventAnimEnd(self, pEventAnimEnd) -> None:
    CNtlPLEventGenerator.AnimEnd(GetSerialID(), pEventAnimEnd.uiAnimKey, INVALID_GRAPHIC_ANIMATION_ID)

def OnEventVisualSound(self, pEventSound) -> None:
    # Sound占쏙옙 Play占싼댐옙.

    if strlen(pEventSound.chSoundName) <= 1:
        return

    # LoopSound占싱곤옙 占싱뱄옙 占쏙옙占쏙옙占쏙옙 Play占실곤옙 占쌍다몌옙 Play占쏙옙占쏙옙 占십는댐옙.
    if pEventSound.bLoop and IsExistLoopSound(pEventSound.chSoundName):
        return

    # ������ ������ ���õǾ� �ִ°�쿡�� �������� �÷��̵ȴ�.
    soundFileName: "str" = None
    nMax = 1
    if strlen(pEventSound.chSoundName4) > 0:
        nMax = 4
    elif strlen(pEventSound.chSoundName3) > 0:
        nMax = 3
    elif strlen(pEventSound.chSoundName2) > 0:
        nMax = 2

    if nMax > 1:
        nRand = NtlRandomNumber(1, nMax)
        match nRand:
            case 1:
                soundFileName = pEventSound.chSoundName
            break
            case 2:
                soundFileName = pEventSound.chSoundName2
            break
            case 3:
                soundFileName = pEventSound.chSoundName3
            break
            case 4:
                soundFileName = pEventSound.chSoundName4
            break
    else:
        soundFileName = pEventSound.chSoundName

    # 占쏙옙치占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙
    fSoundPitch = NtlRandomNumber(pEventSound.fSoundPitchMin, pEventSound.fSoundPitchMax)

    tSoundParam: "sNtlSoundPlayParameta" = None
    tSoundParam.iChannelGroup = pEventSound.eSoundType
    tSoundParam.pcFileName = pEventSound.chSoundName
    tSoundParam.bLoop = B2b(pEventSound.bLoop)
    tSoundParam.fVolume = pEventSound.fSoundVolume * 0.01
    tSoundParam.fPitch = fSoundPitch
    tSoundParam.fXPos = m_vWorldPosition.x
    tSoundParam.fYPos = m_vWorldPosition.y
    tSoundParam.fZPos = m_vWorldPosition.z
    tSoundParam.fMinDistance = pEventSound.fSoundDist
    tSoundParam.fMaxDistance = pEventSound.fSoundDecayDist

    iRet = GetSoundManager().Play(tSoundParam)

    # Loop Sound占쏙옙 占쏙옙占쏙옙트占쏙옙 占쌩곤옙占싼댐옙.
    if iRet == SOUNDRESULT_OK and pEventSound.bLoop and tSoundParam.hHandle != INVALID_SOUND_HANDLE:
        AddLoopSound(tSoundParam.hHandle)

def OnEventVisualEffect(self, pEventVisualEffect) -> None:
    #Effect Name占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 Return占쏙옙 占싼댐옙.
    if strlen(pEventVisualEffect.chEffectName) <= 0:
        return

    if strlen(pEventVisualEffect.chBoneName) <= 0 and pEventVisualEffect.bAttachBone:
        return

    # 占쏙옙占쏙옙 LoopEffect 占쏙옙占쏙옙트占쏙옙 占쏙옙占쏙옙 占싱몌옙,Bone占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占십는댐옙.
    if IsExistLoopEffect(pEventVisualEffect.chEffectName, pEventVisualEffect.chBoneName):
        return
    #	DBO_WARNING_MESSAGE("pEventVisualEffect->chEffectName: " << pEventVisualEffect->chEffectName);
    pPLEntity = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pEventVisualEffect.chEffectName)
    DBO_ASSERT(pPLEntity, "Entity create failed.")

    #Insert the Serial ID of the Object into the Effect (for use in the Client).
    pPLEntity.SetSerialID(GetSerialID())

    pPLEntity.SetVisible(IsVisible(0))

    pInstanceEffect = pPLEntity

    # AutoDelete�� �ƴϸ� LoopEffect��� �����ϰ� ����Ʈ�� �߰��Ѵ�
    if not pPLEntity.IsAutoDelete():
        pLoopEffect = NTL_NEW SLoopEffect()
        pLoopEffect.pLoopEffectIntance = pInstanceEffect
        pLoopEffect.szBoneName = pEventVisualEffect.chBoneName

        AddLoopEffect(pLoopEffect)

    if not pEventVisualEffect.bAttach:
        vPos = GetPosition() + pEventVisualEffect.vOffSetPos
        pInstanceEffect.SetPosition(vPos)
    elif pEventVisualEffect.bAttachBone:
        attachAttr: "SPLAttachAttr" = None
        attachAttr.vOffsetPos = pEventVisualEffect.vOffSetPos

        AttachBone(pPLEntity, pEventVisualEffect.chBoneName, attachAttr)
    else:
        AttachWorldPosAndRotate(pPLEntity, pEventVisualEffect.vOffSetPos)

def OnEventAlphaFade(self, pEventAlpha) -> None:
    # Atomic Alpha占쏙옙 占쏙옙占쌔쇽옙占쏙옙 PL占쌤울옙占쏙옙 처占쏙옙占싼댐옙.
    if pEventAlpha.eAlphaEventType != SEventAlpha.E_ALPHA_EVENT_ATOMIC:
        CNtlPLEventGenerator.AnimEventAlpha(GetSerialID(), pEventAlpha)
        return

    for i in range(0, m_vecAtomicList.size()):
        if Helper_GetBitFlag(pEventAlpha.bfAtomicList, i):
            uiRenderFlag = RpNtlAtomicGetFlag(m_vecAtomicList[i].pData)
            RpNtlAtomicSetFlag(m_vecAtomicList[i].pData, uiRenderFlag | NTL_RUNTIME_ALPHA)

            strAtomicName = Helper_AtomicName(m_vecAtomicList[i].pData)
            GetAlphaBlendController().AddAtomicAlpha(strAtomicName.c_str(), pEventAlpha.nStartAlpha / 255.0, pEventAlpha.nDestAlpha / 255.0, pEventAlpha.fFadeTime, pEventAlpha.fLifeTime, False)

def OnEventTMQ(self, pEventTMQ) -> None:
    bIn: "RwBool" = None
    if pEventTMQ.eAnimCinematicEventType == E_ANIM_CINEMATIC_TMQ_IN:
        bIn = True
    else:
        bIn = False

    CNtlPLEventGenerator.AnimEventTMQ(GetSerialID(), bIn)

def OnEventExplosion(self, pEventExplosion) -> None:
    CNtlPLEventGenerator.AnimEventExplosion(GetSerialID(), pEventExplosion)

def ClearLoopSound(self) -> None:
    it = m_listLoopSound.begin()
    while True:  # was: for(; it != m_listLoopSound.end(); ++it)  TODO(snake): figure out what this loop does
        hSound = *it
        GetSoundManager().Stop(hSound)

    m_listLoopSound.clear()

def IsExistLoopSound(self, szSoundName) -> "RwBool":
    # Check if szSoundName is null
    if not szSoundName:
        return False

    # Check if sound manager is available
    pSoundManager = GetSoundManager()
    if not pSoundManager:
        return False

    it = m_listLoopSound.begin()
    while True:  # was: for(; it != m_listLoopSound.end(); ++it)  TODO(snake): figure out what this loop does
        hListSound = *it
        szListSoundName = pSoundManager.GetSoundName(hListSound)
        if szListSoundName and strlen(szListSoundName) > 0:
            if _strcmpi(szListSoundName, szSoundName) == 0:
                return True

    return False

def GetAnimPlayTime(self, uiAnimKey) -> "RwReal":
    # AnimTable占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占실억옙 占쏙옙占쏙옙 占십다몌옙 占쏙옙占쏙옙占쏙옙占쌔댐옙.
    if not m_pInstanceAnimTable:
        m_pInstanceAnimTable = NTL_NEW CNtlInstanceAnimTable()
        m_pInstanceAnimTable.Create(m_pProperty.GetAnimTable())

    pAnimData = m_pInstanceAnimTable.Get(uiAnimKey)
    if not pAnimData:
        return 0.0

    return pAnimData.pTypeAnimData.fPlayTime

def ClearLoopEffect(self) -> None:
    it = m_listLoopEffect.begin()
    while True:  # was: for(;it != m_listLoopEffect.end(); ++it)  TODO(snake): figure out what this loop does
        pLoopEffect = *it
        if pLoopEffect and pLoopEffect.pLoopEffectIntance:
            pLoopEffect.pLoopEffectIntance.Finish()

        NTL_DELETE(pLoopEffect)

    m_listLoopEffect.clear()

def IsExistLoopEffect(self, szEffectName, szBoneName) -> "RwBool":
    if not szEffectName or not szBoneName:
        return False

    it = m_listLoopEffect.begin()
    while True:  # was: for(;it != m_listLoopEffect.end(); ++it)  TODO(snake): figure out what this loop does
        pLoopEffect = *it
        if pLoopEffect and pLoopEffect.pLoopEffectIntance:
            if strcmp(pLoopEffect.pLoopEffectIntance.GetName(), szEffectName) == 0 and strcmp(pLoopEffect.szBoneName, szBoneName) == 0:
                return True

    return False

def SetAlpha(self, byValue) -> None:
    m_sColor.alpha = byValue

    if m_pClumpResource == None:
        return

    if byValue >= 255:
        for i in range(0, m_vecAtomicList.size()):
            uiRenderFlag = RpNtlAtomicGetFlag(m_vecAtomicList[i].pData)
            RpNtlAtomicSetFlag(m_vecAtomicList[i].pData, uiRenderFlag &(~NTL_RUNTIME_ALPHA))
    else:
        for i in range(0, m_vecAtomicList.size()):
            uiRenderFlag = RpNtlAtomicGetFlag(m_vecAtomicList[i].pData)
            RpNtlAtomicSetFlag(m_vecAtomicList[i].pData, uiRenderFlag | NTL_RUNTIME_ALPHA)

def SetAtomicWeightAlpha(self, pAtomicName, fWeightValue) -> None:
    for i in range(0, m_vecAtomicList.size()):
        if strcmp(Helper_AtomicName(m_vecAtomicList[i].pData), pAtomicName) == 0:
            byAlpha = (fWeightValue * 255.0)
            RpNtlAtomicSetAlpha(m_vecAtomicList[i].pData, byAlpha)
            break


def GetBoneMatrix(self, pBoneName) -> "RwMatrix":
    if not GetClump():
        return None

    if m_mapFrame.find( pBoneName ) == m_mapFrame.end():
        return None

    pFrame = m_mapFrame[pBoneName]

    if pFrame != None:
        return &pFrame.ltm

    return None

def GetBoneName(self, vecBoneName) -> None:
    for it in range(m_mapFrame.begin(), m_mapFrame.end()):
        vecBoneName.push_back(it.first)

def GetDirection(self) -> "RwV3d":
    return *RwMatrixGetAt(GetMatrix())

def UpdateLoopSoundPos(self) -> None:
    for each(SOUND_HANDLE hSound in m_listLoopSound)
        GetSoundManager().SetSoundPosition(hSound, m_vWorldPosition.x, m_vWorldPosition.y, m_vWorldPosition.z)

def CheckToonData(self) -> None:
    pAtomic = None
    pToonGeo = None
    for each(SEntityAtomicData* pAtomicData in m_vecAtomicList)
        pAtomic = pAtomicData.pData
        if pAtomic:
            pToonGeo = RpToonGeometryGetToonGeo( RpAtomicGetGeometry(pAtomic) )
            if pToonGeo:
                break

    if not pToonGeo or not pAtomic:
        return

    # Toon Apply (test)
    m_pToonData = NTL_NEW SToonData()
    m_pToonData.pTexture = CNtlPLResourceManager.GetInstance().LoadTexture("smooth.png", "texture/toon/")
    DBO_ASSERT(m_pToonData.pTexture, "Texture load failed.")

    m_pToonData.pToonInk = RpToonInkCreate()
    RpToonInkSetOverallThickness(m_pToonData.pToonInk, DEFAULT_INK_THICKNESS)
    colInk: "RwRGBA" = None
    colInk.red = colInk.green = colInk.blue = 0
    colInk.alpha = 255
    RpToonInkSetColor(m_pToonData.pToonInk, colInk)
    RpToonInkSetName(m_pToonData.pToonInk, "silhouette")
    m_pToonData.pToonPaint = RpToonPaintCreate()
    RpToonPaintSetGradientTexture(m_pToonData.pToonPaint, m_pToonData.pTexture)
    Helper_SetToonClump(GetClump(), m_pToonData)

# #ifdef dNTL_WORLD_CULLING_NEW
##include "NtlPLRenderGeometry.h"
def CullingTest(self, pRwCamera, uiRenderFrame) -> "RwBool":
    if m_uiRenderFrame != uiRenderFrame:
        if not CNtlPLEntity.CullingTest(pRwCamera, uiRenderFrame):
            iNumAtomic = RwInt32(m_vecAtomicList.size())
            iFrustumCheck = 0
            iOccluderCheck = 0

            if m_bActiveUpdate and iNumAtomic > 0:
                fVisibleDistance = GetVisibleCullingDistance()

                # #ifdef dNTL_WORLD_TOOL_MODE
                if not CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_VISIBILTITY_DIST):
                    fVisibleDistance = RwCameraGetFarClipPlane(pRwCamera)
                # #endif

                if IsCullingTestAllAtomic():
                    # [m_vecAtomicList.size()]占쏙옙 Occluder Proxy占쏙옙 Bounding Sphere占쏙옙.
                    for i in range(0, iNumAtomic):
                        # #ifdef _DEBUG
                        CNtlPLGlobal += 1.m_uiCullTestAtomicCnt
                        # #endif
                        pAtomic = RpAtomic(m_vecAtomicList.at(i).pData)
                        pSphere = RpAtomicGetWorldBoundingSphere(pAtomic)

                        if not CNtlPLGlobal.m_bCollObjVisible and (RpNtlAtomicGetFlag(pAtomic) & NTL_NOT_VISIBLE):
                            iFrustumCheck += 1
                        elif RpNtlCameraFrustumTestSphere(pRwCamera, pSphere, fVisibleDistance) == rwSPHEREOUTSIDE:
                            iFrustumCheck += 1
                        elif OccluderQuery(EOCCLUDER_SPHERE, EPLOCCLUDER_FUNC_OBJECT, pSphere, i):
                            iOccluderCheck += 1
                        else:
                            break
                else:
                    pSphere = GetBoundingSphere()

                    # 					static RwRGBA	clr = { 255, 255, 255 ,255 };
                    # 					static RwMatrix	mat;
                    #
                    # 					RwMatrixTranslate(&mat, &pSphere->center, rwCOMBINEREPLACE);
                    # 					RenderGeometryBillboardSphere(&mat, &clr, pSphere->radius, pRwCamera, TRUE);

                    # #ifdef _DEBUG
                    CNtlPLGlobal += 1.m_uiCullTestAtomicCnt
                    # #endif

                    if RpNtlCameraFrustumTestSphere(pRwCamera, pSphere, fVisibleDistance) == rwSPHEREOUTSIDE:
                        iFrustumCheck = iNumAtomic
                    elif OccluderQuery(EOCCLUDER_SPHERE, EPLOCCLUDER_FUNC_OBJECT, pSphere, iNumAtomic):
                        iOccluderCheck = iNumAtomic

            if iFrustumCheck >= iNumAtomic:
                m_uiCullFlags |= NTL_PLEFLAG_CULLED_CAMERA_FRUSTUM_OUT
            elif iFrustumCheck + iOccluderCheck >= iNumAtomic:
                # Frustum + Occluder 占쏙옙占쏙옙占쏙옙 Atomic 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쌕몌옙
                # OCCLUDER Flag�� ���� �Ѵ�. �� OccluderCheck ������ �����ؾ� �ϹǷ�, iFrustumCheck >= iNumAtomic�� ����ؾ߸� �����ϴ�.
                m_uiCullFlags |= NTL_PLEFLAG_CULLED_OCCLUDER
        SetCullFlags(m_uiCullFlags)
    return not IsVisible()
# #else
def CullingTest(self, pRwCamera) -> "RwBool":
    if not CNtlPLEntity.CullingTest(pRwCamera):
        iNumAtomic = RwInt32(m_vecAtomicList.size())

        if m_bActiveUpdate and iNumAtomic > 0:
            iFrustumCheck = 0
            iOccluderCheck = 0

            fVisibleDistance = GetVisibleCullingDistance()

            if m_bHaveAnim:
                for i in range(0, iNumAtomic):
                    # #ifdef _DEBUG
                    CNtlPLGlobal += 1.m_uiCullTestAtomicCnt
                    # #endif

                    pCullScheduling = GetNtlPLCullingScheduler()
                    if pCullScheduling:
                        pCullScheduling.IncAtomicOperator(PLENTITY_OBJECT)

                    pAtomic = RpAtomic(m_vecAtomicList.at(i).pData)
                    pSphere = &pAtomic.worldBoundingSphere

                    # #ifdef dNTL_WORLD_TOOL_MODE
                    if not CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_VISIBILTITY_DIST):
                        rwObjectSetFlags(pAtomic, rwObjectGetFlags(pAtomic) | rpATOMICRENDER)
                        continue
                    # #endif
                    if RpNtlCameraFrustumTestSphere(pRwCamera, pSphere, fVisibleDistance) == rwSPHEREOUTSIDE:
                        rwObjectSetFlags(pAtomic, rwObjectGetFlags(pAtomic) & (~rpATOMICRENDER))
                        iFrustumCheck += 1
                    elif OccluderQuery(EOCCLUDER_SPHERE, EPLOCCLUDER_FUNC_OBJECT, pSphere, i):
                        rwObjectSetFlags(pAtomic, rwObjectGetFlags(pAtomic) & (~rpATOMICRENDER))
                        iOccluderCheck += 1
                    else:
                        rwObjectSetFlags(pAtomic, rwObjectGetFlags(pAtomic) | rpATOMICRENDER)

                if iFrustumCheck >= iNumAtomic:
                    m_uiCullFlags |= NTL_PLEFLAG_CULLED_CAMERA_FRUSTUM_OUT
                elif iFrustumCheck + iOccluderCheck >= iNumAtomic:
                    # Frustum + Occluder 占쏙옙占쏙옙占쏙옙 Atomic 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쌕몌옙
                    # OCCLUDER Flag�� ���� �Ѵ�. �� OccluderCheck ������ �����ؾ� �ϹǷ�, iFrustumCheck >= iNumAtomic�� ����ؾ߸� �����ϴ�.
                    m_uiCullFlags |= NTL_PLEFLAG_CULLED_OCCLUDER
            else:
                # #ifdef _DEBUG
                CNtlPLGlobal += 1.m_uiCullTestAtomicCnt
                # #endif

                # #ifdef dNTL_WORLD_TOOL_MODE
                if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_VISIBILTITY_DIST):
                    pass  # TODO(snake): port the rest of this
                    # #endif
                if True:  # scoped block (python does not have those, so here is an if)
                    pCullScheduling = GetNtlPLCullingScheduler()
                    if pCullScheduling:
                        pCullScheduling.IncAtomicOperator(PLENTITY_OBJECT)

                    pSphere = GetBoundingSphere()
                    if RpNtlCameraFrustumTestSphere(pRwCamera, pSphere, fVisibleDistance) == rwSPHEREOUTSIDE:
                        m_uiCullFlags |= NTL_PLEFLAG_CULLED_CAMERA_FRUSTUM_OUT
                    elif OccluderQuery(EOCCLUDER_SPHERE, EPLOCCLUDER_FUNC_OBJECT, pSphere, 0):
                        m_uiCullFlags |= NTL_PLEFLAG_CULLED_OCCLUDER

    SetCullFlags(m_uiCullFlags)
    return RwBool(m_uiCullFlags)
# #endif

def GetVisibleCullingDistance(self) -> "RwReal":
    # #ifdef dNTL_WORLD_TOOL_MODE
    return m_fVisibleCullingDistance
    # #else
    # if (m_fVisibleCullingDistance > 1024 || m_fVisibleCullingDistance < GetNtlPLOptionManager()->GetObjectFar())
    # {
    # return m_fVisibleCullingDistance;
    # }
    return GetNtlPLOptionManager().GetObjectFar()
    # #endif

# RwPlane CNtlPLObject::g_planeFar;
#
# void CNtlPLObject::SetFarPlane(RwReal fFarDist)
# {
# 	RwMatrix* pmatCamera	= RwFrameGetLTM(RwCameraGetFrame(CNtlPLGlobal::m_RwCamera));
# 	g_planeFar.normal		= pmatCamera->at;
# 	g_planeFar.distance		= RwV3dDotProduct(&(pmatCamera->at * fFarDist + pmatCamera->pos), &pmatCamera->at);
# }

def SetLightMapMaterialFlags(self, uiFlags) -> None:
    # comment here  for the mini indoor
    # if (GetSceneManager()->GetActiveWorldType() == AW_RWWORLD)
    if GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
        for i in range(0, m_vecAtomicList.size()):
            pAtomic = m_vecAtomicList[i].pData

            pGeom = RpAtomicGetGeometry(pAtomic)
            if pGeom != None:
                nNumMat = RpGeometryGetNumMaterials(pGeom)
                for i in range(0, nNumMat):
                    pMaterial = RpGeometryGetMaterial(pGeom, i)
                    if pMaterial != None:
                        RtLtMapMaterialSetFlags(pMaterial, uiFlags)

def SetLightMapObjectFlags(self, uiFlags) -> None:
    # comment here  for the mini indoor
    # if (GetSceneManager()->GetActiveWorldType() == AW_RWWORLD)
    if GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
        for i in range(0, m_vecAtomicList.size()):
            pAtomic = m_vecAtomicList[i].pData

            RtLtMapAtomicSetFlags(pAtomic, uiFlags)

def GetLightMapMaterialFlags(self) -> "RwUInt32":
    for i in range(0, m_vecAtomicList.size()):
        pAtomic = m_vecAtomicList[i].pData
        pGeom = RpAtomicGetGeometry(pAtomic)
        if pGeom != None:
            nNumMat = RpGeometryGetNumMaterials(pGeom)
            for i in range(0, nNumMat):
                pMaterial = RpGeometryGetMaterial(pGeom, i)
                if pMaterial != None:
                    return RtLtMapMaterialGetFlags(pMaterial)
    return 0

def GetLightMapObjectFlags(self) -> "RwUInt32":
    for i in range(0, m_vecAtomicList.size()):
        pAtomic = m_vecAtomicList[i].pData

        return RtLtMapAtomicGetFlags(pAtomic)
    return 0

def AllocSchedulingLTProp(self) -> None:
    FreeSchedulingLTProp()

    m_pSchedulingLMProp = NTL_NEW sSCHEDULING_LM_PROP

def FreeSchedulingLTProp(self) -> None:
    if m_pSchedulingLMProp:
        for i in range(0, m_pSchedulingLMProp._vecSchedulingLMAtomProp.size()):
            pSchedulingLMAtomProp = m_pSchedulingLMProp._vecSchedulingLMAtomProp.at(i)

            NTL_DELETE(pSchedulingLMAtomProp)
        m_pSchedulingLMProp._vecSchedulingLMAtomProp.clear()

        NTL_DELETE(m_pSchedulingLMProp)

@dataclass  # was a struct
class SNtlRpWorldSectorIntersectionOBB:
    self.pOBB: "CNtlOBB" = None
    list* pvecRpWorldSector

def NtlRpWorldSectorIntersectionOBB(pIntersection, pRpWorldSector, pData) -> "RpWorldSector":
    OBBRpWorldSector: "CNtlOBB" = None
    pNtlRpWorldSectorIntersectionOBB = pData
    pBBoxRpWorldSector = RpWorldSectorGetBBox(pRpWorldSector)

    #占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙占싱깍옙 占쏙옙占쏙옙 占쏙옙占쏙옙 占쌉뤄옙.
    OBBRpWorldSector.fAxisLen[0] = (pBBoxRpWorldSector.sup.x - pBBoxRpWorldSector.inf.x) * 0.5
    OBBRpWorldSector.fAxisLen[1] = (pBBoxRpWorldSector.sup.y - pBBoxRpWorldSector.inf.y) * 0.5
    OBBRpWorldSector.fAxisLen[2] = (pBBoxRpWorldSector.sup.z - pBBoxRpWorldSector.inf.z) * 0.5
    OBBRpWorldSector.vAxisDir[0] = CNtlPLGlobal.m_vXAxisV3
    OBBRpWorldSector.vAxisDir[1] = CNtlPLGlobal.m_vYAxisV3
    OBBRpWorldSector.vAxisDir[2] = CNtlPLGlobal.m_vZAxisV3
    OBBRpWorldSector.vCenterPos.x= (pBBoxRpWorldSector.sup.x + pBBoxRpWorldSector.inf.x) * 0.5
    OBBRpWorldSector.vCenterPos.y= (pBBoxRpWorldSector.sup.y + pBBoxRpWorldSector.inf.y) * 0.5
    OBBRpWorldSector.vCenterPos.z= (pBBoxRpWorldSector.sup.z + pBBoxRpWorldSector.inf.z) * 0.5

    if CNtlOBB.IntersectionOBBvsOBB(pNtlRpWorldSectorIntersectionOBB.pOBB, OBBRpWorldSector):
        pNtlRpWorldSectorIntersectionOBB.pvecRpWorldSector.push_back(pRpWorldSector)
    return pRpWorldSector

def UpdateRpSectorOBBCheck(self) -> None:
    if GetSceneManager().GetActiveWorldType() != AW_RWWORLD:
        return

    bboxAABB = GetDefaultAABB()
    CNtlOBB.CalcOBBData(m_OBB, GetMatrix(), bboxAABB)
    m_vecRpWorldSector.clear()

    intersection: "RpIntersection" = None
    intersection.type = rpINTERSECTSPHERE
    intersection.t.sphere = *GetBoundingSphere()

    sNtlRpWorldSectorIntersectionOBB: "SNtlRpWorldSectorIntersectionOBB" = None
    sNtlRpWorldSectorIntersectionOBB.pOBB = m_OBB
    sNtlRpWorldSectorIntersectionOBB.pvecRpWorldSector = m_vecRpWorldSector

    RpWorldForAllWorldSectorIntersections(CNtlPLGlobal.m_pRpWorld, intersection, NtlRpWorldSectorIntersectionOBB, sNtlRpWorldSectorIntersectionOBB)

def IsRpWorldSectorList(self, pRpWorldSector) -> "RwBool":
    if not m_bHaveAnim and m_vecRpWorldSector.end() == find(m_vecRpWorldSector.begin(), m_vecRpWorldSector.end(), pRpWorldSector):
        return False
    return True

def GetObjectType(self) -> "RwUInt32":
    if m_pObjectType:
        return m_pObjectType.GetType()
    return EPL_OBJECT_TYPE_OUTDOOR_OBJECT

def SetObjectType(self, uiObjectType) -> None:
    if m_pObjectType:
        NTL_DELETE(m_pObjectType)

    match uiObjectType:
        case EPL_OBJECT_TYPE_OUTDOOR_OBJECT:
            break
        case EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE:
            m_pObjectType = NTL_NEW CNtlPLObjectType_MiniIndoor_Close
        break
        case EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
            m_pObjectType = NTL_NEW CNtlPLObjectType_MiniIndoor_Open
        break
        case EPL_OBJECT_TYPE_MINI_INDOOR_OBJECT:
            m_pObjectType = NTL_NEW CNtlPLObjectType_MiniIndoor_Object
        break

    if m_pObjectType:
        m_pObjectType.Create(self)

        AddSceneUpdate()
    else:
        RemoveSceneUpdate()

def AddSceneUpdate(self) -> None:
    # Animation占쏙옙 占쏙옙占신놂옙 ObjectType占쏙옙 MINI_INDOOR_CLOSE 占실댐옙 EPL_OBJECT_TYPE_MINI_INDOOR_OPEN占싱몌옙
    # UpdateList占쏙옙 占쏙옙占쏙옙占싼댐옙. Animation占쏙옙 占쏙옙占쏙옙占쏙옙 占쌍댐옙 Object占쏙옙 SetProperty占쏙옙占쏙옙 Update Flag占쏙옙 占쏙옙占쏙옙 占싹깍옙 占쏙옙占쏙옙占쏙옙
    # 占쏙옙占썩서占쏙옙 占쏙옙占쏙옙占쌔쇽옙占쏙옙 占싫된댐옙.
    if GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN or not m_bHaveAnim:
        GetSceneManager().AddUpdate(self)

def RemoveSceneUpdate(self) -> None:
    # Animation占쏙옙 占쏙옙占신놂옙 ObjectType占쏙옙 MINI_INDOOR_CLOSE 占실댐옙 EPL_OBJECT_TYPE_MINI_INDOOR_OPEN占싱몌옙
    # UpdateList占쏙옙 占쏙옙占쏙옙占싼댐옙. Animation占쏙옙 占쏙옙占쏙옙占쏙옙 占쌍댐옙 Object占쏙옙 SetProperty占쏙옙占쏙옙 Update Flag占쏙옙 占쏙옙占쏙옙 占싹깍옙 占쏙옙占쏙옙占쏙옙
    # 占쏙옙占썩서占쏙옙 占쏙옙占쏙옙占쌔쇽옙占쏙옙 占싫된댐옙.
    if GetObjectType() != EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE and GetObjectType() != EPL_OBJECT_TYPE_MINI_INDOOR_OPEN and not m_bHaveAnim:
        GetSceneManager().RemoveUpdate(self)

# #ifdef dNTL_WORLD_TOOL_MODE

def SaveSwapFile(self, x, y, z) -> None:
    vSectorPos: "RwV3d" = None

    vSectorPos.x = x
    vSectorPos.y = y
    vSectorPos.z = z

    iSectorIdx = GetSceneManager().GetWorld().GetWorldFieldMgr().GetSectorIdx(vSectorPos)
    if iSectorIdx != -1:
        pSector = &GetSceneManager().GetWorld().GetWorldFieldMgr().m_pSectors[iSectorIdx]
        iNumTrigger = 0
        iNumNonTrigger = 0

        iNum = RwInt32(pSector.m_vecNtlPLEntityOrnament.size())
        for i in range(0, iNum):
            pObject = CNtlPLObject(pSector.m_vecNtlPLEntityOrnament.at(i))

            if pObject.GetFlags() & NTL_PLEFLAG_TRIGGER:
                iNumTrigger += 1
            else:
                iNumNonTrigger += 1

        _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
        if _chdir("swap") == -1:
            _mkdir("swap")
            _chdir("swap")

        if _chdir("obj") == -1:
            _mkdir("obj")
            _chdir("obj")

        # trigger file
        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.objt", iSectorIdx)

        pFileTrigger: "FILE" = None
        if fopen_s(pFileTrigger, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
            DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            return

        # nontrigger file
        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.obj", iSectorIdx)

        pFileNonTrigger: "FILE" = None
        if fopen_s(pFileNonTrigger, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
            fclose(pFileTrigger)

            DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            return

        fwrite(iNumTrigger, len(RwInt32), 1, pFileTrigger)
        fwrite(iNumNonTrigger, len(RwInt32), 1, pFileNonTrigger)

        for i in range(0, iNum):
            pObject = CNtlPLObject(pSector.m_vecNtlPLEntityOrnament.at(i))

            uiMinimapLayer = pObject.GetMinimapLayer()
            if pObject.GetFlags() & NTL_PLEFLAG_TRIGGER:
                fwrite(uiMinimapLayer, len(RwUInt32), 1, pFileTrigger)
            else:
                fwrite(uiMinimapLayer, len(RwUInt32), 1, pFileNonTrigger)

        fclose(pFileTrigger)
        fclose(pFileNonTrigger)
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

def LoadSwapFile(self, x, y, z) -> None:
    vSectorPos: "RwV3d" = None

    vSectorPos.x = x
    vSectorPos.y = y
    vSectorPos.z = z

    iSectorIdx = GetSceneManager().GetWorld().GetWorldFieldMgr().GetSectorIdx(vSectorPos)
    if iSectorIdx != -1:
        pSector = &GetSceneManager().GetWorld().GetWorldFieldMgr().m_pSectors[iSectorIdx]

        _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
        _chdir("swap")
        _chdir("obj")

        # trigger file
        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.objt", iSectorIdx)

        pFileTrigger: "FILE" = None
        if fopen_s(pFileTrigger, dGET_WORLD_PARAM().WorldChar64Buf, "rb"):
            DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            return

        # nontrigger file
        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.obj", iSectorIdx)

        pFileNonTrigger: "FILE" = None
        if fopen_s(pFileNonTrigger, dGET_WORLD_PARAM().WorldChar64Buf, "rb"):
            fclose(pFileTrigger)

            DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            return

        iNum: "RwInt32" = None
        iNumTrigger: "RwInt32" = None
        iNumNonTirgger: "RwInt32" = None

        fread(iNumTrigger, len(RwInt32), 1, pFileTrigger)
        fread(iNumNonTirgger, len(RwInt32), 1, pFileNonTrigger)

        iNum = iNumTrigger + iNumNonTirgger
        for i in range(0, iNum):
            pObject = CNtlPLObject(pSector.m_vecNtlPLEntityOrnament.at(i))

            uiMinimapLayer = pObject.GetMinimapLayer()
            if pObject.GetFlags() & NTL_PLEFLAG_TRIGGER:
                fread(uiMinimapLayer, len(RwUInt32), 1, pFileTrigger)
            else:
                fread(uiMinimapLayer, len(RwUInt32), 1, pFileNonTrigger)
            pObject.SetMinimapLayer(uiMinimapLayer)

        fclose(pFileTrigger)
        fclose(pFileNonTrigger)
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

# #endif

def IsCullingTestAllAtomic(self) -> "RwBool":
    if m_uiCurAnimKey != INVALID_DWORD:  # �� Ű���� Ʈ���� �ִϸ��̼��� ����ɶ��� ��ȿ�ϴ�.
        pTypeAnimData = m_pProperty.GetAnimTable().Get(m_uiCurAnimKey)
        if not pTypeAnimData:
            return True

        return pTypeAnimData.IsCullTestAllAtomic()
    else:
        return m_pProperty.IsCullTestAllAtomic()

def LoadFromFile(self, pFile, eActiveWorldType) -> "RwBool":
    if GetObjectTypePtr() and (GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN):
        GetObjectTypePtr().LoadFromFile(pFile)

    # serial id
    uiSID: "RwUInt32" = None
    fread(uiSID, len(RwUInt32), 1, pFile)
    SetSID(uiSID)

    # object id
    uiObjectID: "RwUInt32" = None
    fread(uiObjectID, len(RwUInt32), 1, pFile)
    SetObjectSerialID(uiObjectID)

    # object name index
    dwNameIdx: "DWORD" = None
    fread(dwNameIdx, len(DWORD), 1, pFile)
    SetObjNameIdx(dwNameIdx)

    # visibility distance
    fVisibilityDistance: "RwReal" = None
    fread(fVisibilityDistance, len(RwReal), 1, pFile)
    SetVisibleCullingDistance(fVisibilityDistance)

    uiFlags = 0
    fread(uiFlags, len(RwUInt32), 1, pFile)
    SetFlags(GetFlags() | uiFlags)

    # object PS map
    LoadPSMap(pFile)

    if not GetNtlResourceManager().IsLoadScheduling():
        SetAtomicPSMap()

    # milepost GUID
    bEnableFlag: "RwBool" = None
    fread(bEnableFlag, len(RwBool), 1, pFile)
    if bEnableFlag:
        uiMilePostGUID: "RwUInt32" = None
        fread(uiMilePostGUID, len(RwUInt32), 1, pFile)
        SetMilepostID(uiMilePostGUID)

    # attach lightojbect
    LoadLightObjectAttachData(pFile)

    if eActiveWorldType == AW_HEGITHFIELD:
        bUnknown = False
        fread(bUnknown, len(BOOL), 1, pFile)

        if bUnknown == False:
            return True
    elif eActiveWorldType != AW_RWWORLD:
        return True

    # Illumination
    if GetNtlResourceManager().IsLoadScheduling():
        LoadSchedulingLightmapProp(pFile)
    else:
        LoadLightmap(pFile)

    return True

def SaveIntoFile(self, pFile, eActiveWorldType) -> "RwBool":
    if GetObjectTypePtr() and (GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN):
        GetObjectTypePtr().SaveIntoFile(pFile)

    # serial id
    uiSID = GetSID()
    fwrite(uiSID, len(RwUInt32), 1, pFile)

    # object id, always written: LoadFromFile reads it for every world type
    uiObjectID = GetObjectSerialID()
    if uiObjectID == 0:
        uiObjectID = dGET_WORLD_PARAM().WorldObjectSerialID
        dGET_WORLD_PARAM += 1().WorldObjectSerialID
    fwrite(uiObjectID, len(RwUInt32), 1, pFile)

    # object name index
    dwNameIdx = GetObjNameIdx()
    fwrite(dwNameIdx, len(DWORD), 1, pFile)

    # visibility distance
    fVisibilityDistance = GetVisibleCullingDistance()
    fwrite(fVisibilityDistance, len(RwReal), 1, pFile)

    bEnableFlag: "RwBool" = None
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION_OLD):
        # enable trigger
        bEnableFlag = GetFlags() & NTL_PLEFLAG_TRIGGER
        fwrite(bEnableFlag, len(RwBool), 1, pFile)

        # enable selection
        bEnableFlag = GetFlags() & NTL_PLEFLAG_SELECTION
        fwrite(bEnableFlag, len(RwBool), 1, pFile)

        # enable alterable; dynamic obj.s.
        bEnableFlag = GetFlags() & NTL_PLEFLAG_ALTERABLE
        fwrite(bEnableFlag, len(RwBool), 1, pFile)

        # enable portal
        bEnableFlag = GetFlags() & NTL_PLEFLAG_PORTAL
        fwrite(bEnableFlag, len(RwBool), 1, pFile)

        # enable path engine collision
        bEnableFlag = GetFlags() & NTL_PLEFLAG_PECOLLISION
        fwrite(bEnableFlag, len(RwBool), 1, pFile)

        # enable shadow prop
        bEnableFlag = GetFlags() & NTL_PLEFLAG_SHADOW_PROP
        fwrite(bEnableFlag, len(RwBool), 1, pFile)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION):
        uiFlags = GetFlags() & (NTL_PLEFLAG_TRIGGER | NTL_PLEFLAG_SELECTION | NTL_PLEFLAG_ALTERABLE | NTL_PLEFLAG_PORTAL | NTL_PLEFLAG_PECOLLISION | NTL_PLEFLAG_SHADOW_PROP)

        fwrite(uiFlags, len(RwUInt32), 1, pFile)

    # object PS map
    SavePSMap(pFile)

    # milepost GUID
    uiMilePostGUID = GetMilepostID()

    bEnableFlag = (GetProperty().GetObjectType() == E_OBJECT_MILEPOST and uiMilePostGUID)
    fwrite(bEnableFlag, len(RwBool), 1, pFile)
    if bEnableFlag:
        fwrite(uiMilePostGUID, len(RwUInt32), 1, pFile)

    # attach lightojbect
    SaveLightObjectAttachData(pFile)

    # Illumination; an outdoor object flags whether a lightmap follows, LoadFromFile reads the flag
    if eActiveWorldType == AW_HEGITHFIELD:
        bLightmap = False
        for i in range(0, m_vecAtomicList.size() and not bLightmap):
            bLightmap = RpLtMapAtomicGetLightMap(m_vecAtomicList[i].pData) != None

        fwrite(bLightmap, len(BOOL), 1, pFile)
        if bLightmap:
            SaveLightmap(pFile)
    elif eActiveWorldType == AW_RWWORLD:
        SaveLightmap(pFile)

    return True

def SkipToFile(self, pFile, eActiveWorldType, uiObjectType) -> "RwInt32":
    if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
        CNtlPLObjectTypeHasProperty.SkipToFile(pFile)

    .fseek(pFile, (len(RwUInt32)), SEEK_CUR)  # trigger obj serial id

    .fseek(pFile, (len(RwUInt32)), SEEK_CUR)  # object serial id

    .fseek(pFile, (len(DWORD)), SEEK_CUR)  # object name index
    .fseek(pFile, (len(RwReal)), SEEK_CUR)  # visibility distance

    .fseek(pFile, len(RwUInt32), SEEK_CUR)  # flags

    SkipPSMap(pFile)

    # milepost
    bMilepost: "RwBool" = None
    .fread(bMilepost, len(RwBool), 1, pFile)
    if bMilepost:
        .fseek(pFile, len(RwUInt32), SEEK_CUR)

    # attach light object skip
    SkipLightObjectAttachData(pFile)


    if eActiveWorldType == AW_HEGITHFIELD:
        bUnknown = False
        fread(bUnknown, len(BOOL), 1, pFile)

        if bUnknown == False:
            return True
    elif eActiveWorldType != AW_RWWORLD:
        return True

    # Illumination
    SkipLightmap(pFile)

    return ftell(pFile)

def SaveIntoFileFromFileMem(self, pFile, pFileMem, eActiveWorldType, uiObjectType) -> "BYTE":
    if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
        pFileMem = CNtlPLObjectTypeHasProperty.SaveIntoFileFromFileMem(pFile, pFileMem)

    # trigger obj serial id
    .fwrite(pFileMem, len(RwUInt32), 1, pFile)
    pFileMem += len(RwUInt32)

    # object serial id, present for every world type
    .fwrite(pFileMem, len(RwUInt32), 1, pFile)
    pFileMem += len(RwUInt32)

    # trigger obj object name index
    .fwrite(pFileMem, len(DWORD), 1, pFile)
    pFileMem += len(DWORD)

    # visibility distance
    .fwrite(pFileMem, len(RwReal), 1, pFile)
    pFileMem += len(RwReal)

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        # enable trigger
        .fwrite(pFileMem, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)

        # enable selection
        .fwrite(pFileMem, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)

        # enable alterable
        .fwrite(pFileMem, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)

        # enable portal
        .fwrite(pFileMem, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)

        # enable path engine collision
        .fwrite(pFileMem, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)

        # enable ShadowProp
        .fwrite(pFileMem, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        .fwrite(pFileMem, len(RwUInt32), 1, pFile)
        pFileMem += len(RwUInt32)

    pFileMem = SavePSMapFromFileMem(pFile, pFileMem)

    # milepost
    EnableFlg: "RwBool" = None
    CopyMemory(EnableFlg, pFileMem, len(RwBool))
    fwrite(EnableFlg, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)
    if EnableFlg:
        fwrite(pFileMem, len(RwUInt32), 1, pFile)
        pFileMem += len(RwUInt32)

    pFileMem = SaveLightObjectAttachDataFromFileMem(pFile, pFileMem)

    # an outdoor object flags whether a lightmap follows
    if eActiveWorldType == AW_HEGITHFIELD:
        bLightmap = False
        CopyMemory(bLightmap, pFileMem, len(BOOL))
        .fwrite(pFileMem, len(BOOL), 1, pFile)
        pFileMem += len(BOOL)

        if bLightmap:
            pFileMem = SaveLightmapFromFileMem(pFile, pFileMem)
    elif eActiveWorldType == AW_RWWORLD:
        pFileMem = SaveLightmapFromFileMem(pFile, pFileMem)

    return pFileMem

def SaveLightObjectAttachDataFromFileMem(self, pFile, pFileMem) -> "BYTE":
    iLightObjectNum: "RwInt32" = None
    CopyMemory(iLightObjectNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    fwrite(iLightObjectNum, len(RwInt32), 1, pFile)

    for j in range(0, iLightObjectNum):
        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
            fwrite(pFileMem, len(RwChar) * MAX_ATTR_BONE_NAME, 1, pFile)
            pFileMem += len(RwChar) * MAX_ATTR_BONE_NAME
        elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
            uiLength = 0

            CopyMemory(uiLength, pFileMem, len(RwUInt32))
            fwrite(uiLength, len(RwUInt32), 1, pFile)
            pFileMem += len(RwUInt32)

            fwrite(pFileMem, len(RwChar) * uiLength, 1, pFile)
            pFileMem += len(RwChar) * uiLength

        fwrite(pFileMem, len(RpLightType), 1, pFile)
        pFileMem += len(RpLightType)
        fwrite(pFileMem, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)

        fwrite(pFileMem, len(RwV3d), 1, pFile)
        pFileMem += len(RwV3d)

        fwrite(pFileMem, len(RwV3d), 1, pFile)
        pFileMem += len(RwV3d)

        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
            fwrite(pFileMem, len(RwRGBAReal), 1, pFile)
            pFileMem += len(RwRGBAReal)
        elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
            fwrite(pFileMem, len(RwRGBA), 1, pFile)
            pFileMem += len(RwRGBA)

        fwrite(pFileMem, len(RwReal), 1, pFile)
        pFileMem += len(RwReal)
        fwrite(pFileMem, len(RwReal), 1, pFile)
        pFileMem += len(RwReal)

        fwrite(pFileMem, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)
        fwrite(pFileMem, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)
    return pFileMem

def SaveLightmapFromFileMem(self, pFile, pFileMem) -> "BYTE":
    uiLtMapObjectFlags: "RwUInt32" = None
    CopyMemory(uiLtMapObjectFlags, pFileMem, len(RwUInt32))
    fwrite(uiLtMapObjectFlags, len(RwUInt32), 1, pFile)
    pFileMem += len(RwUInt32)

    uiLtMapMaterialFlags: "RwUInt32" = None
    CopyMemory(uiLtMapMaterialFlags, pFileMem, len(RwUInt32))
    fwrite(uiLtMapMaterialFlags, len(RwUInt32), 1, pFile)
    pFileMem += len(RwUInt32)

    iAtomicCnt: "RwInt32" = None
    CopyMemory(iAtomicCnt, pFileMem, len(RwInt32))
    fwrite(iAtomicCnt, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)

    for j in range(0, iAtomicCnt):
        bLitmapExisted: "RwBool" = None
        CopyMemory(bLitmapExisted, pFileMem, len(RwBool))
        fwrite(bLitmapExisted, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)

        if bLitmapExisted:
            szAtomName = [None] * 64  # was RwChar[64]
            szTexName = [None] * 64  # was RwChar[64]
            if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
                CopyMemory(szAtomName, pFileMem, len(RwChar) * 64)
                fwrite(szAtomName, len(RwChar) * 64, 1, pFile)
                pFileMem += len(RwChar) * 64

                CopyMemory(szTexName, pFileMem, len(RwChar) * 64)
                fwrite(szTexName, len(RwChar) * 64, 1, pFile)
                pFileMem += len(RwChar) * 64
            elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
                uiLength = 0

                CopyMemory(uiLength, pFileMem, len(RwUInt32))
                fwrite(uiLength, len(RwUInt32), 1, pFile)
                pFileMem += len(RwUInt32)

                CopyMemory(szAtomName, pFileMem, len(RwChar) * uiLength)
                szAtomName[uiLength] = '\0'
                fwrite(szAtomName, len(RwChar) * uiLength, 1, pFile)
                pFileMem += len(RwChar) * uiLength

                CopyMemory(uiLength, pFileMem, len(RwUInt32))
                fwrite(uiLength, len(RwUInt32), 1, pFile)
                pFileMem += len(RwUInt32)

                CopyMemory(szAtomName, pFileMem, len(RwChar) * uiLength)
                szAtomName[uiLength] = '\0'
                fwrite(szAtomName, len(RwChar) * uiLength, 1, pFile)
                pFileMem += len(RwChar) * uiLength

            iUVCnt: "RwInt32" = None
            CopyMemory(iUVCnt, pFileMem, len(RwInt32))
            fwrite(iUVCnt, len(RwInt32), 1, pFile)
            pFileMem += len(RwInt32)

            pTexCoords = NTL_NEW RwTexCoords [ iUVCnt ]
            CopyMemory(pTexCoords, pFileMem, len(RwTexCoords) * iUVCnt)
            fwrite(pTexCoords, len(RwTexCoords) * iUVCnt, 1, pFile)
            pFileMem += len(RwTexCoords) * iUVCnt
            NTL_ARRAY_DELETE(pTexCoords)

    return pFileMem

def SkipLightObjectAttachData(self, pFile) -> "RwInt32":
    iLightObjectNum: "RwInt32" = None
    fread(iLightObjectNum, len(RwInt32), 1, pFile)

    for j in range(0, iLightObjectNum):
        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
            uiLength = 0
            fread(uiLength, len(RwUInt32), 1, pFile)
            fseek(pFile, len(RwChar) * uiLength, SEEK_CUR)

        fseek(pFile, len(RpLightType), SEEK_CUR)
        fseek(pFile, len(RwBool), SEEK_CUR)

        fseek(pFile, len(RwV3d), SEEK_CUR)

        fseek(pFile, len(RwV3d), SEEK_CUR)

        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
            fseek(pFile, len(RwRGBA), SEEK_CUR)

        fseek(pFile, len(RwReal), SEEK_CUR)
        fseek(pFile, len(RwReal), SEEK_CUR)

        fseek(pFile, len(RwBool), SEEK_CUR)
        fseek(pFile, len(RwBool), SEEK_CUR)

    return ftell(pFile)

def SkipLightmap(self, pFile) -> "RwInt32":
    .fseek(pFile, len(RwUInt32), SEEK_CUR)  # uiLtMapObjectFlag
    .fseek(pFile, len(RwUInt32), SEEK_CUR)  # uiLtMapMaterialFlags

    iAtomicCnt: "RwInt32" = None
    .fread(iAtomicCnt, len(RwInt32), 1, pFile)

    for j in range(0, iAtomicCnt):
        bLitmapExisted: "RwBool" = None
        .fread(bLitmapExisted, len(RwBool), 1, pFile)

        if bLitmapExisted:
            if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
                uiLength = 0

                fread(uiLength, len(RwUInt32), 1, pFile)
                fseek(pFile, len(RwChar) * uiLength, SEEK_CUR)

                fread(uiLength, len(RwUInt32), 1, pFile)
                fseek(pFile, len(RwChar) * uiLength, SEEK_CUR)

            iUVCnt: "RwInt32" = None
            .fread(iUVCnt, len(RwInt32), 1, pFile)
            .fseek(pFile, len(RwTexCoords) * iUVCnt, SEEK_CUR)

    return ftell(pFile)

def SkipToFileMem(self, pFileMem, eActiveWorldType, uiObjectType) -> "BYTE":
    if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
        pFileMem = CNtlPLObjectTypeHasProperty.SkipToFileMem(pFileMem)

    # trigger obj serial id
    pFileMem += len(RwUInt32)

    # object serial id, present for every world type
    pFileMem += len(RwUInt32)

    # trigger obj object name index
    pFileMem += len(DWORD)

    # visibility distance
    pFileMem += len(RwReal)

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        # enable trigger
        pFileMem += len(RwBool)

        # enable selection
        pFileMem += len(RwBool)

        # enable alterable
        pFileMem += len(RwBool)

        # enable portal
        pFileMem += len(RwBool)

        # enable path engine collision
        pFileMem += len(RwBool)

        # enable ShadowProp
        pFileMem += len(RwBool)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        pFileMem += len(RwUInt32)

    pFileMem = SkipPSMapToFileMem(pFileMem)

    # milepost
    EnableFlg: "RwBool" = None
    CopyMemory(EnableFlg, pFileMem, len(RwBool))
    pFileMem += len(RwBool)
    if EnableFlg:
        pFileMem += len(RwUInt32)

    pFileMem = SkipLightObjectAttachDataToFileMem(pFileMem)

    # an outdoor object flags whether a lightmap follows
    if eActiveWorldType == AW_HEGITHFIELD:
        bLightmap = False
        CopyMemory(bLightmap, pFileMem, len(BOOL))
        pFileMem += len(BOOL)

        if bLightmap:
            pFileMem = SkipLightmapToFileMem(pFileMem)
    elif eActiveWorldType == AW_RWWORLD:
        pFileMem = SkipLightmapToFileMem(pFileMem)

    return pFileMem

def SkipLightObjectAttachDataToFileMem(self, pFileMem) -> "BYTE":
    iLightObjectNum: "RwInt32" = None
    CopyMemory(iLightObjectNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)

    for j in range(0, iLightObjectNum):
        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
            pFileMem += len(RwChar) * MAX_ATTR_BONE_NAME
        elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
            uiLength = 0

            CopyMemory(uiLength, pFileMem, len(RwUInt32))
            pFileMem += len(RwUInt32)

            pFileMem += len(RwChar) * uiLength

        pFileMem += len(RpLightType)
        pFileMem += len(RwBool)

        pFileMem += len(RwV3d)

        pFileMem += len(RwV3d)

        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
            pFileMem += len(RwRGBAReal)
        elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
            pFileMem += len(RwRGBA)

        pFileMem += len(RwReal)
        pFileMem += len(RwReal)

        pFileMem += len(RwBool)
        pFileMem += len(RwBool)
    return pFileMem

def SkipLightmapToFileMem(self, pFileMem) -> "BYTE":
    uiLtMapObjectFlags: "RwUInt32" = None
    CopyMemory(uiLtMapObjectFlags, pFileMem, len(RwUInt32))
    pFileMem += len(RwUInt32)

    uiLtMapMaterialFlags: "RwUInt32" = None
    CopyMemory(uiLtMapMaterialFlags, pFileMem, len(RwUInt32))
    pFileMem += len(RwUInt32)

    iAtomicCnt: "RwInt32" = None
    CopyMemory(iAtomicCnt, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)

    for j in range(0, iAtomicCnt):
        bLitmapExisted: "RwBool" = None
        CopyMemory(bLitmapExisted, pFileMem, len(RwBool))
        pFileMem += len(RwBool)

        if bLitmapExisted:
            szAtomName = [None] * 64  # was RwChar[64]
            szTexName = [None] * 64  # was RwChar[64]
            if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
                CopyMemory(szAtomName, pFileMem, len(RwChar) * 64)
                pFileMem += len(RwChar) * 64

                CopyMemory(szTexName, pFileMem, len(RwChar) * 64)
                pFileMem += len(RwChar) * 64
            elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
                uiLength = 0

                CopyMemory(uiLength, pFileMem, len(RwUInt32))
                pFileMem += len(RwUInt32)

                CopyMemory(szAtomName, pFileMem, len(RwChar) * uiLength)
                szAtomName[uiLength] = '\0'
                pFileMem += len(RwChar) * uiLength

                CopyMemory(uiLength, pFileMem, len(RwUInt32))
                pFileMem += len(RwUInt32)

                CopyMemory(szAtomName, pFileMem, len(RwChar) * uiLength)
                szAtomName[uiLength] = '\0'
                pFileMem += len(RwChar) * uiLength

            iUVCnt: "RwInt32" = None
            CopyMemory(iUVCnt, pFileMem, len(RwInt32))
            pFileMem += len(RwInt32)

            pFileMem += len(RwTexCoords) * iUVCnt

    return pFileMem

def SkipToFileMemGetEnabledTrigger(self, pFileMem, eActiveWorldType, uiObjectType, pResult) -> "BYTE":
    if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
        pFileMem = CNtlPLObjectTypeHasProperty.SkipToFileMem(pFileMem)

    # trigger obj serial id
    pFileMem += len(RwUInt32)

    # object serial id, present for every world type
    pFileMem += len(RwUInt32)

    # trigger obj object name index
    pFileMem += len(DWORD)

    # visibility distance
    pFileMem += len(RwReal)

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        # enable trigger
        CopyMemory(pResult, pFileMem, len(RwBool))
        pFileMem += len(RwBool)

        # enable selection
        pFileMem += len(RwBool)

        # enable alterable
        pFileMem += len(RwBool)

        # enable portal
        pFileMem += len(RwBool)

        # enable path engine collision
        pFileMem += len(RwBool)

        # enable ShadowProp
        pFileMem += len(RwBool)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiFlags = 0
        CopyMemory(uiFlags, pFileMem, len(RwUInt32))
        pFileMem += len(RwUInt32)

        *pResult = ((uiFlags & NTL_PLEFLAG_TRIGGER) != 0)

    pFileMem = SkipPSMapToFileMem(pFileMem)

    # milepost
    EnableFlg: "RwBool" = None
    CopyMemory(EnableFlg, pFileMem, len(RwBool))
    pFileMem += len(RwBool)
    if EnableFlg:
        pFileMem += len(RwUInt32)

    pFileMem = SkipLightObjectAttachDataToFileMem(pFileMem)

    # an outdoor object flags whether a lightmap follows
    if eActiveWorldType == AW_HEGITHFIELD:
        bLightmap = False
        CopyMemory(bLightmap, pFileMem, len(BOOL))
        pFileMem += len(BOOL)

        if bLightmap:
            pFileMem = SkipLightmapToFileMem(pFileMem)
    elif eActiveWorldType == AW_RWWORLD:
        pFileMem = SkipLightmapToFileMem(pFileMem)

    return pFileMem

def SkipToFileMemGetEnabledPEC(self, pFileMem, eActiveWorldType, uiObjectType, pResult) -> "BYTE":
    if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
        pFileMem = CNtlPLObjectTypeHasProperty.SkipToFileMem(pFileMem)

    # trigger obj serial id
    pFileMem += len(RwUInt32)

    # object serial id, present for every world type
    pFileMem += len(RwUInt32)

    # trigger obj object name index
    pFileMem += len(DWORD)

    # visibility distance
    pFileMem += len(RwReal)

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        # enable trigger
        pFileMem += len(RwBool)

        # enable selection
        pFileMem += len(RwBool)

        # enable alterable
        pFileMem += len(RwBool)

        # enable portal
        pFileMem += len(RwBool)

        # enable path engine collision
        CopyMemory(pResult, pFileMem, len(RwBool))
        pFileMem += len(RwBool)

        # enable ShadowProp
        pFileMem += len(RwBool)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiFlags = 0
        CopyMemory(uiFlags, pFileMem, len(RwUInt32))
        pFileMem += len(RwUInt32)

        *pResult = ((uiFlags & NTL_PLEFLAG_PECOLLISION) != 0)


    pFileMem = SkipPSMapToFileMem(pFileMem)

    # milepost
    EnableFlg: "RwBool" = None
    CopyMemory(EnableFlg, pFileMem, len(RwBool))
    pFileMem += len(RwBool)
    if EnableFlg:
        pFileMem += len(RwUInt32)

    pFileMem = SkipLightObjectAttachDataToFileMem(pFileMem)

    # an outdoor object flags whether a lightmap follows
    if eActiveWorldType == AW_HEGITHFIELD:
        bLightmap = False
        CopyMemory(bLightmap, pFileMem, len(BOOL))
        pFileMem += len(BOOL)

        if bLightmap:
            pFileMem = SkipLightmapToFileMem(pFileMem)
    elif eActiveWorldType == AW_RWWORLD:
        pFileMem = SkipLightmapToFileMem(pFileMem)

    return pFileMem

def SaveIntoFileFromFileMemVisibilityDistance(self, pFile, pFileMem, eActiveWorldType, uiObjectType, fVD, fMinVD, fMaxVD) -> "BYTE":
    if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
        pFileMem = CNtlPLObjectTypeHasProperty.SaveIntoFileFromFileMem(pFile, pFileMem)

    # trigger obj serial id
    .fwrite(pFileMem, len(RwUInt32), 1, pFile)
    pFileMem += len(RwUInt32)

    # object serial id, present for every world type
    .fwrite(pFileMem, len(RwUInt32), 1, pFile)
    pFileMem += len(RwUInt32)

    # trigger obj object name index
    .fwrite(pFileMem, len(DWORD), 1, pFile)
    pFileMem += len(DWORD)

    # visibility distance
    CLAMP(fVD, 70, 600)
    CLAMP(fMinVD, 70, 600)
    CLAMP(fMaxVD, 70, 600)

    fCurVD: "RwReal" = None
    CopyMemory(fCurVD, pFileMem, len(RwReal))
    pFileMem += len(RwReal)
    if fCurVD > fMinVD and fCurVD < fMaxVD:
        .fwrite(fVD, len(RwReal), 1, pFile)
    else:
        .fwrite(fCurVD, len(RwReal), 1, pFile)

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        # enable trigger
        .fwrite(pFileMem, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)

        # enable selection
        .fwrite(pFileMem, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)

        # enable alterable
        .fwrite(pFileMem, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)

        # enable portal
        .fwrite(pFileMem, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)

        # enable path engine collision
        .fwrite(pFileMem, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)

        # enable ShadowProp
        .fwrite(pFileMem, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        .fwrite(pFileMem, len(RwUInt32), 1, pFile)
        pFileMem += len(RwUInt32)

    pFileMem = SavePSMapFromFileMem(pFile, pFileMem)

    # milepost
    EnableFlg: "RwBool" = None
    CopyMemory(EnableFlg, pFileMem, len(RwBool))
    fwrite(EnableFlg, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)
    if EnableFlg:
        fwrite(pFileMem, len(RwUInt32), 1, pFile)
        pFileMem += len(RwUInt32)

    pFileMem = SaveLightObjectAttachDataFromFileMem(pFile, pFileMem)

    # an outdoor object flags whether a lightmap follows
    if eActiveWorldType == AW_HEGITHFIELD:
        bLightmap = False
        CopyMemory(bLightmap, pFileMem, len(BOOL))
        .fwrite(pFileMem, len(BOOL), 1, pFile)
        pFileMem += len(BOOL)

        if bLightmap:
            pFileMem = SaveLightmapFromFileMem(pFile, pFileMem)
    elif eActiveWorldType == AW_RWWORLD:
        pFileMem = SaveLightmapFromFileMem(pFile, pFileMem)

    return pFileMem

def SavePSMap(self, pFile) -> "RwBool":
    PSAtomicCnt = 0
    for i in range(0, m_vecAtomicList.size()):
        pUserDat = CNtlWorldShadow(RpNtlAtomicGetUserDat(m_vecAtomicList[i].pData))
        if pUserDat and pUserDat.m_pTexShadow:
            PSAtomicCnt += 1

    fwrite(PSAtomicCnt, len(RwInt32), 1, pFile)

    for i in range(0, m_vecAtomicList.size()):
        pUserDat = CNtlWorldShadow(RpNtlAtomicGetUserDat(m_vecAtomicList[i].pData))
        if pUserDat and pUserDat.m_pTexShadow:
            # atomic name to match for loading
            if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION_OLD):
                fwrite(pUserDat.m_pTexShadow.name, rwTEXTUREBASENAMELENGTH, 1, pFile)
            elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION):
                uiLength = strlen(pUserDat.m_pTexShadow.name)

                fwrite(uiLength, len(RwUInt32), 1, pFile)
                fwrite(pUserDat.m_pTexShadow.name, uiLength, 1, pFile)

            # frustum view window
            fwrite(pUserDat.m_CamViewWindowX, len(RwReal), 1, pFile)

            # light matrices
            fwrite(pUserDat.m_matLight, len(RwMatrix), 1, pFile)

            # 			if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldSaveVer, dNTL_WORLD_VERSION_OLD))
            # 			{
            # 			}
            # 			else if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldSaveVer, dNTL_WORLD_VERSION))
            # 			{
            # 				// Save 占쏙옙 占쏙옙 占쏙옙占쏙옙占쏙옙 占쌓몌옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙. 占쏙옙 占쏙옙 占싸듸옙 占쏙옙 PSMap 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙 占쌍댐옙.
            # 				// Load 占쏙옙 占싹깍옙 占쏙옙占쌔쇽옙占쏙옙 Shadow 占쏙옙占쏙옙占쏙옙 Object占쏙옙占쏙옙 占쏙옙占쏙옙 Load占실억옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 Shadow占쏙옙 Object占쏙옙占쏙옙 占쏙옙占쌩울옙 占싻깍옙 占쏙옙占쏙옙占쏙옙
            # 				// ������ �̷��� �ذ��Ѵ�. ���߿� ������ �ٲپ� �����ϴ� ����� ������ ����.
            #
            # 				CNtlWorldFieldManager* pMgr = GetSceneManager()->GetWorld()->GetWorldFieldMgr();
            #
            # 				RwInt32 iSectorIdx = pMgr->GetSectorIdx(GetPosition());
            # 				if (iSectorIdx != -1)
            # 				{
            # 					pUserDat->m_rgbaShadow = pMgr->m_pSectors[iSectorIdx].m_pNtlWorldShadow->m_rgbaShadow;
            # 				}
            #
            # 				fwrite(&pUserDat->m_rgbaShadow, sizeof(RwRGBA), 1, pFile);
            # 			}

            # size
            Size = RwRasterGetWidth(pUserDat.m_pTexShadow.raster)
            fwrite(Size, len(RwInt32), 1, pFile)

            if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION_OLD):
                # texture data
                CNtlPLResourceManager.GetInstance().SaveTexture(pUserDat.m_pTexShadow, pFile)
            elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION):
                CNtlPLResourceManager.GetInstance().SaveTextureShadowMap(pUserDat.m_pTexShadow, pFile)
                #CNtlPLResourceManager::GetInstance()->SaveAlphaBitsShadowMap(pUserDat->m_pTexShadow, pFile);
    return True

def LoadPSMap(self, pFile) -> "RwBool":
    PSAtomicCnt = 0
    fread(PSAtomicCnt, len(RwInt32), 1, pFile)

    for i in range(0, PSAtomicCnt):
        pLoadNWS = NTL_NEW CNtlWorldShadow

        # name
        ReadBuff = [0,]

        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
            uiLength = 0

            fread(uiLength, len(RwUInt32), 1, pFile)
            fread(ReadBuff, len(RwChar) * uiLength, 1, pFile)
            ReadBuff[uiLength] = '\0'

        # frustum view window
        fread(pLoadNWS.m_CamViewWindowX, len(RwReal), 1, pFile)

        # light matrices
        fread(pLoadNWS.m_matLight, len(RwMatrix), 1, pFile)

        # 		if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldLoadVer, dNTL_WORLD_VERSION_OLD))
        # 		{
        # 		}
        # 		else if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldLoadVer, dNTL_WORLD_VERSION))
        # 		{
        # 			fread(&pLoadNWS->m_rgbaShadow, sizeof(RwRGBA), 1, pFile);
        # 		}

        Size = 0
        fread(Size, len(RwInt32), 1, pFile)
        pLoadNWS.m_pTexShadow = CNtlPLResourceManager.GetInstance().CreateTexture(ReadBuff, Size, Size, 32, rwRASTERFORMAT8888)
        DBO_ASSERT(pLoadNWS.m_pTexShadow, "Texture load failed.")

        RwTextureSetFilterMode(pLoadNWS.m_pTexShadow, rwFILTERLINEAR)
        RwTextureSetAddressing(pLoadNWS.m_pTexShadow, rwTEXTUREADDRESSCLAMP)

        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION_OLD):
            CNtlPLResourceManager.GetInstance().LoadTexture(pLoadNWS.m_pTexShadow, pFile)
        elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
            CNtlPLResourceManager.GetInstance().LoadTextureShadowMap(pLoadNWS.m_pTexShadow, pFile)
            #CNtlPLResourceManager::GetInstance()->LoadAlphaBitsShadowMap(pLoadNWS->m_pTexShadow, pFile, &pLoadNWS->m_rgbaShadow);


        m_vecNtlWorldShadow.push_back(pLoadNWS)
    return True

def SkipPSMap(self, pFile) -> "RwInt32":
    # PS Map Size
    PSAtomicCnt = 0
    .fread(PSAtomicCnt, len(RwInt32), 1, pFile)

    for j in range(0, PSAtomicCnt):
        # Map name
        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION_OLD):
            .fseek(pFile, len(RwChar) * rwTEXTUREBASENAMELENGTH, SEEK_CUR)
        elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
            uiLength = 0

            .fread(uiLength, len(RwUInt32), 1, pFile)
            .fseek(pFile, len(RwChar) * uiLength, SEEK_CUR)


        # Frustum view window extent
        .fseek(pFile, len(RwReal), SEEK_CUR)

        # Light matrices
        .fseek(pFile, len(RwMatrix), SEEK_CUR)

        # 		if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldLoadVer, dNTL_WORLD_VERSION_OLD))
        # 		{
        # 		}
        # 		else if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldLoadVer, dNTL_WORLD_VERSION))
        # 		{
        # 			::fseek(pFile, sizeof(RwRGBA), SEEK_CUR);
        # 		}

        # Map size
        Size = 0
        .fread(Size, len(RwInt32), 1, pFile)

        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION_OLD):
            .fseek(pFile, len(DWORD) * Size * Size, SEEK_CUR)
        elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
            .fseek(pFile, len(RwUInt8) * 3 * Size * Size, SEEK_CUR)
            #::fseek(pFile, sizeof(RwUInt8) * Size * Size, SEEK_CUR);


    return .ftell(pFile)

def SavePSMapFromFileMem(self, pFile, pFileMem) -> "BYTE":
    PSAtomicCnt = 0
    CopyMemory(PSAtomicCnt, pFileMem, len(RwInt32))

    .fwrite(PSAtomicCnt, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)

    for j in range(0, PSAtomicCnt):
        # Map name
        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
            fwrite(pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile)
            pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH
        elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
            uiLength = 0

            CopyMemory(uiLength, pFileMem, len(RwUInt32))
            fwrite(uiLength, len(RwUInt32), 1, pFile)
            pFileMem += len(RwUInt32)

            fwrite(pFileMem, len(RwChar) * uiLength, 1, pFile)
            pFileMem += len(RwChar) * uiLength

        # Frustum view window extent
        fwrite(pFileMem, len(RwReal), 1, pFile)
        pFileMem += len(RwReal)

        # Light matrices
        fwrite(pFileMem, len(RwMatrix), 1, pFile)
        pFileMem += (len(RwMatrix))

        # 		if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldVer, dNTL_WORLD_VERSION_OLD))
        # 		{
        # 		}
        # 		else if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldVer, dNTL_WORLD_VERSION))
        # 		{
        # 			fwrite(pFileMem, sizeof(RwRGBA), 1, pFile);
        # 			pFileMem += sizeof(RwRGBA);
        # 		}

        # Map size
        Size = 0
        CopyMemory(Size, pFileMem, len(RwInt32))
        fwrite(Size, len(RwInt32), 1, pFile)
        pFileMem += (len(RwInt32))

        # Map
        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
            fwrite(pFileMem, len(DWORD) * Size * Size, 1, pFile)
            pFileMem += (len(DWORD) * Size * Size)
        elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
            fwrite(pFileMem, len(RwUInt8) * 3 * Size * Size, 1, pFile)
            pFileMem += (len(RwUInt8) * 3 * Size * Size)


    return pFileMem

def SkipPSMapToFileMem(self, pFileMem) -> "BYTE":
    PSAtomicCnt = 0
    CopyMemory(PSAtomicCnt, pFileMem, len(RwInt32))

    pFileMem += len(RwInt32)

    for j in range(0, PSAtomicCnt):
        # Map name
        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
            pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH
        elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
            uiLength = 0

            CopyMemory(uiLength, pFileMem, len(RwUInt32))
            pFileMem += len(RwUInt32)
            pFileMem += len(RwChar) * uiLength

        # Frustum view window extent
        pFileMem += len(RwReal)

        # Light matrices
        pFileMem += (len(RwMatrix))

        # 		if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldVer, dNTL_WORLD_VERSION_OLD))
        # 		{
        # 		}
        # 		else if (dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM()->WorldVer, dNTL_WORLD_VERSION))
        # 		{
        # 			pFileMem += sizeof(RwRGBA);
        # 		}

        # Map size
        Size = 0
        CopyMemory(Size, pFileMem, len(RwInt32))
        pFileMem += (len(RwInt32))

        # Map
        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
            pFileMem += (len(DWORD) * Size * Size)
        elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
            pFileMem += (len(RwUInt8) * 3 * Size * Size)

    return pFileMem

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

def __init__(self):
    m_pProperty = None
    m_pClumpResource = None
    m_pUVAnim = None
    m_pBaseHierarchy = None
    m_pAnimResource = None
    m_bAnimPlay = False
    m_bHaveAnim = False

    m_fAnimSpeed = 1.

    ZeroMemory( m_vWorldPosition, len( RwV3d ) )
    ZeroMemory( m_vModelAngle, len( RwV3d ) )

    m_vModelScale.x = m_vModelScale.y = m_vModelScale.z = 1.0

    SetLayer(PLENTITY_LAYER_RWWORLD)
    SetMinimapLayer(NTL_PLEFLAG_MINIMAP_LAYER_ONE)
    SetClassType(PLENTITY_OBJECT)
    SetFlags(NTL_PLEFLAG_ATTACH | NTL_PLEFLAG_NOTUPDATE | NTL_PLEFLAG_FADE | NTL_PLEFLAG_COLLISION)

    m_sColor.red = 255
    m_sColor.green = 255
    m_sColor.blue = 255
    m_sColor.alpha = 255

    m_sAddColor.red = 0
    m_sAddColor.green = 0
    m_sAddColor.blue = 0
    m_sAddColor.alpha = 255

    m_eFadeState = FADE_VISIBLE
    m_fFadeTime = 0.0

    m_bActiveUpdate = False
    m_bLoadMap = True

    m_pAnimLayer = None
    m_pInstanceAnimTable = None
    m_uiCurAnimKey = INVALID_DWORD

    m_uiMilepostTextID = None
    m_pFadeBlend = None
    m_pToonData = None

    m_uiObjectSerialID = None

    m_pSchedulingLMProp = None

    m_pDojoEntity = None

    m_pObjectType = None

    ZeroMemory(m_bbox, len(RwBBox))

    m_vecNtlWorldShadow.clear()
    m_vecNtlWorldShadow.reserve(4)

    # #ifndef dNTL_WORLD_CULLING_NEW
    GetNtlPLCullingScheduler().AddCulling(self)
    # #endif

def __del__(self):
    # #ifndef dNTL_WORLD_CULLING_NEW
    GetNtlPLCullingScheduler().RemoveCulling(GetClassType(), self)
    # #endif

    m_vecNtlWorldShadow.clear()

    FreeSchedulingLTProp()

def new(size) -> "void* CNtlPLObject.operator":
    NTL_FUNCTION("CNtlPLObject::operator new")

    NTL_RETURN(CNtlPLEntityFreeList.Alloc(PLENTITY_OBJECT))

def delete(pObj) -> "void CNtlPLObject.operator":
    CNtlPLEntityFreeList.Free(PLENTITY_OBJECT, pObj)

def CreateScheduling(self, pParam) -> "RwBool":
    NTL_FUNCTION("CNtlPLObject::CreateScheduling")

    DBO_ASSERT(pParam != None, "null create param")
    if pParam:
        pObjectParam = pParam
        m_bLoadMap = pObjectParam.bLoadMap
        RwV3dAssign(m_vWorldPosition, pParam.pPos)

    strDff = CNtlPLObjectProperty.m_strMeshPath + m_pProperty.m_strDffFile
    if m_pProperty.m_strDffFile.c_str() != None and rwstrlen( m_pProperty.m_strDffFile.c_str() ) > 0:
        CNtlPLResourceManager.GetInstance().LoadSchedulingClump( strDff.c_str(), CNtlPLObjectProperty.m_strTexPath.c_str(), self )

    NTL_RETURN( True )

def CreateThreadSafe(self) -> "RwBool":
    NTL_SPROFILE("CNtlPLObject::CreateThreadSafe")

    Helper_SetClumpAllAtomics(GetClump(), m_vecAtomicList)
    Helper_GetBoneList(GetClump(), m_mapFrame)  # Bone List占쏙옙 占쏙옙占쏙옙占쏙옙 占싻댐옙.

    # Anim占쏙옙 占쏙옙占쏙옙占싼댐옙
    if m_pProperty.m_strAnimFileName.size() > 0:
        SetAnimation(m_pProperty.m_strAnimFileName.c_str())

    # Ʈ���� �ִϸ��̼��� ����Ȱ� ������ �����Ѵ�.
    m_sScheduleInfo.bLoadComplete = True
    if m_sScheduleInfo.uiAnimKey > 0:
        SetTriggerAnimation(m_sScheduleInfo.uiAnimKey, m_sScheduleInfo.fAnimStartTime, m_sScheduleInfo.bAnimLoop)


    # UVAnim占쏙옙 Clump占쏙옙 占쏙옙占쏙옙占싼댐옙.
    if m_pUVAnim:
        m_pUVAnim.SetClump(GetClump())
        m_pUVAnim.SetUVAnimSpeed(m_pProperty.GetUVAnimSpeed())

        m_bHaveAnim = True
        m_bAnimPlay = True

    # bbox Update
    m_bbox = GetTriggerAABBInfo()

    if m_pProperty.GetCollision():
        SetFlags(GetFlags() | NTL_PLEFLAG_PECOLLISION)

    if m_pProperty.GetEnableShadow():
        SetFlags(GetFlags() | NTL_PLEFLAG_SHADOW)

    # clump占쏙옙 占쏙옙占쏙옙 atomic
    if GetClump() != None:
        # Toon
        CheckToonData()

        for i in range(0, m_vecAtomicList.size()):
            pAtomic = m_vecAtomicList[i].pData
            RpNtlAtomicSetRenderCallBack( pAtomic, RpAtomicGetRenderCallBack(pAtomic) )
            RpAtomicSetRenderCallBack(pAtomic, CNtlPLObject.RenderCallBack)
            RpNtlAtomicSetData(pAtomic, self)

            # ����ó�� UV�ִϸ� ���� ������Ʈ�� FX����������, ȯ����� ������ �־ FX������������ ������ ������
            # 占쌔울옙 if(!RpMaterialUVAnimExists(pMaterial))占쏙옙占쏙옙 占쏙옙占싼뱄옙 체크占싹므뤄옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쌍쇽옙처占쏙옙占쌌니댐옙.
            # ȯ���, UV�ִϵ��� ���� ������Ʈ�� ������ ����ٸ� �̺κ��� �ٽ� �ѹ� ������ �Ǿ� �մϴ�.
            # �ּ��� Ǯ�� �Ǹ� UV�� ȯ����� ���� ������Ʈ�� �����ҽ� ������������ Ʋ���Ƿ� addcolor���� �ʽ��ϴ�.
            # - 占쏙옙占쏙옙
            #if(pAtomic->pipeline == NULL && m_pUVAnim == NULL)
            if pAtomic.pipeline == None:
                pGeom = RpAtomicGetGeometry(pAtomic)
                if pGeom != None:
                    nNumMat = RpGeometryGetNumMaterials(pGeom)
                    for i in range(0, nNumMat):
                        pMaterial = RpGeometryGetMaterial(pGeom, i)
                        if pMaterial != None:
                            if not RpMaterialUVAnimExists(pMaterial):
                                NtlMatExtSetPipeline(pAtomic)


        RwMatrixSetIdentity(RwFrameGetMatrix(RpClumpGetFrame(GetClump())))

        RpNtlClumpSetData( GetClump(), self )

        SetTransform()

        # BBox Update
        m_bbox = GetTriggerAABBInfo()

        CalcBoundingSphere()

    if GetNtlResourceManager().IsLoadScheduling():
        if GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
            LoadLightmap(None)

        AttachLightObject()

    # 占쏙옙占쏙옙占쏙옙 占쏙옙체占쏙옙 占쏙옙占쏙옙占싹곤옙 占쏙옙占쏙옙트占쏙옙 占쌩곤옙占싼댐옙.
    m_pFadeBlend = GetAlphaBlendController().AddAlpha(1.0)

    # Link Effect占쏙옙 占쏙옙占쏙옙占싼댐옙.
    for i in range(0, m_pProperty.m_vLinkEffect.size()):
        pEventLinkEffect = m_pProperty.m_vLinkEffect[i]
        m_LinkEffectInstance.AttachLinkEffect(self, pEventLinkEffect)
    if not m_pProperty.m_vLinkEffect.empty():
        Update(0.0)  # ��ũ����Ʈ�� ������ ���ʿ� ������Ʈ�� �ѹ� ����� �Ѵ�. (Effect�� Object���� Updateȣ���� ������ ����)

    # Sound�� ����Ѵ�.
    if strlen(m_pProperty.GetSoundProp().chSoundName) > 0:
        tSoundParam: "sNtlSoundPlayParameta" = None
        tSoundParam.iChannelGroup = CHANNEL_GROUP_OBJECT_MUSIC
        tSoundParam.pcFileName = m_pProperty.GetSoundProp().chSoundName
        tSoundParam.bLoop = True
        tSoundParam.fVolume = m_pProperty.GetSoundProp().fSoundVolume * 0.01
        tSoundParam.fPitch = m_pProperty.GetSoundProp().fSoundPitchMin
        tSoundParam.fXPos = m_vWorldPosition.x
        tSoundParam.fYPos = m_vWorldPosition.y
        tSoundParam.fZPos = m_vWorldPosition.z
        tSoundParam.fMinDistance = m_pProperty.GetSoundProp().fSoundDist
        tSoundParam.fMaxDistance = m_pProperty.GetSoundProp().fSoundDecayDist

        GetSoundManager().Play(tSoundParam)

        AddLoopSound(tSoundParam.hHandle)

    # 처占쏙옙 占십울옙 占쏙옙占쌉시울옙 占쏙옙타占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙트占쏙옙占쏙옙 Fade 효占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占십는댐옙.
    if m_bLoadMap or (not GetSceneManager().GetDistanceFilterEnable()):
        m_eFadeState = FADE_VISIBLE
    else:
        m_eFadeState = FADE_NOT_VISIBLE
        m_pFadeBlend.SetWeight(0.0)
        SetWeightAlpha(0.0)

    CreateOccluderProxy()

    UpdateRpSectorOBBCheck()

    m_bActiveUpdate = True

    NTL_RPROFILE(True)
    #return TRUE;

def CreateOccluderProxy(self) -> "RwBool":
    # #ifdef dNTL_WORLD_CULLING_NEW
    # +1 == Bounding Sphere Check�� ���ؼ� ����Ѵ�.
    return COccluderProxy.CreateOccluderProxy(0.5, m_vecAtomicList.size() + 1)
    # #else
    if m_bHaveAnim:
        return COccluderProxy.CreateOccluderProxy(0.5, m_vecAtomicList.size())
    else:  # Animetion 占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙 Entity Bounding Sphere占쏙옙 처占쏙옙占싼댐옙.
        return COccluderProxy.CreateOccluderProxy(0.5, 1)
    # #endif


def SaveLightmap(self, pFile) -> "RwBool":
    pCurAtomic: "RpAtomic" = None
    pCurTexture: "RwTexture" = None
    UVCnt: "RwInt32" = None
    pTexCoords4Second: "RwTexCoords" = None
    szAtomName = [0,]
    szLMTexName = [0,]
    TotAtomicCnt = m_vecAtomicList.size()
    LitmapExisted: "RwBool" = None

    uiLtMapObjectFlags = GetLightMapObjectFlags()
    uiLtMapMaterialFlags = GetLightMapMaterialFlags()

    fwrite(uiLtMapObjectFlags, len(RwUInt32), 1, pFile)
    fwrite(uiLtMapMaterialFlags, len(RwUInt32), 1, pFile)

    fwrite(TotAtomicCnt, len(RwInt32), 1, pFile)
    for i in range(0, TotAtomicCnt):
        pCurAtomic = m_vecAtomicList[i].pData
        pCurTexture = RpLtMapAtomicGetLightMap(pCurAtomic)

        if pCurTexture:
            LitmapExisted = True
        else:
            LitmapExisted = False

        fwrite(LitmapExisted, len(RwBool), 1, pFile)

        if LitmapExisted:
            strcpy_s(szAtomName, 64, Helper_AtomicName(pCurAtomic))
            fwrite(szAtomName, len(RwChar) * 64, 1, pFile)

            sprintf_s(szLMTexName, "%u%s", m_uiObjectSerialID, szAtomName)
            CNtlWorldLTManager.GetInstance().SaveLightmap(pCurTexture, szLMTexName)
            fwrite(szLMTexName, len(RwChar) * 64, 1, pFile)

            UVCnt = pCurAtomic.geometry.numVertices
            fwrite(UVCnt, len(RwInt32), 1, pFile)

            pTexCoords4Second = pCurAtomic.geometry.texCoords[1]
            fwrite(pTexCoords4Second, len(RwTexCoords) * UVCnt, 1, pFile)

    return True

def LoadSchedulingLightmapProp(self, pFile) -> "RwBool":
    AllocSchedulingLTProp()

    fread(m_pSchedulingLMProp._uiLtMapObjectFlags, len(RwUInt32), 1, pFile)
    fread(m_pSchedulingLMProp._uiLtMapMaterialFlags, len(RwUInt32), 1, pFile)

    TotAtomicCnt: "RwInt32" = None
    fread(TotAtomicCnt, len(RwInt32), 1, pFile)

    for i in range(0, TotAtomicCnt):
        LitmapExisted: "RwBool" = None
        fread(LitmapExisted, len(RwBool), 1, pFile)

        if LitmapExisted:
            psSchedulingLMAtomProp = NTL_NEW sSCHEDULING_LM_ATOM_PROP

            fread(psSchedulingLMAtomProp._szAtomName, len(RwChar) * 64, 1, pFile)
            fread(psSchedulingLMAtomProp._szTexName, len(RwChar) * 64, 1, pFile)

            fread(psSchedulingLMAtomProp._UVCnt, len(RwInt32), 1, pFile)
            psSchedulingLMAtomProp._pTexCoords = NTL_NEW RwTexCoords [psSchedulingLMAtomProp._UVCnt]
            fread(psSchedulingLMAtomProp._pTexCoords, len(RwTexCoords) * psSchedulingLMAtomProp._UVCnt, 1, pFile)

            m_pSchedulingLMProp._vecSchedulingLMAtomProp.push_back(psSchedulingLMAtomProp)

    return True

def LoadLightmap(self, pFile) -> "RwBool":
    szTexName = [0,]
    UVCnt = 0
    szAtomName = [0,]
    TotAtomicCnt: "RwInt32" = None
    LitmapExisted = False
    pOldAtomicName = None
    pUVDat = None
    pCurAtomic = None
    pCurLitmap = None
    szFullPathName = [None] * 256  # was RwChar[256]
    szBPS = [None] * 64  # was RwChar[64]

    if GetNtlResourceManager().IsLoadScheduling():
        if not m_pSchedulingLMProp:
            return True

        SetLightMapObjectFlags(m_pSchedulingLMProp._uiLtMapObjectFlags)
        SetLightMapMaterialFlags(m_pSchedulingLMProp._uiLtMapMaterialFlags)

        for i in range(0, m_pSchedulingLMProp._vecSchedulingLMAtomProp.size()):
            pThe = m_pSchedulingLMProp._vecSchedulingLMAtomProp[i]

            for k in range(0, m_vecAtomicList.size()):
                pOldAtomicName = Helper_AtomicName(m_vecAtomicList[i].pData)
                if not strcmp(pOldAtomicName, pThe._szAtomName):
                    pCurAtomic = m_vecAtomicList[i].pData
                    break
                else:
                    pCurAtomic = None

            if pCurAtomic:
                _itoa_s(dGET_WORLD_PARAM().WorldResourceID, szBPS, len(szBPS), 10)

                strcpy_s(szFullPathName, 256, ".\\Texture\\ntlwe\\ltmap\\")
                strcat_s(szFullPathName, 256, szBPS)
                strcat_s(szFullPathName, 256, "\\Objlm\\")

                pCurLitmap = GetNtlResourceManager().LoadTexture(pThe._szTexName, szFullPathName)
                DBO_ASSERT(pCurLitmap, "Texture load failed.")
                RwTextureSetFilterMode(pCurLitmap, rwFILTERLINEAR)

                RpLtMapAtomicSetLightMap(pCurAtomic, pCurLitmap)
                RpAtomicSetPipeline(pCurAtomic, RpLtMapGetPlatformAtomicPipeline())

                RpGeometryLock(pCurAtomic.geometry, rpGEOMETRYLOCKTEXCOORDS2)
                CopyMemory(pCurAtomic.geometry.texCoords[1], pThe._pTexCoords, len(RwTexCoords) * pThe._UVCnt)
                RpGeometryUnlock(pCurAtomic.geometry)
        FreeSchedulingLTProp()
    else:
        uiLtMapObjectFlags: "RwUInt32" = None
        uiLtMapMaterialFlags: "RwUInt32" = None

        fread(uiLtMapObjectFlags, len(RwUInt32), 1, pFile)
        fread(uiLtMapMaterialFlags, len(RwUInt32), 1, pFile)

        SetLightMapObjectFlags(uiLtMapObjectFlags)
        SetLightMapMaterialFlags(uiLtMapMaterialFlags)

        fread(TotAtomicCnt, len(RwInt32), 1, pFile)
        for i in range(0, TotAtomicCnt):
            fread(LitmapExisted, len(RwBool), 1, pFile)
            if LitmapExisted:
                fread(szAtomName, len(RwChar) * 64, 1, pFile)

                for i in range(0, m_vecAtomicList.size()):
                    pOldAtomicName = Helper_AtomicName(m_vecAtomicList[i].pData)
                    if not strcmp(pOldAtomicName, szAtomName):
                        pCurAtomic = m_vecAtomicList[i].pData
                        break
                    else:
                        pCurAtomic = None

                if pCurAtomic:
                    fread(szTexName, len(RwChar) * 64, 1, pFile)

                    _itoa_s(dGET_WORLD_PARAM().WorldResourceID, szBPS, len(szBPS), 10)

                    strcpy_s(szFullPathName, 256, ".\\Texture\\ntlwe\\ltmap\\")
                    strcat_s(szFullPathName, 256, szBPS)
                    strcat_s(szFullPathName, 256, "\\Objlm\\")

                    pCurLitmap = GetNtlResourceManager().LoadTexture(szTexName, szFullPathName)
                    DBO_ASSERT(pCurLitmap, "Texture load failed.")
                    RwTextureSetFilterMode(pCurLitmap, rwFILTERLINEAR)

                    RpLtMapAtomicSetLightMap(pCurAtomic, pCurLitmap)
                    RpAtomicSetPipeline(pCurAtomic, RpLtMapGetPlatformAtomicPipeline())

                    fread(UVCnt, len(RwInt32), 1, pFile)

                    RpGeometryLock(pCurAtomic.geometry, rpGEOMETRYLOCKTEXCOORDS2)
                    fread(pCurAtomic.geometry.texCoords[1], len(RwTexCoords) * UVCnt, 1, pFile)
                    RpGeometryUnlock(pCurAtomic.geometry)

    return True

def Create(self, pParam) -> "RwBool":
    return CreateScheduling(pParam)

def DeleteLightmapFile(self) -> None:
    if GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
        strFullPath = dGET_WORLD_PARAM().CurWorkingFolderName
        strSubPath = "\\texture\\ntlwe\\indoor\\lightmap\\"
        strFileName: "string" = None
        strExt = ".png"
        szAtomName = [None] * 64  # was RwChar[64]

        for i in range(0, m_vecAtomicList.size()):
            strcpy_s(szAtomName, 64, Helper_AtomicName(m_vecAtomicList[i].pData))

            strFullPath = dGET_WORLD_PARAM().CurWorkingFolderName

            szIdxTmp = [None] * 64  # was RwChar[64]
            sprintf_s(szIdxTmp, "%u%s", m_uiObjectSerialID, szAtomName)
            strFileName = szIdxTmp
            strFullPath = strFullPath + strSubPath + strFileName + strExt

            if (_access(strFullPath.c_str(), 0)) != -1:
                # The file exists, force it to do write permission
                SetFileAttributes(strFullPath.c_str(), FILE_ATTRIBUTE_ARCHIVE)
                .DeleteFile(strFullPath.c_str())

def CheckLightmapFlags(self) -> None:
    if GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
        for i in range(0, m_vecAtomicList.size()):
            if not (RpNtlAtomicGetFlag(m_vecAtomicList.at(i).pData) & NTL_NOT_VISIBLE):
                return
        SetLightMapObjectFlags(rtLTMAPOBJECTNOSHADOW)

def LoadLightObjectAttachData(self, pFile) -> "RwBool":
    iLightObjectNum: "RwInt32" = None
    fread(iLightObjectNum, len(RwInt32), 1, pFile)

    for i in range(0, iLightObjectNum):
        pLightObjectAttachData = NTL_NEW SLightObjectAttachData
        pLightObjectAttachData.pPLLightObjectCreateParam = NTL_NEW SPLLightObjectCreateParam

        pCreateParam = pLightObjectAttachData.pPLLightObjectCreateParam

        fread(pLightObjectAttachData.chBoneName, len(RwChar) * MAX_ATTR_BONE_NAME, 1, pFile)

        fread(pCreateParam.rpLightType, len(RpLightType), 1, pFile)
        fread(pCreateParam.bRealLight, len(RwBool), 1, pFile)

        fread(pLightObjectAttachData.vPos, len(RwV3d), 1, pFile)
        pCreateParam.pPos = pLightObjectAttachData.vPos

        fread(pCreateParam.vRotate, len(RwV3d), 1, pFile)
        fread(pCreateParam.rgbafColor, len(RwRGBAReal), 1, pFile)
        fread(pCreateParam.fRadius, len(RwReal), 1, pFile)
        fread(pCreateParam.fAngle, len(RwReal), 1, pFile)

        # CZ-LO
        fread(pCreateParam.bDecal, len(RwBool), 1, pFile)
        fread(pCreateParam.bWorldLight, len(RwBool), 1, pFile)

        m_vecAttachLightParam.push_back(pLightObjectAttachData)

    if not GetNtlResourceManager().IsLoadScheduling():
        AttachLightObject()

    return True

def AttachLightObject(self) -> None:
    for i in range(0, m_vecAttachLightParam.size()):
        pLightObjectAttachData = m_vecAttachLightParam.at(i)

        pNtlPLLightObject = CNtlPLLightObject(GetSceneManager().CreateEntity(PLENTITY_LIGHT_OBJECT, "NULL", pLightObjectAttachData.pPLLightObjectCreateParam))
        DBO_ASSERT(pNtlPLLightObject, "Entity create failed.")

        bReturn = AttachBone(pNtlPLLightObject, pLightObjectAttachData.chBoneName)
        NTL_ASSERT(bReturn, "Attach Bone Failed.")
        if not bReturn:
            # #ifndef dNTL_WORLD_TOOL_MODE
            GetSceneManager().DeleteEntity(pNtlPLLightObject)
            # #endif

        NTL_DELETE(pLightObjectAttachData.pPLLightObjectCreateParam)
        NTL_DELETE(pLightObjectAttachData)
    m_vecAttachLightParam.clear()

def SaveLightObjectAttachData(self, pFile) -> "RwBool":
    iLightObjectNum = 0
    for each(SPLAttachAttr* pPLAttachAttr in m_listAttachAttr)
        if not pPLAttachAttr.pPLEntity:
            continue

        if pPLAttachAttr.pPLEntity.GetClassType() == PLENTITY_LIGHT_OBJECT:
            iLightObjectNum += 1
    fwrite(iLightObjectNum, len(RwInt32), 1, pFile)

    for each(SPLAttachAttr* pPLAttachAttr in m_listAttachAttr)
        if not pPLAttachAttr.pPLEntity:
            continue

        if pPLAttachAttr.pPLEntity.GetClassType() == PLENTITY_LIGHT_OBJECT:
            pLightObject = pPLAttachAttr.pPLEntity

            fwrite(pPLAttachAttr.chBoneName, len(RwChar) * MAX_ATTR_BONE_NAME, 1, pFile)

            eType: "RpLightType" = None
            eType = pLightObject.GetLightType()
            fwrite(eType, len(RpLightType), 1, pFile)

            bTemp: "RwBool" = None
            bTemp = pLightObject.IsRealLight()
            fwrite(bTemp, len(RwBool), 1, pFile)

            vTemp: "RwV3d" = None
            vTemp = pLightObject.GetPosition()
            fwrite(vTemp, len(RwV3d), 1, pFile)

            vTemp = *pLightObject.GetRotate()
            fwrite(vTemp, len(RwV3d), 1, pFile)

            rgbafTemp: "RwRGBAReal" = None
            rgbafTemp = pLightObject.GetColor()
            fwrite(rgbafTemp, len(RwRGBAReal), 1, pFile)

            fTemp: "RwReal" = None
            fTemp = pLightObject.GetRadius()
            fwrite(fTemp, len(RwReal), 1, pFile)

            fTemp = pLightObject.GetAngle()
            fwrite(fTemp, len(RwReal), 1, pFile)

            bTemp = pLightObject.IsEnabledDecal()
            fwrite(bTemp, len(RwBool), 1, pFile)

            bTemp = pLightObject.IsEnabledWorldLight()
            fwrite(bTemp, len(RwBool), 1, pFile)
    return True

def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLObject::Destroy")

    if CNtlPLWorldState.GetActiveMiniIndoor() == self:
        CNtlPLWorldState.InitSpace()

    if m_pObjectType:
        m_pObjectType.Destroy()
        NTL_DELETE(m_pObjectType)

    # delete lightobject
    for each(SPLAttachAttr* pPLAttachAttr in m_listAttachAttr)
        if not pPLAttachAttr.pPLEntity:
            continue

        if pPLAttachAttr.pPLEntity.GetClassType() == PLENTITY_LIGHT_OBJECT:
            pPLAttachAttr.pPLEntity.SetAttachParent(None)
            GetSceneManager().DeleteEntity(pPLAttachAttr.pPLEntity)
            pPLAttachAttr.pPLEntity = None

    for i in range(0, m_vecAttachLightParam.size()):
        pLightObjectAttachData = m_vecAttachLightParam.at(i)

        NTL_DELETE(pLightObjectAttachData.pPLLightObjectCreateParam)
        NTL_DELETE(pLightObjectAttachData)
    m_vecAttachLightParam.clear()

    # remove PS map before destroying clumps
    if GetEnableGenShadowMap():
        _pEAV = GetAtomicList()
        _The = _pEAV.begin()

        while _The != _pEAV.end():
            pUserDat = CNtlWorldShadow(RpNtlAtomicGetUserDat(RpAtomic((*_The).pData)))
            NTL_DELETE(pUserDat)
            RpNtlAtomicSetUserDat(RpAtomic((*_The).pData), None)
            _The += 1

    # remove PS map before destroying clumps
    DestroyEmblemMap()

    m_vecNtlWorldShadow.clear()

    ClearLoopEffect()
    ClearLoopSound()

    NTL_DELETE(m_pUVAnim)

    if m_pAnimResource:
        CNtlPLResourceManager.GetInstance().UnLoad(m_pAnimResource)
        m_pAnimResource = None

    if m_pBaseHierarchy:
        RpHAnimHierarchyDestroy(m_pBaseHierarchy)
        m_pBaseHierarchy = None

    # Toon
    if m_pToonData:
        RpToonPaintDestroy(m_pToonData.pToonPaint)
        RpToonInkDestroy(m_pToonData.pToonInk)
        CNtlPLResourceManager.GetInstance().UnLoadTexture(m_pToonData.pTexture)
        NTL_DELETE(m_pToonData)
        m_pToonData = None

    if m_pClumpResource != None:
        Helper_DestroyAllAtomics(m_vecAtomicList)
        RemoveWorld()

    # 占쏙옙占썩서占쏙옙 m_pClumpResource占쏙옙 null pointer占쏙옙 占싯삼옙占쏙옙占쏙옙 占십는댐옙(占쏙옙占쏙옙)
    CNtlPLResourceManager.GetInstance().UnLoadScheduling(self, m_pClumpResource )
    m_pClumpResource = None

    if m_pInstanceAnimTable:
        m_pInstanceAnimTable.Destroy()
        NTL_DELETE(m_pInstanceAnimTable)

    if m_pAnimLayer:
        m_pAnimLayer.Destroy()
        NTL_DELETE(m_pAnimLayer)

    DestroyOccluderProxy()

    NTL_RETURNVOID()

def CheckUVsSetUpForLightMapping(self) -> "RwBool":
    axes = [None] * 3  # was RwUInt32[3]
    outOfRange = False
    unEqual = False

    for j in range(0, m_vecAtomicList.size()):
        geom = m_vecAtomicList[j].pData.geometry

        if RpGeometryGetNumTexCoordSets(geom) > 1:
            texCoords = RpGeometryGetVertexTexCoords(geom, (RwTextureCoordinateIndex)2)
            triangles = RpGeometryGetTriangles(geom)

            for k in range(0, RpGeometryGetNumTriangles(geom)):
                for n in range(0, 3):
                    axes[n] = RwFastRealToUInt32(10.0001 * texCoords[triangles[k].vertIndex[n]].u)
                    if axes[n] > 5:
                        outOfRange = True

                # Make sure UVs are the same for all vertices in a triangle
                if (axes[0] != axes[1]) or (axes[1] != axes[2]):
                    unEqual = True

    if outOfRange or unEqual:
        return False

    return True

def ResetUV(self) -> None:
    for j in range(0, m_vecAtomicList.size()):
        geom = m_vecAtomicList[j].pData.geometry

        RpGeometryLock(geom, rpGEOMETRYLOCKTEXCOORDS)
        texCoords = RpGeometryGetVertexTexCoords(geom, (RwTextureCoordinateIndex)2)

        for k in range(0, RpGeometryGetNumVertices(geom)):
            intUVs: "LtMapIntUV_" = None

            # NOTE: we use a union as when calculating the UVs
            # (see comment there for why)
            intUVs.uv = texCoords[k]

            intUVs.uv.u = 0.1 * (intUVs.intUV[0] & 0x7)
            intUVs.uv.v = 0.1 * (intUVs.intUV[1] & 0x7)
            texCoords[k] = intUVs.uv

        RpGeometryUnlock(geom)

def Update(self, fElapsed) -> "RwBool":
    NTL_SPROFILE("CNtlPLObject::Update")

    if m_pObjectType:
        m_pObjectType.Update(fElapsed)

    # Ʈ���� �ִϸ��̼��� ���õǸ�, �����ɶ����� Time�� �����Ų��.
    if not IsSchedulingLoadingComplete():
        if m_sScheduleInfo.uiAnimKey > 0:
            m_sScheduleInfo.fAnimStartTime += fElapsed

        NTL_RPROFILE(True)

    if not m_bActiveUpdate:
        NTL_RPROFILE(True)

    if m_pUVAnim:
        m_pUVAnim.Update(fElapsed)

    # #ifdef dNTL_WORLD_TOOL_MODE
    if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_OBJECT_ANIMATION):
        pass  # TODO(snake): port the rest of this
        # #endif
    if True:  # scoped block (python does not have those, so here is an if)
        if m_bAnimPlay and m_pBaseHierarchy:
            if m_pAnimLayer:
                m_pAnimLayer.Update(fElapsed * m_fAnimSpeed)
                RpHAnimHierarchyUpdateMatrices(m_pBaseHierarchy)
            else:
                RpHAnimHierarchyAddAnimTime(m_pBaseHierarchy, fElapsed * m_fAnimSpeed)
                RpHAnimHierarchyUpdateMatrices(m_pBaseHierarchy)

    if m_eFadeState != FADE_NOT_VISIBLE and m_eFadeState != FADE_VISIBLE:
        UpdateFading(fElapsed)

    CNtlPLAttach.Update(fElapsed)

    NTL_RPROFILE(True)


def SetThreadSafeProperty(self, pData) -> "RwBool":
    NTL_FUNCTION("CNtlPLObject::SetThreadSafeProperty")

    m_pProperty = CNtlPLObjectProperty(CNtlPLProperty(pData))

    if m_pProperty.m_strAnimFileName.size() > 0:
        m_bHaveAnim = True
        if GetFlags() & NTL_PLEFLAG_NOTUPDATE:
            SetFlags(GetFlags() & ~NTL_PLEFLAG_NOTUPDATE)

    if m_pProperty.m_strUVAnimFileName.size() > 0:
        m_bHaveAnim = True
        if GetFlags() & NTL_PLEFLAG_NOTUPDATE:
            SetFlags(GetFlags() & ~NTL_PLEFLAG_NOTUPDATE)

    if m_pProperty.m_vLinkEffect.size() > 0:
        m_bHaveAnim = True
        if GetFlags() & NTL_PLEFLAG_NOTUPDATE:
            SetFlags(GetFlags() & ~NTL_PLEFLAG_NOTUPDATE)

    #  트占쏙옙占쏙옙 占쌍니몌옙占싱쇽옙占쏙옙 占쏙옙占쏙옙占쏙옙 Update Flag占쏙옙 占쌀댐옙
    if m_pProperty.GetAnimTable().GetTypeAnimMap().size() > 0:
        m_bHaveAnim = True
        if GetFlags() & NTL_PLEFLAG_NOTUPDATE:
            SetFlags(GetFlags() & ~NTL_PLEFLAG_NOTUPDATE)

    m_bbox = GetTriggerAABBInfo()

    # Anim Table
    m_pInstanceAnimTable = NTL_NEW CNtlInstanceAnimTable()
    m_pInstanceAnimTable.Create(m_pProperty.GetAnimTable())

    NTL_RETURN(True)

def SetProperty(self, pData) -> "RwBool":
    return SetThreadSafeProperty(pData)


def AddWorld(self) -> None:
    if CNtlPLGlobal.m_pRpWorld == None:
        return

    pClump = GetClump()
    if pClump != None:
        if RpClumpGetWorld(pClump) == None:
            RpWorldAddClump( CNtlPLGlobal.m_pRpWorld, pClump )

def RemoveWorld(self) -> None:
    if CNtlPLGlobal.m_pRpWorld == None:
        return

    pClump = GetClump()
    if pClump != None:
        if RpClumpGetWorld(pClump) != None:
            RpWorldRemoveClump( CNtlPLGlobal.m_pRpWorld,pClump )

def CallPreSchedulingResource(self) -> None:
    # ������ UVAnim�� ������ �����Ѵ�.(Clump�� Load�Ǳ����� Load �Ǿ�� �Ѵ�)
    if m_pProperty.m_strUVAnimFileName.size():
        SetUVAnim(m_pProperty.m_strUVAnimFileName.c_str())

def CallSchedulingResource(self, pResource) -> None:
    NTL_FUNCTION("CNtlPLObject::CallSchedulingResource")

    m_pClumpResource = pResource
    if m_pClumpResource == None:
        NTL_RETURNVOID()

    AddWorld()

    CreateThreadSafe()

    SetTransform()
    SetAlpha(m_sColor.alpha)

    # �ε��� �Ϸ�Ǿ����� �̺�Ʈ�� ���.
    CNtlPLEventGenerator.CreateEventThreadLoading(GetSerialID())

    NTL_RETURNVOID()

def CallSchedulingResourceOnly(self) -> None:
    if GetSceneManager().GetActiveWorldType() == AW_HEGITHFIELD:
        SetAtomicPSMap()

def SetPosition(self, pPos) -> None:
    m_vWorldPosition = *pPos
    if m_pClumpResource == None:
        return

    pFrame = RpClumpGetFrame( GetClump() )

    pMat = RwFrameGetMatrix( pFrame )
    pOriPos = RwMatrixGetPos ( pMat )
    RwV3dAssign(pOriPos, pPos)
    RwFrameTranslate(pFrame, CNtlPLGlobal.m_vZeroV3, rwCOMBINEPOSTCONCAT)

    # BBox Update
    m_bbox = GetTriggerAABBInfo()

    UpdateLoopSoundPos()

    CalcBoundingSphere()

    UpdateRpSectorOBBCheck()

def SetRotate(self, fXAngle, fYAngle, fZAngle) -> None:
    m_vModelAngle.x = fXAngle
    m_vModelAngle.y = fYAngle
    m_vModelAngle.z = fZAngle

    if m_pClumpResource == None:
        return

    SetTransform()

    # BBox Update
    m_bbox = GetTriggerAABBInfo()

    UpdateRpSectorOBBCheck()

def GetPosition(self) -> "RwV3d":
    if m_pClumpResource == None:
        return m_vWorldPosition

    pFrame = RpClumpGetFrame( GetClump() )
    return *RwMatrixGetPos(RwFrameGetMatrix(pFrame))


def SetScale(self, pScale) -> None:
    memcpy( m_vModelScale, pScale, len( RwV3d ) )

    if m_pClumpResource == None:
        return

    SetTransform()

    # BBox Update
    m_bbox = GetTriggerAABBInfo()

    CalcBoundingSphere()

    UpdateRpSectorOBBCheck()


def GetScale(self) -> "RwV3d":
    return &m_vModelScale

def GetRotate(self) -> "RwV3d":
    return &m_vModelAngle

def GetEnableShadow(self) -> "RwBool":
    return (GetFlags() & NTL_PLEFLAG_SHADOW)

def DeleteDoodadShadow(self) -> "VOID":
    if m_vecAtomicList.size() == 0:
        return

    for i in range(0, m_vecAtomicList.size()):
        pAtomic = m_vecAtomicList[i].pData
        if pAtomic != None:
            pNtlWorldShadow = CNtlWorldShadow(RpNtlAtomicGetUserDat(pAtomic))
            NTL_DELETE(pNtlWorldShadow)
            RpNtlAtomicSetUserDat(pAtomic, None)

def AreThereObjPSMap(self) -> "RwBool":
    if m_vecAtomicList.size() == 0:
        return False

    for i in range(0, m_vecAtomicList.size()):
        pAtomic = m_vecAtomicList[i].pData
        if pAtomic != None:
            pUserDat = CNtlWorldShadow(RpNtlAtomicGetUserDat(pAtomic))
            if pUserDat and pUserDat.m_pTexShadow:
                return True

    return False

def GetEnableGenShadowMap(self) -> "RwBool":
    if m_vecAtomicList.size() == 0:
        return False

    for i in range(0, m_vecAtomicList.size()):
        pAtomic = m_vecAtomicList[i].pData
        if pAtomic != None:
            if RpNtlAtomicGetFlag(pAtomic) & NTL_SHADOW_MAP:
                return True

    return False

def GetEmblemMarkEnabled(self) -> "RwBool":
    if m_vecAtomicList.size() == 0:
        return False

    for i in range(0, m_vecAtomicList.size()):
        pAtomic = m_vecAtomicList[i].pData
        if pAtomic != None:
            if (RpNtlAtomicGetFlag(pAtomic) & NTL_EMBLEM_MARK) and RpNtlAtomicGetUserDat4RwTex(pAtomic):
                return True

    return False

def GetAtomicList(self) -> "ENTITY_ATOMIC_VEC":
    return &m_vecAtomicList

def SavePSMap(self, _pFile) -> "VOID":
    PSAtomicCnt = 0
    for i in range(0, m_vecAtomicList.size()):
        pUserDat = CNtlWorldShadow(RpNtlAtomicGetUserDat(m_vecAtomicList[i].pData))
        if pUserDat and pUserDat.m_pTexShadow:
            PSAtomicCnt += 1

    fwrite(PSAtomicCnt, len(RwInt32), 1, _pFile)

    for i in range(0, m_vecAtomicList.size()):
        pUserDat = CNtlWorldShadow(RpNtlAtomicGetUserDat(m_vecAtomicList[i].pData))
        if pUserDat and pUserDat.m_pTexShadow:
            # atomic name to match for loading
            fwrite(pUserDat.m_pTexShadow.name, rwTEXTUREBASENAMELENGTH, 1, _pFile)

            # frustum view window
            fwrite(pUserDat.m_CamViewWindowX, len(RwReal), 1, _pFile)

            # light matrices
            fwrite(pUserDat.m_matLight, len(RwMatrix), 1, _pFile)

            # size
            Size = RwRasterGetWidth(pUserDat.m_pTexShadow.raster)
            fwrite(Size, len(RwInt32), 1, _pFile)

            # texture data
            CNtlPLResourceManager.GetInstance().SaveTexture(pUserDat.m_pTexShadow, _pFile)

def LoadPSMap(self, _pFile) -> "VOID":
    PSAtomicCnt = 0
    fread(PSAtomicCnt, len(RwInt32), 1, _pFile)

    for i in range(0, PSAtomicCnt):
        pLoadNWS = NTL_NEW CNtlWorldShadow

        # name
        ReadBuff = [0,]
        fread(ReadBuff, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, _pFile)

        # frustum view window
        fread(pLoadNWS.m_CamViewWindowX, len(RwReal), 1, _pFile)

        # light matrices
        fread(pLoadNWS.m_matLight, len(RwMatrix), 1, _pFile)

        Size = 0
        fread(Size, len(RwInt32), 1, _pFile)
        pLoadNWS.m_pTexShadow = CNtlPLResourceManager.GetInstance().CreateTexture(ReadBuff, Size, Size, 32, rwRASTERFORMAT8888)
        RwTextureSetFilterMode(pLoadNWS.m_pTexShadow, rwFILTERLINEAR)
        RwTextureSetAddressing(pLoadNWS.m_pTexShadow, rwTEXTUREADDRESSCLAMP)
        CNtlPLResourceManager.GetInstance().LoadTexture(pLoadNWS.m_pTexShadow, _pFile)
        DBO_ASSERT(pLoadNWS.m_pTexShadow, "Texture load failed.")
        m_vecNtlWorldShadow.push_back(pLoadNWS)

def SetAtomicEmblemMap(self, _pEmblemMap) -> "RwBool":
    DBO_ASSERT(_pEmblemMap, "CNtlPLObject::SetAtomicEmblemMap(RwTexture* _pEmblemMap), _pEmblemMap is NULL")

    for i in range(0, m_vecAtomicList.size()):
        if RpNtlAtomicGetFlag(m_vecAtomicList[i].pData) & NTL_EMBLEM_MARK:
            pEmblemMarkTex = RpNtlAtomicGetUserDat4RwTex(m_vecAtomicList[i].pData)
            if pEmblemMarkTex:
                GetEmblemMaker().DestoyEmblem(pEmblemMarkTex)

            RpNtlAtomicSetUserDat4RwTex(m_vecAtomicList[i].pData, _pEmblemMap)

    return True

def DestroyEmblemMap(self) -> None:
    if GetEmblemMarkEnabled():
        _pEAV = GetAtomicList()
        _The = _pEAV.begin()

        while _The != _pEAV.end():
            pUserDat = RwTexture(RpNtlAtomicGetUserDat(RpAtomic((*_The).pData)))
            if pUserDat:
                GetEmblemMaker().DestoyEmblem(pUserDat)
                RpNtlAtomicSetUserDat(RpAtomic((*_The).pData), None)

            _The += 1

def SetAtomicPSMap(self) -> "VOID":
    for k in range(0, m_vecNtlWorldShadow.size()):
        for i in range(0, m_vecAtomicList.size()):
            if not strcmp(Helper_AtomicName(m_vecAtomicList[i].pData), m_vecNtlWorldShadow[k].m_pTexShadow.name):
                RpNtlAtomicSetUserDat(m_vecAtomicList[i].pData, m_vecNtlWorldShadow[k])
                break

    m_vecNtlWorldShadow.clear()

def SetTransform(self) -> None:
    NTL_FUNCTION("CNtlPLObject::SetTransform")

    pFrame = RpClumpGetFrame( GetClump() )
    pMatrix = RwFrameGetMatrix( pFrame )

    Matrix: "RwMatrix" = None
    RwV3d Front, Left, Up

    RwMatrixRotate( Matrix, CNtlPLGlobal.m_vYAxisV3, m_vModelAngle.y, rwCOMBINEREPLACE )

    RwV3dTransformVector( Front, CNtlPLGlobal.m_vZAxisV3, Matrix )
    RwV3dTransformVector( Left, CNtlPLGlobal.m_vXAxisV3, Matrix )

    RwMatrixRotate( Matrix, Left, m_vModelAngle.x, rwCOMBINEREPLACE )

    RwV3dTransformVector( Front, Front, Matrix )
    RwV3dTransformVector( Up, CNtlPLGlobal.m_vYAxisV3, Matrix )

    RwMatrixScale( pMatrix, m_vModelScale, rwCOMBINEREPLACE )
    RwMatrixRotate( pMatrix, CNtlPLGlobal.m_vYAxisV3, m_vModelAngle.y, rwCOMBINEPOSTCONCAT )
    RwMatrixRotate( pMatrix, Left, m_vModelAngle.x, rwCOMBINEPOSTCONCAT )
    RwMatrixRotate( pMatrix, Front, m_vModelAngle.z, rwCOMBINEPOSTCONCAT )
    RwMatrixTranslate( pMatrix, m_vWorldPosition, rwCOMBINEPOSTCONCAT )

    RwFrameUpdateObjects( pFrame )

    NTL_RETURNVOID()

def GetFrame(self) -> "RwFrame":
    if GetClump() == None:
        return None

    return RpClumpGetFrame( GetClump() )

def SetMatrix(self, matWorld) -> None:
    pFrame = GetFrame()

    if pFrame == None:
        return

    if RwFrameGetMatrix( pFrame ) == None:
        return

    RwMatrixCopy( RwFrameGetMatrix( pFrame ), matWorld )

    # 占쏙옙치占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙.
    m_vWorldPosition = *RwMatrixGetPos(matWorld)

    RwFrameUpdateObjects( pFrame )

    UpdateLoopSoundPos()

    return


def GetMatrix(self) -> "RwMatrix":
    pFrame = GetFrame()

    if pFrame == None:
        return CNtlPLEntity.GetMatrix()

    return *RwFrameGetMatrix( pFrame )


def SetUVAnim(self, szUVAnimFileName) -> "RwBool":
    if not szUVAnimFileName:
        return False

    if not m_pUVAnim:
        m_pUVAnim = NTL_NEW CNtlPLUVAnim()

    # NOTE: UVAnim�� Clump�� Load �Ǳ����� ȣ��Ǿ�߸� ����ȴ�.
    return m_pUVAnim.Create(szUVAnimFileName)

#
# 占쌍니몌옙占싱쇽옙 占쏙옙占쌀쏙옙占쏙옙 占쏙옙체占쏙옙 占쏙옙占쏙옙占싹곤옙, 占쏙옙占쏙옙占쏙옙트占쏙옙 占쏙옙占쏙옙占싼댐옙.
# \param szAnimFileName 占쏙옙占쏙옙占쏙옙 AnimFileName (*.anm)
# return 占쏙옙占쏙옙 占쏙옙占쏙옙
def SetAnimation(self, szAnimFileName) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not GetClump():
        NTL_RETURN(False)

    if m_pAnimResource == None:
        if not CreateAnim():
            NTL_RETURN(False)
    else:
        # 占싸듸옙占쏙옙 Anim占쏙옙 占쌨모리울옙占쏙옙 占쏙옙占쏙옙占싼댐옙.
        CNtlPLResourceManager.GetInstance().UnLoad(m_pAnimResource)
        m_pAnimResource = None

    if szAnimFileName == None:
        RpHAnimHierarchyDetach(m_pBaseHierarchy)
        m_bAnimPlay = False
    else:
        m_pAnimResource = CNtlPLResourceManager.GetInstance().LoadAnimation(szAnimFileName)
        if not m_pAnimResource:
            return False

        RpHAnimHierarchySetCurrentAnim(m_pBaseHierarchy, m_pAnimResource.GetAnimation())
        m_bAnimPlay = True

        RpHAnimUpdateHierarchyMatrices(m_pBaseHierarchy)

    NTL_RETURN(True)

def SetTriggerAnimation(self, uiAnimKey, fStartTime=0.0 */, bLoop=True */) -> "RwBool":
    if not IsSchedulingLoadingComplete():
        m_sScheduleInfo.uiAnimKey = uiAnimKey
        m_sScheduleInfo.fAnimStartTime = fStartTime
        m_sScheduleInfo.bAnimLoop = bLoop
        return False

    # AnimTable占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占실억옙 占쏙옙占쏙옙 占십다몌옙 占쏙옙占쏙옙占쏙옙占쌔댐옙.
    if not m_pInstanceAnimTable:
        m_pInstanceAnimTable = NTL_NEW CNtlInstanceAnimTable()
        m_pInstanceAnimTable.Create(m_pProperty.GetAnimTable())

    pInstanceAnimData = m_pInstanceAnimTable.Get(uiAnimKey)
    if not pInstanceAnimData:
        NTL_RETURN(False)

    # Instance Anim Table 占쏙옙占쏙옙
    if not m_pAnimLayer:
        CreateAnim()

        # AnimLayer ��ü�� ����� ���ؼ��� �켱 �ִϸ��̼��� ����Ǿ� �־�� �Ѵ�.
        RpHAnimHierarchySetCurrentAnim(m_pBaseHierarchy, pInstanceAnimData.pResource.GetAnimation())
        RpHAnimUpdateHierarchyMatrices(m_pBaseHierarchy)

        m_pAnimLayer = NTL_NEW CNtlAnimLayer()
        if not m_pAnimLayer.Create(m_pBaseHierarchy):
            NTL_RETURN(False)

        m_pAnimLayer.SetCallBack(self, CNtlPLObject.CallBackBaseAnim)

    m_bAnimPlay = True

    ClearLoopEffect()
    ClearLoopSound()

    m_uiCurAnimKey = uiAnimKey

    # Play time占쏙옙 0 ~ 1 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙
    fPlayTime = fStartTime
    fPlayTime = (FLT_MAX == fPlayTime ? 0. : fPlayTime)
    fPlayTime = fabs(fPlayTime)

    if fPlayTime > 0.0:
        fPlayTime = fPlayTime / m_pAnimLayer.GetDurationAnimTime()
        fPlayTime -= floor(fPlayTime)

    return m_pAnimLayer.SetAnimation(pInstanceAnimData, fPlayTime, bLoop, False)

def CreateAnim(self) -> "RwBool":
    m_pBaseHierarchy = Helper_GetHierarchyClump(GetClump())
    if not m_pBaseHierarchy:
        return False

    Helper_SetHierarchyClumpSkin(GetClump(), m_pBaseHierarchy)

    RpHAnimHierarchySetFlags( m_pBaseHierarchy, (RpHAnimHierarchyGetFlags(m_pBaseHierarchy) | rpHANIMHIERARCHYUPDATELTMS | rpHANIMHIERARCHYUPDATEMODELLINGMATRICES))

    RpHAnimHierarchyAttach(m_pBaseHierarchy)

    return True

def GetBoundingSphere(self) -> "RwSphere":
    m_BSphereCur.center = GetPosition() + m_BSphere.center
    m_BSphereCur.radius = m_BSphere.radius

    return &m_BSphereCur

def CalcBoundingSphere(self) -> None:
    m_BSphere.center = GetPosition()
    m_BSphere.radius = 0.0

    for iAtomicCnt in range(0, m_vecAtomicList.size()):
        pAtomic = m_vecAtomicList.at(iAtomicCnt).pData
        pCurSphere = RwSphere(RpAtomicGetWorldBoundingSphere(pAtomic))

        m_BSphere.center = (m_BSphere.center + pCurSphere.center) * 0.5
        m_BSphere.radius = RwV3dLength(&((m_BSphere.center - pCurSphere.center) * 0.5)) + (m_BSphere.radius < pCurSphere.radius ? pCurSphere.radius : m_BSphere.radius)

    m_BSphere.center = m_BSphere.center - GetPosition()

# GetPosition占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙트占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙.
# ������ �� ��� �ٽ� �����Ѵ�.
# RwSphere* CNtlPLObject::GetBoundingSphere()
# {
# 	return &m_BSphere;
# }
#
# void CNtlPLObject::CalcBoundingSphere()
# {
# 	if (GetClump()
# 	if(m_pClumpResource == NULL)
# 		return;
#
# 	RwSphere*	pCurSphere;
# 	RpClump*	pClump			= GetClump();
# 	RwLLLink*	pCur;
# 	RwLLLink*	pEnd;
# 	RwLLLink*	pNext;
# 	RpAtomic*	pCurAtomic;
# 	RwInt32		NumSphere = 0;
# 	RpAtomic*	pAtomicOfMaxRadius;
# 	RwReal		LenMaxRadius;
#
# 	m_BSphere.center.x	= 0.0f;
# 	m_BSphere.center.y	= 0.0f;
# 	m_BSphere.center.z	= 0.0f;
# 	m_BSphere.radius	= 0.0f;
#
# 	pCur = rwLinkListGetFirstLLLink(&pClump->atomicList);
# 	pEnd = rwLinkListGetTerminator(&pClump->atomicList);
#
# 	while(pCur != pEnd)
# 	{
# 		pCurAtomic	= rwLLLinkGetData(pCur, RpAtomic, inClumpLink);
# 		pCurSphere	= const_cast<RwSphere*>(RpAtomicGetWorldBoundingSphere(pCurAtomic));
#
# 		if(!NumSphere)
# 		{
# 			LenMaxRadius		= pCurSphere->radius;
# 			pAtomicOfMaxRadius	= pCurAtomic;
#
# 			CNtlMath::MathRwV3dAssign(&m_BSphere.center, pCurSphere->center.x, pCurSphere->center.y, pCurSphere->center.z);
# 		}
# 		else
# 		{
# 			if(LenMaxRadius < pCurSphere->radius)
# 			{
# 				LenMaxRadius		= pCurSphere->radius;
# 				pAtomicOfMaxRadius	= pCurAtomic;
# 			}
#
# 			m_BSphere.center.x += pCurSphere->center.x;
# 			m_BSphere.center.y += pCurSphere->center.y;
# 			m_BSphere.center.z += pCurSphere->center.z;
# 		}
#
# 		pNext	= rwLLLinkGetNext(pCur);
# 		pCur	= pNext;
#
# 		NumSphere++;
# 	}
#
# 	m_BSphere.center.x /= NumSphere;
# 	m_BSphere.center.y /= NumSphere;
# 	m_BSphere.center.z /= NumSphere;
# 	m_BSphere.radius	= LenMaxRadius + sqrtf((m_BSphere.center.x - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius)->center.x) * (m_BSphere.center.x - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius)->center.x) + (m_BSphere.center.y - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius)->center.y) * (m_BSphere.center.y - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius)->center.y) + (m_BSphere.center.z - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius)->center.z) * (m_BSphere.center.z - RpAtomicGetWorldBoundingSphere(pAtomicOfMaxRadius)->center.z));
# }

def RenderToTexture(self) -> "RwBool":
    if m_pClumpResource == None:
        return True

    pClump = GetClump()
    # atomicList is now a direct RpAtomic* circular list after the x64 struct refactor
    pCurAtomicInClump: "RpAtomic" = None
    pNext: "RpAtomic" = None





    BeginFogState(False)

    if pClump.atomicList:
        pCurAtomicInClump = pClump.atomicList
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            pNext = pCurAtomicInClump.next

            uiRenderFlags = RpNtlAtomicGetFlag(pCurAtomicInClump)
            if (uiRenderFlags & NTL_ALPHATEST) or (uiRenderFlags & NTL_ALPHA):
                if uiRenderFlags & NTL_ALPHATEST:
                    BeginNtlAotmicAlphaTestStateShadow()
                if uiRenderFlags & NTL_TWOSIDE:
                    BeginNtlAtomicTwoSideState()

                pCurAtomicInClump.renderCallBack(pCurAtomicInClump)

                if uiRenderFlags & NTL_TWOSIDE:
                    EndNtlAtomicTwoSideState()
                if uiRenderFlags & NTL_ALPHATEST:
                    EndNtlAtomicAlphaTestState()
            else:
                pCurAtomicInClump.renderCallBack(pCurAtomicInClump)

            pCurAtomicInClump = pNext
        if not (pCurAtomicInClump != pClump.atomicList): break  # end of do-while

    CNtlPLAttach.RenderToTexture()

    EndFogState()

    return True

def Render(self) -> "RwBool":
    NTL_SPROFILE("CNtlPLObject::Render")

    if m_pClumpResource == None:
        NTL_RPROFILE(True)

    if not GetEnableShadow() or not self.IsVisible():
        NTL_RPROFILE(False)

    pClump = GetClump()
    # atomicList is now a direct RpAtomic* circular list after the x64 struct refactor
    pCurAtomicInClump: "RpAtomic" = None
    pNext: "RpAtomic" = None





    if pClump.atomicList:
        pCurAtomicInClump = pClump.atomicList
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            pNext = pCurAtomicInClump.next

            uiRenderFlags = RpNtlAtomicGetFlag(pCurAtomicInClump)

            if not (uiRenderFlags & NTL_NOT_VISIBLE):
                if (uiRenderFlags & NTL_ALPHATEST) or (uiRenderFlags & NTL_ALPHA):
                    if uiRenderFlags & NTL_ALPHATEST:
                        BeginNtlAotmicAlphaTestStateShadow()
                    if uiRenderFlags & NTL_TWOSIDE:
                        BeginNtlAtomicTwoSideState()

                    pCurAtomicInClump.renderCallBack(pCurAtomicInClump)

                    if uiRenderFlags & NTL_TWOSIDE:
                        EndNtlAtomicTwoSideState()
                    if uiRenderFlags & NTL_ALPHATEST:
                        EndNtlAtomicAlphaTestState()
                else:
                    pCurAtomicInClump.renderCallBack(pCurAtomicInClump)

            pCurAtomicInClump = pNext
        if not (pCurAtomicInClump != pClump.atomicList): break  # end of do-while

    NTL_RPROFILE(True)

def AttachLinkEffect(self, pEventLinkEffect) -> "CNtlInstanceEffect":
    if not pEventLinkEffect:
        return False

    return m_LinkEffectInstance.AttachLinkEffect(self, pEventLinkEffect)

def DetachLinkEffect(self, pLinkEffect) -> "RwBool":
    if not pLinkEffect:
        return False

    return m_LinkEffectInstance.DetachLinkEffect(self, pLinkEffect)



def SetColor(self, byRed, byGreen, byBlue) -> None:
    m_sColor.red = byRed
    m_sColor.green = byGreen
    m_sColor.blue = byBlue

def SetAddColor(self, byRed, byGreen, byBlue) -> None:
    m_sAddColor.red = byRed
    m_sAddColor.green = byGreen
    m_sAddColor.blue = byBlue

def SetPlayAnimTime(self, fStartAnimTime) -> "RwBool":
    if m_pClumpResource == None:
        return True

    if not m_pBaseHierarchy:
        return False

    if not m_pBaseHierarchy.currentAnim:
        return False

    if fStartAnimTime < 0. or fStartAnimTime > 1.:
        return False

    fDurationTime = m_pBaseHierarchy.currentAnim.pCurrentAnim.duration
    RpHAnimHierarchySetCurrentAnimTime(m_pBaseHierarchy, fDurationTime * fStartAnimTime)

    return True

def SetPlayAnimSpeed(self, fAnimSpeed) -> "RwBool":
    if fAnimSpeed < 0.:
        return False
    m_fAnimSpeed = fAnimSpeed

    return True


def GetTriggerAABBInfo(self) -> "RwBBox":
    return GetTriggerAABBInfo(GetPosition(), *GetRotate(), *GetScale())

def GetDefaultAABB(self) -> "RwBBox":
    bbox: "RwBBox" = None
    if m_pProperty.GetBBox():
        bbox = *m_pProperty.GetBBox()
    else:
        bbox = CreateDefaultAABB()
    return bbox

def GetTriggerAABBInfo(self, vPos, vRotate, vScale) -> "RwBBox":
    bboxOut: "RwBBox" = None
    ZeroMemory(bboxOut, len(RwBBox))

    pBBox = m_pProperty.GetBBox()
    if not pBBox:
        return bboxOut

    # ������Ƽ�� ������ �ٿ�� �ڽ��� ������ ����ؼ� �����Ѵ�.
    if RwV3dLength(&(pBBox.sup)) == 0:
        m_pProperty.SetBBox(CreateDefaultAABB())
        pBBox = m_pProperty.GetBBox()
        #return bboxOut;

    RwV3d vertsIn[8], vertsOut[8]

    vertsIn[0] = pBBox.inf
    vertsIn[1] = pBBox.inf
    vertsIn[1].z = pBBox.sup.z
    vertsIn[2] = vertsIn[1]
    vertsIn[2].x = pBBox.sup.x
    vertsIn[3] = pBBox.inf
    vertsIn[3].x = pBBox.sup .x

    for i in range(4, 8):
        vertsIn[i] = vertsIn[i - 4]
        vertsIn[i].y = pBBox.sup.y

    matLtm: "RwMatrix" = None
    RwMatrixSetIdentity(matLtm)
    RwMatrixScale(matLtm, vScale, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(matLtm, XAxis, vRotate.x, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(matLtm, YAxis, vRotate.y, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(matLtm, ZAxis, vRotate.z, rwCOMBINEPOSTCONCAT)
    RwMatrixTranslate(matLtm, vPos, rwCOMBINEPOSTCONCAT)

    RwV3dTransformPoints(vertsOut, vertsIn, 8, matLtm)

    RwBBoxCalculate(bboxOut, vertsOut, 8)

    return bboxOut

def GetAABB(pAtomic, data) -> "RpAtomic":
    pBBox = data

    pGeom = RpAtomicGetGeometry(pAtomic)
    numVerts = RpGeometryGetNumVertices(pGeom)

    vertIn = RpMorphTargetGetVertices(RpGeometryGetMorphTarget(pGeom, 0))

    for i in range(0, numVerts):
        RwBBoxAddPoint(pBBox, vertIn[i])

    return pAtomic

def CreateDefaultAABB(self) -> "RwBBox":
    bBox: "RwBBox" = None

    if GetClump() == None:
        memset(bBox, 0, len(RwBBox))
        return bBox

    bBox.sup.x = bBox.sup.y = bBox.sup.z = RwRealMINVAL
    bBox.inf.x = bBox.inf.y = bBox.inf.z = RwRealMAXVAL

    RpClumpForAllAtomics(GetClump(), GetAABB, (void*)&bBox)

    return bBox

def UpdateFadeSystem(self) -> "RwBool":
    if not CNtlPLGlobal.m_RwCamera:
        return False

    if not (GetFlags() & NTL_PLEFLAG_FADE):
        return False

    if m_eFadeState == FADE_NOT_VISIBLE or m_eFadeState == FADE_VISIBLE:
        # ī�޶���� �Ÿ��� üũ�Ѵ�. (���̴� üũ���� �ʴ´�)
        pFrame = RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)
        vPosCamera = *RwMatrixGetPos(RwFrameGetMatrix(pFrame))
        vPosObject = GetPosition()
        vPosCamera.y = vPosObject.y = 0.0
        vDistCamera = vPosCamera - vPosObject
        fDistCamera = RwV3dLength(vDistCamera)

        # Fade Out
        if m_eFadeState == FADE_VISIBLE and fDistCamera >= GetVisibleCullingDistance():
            m_eFadeState = FADE_OUT_OBJECT  # ��������� object���� ������� (����Ʈ�� �����ִ�)
            m_fFadeTime = 0.0

            for i in range(0, m_vecAtomicList.size()):
                uiRenderFlag = RpNtlAtomicGetFlag(m_vecAtomicList[i].pData)
                RpNtlAtomicSetFlag(m_vecAtomicList[i].pData, uiRenderFlag | NTL_RUNTIME_ALPHA)

            AddSceneUpdate()

            # 	 		if(!m_bAnimPlay)            // �ִϸ��̼��� ����ȵ� ������Ʈ�� update�� ȣ����� �ʱ⶧���� Update�� ȣ���Ҽ��ֵ��� �߰��Ѵ�.
            #   			{
            #   				GetSceneManager()->AddUpdate(this);
            # 	  		}
        # Fade In
        elif m_eFadeState == FADE_NOT_VISIBLE and fDistCamera <= GetVisibleCullingDistance():
            #m_eFadeState = FADE_IN_EFFECT;             // 占쏙옙타占쏙옙占쏙옙占쏙옙 Effect占쏙옙占쏙옙 占쏙옙타占쏙옙占쏙옙 (占쏙옙占쏙옙占쏙옙트占쏙옙 占쏙옙占식울옙 占쏙옙타占쏙옙占쏙옙)
            #/ -- Fade In �ɶ��� ������Ʈ�� ����Ʈ�� ���� ��Ÿ���� (2007.7.31 by agebreak - �μ��� �䱸����)
            m_eFadeState = FADE_IN_OBJECT
            m_fFadeTime = 0.0

            SetEffectVisible(True)

            for i in range(0, m_vecAtomicList.size()):
                uiRenderFlag = RpNtlAtomicGetFlag(m_vecAtomicList[i].pData)
                RpNtlAtomicSetFlag(m_vecAtomicList[i].pData, uiRenderFlag | NTL_RUNTIME_ALPHA)

            AddSceneUpdate()

            # 			if(!m_bAnimPlay)
            # 			{
            # 				GetSceneManager()->AddUpdate(this);
            # 			}

        m_fPrevCameraDistance = fDistCamera
    return True

def UpdateFading(self, fElapsedTime) -> "RwBool":
    NTL_SPROFILE("CNtlPLObject::UpdateFading")

    m_fFadeTime += fElapsedTime

    match m_eFadeState:
        case FADE_IN_EFFECT:
            if m_fFadeTime >= FADE_EFFECT_GAP_TIME:
                m_eFadeState = FADE_IN_OBJECT
                m_fFadeTime = 0.0
        break
        case FADE_IN_OBJECT:
            if m_fFadeTime >= CNtlPLGlobal.m_fDistFiterObjFrequency:
                m_eFadeState = FADE_VISIBLE
                m_fFadeTime = 0.0
                m_pFadeBlend.SetWeight(1.0)

                for i in range(0, m_vecAtomicList.size()):
                    uiRenderFlag = RpNtlAtomicGetFlag(m_vecAtomicList[i].pData)
                    RpNtlAtomicSetFlag(m_vecAtomicList[i].pData, uiRenderFlag &(~NTL_RUNTIME_ALPHA))

                RemoveSceneUpdate()

                # 			if(!m_bAnimPlay)
                # 			{
                # 				GetSceneManager()->RemoveUpdate(this);
                # 			}
        else:
            # Alpha占쏙옙 0%->100%占쏙옙 占쏙옙화占쏙옙킨占쏙옙.
            m_pFadeBlend.SetWeight(m_fFadeTime / CNtlPLGlobal.m_fDistFiterObjFrequency)
        break
        case FADE_OUT_EFFECT:
            if m_fFadeTime >= FADE_EFFECT_GAP_TIME:
                SetEffectVisible(False)
                m_eFadeState = FADE_NOT_VISIBLE
                m_fFadeTime = 0.0

                RemoveSceneUpdate()

                # 			if(!m_bAnimPlay)
                # 			{
                # 				GetSceneManager()->RemoveUpdate(this);
                # 			}
        break
        case FADE_OUT_OBJECT:
            if m_fFadeTime >= CNtlPLGlobal.m_fDistFiterObjFrequency:
                m_pFadeBlend.SetWeight(0.0)
                m_eFadeState = FADE_OUT_EFFECT
                m_fFadeTime = 0.0
        else:
            # Alpha占쏙옙 100%->0%占쏙옙 占쏙옙환占쏙옙칸占쏙옙.
            m_pFadeBlend.SetWeight((CNtlPLGlobal.m_fDistFiterObjFrequency - m_fFadeTime) / CNtlPLGlobal.m_fDistFiterObjFrequency)
        break

    NTL_RPROFILE(True)

def SetVisible(self, bVisible) -> None:
    CNtlPLAttach.SetVisible(bVisible)
    SetEffectVisible(bVisible)

def SetEffectVisible(self, bVisible) -> None:
    m_LinkEffectInstance.SetVisible(bVisible)
    if not bVisible:
        ClearLoopEffect()
        ClearLoopSound()

RENDER_MAX_COLOR_TEMP = 50
g_sColorTemp = [None] * RENDER_MAX_COLOR_TEMP  # was RwRGBA[RENDER_MAX_COLOR_TEMP]
def RenderCallBack(self, pAtomic) -> "RpAtomic":
    NTL_SPROFILE("CNtlPLObject::RenderCallBack")

    pEntity = RpNtlAtomicGetData(pAtomic)
    if pEntity:
        if pEntity.GetClassType() == PLENTITY_OBJECT:
            pObjEntity = pEntity

            sColorRatioReal: "RwRGBAReal" = None
            RwRGBARealFromRwRGBA(sColorRatioReal, pObjEntity.GetColor())

            sColor: "RwRGBA" = None
            pGeom = RpAtomicGetGeometry(pAtomic)

            bSetMaterialColor = False
            if pGeom:
                uFlags = RpGeometryGetFlags(pGeom)
                if not (uFlags & rpGEOMETRYMODULATEMATERIALCOLOR):
                    bSetMaterialColor = True
                    uFlags |= rpGEOMETRYMODULATEMATERIALCOLOR
                    RpGeometrySetFlags(pGeom, uFlags)

                nMatCount = RpGeometryGetNumMaterials(pGeom)

                if nMatCount > RENDER_MAX_COLOR_TEMP:
                    def NTL_ASSERT(nMatCount=RENDER_MAX_COLOR_TEMP and nMatCount >= 0, range):
                        nMatCount = RENDER_MAX_COLOR_TEMP

                # Atomic占쏙옙 占쏙옙占쏙옙占쏙옙 Alpha 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙
                sColorRatioReal.alpha *= RpNtlAtomicGetAlpha(pAtomic) / 255.0

                # Fade占쏙옙 占쏙옙占쏙옙 Weight Alpha占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙
                # #ifdef dNTL_WORLD_TOOL_MODE	// 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 Fade Alpha 占쏙옙占쏙옙
                sColorRatioReal.alpha *= pEntity.GetWeightAlpha()
                # #else
                if not (pEntity.GetFlags() & NTL_PLEFLAG_OBJECT_FORCE_VISIBLE):  # 占시뤄옙占쌓곤옙 占쏙옙占쏙옙占쌍다몌옙, Fade alpha占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占십는댐옙.
                    sColorRatioReal.alpha *= pEntity.GetWeightAlpha()
                # #endif

                if sColorRatioReal.alpha == 0.0:  # 占쏙옙占식곤옙 0.0占싱몌옙 占쏙옙占쏙옙占쏙옙占쏙옙占쏙옙 占십는댐옙.
                    NTL_RPROFILE(pAtomic)

                # Alpha Test ATomic�� Alpha ���� ����( Alpha Test�� ��� 208 �̻��� ��� ����� �����)
                if RpNtlAtomicGetFlag(pAtomic) & NTL_ALPHATEST and RpNtlAtomicGetFlag(pAtomic) & NTL_RUNTIME_ALPHA:
                    sColorRatioReal.alpha = sColorRatioReal.alpha * 0.18823 + 0.81176

                for i in range(0, nMatCount):
                    pMaterial = RpGeometryGetMaterial(pGeom, i)

                    # get through the proper renderpipe
                    if pObjEntity.GetToonData():
                        # Toon�� ����Ǿ� �ִ� ��쿡�� Material Render CallBack�� ������. �ȵǾ������� �ȳ��´�. (by agebreak)
                        RpNtlMaterialSetRenderCB(pMaterial, CNtlPLCharacter.fpRenderCB)

                    pMatColor = RpMaterialGetColor(pMaterial)

                    g_sColorTemp[i].red = pMatColor.red
                    g_sColorTemp[i].green = pMatColor.green
                    g_sColorTemp[i].blue = pMatColor.green
                    g_sColorTemp[i].alpha = pMatColor.alpha


                    sColor.red = RwUInt8(g_sColorTemp[i].red * sColorRatioReal.red)
                    sColor.green = RwUInt8(g_sColorTemp[i].green * sColorRatioReal.green)
                    sColor.blue = RwUInt8(g_sColorTemp[i].blue * sColorRatioReal.blue)
                    sColor.alpha = RwUInt8(g_sColorTemp[i].alpha * sColorRatioReal.alpha)

                    RpMaterialSetColor(pMaterial, sColor)
                    RpNtlMaterialExtSetAddColor(pMaterial, pObjEntity.GetAddColor())

            # Toon
            pToonData = pObjEntity.GetToonData()
            if pToonData:
                Helper_SetToonAtomicRender(pAtomic, pToonData)

            if RpNtlAtomicGetRenderCallBack(pAtomic) != None:
                # #ifdef dNTL_WORLD_TOOL_MODE
                if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_WIRE_OBJECT):
                    API_PL_RenderWireMesh(pAtomic, None)
                else:
                    # #endif
                    RpNtlAtomicGetRenderCallBack(pAtomic)
                    # #ifdef dNTL_WORLD_TOOL_MODE
                # #endif


            if pGeom:
                if bSetMaterialColor:
                    uiFlags = RpGeometryGetFlags(pGeom)
                    uiFlags = uiFlags & (~rpGEOMETRYMODULATEMATERIALCOLOR)
                    RpGeometrySetFlags(pGeom, uiFlags)

                nMatCount = RpGeometryGetNumMaterials(pGeom)

                for i in range(0, nMatCount):
                    pMaterial = RpGeometryGetMaterial(pGeom, i)
                    RpMaterialSetColor(pMaterial, g_sColorTemp[i])
        else:
            if RpNtlAtomicGetRenderCallBack(pAtomic) != None:
                RpNtlAtomicGetRenderCallBack(pAtomic)
    NTL_RPROFILE(pAtomic)


def GetClump(self) -> "RpClump":
    if m_pClumpResource != None:
        return m_pClumpResource.GetData()
    else:
        return None

#
# Fade 효占쏙옙 占쏙옙占승몌옙 占쏙옙占쏙옙占싼댐옙.
# \param bEnable Fade 효占쏙옙 占쏙옙占쏙옙
# return
def SetFadeEnable(self, bEnable) -> None:
    uiFlags = GetFlags()
    if bEnable:
        SetFlags(uiFlags | NTL_PLEFLAG_FADE)

        if m_eFadeState == FADE_NOT_VISIBLE:
            m_pFadeBlend.SetWeight(0.0)
        elif m_eFadeState == FADE_VISIBLE:
            m_pFadeBlend.SetWeight(1.0)
        else:
            AddSceneUpdate()

        # 		else if(!m_bAnimPlay)
        # 		{
        # 			GetSceneManager()->AddUpdate(this);
        # 		}
    else:
        SetFlags(uiFlags & (~NTL_PLEFLAG_FADE))

        # Visual Manager占쏙옙 Update List占쏙옙 占쏙옙占쌉되억옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙
        if m_eFadeState != FADE_VISIBLE and m_eFadeState != FADE_NOT_VISIBLE and not m_bHaveAnim:
            RemoveSceneUpdate()
            #GetSceneManager()->RemoveUpdate(this);

        # ������Ʈ�� ȭ�鿡 ǥ���Ѵ�.
        m_eFadeState = FADE_VISIBLE
        m_pFadeBlend.SetWeight(1.0)
        SetWeightAlpha(1.0)

def GetBaseDurationAnimTime(self) -> "RwReal":
    if not m_pAnimLayer:
        return 0.0

    return m_pAnimLayer.GetDurationAnimTime()

def GetBaseCurrentAnimTime(self) -> "RwReal":
    return m_pAnimLayer.GetCurrentAnimTime()
def SetBaseCurrentAnimTime(self, fCurrTime) -> None:
    return m_pAnimLayer.SetCurrentAnimTime(fCurrTime)

def CallBackBaseAnim(self, pEventData) -> "int":
    pEventAnim = pEventData

    match pEventAnim.eEventID:
        case EVENT_ANIM_END:
            OnEventAnimEnd(pEventData)
        break
        case EVENT_ANIM_VISUAL_EFFECT:
            OnEventVisualEffect(pEventData)
        break
        case EVENT_ANIM_VISUAL_SOUND:
            OnEventVisualSound(pEventData)
        break
        case EVENT_ANIM_ALPHA:
            OnEventAlphaFade(pEventData)
        break
        case EVENT_ANIM_TMQ:
            OnEventTMQ(pEventData)
        break
        case EVENT_ANIM_EXPLOSION:
            OnEventExplosion(pEventData)
        break

    return True

def OnEventAnimEnd(self, pEventAnimEnd) -> None:
    CNtlPLEventGenerator.AnimEnd(GetSerialID(), pEventAnimEnd.uiAnimKey, INVALID_GRAPHIC_ANIMATION_ID)

def OnEventVisualSound(self, pEventSound) -> None:
    # Sound占쏙옙 Play占싼댐옙.

    if strlen(pEventSound.chSoundName) <= 1:
        return

    # LoopSound占싱곤옙 占싱뱄옙 占쏙옙占쏙옙占쏙옙 Play占실곤옙 占쌍다몌옙 Play占쏙옙占쏙옙 占십는댐옙.
    if pEventSound.bLoop and IsExistLoopSound(pEventSound.chSoundName):
        return

    # ������ ������ ���õǾ� �ִ°�쿡�� �������� �÷��̵ȴ�.
    soundFileName: "str" = None
    nMax = 1
    if strlen(pEventSound.chSoundName4) > 0:
        nMax = 4
    elif strlen(pEventSound.chSoundName3) > 0:
        nMax = 3
    elif strlen(pEventSound.chSoundName2) > 0:
        nMax = 2

    if nMax > 1:
        nRand = NtlRandomNumber(1, nMax)
        match nRand:
            case 1:
                soundFileName = pEventSound.chSoundName
            break
            case 2:
                soundFileName = pEventSound.chSoundName2
            break
            case 3:
                soundFileName = pEventSound.chSoundName3
            break
            case 4:
                soundFileName = pEventSound.chSoundName4
            break
    else:
        soundFileName = pEventSound.chSoundName

    # 占쏙옙치占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싼댐옙
    fSoundPitch = NtlRandomNumber(pEventSound.fSoundPitchMin, pEventSound.fSoundPitchMax)

    tSoundParam: "sNtlSoundPlayParameta" = None
    tSoundParam.iChannelGroup = pEventSound.eSoundType
    tSoundParam.pcFileName = pEventSound.chSoundName
    tSoundParam.bLoop = B2b(pEventSound.bLoop)
    tSoundParam.fVolume = pEventSound.fSoundVolume * 0.01
    tSoundParam.fPitch = fSoundPitch
    tSoundParam.fXPos = m_vWorldPosition.x
    tSoundParam.fYPos = m_vWorldPosition.y
    tSoundParam.fZPos = m_vWorldPosition.z
    tSoundParam.fMinDistance = pEventSound.fSoundDist
    tSoundParam.fMaxDistance = pEventSound.fSoundDecayDist

    iRet = GetSoundManager().Play(tSoundParam)

    # Loop Sound占쏙옙 占쏙옙占쏙옙트占쏙옙 占쌩곤옙占싼댐옙.
    if iRet == SOUNDRESULT_OK and pEventSound.bLoop and tSoundParam.hHandle != INVALID_SOUND_HANDLE:
        AddLoopSound(tSoundParam.hHandle)

def OnEventVisualEffect(self, pEventVisualEffect) -> None:
    #Effect Name占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 Return占쏙옙 占싼댐옙.
    if strlen(pEventVisualEffect.chEffectName) <= 0:
        return

    if strlen(pEventVisualEffect.chBoneName) <= 0 and pEventVisualEffect.bAttachBone:
        return

    # 占쏙옙占쏙옙 LoopEffect 占쏙옙占쏙옙트占쏙옙 占쏙옙占쏙옙 占싱몌옙,Bone占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占십는댐옙.
    if IsExistLoopEffect(pEventVisualEffect.chEffectName, pEventVisualEffect.chBoneName):
        return

    pPLEntity = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pEventVisualEffect.chEffectName)
    def DBO_ASSERT(pPLEntity, failed):
        if pPLEntity == None:
            return

    #Effect�� Object�� Serial ID�� �ִ´�.(Client���� ����� �ϱ� ���ؼ�)
    pPLEntity.SetSerialID(GetSerialID())

    pPLEntity.SetVisible(IsVisible(0))

    pInstanceEffect = pPLEntity

    # AutoDelete�� �ƴϸ� LoopEffect��� �����ϰ� ����Ʈ�� �߰��Ѵ�
    if not pPLEntity.IsAutoDelete():
        pLoopEffect = NTL_NEW SLoopEffect()
        pLoopEffect.pLoopEffectIntance = pInstanceEffect
        pLoopEffect.szBoneName = pEventVisualEffect.chBoneName

        AddLoopEffect(pLoopEffect)

    if not pEventVisualEffect.bAttach:
        vPos = GetPosition() + pEventVisualEffect.vOffSetPos
        pInstanceEffect.SetPosition(vPos)
    elif pEventVisualEffect.bAttachBone:
        attachAttr: "SPLAttachAttr" = None
        attachAttr.vOffsetPos = pEventVisualEffect.vOffSetPos

        AttachBone(pPLEntity, pEventVisualEffect.chBoneName, attachAttr)
    else:
        AttachWorldPosAndRotate(pPLEntity, pEventVisualEffect.vOffSetPos)

def OnEventAlphaFade(self, pEventAlpha) -> None:
    # Atomic Alpha占쏙옙 占쏙옙占쌔쇽옙占쏙옙 PL占쌤울옙占쏙옙 처占쏙옙占싼댐옙.
    if pEventAlpha.eAlphaEventType != SEventAlpha.E_ALPHA_EVENT_ATOMIC:
        CNtlPLEventGenerator.AnimEventAlpha(GetSerialID(), pEventAlpha)
        return

    for i in range(0, m_vecAtomicList.size()):
        if Helper_GetBitFlag(pEventAlpha.bfAtomicList, i):
            uiRenderFlag = RpNtlAtomicGetFlag(m_vecAtomicList[i].pData)
            RpNtlAtomicSetFlag(m_vecAtomicList[i].pData, uiRenderFlag | NTL_RUNTIME_ALPHA)

            strAtomicName = Helper_AtomicName(m_vecAtomicList[i].pData)
            GetAlphaBlendController().AddAtomicAlpha(strAtomicName.c_str(), pEventAlpha.nStartAlpha / 255.0, pEventAlpha.nDestAlpha / 255.0, pEventAlpha.fFadeTime, pEventAlpha.fLifeTime, False)

def OnEventTMQ(self, pEventTMQ) -> None:
    bIn: "RwBool" = None
    if pEventTMQ.eTMQEventType == E_TMQ_EVENT_IN:
        bIn = True
    else:
        bIn = False

    CNtlPLEventGenerator.AnimEventTMQ(GetSerialID(), bIn)

def OnEventExplosion(self, pEventExplosion) -> None:
    CNtlPLEventGenerator.AnimEventExplosion(GetSerialID(), pEventExplosion)

def ClearLoopSound(self) -> None:
    it = m_listLoopSound.begin()
    while True:  # was: for(; it != m_listLoopSound.end(); ++it)  TODO(snake): figure out what this loop does
        hSound = *it
        GetSoundManager().Stop(hSound)

    m_listLoopSound.clear()

def IsExistLoopSound(self, szSoundName) -> "RwBool":
    it = m_listLoopSound.begin()
    while True:  # was: for(; it != m_listLoopSound.end(); ++it)  TODO(snake): figure out what this loop does
        hListSound = *it
        if strlen(GetSoundManager().GetSoundName(hListSound)) > 0:
            if _strcmpi(GetSoundManager().GetSoundName(hListSound),szSoundName) == 0:
                return True

    return False

def GetAnimPlayTime(self, uiAnimKey) -> "RwReal":
    # AnimTable占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占실억옙 占쏙옙占쏙옙 占십다몌옙 占쏙옙占쏙옙占쏙옙占쌔댐옙.
    if not m_pInstanceAnimTable:
        m_pInstanceAnimTable = NTL_NEW CNtlInstanceAnimTable()
        m_pInstanceAnimTable.Create(m_pProperty.GetAnimTable())

    pAnimData = m_pInstanceAnimTable.Get(uiAnimKey)
    if not pAnimData:
        return 0.0

    return pAnimData.pTypeAnimData.fPlayTime

def ClearLoopEffect(self) -> None:
    it = m_listLoopEffect.begin()
    while True:  # was: for(;it != m_listLoopEffect.end(); ++it)  TODO(snake): figure out what this loop does
        pLoopEffect = *it
        if pLoopEffect and pLoopEffect.pLoopEffectIntance:
            pLoopEffect.pLoopEffectIntance.Finish()

        NTL_DELETE(pLoopEffect)

    m_listLoopEffect.clear()

def IsExistLoopEffect(self, szEffectName, szBoneName) -> "RwBool":
    if not szEffectName or not szBoneName:
        return False

    it = m_listLoopEffect.begin()
    while True:  # was: for(;it != m_listLoopEffect.end(); ++it)  TODO(snake): figure out what this loop does
        pLoopEffect = *it
        if pLoopEffect and pLoopEffect.pLoopEffectIntance:
            if strcmp(pLoopEffect.pLoopEffectIntance.GetName(), szEffectName) == 0 and strcmp(pLoopEffect.szBoneName, szBoneName) == 0:
                return True

    return False

def SetAlpha(self, byValue) -> None:
    m_sColor.alpha = byValue

    if m_pClumpResource == None:
        return

    if byValue >= 255:
        for i in range(0, m_vecAtomicList.size()):
            uiRenderFlag = RpNtlAtomicGetFlag(m_vecAtomicList[i].pData)
            RpNtlAtomicSetFlag(m_vecAtomicList[i].pData, uiRenderFlag &(~NTL_RUNTIME_ALPHA))
    else:
        for i in range(0, m_vecAtomicList.size()):
            uiRenderFlag = RpNtlAtomicGetFlag(m_vecAtomicList[i].pData)
            RpNtlAtomicSetFlag(m_vecAtomicList[i].pData, uiRenderFlag | NTL_RUNTIME_ALPHA)

def SetAtomicWeightAlpha(self, pAtomicName, fWeightValue) -> None:
    for i in range(0, m_vecAtomicList.size()):
        if strcmp(Helper_AtomicName(m_vecAtomicList[i].pData), pAtomicName) == 0:
            byAlpha = (fWeightValue * 255.0)
            RpNtlAtomicSetAlpha(m_vecAtomicList[i].pData, byAlpha)
            break


def GetBoneMatrix(self, pBoneName) -> "RwMatrix":
    if not GetClump():
        return None

    if m_mapFrame.find( pBoneName ) == m_mapFrame.end():
        return None

    pFrame = m_mapFrame[pBoneName]

    if pFrame != None:
        return &pFrame.ltm

    return None

def GetBoneName(self, vecBoneName) -> None:
    for it in range(m_mapFrame.begin(), m_mapFrame.end()):
        vecBoneName.push_back(it.first)

def GetDirection(self) -> "RwV3d":
    return *RwMatrixGetAt(GetMatrix())

def UpdateLoopSoundPos(self) -> None:
    for each(SOUND_HANDLE hSound in m_listLoopSound)
        GetSoundManager().SetSoundPosition(hSound, m_vWorldPosition.x, m_vWorldPosition.y, m_vWorldPosition.z)

def CheckToonData(self) -> None:
    pAtomic = None
    pToonGeo = None
    for each(SEntityAtomicData* pAtomicData in m_vecAtomicList)
        pAtomic = pAtomicData.pData
        if pAtomic:
            pToonGeo = RpToonGeometryGetToonGeo( RpAtomicGetGeometry(pAtomic) )
            if pToonGeo:
                break

    if not pToonGeo or not pAtomic:
        return

    # Toon 占쏙옙占쏙옙 (占쌓쏙옙트)
    m_pToonData = NTL_NEW SToonData()
    m_pToonData.pTexture = CNtlPLResourceManager.GetInstance().LoadTexture("smooth.png", "texture/toon/")
    DBO_ASSERT(m_pToonData.pTexture, "Texture load failed.")

    m_pToonData.pToonInk = RpToonInkCreate()
    RpToonInkSetOverallThickness(m_pToonData.pToonInk, DEFAULT_INK_THICKNESS)
    colInk: "RwRGBA" = None
    colInk.red = colInk.green = colInk.blue = 0
    colInk.alpha = 255
    RpToonInkSetColor(m_pToonData.pToonInk, colInk)
    RpToonInkSetName(m_pToonData.pToonInk, "silhouette")
    m_pToonData.pToonPaint = RpToonPaintCreate()
    RpToonPaintSetGradientTexture(m_pToonData.pToonPaint, m_pToonData.pTexture)
    Helper_SetToonClump(GetClump(), m_pToonData)

# #ifdef dNTL_WORLD_CULLING_NEW
##include "NtlPLRenderGeometry.h"
def CullingTest(self, pRwCamera, uiRenderFrame) -> "RwBool":
    if m_uiRenderFrame != uiRenderFrame:
        if not CNtlPLEntity.CullingTest(pRwCamera, uiRenderFrame):
            iNumAtomic = RwInt32(m_vecAtomicList.size())
            iFrustumCheck = 0
            iOccluderCheck = 0

            if m_bActiveUpdate and iNumAtomic > 0:
                fVisibleDistance = GetVisibleCullingDistance()

                # #ifdef dNTL_WORLD_TOOL_MODE
                if not CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_VISIBILTITY_DIST):
                    fVisibleDistance = RwCameraGetFarClipPlane(pRwCamera)
                # #endif

                if IsCullingTestAllAtomic():
                    # [m_vecAtomicList.size()]占쏙옙 Occluder Proxy占쏙옙 Bounding Sphere占쏙옙.
                    for i in range(0, iNumAtomic):
                        # #ifdef _DEBUG
                        CNtlPLGlobal += 1.m_uiCullTestAtomicCnt
                        # #endif
                        pAtomic = RpAtomic(m_vecAtomicList.at(i).pData)
                        pSphere = RpAtomicGetWorldBoundingSphere(pAtomic)

                        if not CNtlPLGlobal.m_bCollObjVisible and (RpNtlAtomicGetFlag(pAtomic) & NTL_NOT_VISIBLE):
                            iFrustumCheck += 1
                        elif RpNtlCameraFrustumTestSphere(pRwCamera, pSphere, fVisibleDistance) == rwSPHEREOUTSIDE:
                            iFrustumCheck += 1
                        elif OccluderQuery(EOCCLUDER_SPHERE, EPLOCCLUDER_FUNC_OBJECT, pSphere, i):
                            iOccluderCheck += 1
                        else:
                            break
                else:
                    pSphere = GetBoundingSphere()

                    # 					static RwRGBA	clr = { 255, 255, 255 ,255 };
                    # 					static RwMatrix	mat;
                    #
                    # 					RwMatrixTranslate(&mat, &pSphere->center, rwCOMBINEREPLACE);
                    # 					RenderGeometryBillboardSphere(&mat, &clr, pSphere->radius, pRwCamera, TRUE);

                    # #ifdef _DEBUG
                    CNtlPLGlobal += 1.m_uiCullTestAtomicCnt
                    # #endif

                    if RpNtlCameraFrustumTestSphere(pRwCamera, pSphere, fVisibleDistance) == rwSPHEREOUTSIDE:
                        iFrustumCheck = iNumAtomic
                    elif OccluderQuery(EOCCLUDER_SPHERE, EPLOCCLUDER_FUNC_OBJECT, pSphere, iNumAtomic):
                        iOccluderCheck = iNumAtomic

            if iFrustumCheck >= iNumAtomic:
                m_uiCullFlags |= NTL_PLEFLAG_CULLED_CAMERA_FRUSTUM_OUT
            elif iFrustumCheck + iOccluderCheck >= iNumAtomic:
                # Frustum + Occluder 占쏙옙占쏙옙占쏙옙 Atomic 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쌕몌옙
                # OCCLUDER Flag�� ���� �Ѵ�. �� OccluderCheck ������ �����ؾ� �ϹǷ�, iFrustumCheck >= iNumAtomic�� ����ؾ߸� �����ϴ�.
                m_uiCullFlags |= NTL_PLEFLAG_CULLED_OCCLUDER
        SetCullFlags(m_uiCullFlags)
    return not IsVisible()
# #else
def CullingTest(self, pRwCamera) -> "RwBool":
    if not CNtlPLEntity.CullingTest(pRwCamera):
        iNumAtomic = RwInt32(m_vecAtomicList.size())

        if m_bActiveUpdate and iNumAtomic > 0:
            iFrustumCheck = 0
            iOccluderCheck = 0

            fVisibleDistance = GetVisibleCullingDistance()

            if m_bHaveAnim:
                for i in range(0, iNumAtomic):
                    # #ifdef _DEBUG
                    CNtlPLGlobal += 1.m_uiCullTestAtomicCnt
                    # #endif

                    pCullScheduling = GetNtlPLCullingScheduler()
                    if pCullScheduling:
                        pCullScheduling.IncAtomicOperator(PLENTITY_OBJECT)

                    pAtomic = RpAtomic(m_vecAtomicList.at(i).pData)
                    pSphere = &pAtomic.worldBoundingSphere

                    # #ifdef dNTL_WORLD_TOOL_MODE
                    if not CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_VISIBILTITY_DIST):
                        rwObjectSetFlags(pAtomic, rwObjectGetFlags(pAtomic) | rpATOMICRENDER)
                        continue
                    # #endif
                    if RpNtlCameraFrustumTestSphere(pRwCamera, pSphere, fVisibleDistance) == rwSPHEREOUTSIDE:
                        rwObjectSetFlags(pAtomic, rwObjectGetFlags(pAtomic) & (~rpATOMICRENDER))
                        iFrustumCheck += 1
                    elif OccluderQuery(EOCCLUDER_SPHERE, EPLOCCLUDER_FUNC_OBJECT, pSphere, i):
                        rwObjectSetFlags(pAtomic, rwObjectGetFlags(pAtomic) & (~rpATOMICRENDER))
                        iOccluderCheck += 1
                    else:
                        rwObjectSetFlags(pAtomic, rwObjectGetFlags(pAtomic) | rpATOMICRENDER)

                if iFrustumCheck >= iNumAtomic:
                    m_uiCullFlags |= NTL_PLEFLAG_CULLED_CAMERA_FRUSTUM_OUT
                elif iFrustumCheck + iOccluderCheck >= iNumAtomic:
                    # Frustum + Occluder 占쏙옙占쏙옙占쏙옙 Atomic 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쌕몌옙
                    # OCCLUDER Flag�� ���� �Ѵ�. �� OccluderCheck ������ �����ؾ� �ϹǷ�, iFrustumCheck >= iNumAtomic�� ����ؾ߸� �����ϴ�.
                    m_uiCullFlags |= NTL_PLEFLAG_CULLED_OCCLUDER
            else:
                # #ifdef _DEBUG
                CNtlPLGlobal += 1.m_uiCullTestAtomicCnt
                # #endif

                # #ifdef dNTL_WORLD_TOOL_MODE
                if CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_VISIBILTITY_DIST):
                    pass  # TODO(snake): port the rest of this
                    # #endif
                if True:  # scoped block (python does not have those, so here is an if)
                    pCullScheduling = GetNtlPLCullingScheduler()
                    if pCullScheduling:
                        pCullScheduling.IncAtomicOperator(PLENTITY_OBJECT)

                    pSphere = GetBoundingSphere()
                    if RpNtlCameraFrustumTestSphere(pRwCamera, pSphere, fVisibleDistance) == rwSPHEREOUTSIDE:
                        m_uiCullFlags |= NTL_PLEFLAG_CULLED_CAMERA_FRUSTUM_OUT
                    elif OccluderQuery(EOCCLUDER_SPHERE, EPLOCCLUDER_FUNC_OBJECT, pSphere, 0):
                        m_uiCullFlags |= NTL_PLEFLAG_CULLED_OCCLUDER

    SetCullFlags(m_uiCullFlags)
    return RwBool(m_uiCullFlags)
# #endif

def GetVisibleCullingDistance(self) -> "RwReal":
    # #ifdef dNTL_WORLD_TOOL_MODE
    return m_fVisibleCullingDistance
    # #else
    # if (m_fVisibleCullingDistance > 512 || m_fVisibleCullingDistance < GetNtlPLOptionManager()->GetObjectFar())
    # {
    # return m_fVisibleCullingDistance;
    # }
    return GetNtlPLOptionManager().GetObjectFar()
    # #endif

# RwPlane CNtlPLObject::g_planeFar;
#
# void CNtlPLObject::SetFarPlane(RwReal fFarDist)
# {
# 	RwMatrix* pmatCamera	= RwFrameGetLTM(RwCameraGetFrame(CNtlPLGlobal::m_RwCamera));
# 	g_planeFar.normal		= pmatCamera->at;
# 	g_planeFar.distance		= RwV3dDotProduct(&(pmatCamera->at * fFarDist + pmatCamera->pos), &pmatCamera->at);
# }

def SetLightMapMaterialFlags(self, uiFlags) -> None:
    # comment here  for the mini indoor
    # if (GetSceneManager()->GetActiveWorldType() == AW_RWWORLD)
    if GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
        for i in range(0, m_vecAtomicList.size()):
            pAtomic = m_vecAtomicList[i].pData

            pGeom = RpAtomicGetGeometry(pAtomic)
            if pGeom != None:
                nNumMat = RpGeometryGetNumMaterials(pGeom)
                for i in range(0, nNumMat):
                    pMaterial = RpGeometryGetMaterial(pGeom, i)
                    if pMaterial != None:
                        RtLtMapMaterialSetFlags(pMaterial, uiFlags)

def SetLightMapObjectFlags(self, uiFlags) -> None:
    # comment here  for the mini indoor
    # if (GetSceneManager()->GetActiveWorldType() == AW_RWWORLD)
    if GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
        for i in range(0, m_vecAtomicList.size()):
            pAtomic = m_vecAtomicList[i].pData

            RtLtMapAtomicSetFlags(pAtomic, uiFlags)

def GetLightMapMaterialFlags(self) -> "RwUInt32":
    for i in range(0, m_vecAtomicList.size()):
        pAtomic = m_vecAtomicList[i].pData
        pGeom = RpAtomicGetGeometry(pAtomic)
        if pGeom != None:
            nNumMat = RpGeometryGetNumMaterials(pGeom)
            for i in range(0, nNumMat):
                pMaterial = RpGeometryGetMaterial(pGeom, i)
                if pMaterial != None:
                    return RtLtMapMaterialGetFlags(pMaterial)
    return 0

def GetLightMapObjectFlags(self) -> "RwUInt32":
    for i in range(0, m_vecAtomicList.size()):
        pAtomic = m_vecAtomicList[i].pData

        return RtLtMapAtomicGetFlags(pAtomic)
    return 0

def AllocSchedulingLTProp(self) -> None:
    FreeSchedulingLTProp()

    m_pSchedulingLMProp = NTL_NEW sSCHEDULING_LM_PROP

def FreeSchedulingLTProp(self) -> None:
    if m_pSchedulingLMProp:
        for i in range(0, m_pSchedulingLMProp._vecSchedulingLMAtomProp.size()):
            pSchedulingLMAtomProp = m_pSchedulingLMProp._vecSchedulingLMAtomProp.at(i)

            NTL_DELETE(pSchedulingLMAtomProp)
        m_pSchedulingLMProp._vecSchedulingLMAtomProp.clear()

        NTL_DELETE(m_pSchedulingLMProp)

@dataclass  # was a struct
class SNtlRpWorldSectorIntersectionOBB:
    self.pOBB: "CNtlOBB" = None
    list* pvecRpWorldSector

def NtlRpWorldSectorIntersectionOBB(pIntersection, pRpWorldSector, pData) -> "RpWorldSector":
    OBBRpWorldSector: "CNtlOBB" = None
    pNtlRpWorldSectorIntersectionOBB = pData
    pBBoxRpWorldSector = RpWorldSectorGetBBox(pRpWorldSector)

    #占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙占싱깍옙 占쏙옙占쏙옙 占쏙옙占쏙옙 占쌉뤄옙.
    OBBRpWorldSector.fAxisLen[0] = (pBBoxRpWorldSector.sup.x - pBBoxRpWorldSector.inf.x) * 0.5
    OBBRpWorldSector.fAxisLen[1] = (pBBoxRpWorldSector.sup.y - pBBoxRpWorldSector.inf.y) * 0.5
    OBBRpWorldSector.fAxisLen[2] = (pBBoxRpWorldSector.sup.z - pBBoxRpWorldSector.inf.z) * 0.5
    OBBRpWorldSector.vAxisDir[0] = CNtlPLGlobal.m_vXAxisV3
    OBBRpWorldSector.vAxisDir[1] = CNtlPLGlobal.m_vYAxisV3
    OBBRpWorldSector.vAxisDir[2] = CNtlPLGlobal.m_vZAxisV3
    OBBRpWorldSector.vCenterPos.x= (pBBoxRpWorldSector.sup.x + pBBoxRpWorldSector.inf.x) * 0.5
    OBBRpWorldSector.vCenterPos.y= (pBBoxRpWorldSector.sup.y + pBBoxRpWorldSector.inf.y) * 0.5
    OBBRpWorldSector.vCenterPos.z= (pBBoxRpWorldSector.sup.z + pBBoxRpWorldSector.inf.z) * 0.5

    if CNtlOBB.IntersectionOBBvsOBB(pNtlRpWorldSectorIntersectionOBB.pOBB, OBBRpWorldSector):
        pNtlRpWorldSectorIntersectionOBB.pvecRpWorldSector.push_back(pRpWorldSector)
    return pRpWorldSector

def UpdateRpSectorOBBCheck(self) -> None:
    if GetSceneManager().GetActiveWorldType() != AW_RWWORLD:
        return

    bboxAABB = GetDefaultAABB()
    CNtlOBB.CalcOBBData(m_OBB, GetMatrix(), bboxAABB)
    m_vecRpWorldSector.clear()

    intersection: "RpIntersection" = None
    intersection.type = rpINTERSECTSPHERE
    intersection.t.sphere = *GetBoundingSphere()

    sNtlRpWorldSectorIntersectionOBB: "SNtlRpWorldSectorIntersectionOBB" = None
    sNtlRpWorldSectorIntersectionOBB.pOBB = m_OBB
    sNtlRpWorldSectorIntersectionOBB.pvecRpWorldSector = m_vecRpWorldSector

    RpWorldForAllWorldSectorIntersections(CNtlPLGlobal.m_pRpWorld, intersection, NtlRpWorldSectorIntersectionOBB, sNtlRpWorldSectorIntersectionOBB)

def IsRpWorldSectorList(self, pRpWorldSector) -> "RwBool":
    if not m_bHaveAnim and m_vecRpWorldSector.end() == find(m_vecRpWorldSector.begin(), m_vecRpWorldSector.end(), pRpWorldSector):
        return False
    return True

def GetObjectType(self) -> "RwUInt32":
    if m_pObjectType:
        return m_pObjectType.GetType()
    return EPL_OBJECT_TYPE_OUTDOOR_OBJECT

def SetObjectType(self, uiObjectType) -> None:
    if m_pObjectType:
        NTL_DELETE(m_pObjectType)

    match uiObjectType:
        case EPL_OBJECT_TYPE_OUTDOOR_OBJECT:
            break
        case EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE:
            m_pObjectType = NTL_NEW CNtlPLObjectType_MiniIndoor_Close
        break
        case EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
            m_pObjectType = NTL_NEW CNtlPLObjectType_MiniIndoor_Open
        break
        case EPL_OBJECT_TYPE_MINI_INDOOR_OBJECT:
            m_pObjectType = NTL_NEW CNtlPLObjectType_MiniIndoor_Object
        break

    if m_pObjectType:
        m_pObjectType.Create(self)

        AddSceneUpdate()
    else:
        RemoveSceneUpdate()

def AddSceneUpdate(self) -> None:
    # Animation占쏙옙 占쏙옙占신놂옙 ObjectType占쏙옙 MINI_INDOOR_CLOSE 占실댐옙 EPL_OBJECT_TYPE_MINI_INDOOR_OPEN占싱몌옙
    # UpdateList占쏙옙 占쏙옙占쏙옙占싼댐옙. Animation占쏙옙 占쏙옙占쏙옙占쏙옙 占쌍댐옙 Object占쏙옙 SetProperty占쏙옙占쏙옙 Update Flag占쏙옙 占쏙옙占쏙옙 占싹깍옙 占쏙옙占쏙옙占쏙옙
    # 占쏙옙占썩서占쏙옙 占쏙옙占쏙옙占쌔쇽옙占쏙옙 占싫된댐옙.
    if GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN or not m_bHaveAnim:
        GetSceneManager().AddUpdate(self)

def RemoveSceneUpdate(self) -> None:
    # Animation占쏙옙 占쏙옙占신놂옙 ObjectType占쏙옙 MINI_INDOOR_CLOSE 占실댐옙 EPL_OBJECT_TYPE_MINI_INDOOR_OPEN占싱몌옙
    # UpdateList占쏙옙 占쏙옙占쏙옙占싼댐옙. Animation占쏙옙 占쏙옙占쏙옙占쏙옙 占쌍댐옙 Object占쏙옙 SetProperty占쏙옙占쏙옙 Update Flag占쏙옙 占쏙옙占쏙옙 占싹깍옙 占쏙옙占쏙옙占쏙옙
    # 占쏙옙占썩서占쏙옙 占쏙옙占쏙옙占쌔쇽옙占쏙옙 占싫된댐옙.
    if GetObjectType() != EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE and GetObjectType() != EPL_OBJECT_TYPE_MINI_INDOOR_OPEN and not m_bHaveAnim:
        GetSceneManager().RemoveUpdate(self)

# #ifdef dNTL_WORLD_TOOL_MODE

def SaveSwapFile(self, x, y, z) -> None:
    vSectorPos: "RwV3d" = None

    vSectorPos.x = x
    vSectorPos.y = y
    vSectorPos.z = z

    iSectorIdx = GetSceneManager().GetWorld().GetWorldFieldMgr().GetSectorIdx(vSectorPos)
    if iSectorIdx != -1:
        pSector = &GetSceneManager().GetWorld().GetWorldFieldMgr().m_pSectors[iSectorIdx]
        iNumTrigger = 0
        iNumNonTrigger = 0

        iNum = RwInt32(pSector.m_vecNtlPLEntityOrnament.size())
        for i in range(0, iNum):
            pObject = CNtlPLObject(pSector.m_vecNtlPLEntityOrnament.at(i))

            if pObject.GetFlags() & NTL_PLEFLAG_TRIGGER:
                iNumTrigger += 1
            else:
                iNumNonTrigger += 1

        _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
        if _chdir("swap") == -1:
            _mkdir("swap")
            _chdir("swap")

        if _chdir("obj") == -1:
            _mkdir("obj")
            _chdir("obj")

        # trigger file
        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.objt", iSectorIdx)

        pFileTrigger: "FILE" = None
        if fopen_s(pFileTrigger, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
            DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            return

        # nontrigger file
        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.obj", iSectorIdx)

        pFileNonTrigger: "FILE" = None
        if fopen_s(pFileNonTrigger, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
            fclose(pFileTrigger)

            DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            return

        fwrite(iNumTrigger, len(RwInt32), 1, pFileTrigger)
        fwrite(iNumNonTrigger, len(RwInt32), 1, pFileNonTrigger)

        for i in range(0, iNum):
            pObject = CNtlPLObject(pSector.m_vecNtlPLEntityOrnament.at(i))

            uiMinimapLayer = pObject.GetMinimapLayer()
            if pObject.GetFlags() & NTL_PLEFLAG_TRIGGER:
                fwrite(uiMinimapLayer, len(RwUInt32), 1, pFileTrigger)
            else:
                fwrite(uiMinimapLayer, len(RwUInt32), 1, pFileNonTrigger)

        fclose(pFileTrigger)
        fclose(pFileNonTrigger)
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

def LoadSwapFile(self, x, y, z) -> None:
    vSectorPos: "RwV3d" = None

    vSectorPos.x = x
    vSectorPos.y = y
    vSectorPos.z = z

    iSectorIdx = GetSceneManager().GetWorld().GetWorldFieldMgr().GetSectorIdx(vSectorPos)
    if iSectorIdx != -1:
        pSector = &GetSceneManager().GetWorld().GetWorldFieldMgr().m_pSectors[iSectorIdx]

        _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
        _chdir("swap")
        _chdir("obj")

        # trigger file
        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.objt", iSectorIdx)

        pFileTrigger: "FILE" = None
        if fopen_s(pFileTrigger, dGET_WORLD_PARAM().WorldChar64Buf, "rb"):
            DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            return

        # nontrigger file
        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.obj", iSectorIdx)

        pFileNonTrigger: "FILE" = None
        if fopen_s(pFileNonTrigger, dGET_WORLD_PARAM().WorldChar64Buf, "rb"):
            fclose(pFileTrigger)

            DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            return

        iNum: "RwInt32" = None
        iNumTrigger: "RwInt32" = None
        iNumNonTirgger: "RwInt32" = None

        fread(iNumTrigger, len(RwInt32), 1, pFileTrigger)
        fread(iNumNonTirgger, len(RwInt32), 1, pFileNonTrigger)

        iNum = iNumTrigger + iNumNonTirgger
        for i in range(0, iNum):
            pObject = CNtlPLObject(pSector.m_vecNtlPLEntityOrnament.at(i))

            uiMinimapLayer = pObject.GetMinimapLayer()
            if pObject.GetFlags() & NTL_PLEFLAG_TRIGGER:
                fread(uiMinimapLayer, len(RwUInt32), 1, pFileTrigger)
            else:
                fread(uiMinimapLayer, len(RwUInt32), 1, pFileNonTrigger)
            pObject.SetMinimapLayer(uiMinimapLayer)

        fclose(pFileTrigger)
        fclose(pFileNonTrigger)
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

# #endif

def IsCullingTestAllAtomic(self) -> "RwBool":
    if m_uiCurAnimKey != INVALID_DWORD:  # �� Ű���� Ʈ���� �ִϸ��̼��� ����ɶ��� ��ȿ�ϴ�.
        pTypeAnimData = m_pProperty.GetAnimTable().Get(m_uiCurAnimKey)
        if not pTypeAnimData:
            return True

        return pTypeAnimData.IsCullTestAllAtomic()
    else:
        return m_pProperty.IsCullTestAllAtomic()

def LoadFromFile(self, pFile, eActiveWorldType) -> "RwBool":
    if GetObjectTypePtr() and (GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN):
        GetObjectTypePtr().LoadFromFile(pFile)

    # serial id
    uiSID: "RwUInt32" = None
    fread(uiSID, len(RwUInt32), 1, pFile)
    SetSID(uiSID)

    # object id
    if eActiveWorldType == AW_RWWORLD:
        uiObjectID: "RwUInt32" = None
        fread(uiObjectID, len(RwUInt32), 1, pFile)
        SetObjectSerialID(uiObjectID)

    # object name index
    dwNameIdx: "DWORD" = None
    fread(dwNameIdx, len(DWORD), 1, pFile)
    SetObjNameIdx(dwNameIdx)

    # visibility distance
    fVisibilityDistance: "RwReal" = None
    fread(fVisibilityDistance, len(RwReal), 1, pFile)
    SetVisibleCullingDistance(fVisibilityDistance)

    bEnableFlag: "RwBool" = None

    # enable trigger
    fread(bEnableFlag, len(RwBool), 1, pFile)
    if bEnableFlag:
        SetFlags(GetFlags() | NTL_PLEFLAG_TRIGGER)

    # enable selection
    fread(bEnableFlag, len(RwBool), 1, pFile)
    if bEnableFlag:
        SetFlags(GetFlags() | NTL_PLEFLAG_SELECTION)

    # enable alterable; dynamic obj.s.
    fread(bEnableFlag, len(RwBool), 1, pFile)
    if bEnableFlag:
        SetFlags(GetFlags() | NTL_PLEFLAG_ALTERABLE)

    # enable portal
    fread(bEnableFlag, len(RwBool), 1, pFile)
    if bEnableFlag:
        SetFlags(GetFlags() | NTL_PLEFLAG_PORTAL)

    # enable path engine collision
    fread(bEnableFlag, len(RwBool), 1, pFile)
    if bEnableFlag:
        SetFlags(GetFlags() | NTL_PLEFLAG_PECOLLISION)

    # enable shadow prop
    fread(bEnableFlag, len(RwBool), 1, pFile)
    if bEnableFlag:
        SetFlags(GetFlags() | NTL_PLEFLAG_SHADOW_PROP)

    # object PS map
    LoadPSMap(pFile)

    if not GetNtlResourceManager().IsLoadScheduling():
        SetAtomicPSMap()

    # milepost GUID
    fread(bEnableFlag, len(RwBool), 1, pFile)
    if bEnableFlag:
        uiMilePostGUID: "RwUInt32" = None
        fread(uiMilePostGUID, len(RwUInt32), 1, pFile)
        SetMilepostID(uiMilePostGUID)

    # attach lightojbect
    LoadLightObjectAttachData(pFile)

    # Illumination
    if eActiveWorldType == AW_RWWORLD:
        if GetNtlResourceManager().IsLoadScheduling():
            LoadSchedulingLightmapProp(pFile)
        else:
            LoadLightmap(pFile)

    return True

def SaveIntoFile(self, pFile, eActiveWorldType) -> "RwBool":
    if GetObjectTypePtr() and (GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or GetObjectType() == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN):
        GetObjectTypePtr().SaveIntoFile(pFile)

    # serial id
    uiSID = GetSID()
    fwrite(uiSID, len(RwUInt32), 1, pFile)

    # object id
    if eActiveWorldType == AW_RWWORLD:
        uiObjectID = GetObjectSerialID()
        if uiObjectID == 0:
            uiObjectID = dGET_WORLD_PARAM().WorldObjectSerialID
            dGET_WORLD_PARAM += 1().WorldObjectSerialID
        fwrite(uiObjectID, len(RwUInt32), 1, pFile)


    # object name index
    dwNameIdx = GetObjNameIdx()
    fwrite(dwNameIdx, len(DWORD), 1, pFile)

    # visibility distance
    fVisibilityDistance = GetVisibleCullingDistance()
    fwrite(fVisibilityDistance, len(RwReal), 1, pFile)

    bEnableFlag: "RwBool" = None

    # enable trigger
    bEnableFlag = GetFlags() & NTL_PLEFLAG_TRIGGER
    fwrite(bEnableFlag, len(RwBool), 1, pFile)

    # enable selection
    bEnableFlag = GetFlags() & NTL_PLEFLAG_SELECTION
    fwrite(bEnableFlag, len(RwBool), 1, pFile)

    # enable alterable; dynamic obj.s.
    bEnableFlag = GetFlags() & NTL_PLEFLAG_ALTERABLE
    fwrite(bEnableFlag, len(RwBool), 1, pFile)

    # enable portal
    bEnableFlag = GetFlags() & NTL_PLEFLAG_PORTAL
    fwrite(bEnableFlag, len(RwBool), 1, pFile)

    # enable path engine collision
    bEnableFlag = GetFlags() & NTL_PLEFLAG_PECOLLISION
    fwrite(bEnableFlag, len(RwBool), 1, pFile)

    # enable shadow prop
    bEnableFlag = GetFlags() & NTL_PLEFLAG_SHADOW_PROP
    fwrite(bEnableFlag, len(RwBool), 1, pFile)

    # object PS map
    SavePSMap(pFile)

    # milepost GUID
    uiMilePostGUID = GetMilepostID()

    bEnableFlag = (GetProperty().GetObjectType() == E_OBJECT_MILEPOST and uiMilePostGUID)
    fwrite(bEnableFlag, len(RwBool), 1, pFile)
    if bEnableFlag:
        fwrite(uiMilePostGUID, len(RwUInt32), 1, pFile)

    # attach lightojbect
    SaveLightObjectAttachData(pFile)

    # Illumination
    if eActiveWorldType == AW_RWWORLD:
        SaveLightmap(pFile)

    return True

def SkipToFile(self, pFile, eActiveWorldType, uiObjectType) -> "RwInt32":
    if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
        CNtlPLObjectTypeHasProperty.SkipToFile(pFile)

    .fseek(pFile, (len(RwUInt32)), SEEK_CUR)  # trigger obj serial id
    if eActiveWorldType == AW_RWWORLD:
        .fseek(pFile, (len(RwUInt32)), SEEK_CUR)  # object serial id
    .fseek(pFile, (len(DWORD)), SEEK_CUR)  # object name index
    .fseek(pFile, (len(RwReal)), SEEK_CUR)  # visibility distance
    .fseek(pFile, (len(RwBool)), SEEK_CUR)  # enable trigger
    .fseek(pFile, (len(RwBool)), SEEK_CUR)  # enable selection
    .fseek(pFile, (len(RwBool)), SEEK_CUR)  # enable alterable
    .fseek(pFile, (len(RwBool)), SEEK_CUR)  # enable portal
    .fseek(pFile, (len(RwBool)), SEEK_CUR)  # enable p.e. collision
    .fseek(pFile, (len(RwBool)), SEEK_CUR)  # shadow prop

    # PS Map Size
    PSAtomicCnt = 0
    .fread(PSAtomicCnt, len(RwInt32), 1, pFile)

    for j in range(0, PSAtomicCnt):
        # Map name
        .fseek(pFile, len(RwChar) * rwTEXTUREBASENAMELENGTH, SEEK_CUR)

        # Frustum view window extent
        .fseek(pFile, len(RwReal), SEEK_CUR)

        # Light matrices
        .fseek(pFile, len(RwMatrix), SEEK_CUR)

        # Map size
        Size = 0
        .fread(Size, len(RwInt32), 1, pFile)
        .fseek(pFile, len(DWORD) * Size * Size, SEEK_CUR)

    # milepost
    bMilepost: "RwBool" = None
    .fread(bMilepost, len(RwBool), 1, pFile)
    if bMilepost:
        .fseek(pFile, len(RwUInt32), SEEK_CUR)

    # attach light object skip
    SkipLightObjectAttachData(pFile)

    if eActiveWorldType == AW_RWWORLD:
        SkipLightmap(pFile)

    return ftell(pFile)

def SaveIntoFileFromFileMem(self, pFile, pFileMem, eActiveWorldType, uiObjectType) -> "BYTE":
    if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
        pFileMem = CNtlPLObjectTypeHasProperty.SaveIntoFileFromFileMem(pFile, pFileMem)

    # trigger obj serial id
    .fwrite(pFileMem, len(RwUInt32), 1, pFile)
    pFileMem += len(RwUInt32)

    # object serial id
    if eActiveWorldType == AW_RWWORLD:
        .fwrite(pFileMem, len(RwUInt32), 1, pFile)
        pFileMem += len(RwUInt32)

    # trigger obj object name index
    .fwrite(pFileMem, len(DWORD), 1, pFile)
    pFileMem += len(DWORD)

    # visibility distance
    .fwrite(pFileMem, len(RwReal), 1, pFile)
    pFileMem += len(RwReal)

    # enable trigger
    .fwrite(pFileMem, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)

    # enable selection
    .fwrite(pFileMem, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)

    # enable alterable
    .fwrite(pFileMem, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)

    # enable portal
    .fwrite(pFileMem, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)

    # enable path engine collision
    .fwrite(pFileMem, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)

    # enable ShadowProp
    .fwrite(pFileMem, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)

    PSAtomicCnt = 0
    CopyMemory(PSAtomicCnt, pFileMem, len(RwInt32))

    .fwrite(PSAtomicCnt, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)

    for j in range(0, PSAtomicCnt):
        # Map name
        fwrite(pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile)
        pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

        # Frustum view window extent
        fwrite(pFileMem, len(RwReal), 1, pFile)
        pFileMem += len(RwReal)

        # Light matrices
        fwrite(pFileMem, len(RwMatrix), 1, pFile)
        pFileMem += (len(RwMatrix))

        # Map size
        Size = 0
        CopyMemory(Size, pFileMem, len(RwInt32))
        fwrite(Size, len(RwInt32), 1, pFile)
        pFileMem += (len(RwInt32))

        # Map
        fwrite(pFileMem, len(DWORD) * Size * Size, 1, pFile)
        pFileMem += (len(DWORD) * Size * Size)

    # milepost
    EnableFlg: "RwBool" = None
    CopyMemory(EnableFlg, pFileMem, len(RwBool))
    fwrite(EnableFlg, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)
    if EnableFlg:
        fwrite(pFileMem, len(RwUInt32), 1, pFile)
        pFileMem += len(RwUInt32)

    pFileMem = SaveLightObjectAttachDataFromFileMem(pFile, pFileMem)

    if eActiveWorldType == AW_RWWORLD:
        pFileMem = SaveLightmapFromFileMem(pFile, pFileMem)

    return pFileMem

def SaveLightObjectAttachDataFromFileMem(self, pFile, pFileMem) -> "BYTE":
    iLightObjectNum: "RwInt32" = None
    CopyMemory(iLightObjectNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)
    fwrite(iLightObjectNum, len(RwInt32), 1, pFile)

    for j in range(0, iLightObjectNum):
        fwrite(pFileMem, len(RwChar) * MAX_ATTR_BONE_NAME, 1, pFile)
        pFileMem += len(RwChar) * MAX_ATTR_BONE_NAME

        fwrite(pFileMem, len(RpLightType), 1, pFile)
        pFileMem += len(RpLightType)
        fwrite(pFileMem, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)

        fwrite(pFileMem, len(RwV3d), 1, pFile)
        pFileMem += len(RwV3d)

        fwrite(pFileMem, len(RwV3d), 1, pFile)
        pFileMem += len(RwV3d)
        fwrite(pFileMem, len(RwRGBAReal), 1, pFile)
        pFileMem += len(RwRGBAReal)
        fwrite(pFileMem, len(RwReal), 1, pFile)
        pFileMem += len(RwReal)
        fwrite(pFileMem, len(RwReal), 1, pFile)
        pFileMem += len(RwReal)

        fwrite(pFileMem, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)
        fwrite(pFileMem, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)
    return pFileMem

def SaveLightmapFromFileMem(self, pFile, pFileMem) -> "BYTE":
    uiLtMapObjectFlags: "RwUInt32" = None
    CopyMemory(uiLtMapObjectFlags, pFileMem, len(RwUInt32))
    fwrite(uiLtMapObjectFlags, len(RwUInt32), 1, pFile)
    pFileMem += len(RwUInt32)

    uiLtMapMaterialFlags: "RwUInt32" = None
    CopyMemory(uiLtMapMaterialFlags, pFileMem, len(RwUInt32))
    fwrite(uiLtMapMaterialFlags, len(RwUInt32), 1, pFile)
    pFileMem += len(RwUInt32)

    iAtomicCnt: "RwInt32" = None
    CopyMemory(iAtomicCnt, pFileMem, len(RwInt32))
    fwrite(iAtomicCnt, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)

    for j in range(0, iAtomicCnt):
        bLitmapExisted: "RwBool" = None
        CopyMemory(bLitmapExisted, pFileMem, len(RwBool))
        fwrite(bLitmapExisted, len(RwBool), 1, pFile)
        pFileMem += len(RwBool)

        if bLitmapExisted:
            szAtomName = [None] * 64  # was RwChar[64]
            CopyMemory(szAtomName, pFileMem, len(RwChar) * 64)
            fwrite(szAtomName, len(RwChar) * 64, 1, pFile)
            pFileMem += len(RwChar) * 64

            szTexName = [None] * 64  # was RwChar[64]
            CopyMemory(szTexName, pFileMem, len(RwChar) * 64)
            fwrite(szTexName, len(RwChar) * 64, 1, pFile)
            pFileMem += len(RwChar) * 64

            iUVCnt: "RwInt32" = None
            CopyMemory(iUVCnt, pFileMem, len(RwInt32))
            fwrite(iUVCnt, len(RwInt32), 1, pFile)
            pFileMem += len(RwInt32)

            pTexCoords = NTL_NEW RwTexCoords [ iUVCnt ]
            CopyMemory(pTexCoords, pFileMem, len(RwTexCoords) * iUVCnt)
            fwrite(pTexCoords, len(RwTexCoords) * iUVCnt, 1, pFile)
            pFileMem += len(RwTexCoords) * iUVCnt
            NTL_ARRAY_DELETE(pTexCoords)

    return pFileMem

def SkipLightObjectAttachData(self, pFile) -> "RwInt32":
    iLightObjectNum: "RwInt32" = None
    fread(iLightObjectNum, len(RwInt32), 1, pFile)

    for j in range(0, iLightObjectNum):
        fseek(pFile, len(RwChar) * MAX_ATTR_BONE_NAME, SEEK_CUR)

        fseek(pFile, len(RpLightType), SEEK_CUR)
        fseek(pFile, len(RwBool), SEEK_CUR)

        fseek(pFile, len(RwV3d), SEEK_CUR)

        fseek(pFile, len(RwV3d), SEEK_CUR)
        fseek(pFile, len(RwRGBAReal), SEEK_CUR)
        fseek(pFile, len(RwReal), SEEK_CUR)
        fseek(pFile, len(RwReal), SEEK_CUR)

        fseek(pFile, len(RwBool), SEEK_CUR)
        fseek(pFile, len(RwBool), SEEK_CUR)

    return ftell(pFile)

def SkipLightmap(self, pFile) -> "RwInt32":
    .fseek(pFile, len(RwUInt32), SEEK_CUR)  # uiLtMapObjectFlag
    .fseek(pFile, len(RwUInt32), SEEK_CUR)  # uiLtMapMaterialFlags

    iAtomicCnt: "RwInt32" = None
    .fread(iAtomicCnt, len(RwInt32), 1, pFile)

    for j in range(0, iAtomicCnt):
        bLitmapExisted: "RwBool" = None
        .fread(bLitmapExisted, len(RwBool), 1, pFile)

        if bLitmapExisted:
            .fseek(pFile, len(RwChar) * 64, SEEK_CUR)
            .fseek(pFile, len(RwChar) * 64, SEEK_CUR)

            iUVCnt: "RwInt32" = None
            .fread(iUVCnt, len(RwInt32), 1, pFile)
            .fseek(pFile, len(RwTexCoords) * iUVCnt, SEEK_CUR)

    return ftell(pFile)

def SkipToFileMem(self, pFileMem, eActiveWorldType, uiObjectType) -> "BYTE":
    if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
        pFileMem = CNtlPLObjectTypeHasProperty.SkipToFileMem(pFileMem)

    # trigger obj serial id
    pFileMem += len(RwUInt32)

    # object serial id
    if eActiveWorldType == AW_RWWORLD:
        pFileMem += len(RwUInt32)

    # trigger obj object name index
    pFileMem += len(DWORD)

    # visibility distance
    pFileMem += len(RwReal)

    # enable trigger
    pFileMem += len(RwBool)

    # enable selection
    pFileMem += len(RwBool)

    # enable alterable
    pFileMem += len(RwBool)

    # enable portal
    pFileMem += len(RwBool)

    # enable path engine collision
    pFileMem += len(RwBool)

    # enable ShadowProp
    pFileMem += len(RwBool)

    PSAtomicCnt = 0
    CopyMemory(PSAtomicCnt, pFileMem, len(RwInt32))

    pFileMem += len(RwInt32)

    for j in range(0, PSAtomicCnt):
        # Map name
        pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

        # Frustum view window extent
        pFileMem += len(RwReal)

        # Light matrices
        pFileMem += (len(RwMatrix))

        # Map size
        Size = 0
        CopyMemory(Size, pFileMem, len(RwInt32))
        pFileMem += (len(RwInt32))

        # Map
        pFileMem += (len(DWORD) * Size * Size)

    # milepost
    EnableFlg: "RwBool" = None
    CopyMemory(EnableFlg, pFileMem, len(RwBool))
    pFileMem += len(RwBool)
    if EnableFlg:
        pFileMem += len(RwUInt32)

    pFileMem = SkipLightObjectAttachDataToFileMem(pFileMem)

    if eActiveWorldType == AW_RWWORLD:
        pFileMem = SkipLightmapToFileMem(pFileMem)

    return pFileMem

def SkipLightObjectAttachDataToFileMem(self, pFileMem) -> "BYTE":
    iLightObjectNum: "RwInt32" = None
    CopyMemory(iLightObjectNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)

    for j in range(0, iLightObjectNum):
        pFileMem += len(RwChar) * MAX_ATTR_BONE_NAME

        pFileMem += len(RpLightType)
        pFileMem += len(RwBool)

        pFileMem += len(RwV3d)

        pFileMem += len(RwV3d)
        pFileMem += len(RwRGBAReal)
        pFileMem += len(RwReal)
        pFileMem += len(RwReal)

        pFileMem += len(RwBool)
        pFileMem += len(RwBool)
    return pFileMem

def SkipLightmapToFileMem(self, pFileMem) -> "BYTE":
    uiLtMapObjectFlags: "RwUInt32" = None
    CopyMemory(uiLtMapObjectFlags, pFileMem, len(RwUInt32))
    pFileMem += len(RwUInt32)

    uiLtMapMaterialFlags: "RwUInt32" = None
    CopyMemory(uiLtMapMaterialFlags, pFileMem, len(RwUInt32))
    pFileMem += len(RwUInt32)

    iAtomicCnt: "RwInt32" = None
    CopyMemory(iAtomicCnt, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)

    for j in range(0, iAtomicCnt):
        bLitmapExisted: "RwBool" = None
        CopyMemory(bLitmapExisted, pFileMem, len(RwBool))
        pFileMem += len(RwBool)

        if bLitmapExisted:
            szAtomName = [None] * 64  # was RwChar[64]
            CopyMemory(szAtomName, pFileMem, len(RwChar) * 64)
            pFileMem += len(RwChar) * 64

            szTexName = [None] * 64  # was RwChar[64]
            CopyMemory(szTexName, pFileMem, len(RwChar) * 64)
            pFileMem += len(RwChar) * 64

            iUVCnt: "RwInt32" = None
            CopyMemory(iUVCnt, pFileMem, len(RwInt32))
            pFileMem += len(RwInt32)

            pFileMem += len(RwTexCoords) * iUVCnt

    return pFileMem

def SkipToFileMemGetEnabledTrigger(self, pFileMem, eActiveWorldType, uiObjectType, pResult) -> "BYTE":
    if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
        pFileMem = CNtlPLObjectTypeHasProperty.SkipToFileMem(pFileMem)

    # trigger obj serial id
    pFileMem += len(RwUInt32)

    # object serial id
    if eActiveWorldType == AW_RWWORLD:
        pFileMem += len(RwUInt32)

    # trigger obj object name index
    pFileMem += len(DWORD)

    # visibility distance
    pFileMem += len(RwReal)

    # enable trigger
    CopyMemory(pResult, pFileMem, len(RwBool))
    pFileMem += len(RwBool)

    # enable selection
    pFileMem += len(RwBool)

    # enable alterable
    pFileMem += len(RwBool)

    # enable portal
    pFileMem += len(RwBool)

    # enable path engine collision
    pFileMem += len(RwBool)

    # enable ShadowProp
    pFileMem += len(RwBool)

    PSAtomicCnt = 0
    CopyMemory(PSAtomicCnt, pFileMem, len(RwInt32))

    pFileMem += len(RwInt32)

    for j in range(0, PSAtomicCnt):
        # Map name
        pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

        # Frustum view window extent
        pFileMem += len(RwReal)

        # Light matrices
        pFileMem += (len(RwMatrix))

        # Map size
        Size = 0
        CopyMemory(Size, pFileMem, len(RwInt32))
        pFileMem += (len(RwInt32))

        # Map
        pFileMem += (len(DWORD) * Size * Size)

    # milepost
    EnableFlg: "RwBool" = None
    CopyMemory(EnableFlg, pFileMem, len(RwBool))
    pFileMem += len(RwBool)
    if EnableFlg:
        pFileMem += len(RwUInt32)

    pFileMem = SkipLightObjectAttachDataToFileMem(pFileMem)

    if eActiveWorldType == AW_RWWORLD:
        pFileMem = SkipLightmapToFileMem(pFileMem)

    return pFileMem

def SkipToFileMemGetEnabledPEC(self, pFileMem, eActiveWorldType, uiObjectType, pResult) -> "BYTE":
    if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
        pFileMem = CNtlPLObjectTypeHasProperty.SkipToFileMem(pFileMem)

    # trigger obj serial id
    pFileMem += len(RwUInt32)

    # object serial id
    if eActiveWorldType == AW_RWWORLD:
        pFileMem += len(RwUInt32)

    # trigger obj object name index
    pFileMem += len(DWORD)

    # visibility distance
    pFileMem += len(RwReal)

    # enable trigger
    pFileMem += len(RwBool)

    # enable selection
    pFileMem += len(RwBool)

    # enable alterable
    pFileMem += len(RwBool)

    # enable portal
    pFileMem += len(RwBool)

    # enable path engine collision
    CopyMemory(pResult, pFileMem, len(RwBool))
    pFileMem += len(RwBool)

    # enable ShadowProp
    pFileMem += len(RwBool)

    PSAtomicCnt = 0
    CopyMemory(PSAtomicCnt, pFileMem, len(RwInt32))

    pFileMem += len(RwInt32)

    for j in range(0, PSAtomicCnt):
        # Map name
        pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

        # Frustum view window extent
        pFileMem += len(RwReal)

        # Light matrices
        pFileMem += (len(RwMatrix))

        # Map size
        Size = 0
        CopyMemory(Size, pFileMem, len(RwInt32))
        pFileMem += (len(RwInt32))

        # Map
        pFileMem += (len(DWORD) * Size * Size)

    # milepost
    EnableFlg: "RwBool" = None
    CopyMemory(EnableFlg, pFileMem, len(RwBool))
    pFileMem += len(RwBool)
    if EnableFlg:
        pFileMem += len(RwUInt32)

    pFileMem = SkipLightObjectAttachDataToFileMem(pFileMem)

    if eActiveWorldType == AW_RWWORLD:
        pFileMem = SkipLightmapToFileMem(pFileMem)

    return pFileMem

def SaveIntoFileFromFileMemVisibilityDistance(self, pFile, pFileMem, eActiveWorldType, uiObjectType, fVD, fMinVD, fMaxVD) -> "BYTE":
    if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
        pFileMem = CNtlPLObjectTypeHasProperty.SaveIntoFileFromFileMem(pFile, pFileMem)

    # trigger obj serial id
    .fwrite(pFileMem, len(RwUInt32), 1, pFile)
    pFileMem += len(RwUInt32)

    # object serial id
    if eActiveWorldType == AW_RWWORLD:
        .fwrite(pFileMem, len(RwUInt32), 1, pFile)
        pFileMem += len(RwUInt32)

    # trigger obj object name index
    .fwrite(pFileMem, len(DWORD), 1, pFile)
    pFileMem += len(DWORD)

    # visibility distance
    CLAMP(fVD, 70, 600)
    CLAMP(fMinVD, 70, 600)
    CLAMP(fMaxVD, 70, 600)

    fCurVD: "RwReal" = None
    CopyMemory(fCurVD, pFileMem, len(RwReal))
    pFileMem += len(RwReal)
    if fCurVD > fMinVD and fCurVD < fMaxVD:
        .fwrite(fVD, len(RwReal), 1, pFile)
    else:
        .fwrite(fCurVD, len(RwReal), 1, pFile)

    # enable trigger
    .fwrite(pFileMem, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)

    # enable selection
    .fwrite(pFileMem, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)

    # enable alterable
    .fwrite(pFileMem, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)

    # enable portal
    .fwrite(pFileMem, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)

    # enable path engine collision
    .fwrite(pFileMem, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)

    # enable ShadowProp
    .fwrite(pFileMem, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)

    PSAtomicCnt = 0
    CopyMemory(PSAtomicCnt, pFileMem, len(RwInt32))

    .fwrite(PSAtomicCnt, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)

    for j in range(0, PSAtomicCnt):
        # Map name
        fwrite(pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile)
        pFileMem += len(RwChar) * rwTEXTUREBASENAMELENGTH

        # Frustum view window extent
        fwrite(pFileMem, len(RwReal), 1, pFile)
        pFileMem += len(RwReal)

        # Light matrices
        fwrite(pFileMem, len(RwMatrix), 1, pFile)
        pFileMem += (len(RwMatrix))

        # Map size
        Size = 0
        CopyMemory(Size, pFileMem, len(RwInt32))
        fwrite(Size, len(RwInt32), 1, pFile)
        pFileMem += (len(RwInt32))

        # Map
        fwrite(pFileMem, len(DWORD) * Size * Size, 1, pFile)
        pFileMem += (len(DWORD) * Size * Size)

    # milepost
    EnableFlg: "RwBool" = None
    CopyMemory(EnableFlg, pFileMem, len(RwBool))
    fwrite(EnableFlg, len(RwBool), 1, pFile)
    pFileMem += len(RwBool)
    if EnableFlg:
        fwrite(pFileMem, len(RwUInt32), 1, pFile)
        pFileMem += len(RwUInt32)

    pFileMem = SaveLightObjectAttachDataFromFileMem(pFile, pFileMem)

    if eActiveWorldType == AW_RWWORLD:
        pFileMem = SaveLightmapFromFileMem(pFile, pFileMem)

    return pFileMem
#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
