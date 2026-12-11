# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCharacter.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCharacter.cpp` (3264 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from NtlAtomic import *  # noqa: F403 (it is fine)
from NtlTimer import *  # noqa: F403 (it is fine)

from NtlPLEntityFreeList import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLProperty import *  # noqa: F403 (it is fine)
from NtlWorldInterface import *  # noqa: F403 (it is fine)
from NtlPLCharacterParser import *  # noqa: F403 (it is fine)
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlInstanceEffect import *  # noqa: F403 (it is fine)
from NtlPLMaterialExtWrapper import *  # noqa: F403 (it is fine)
from NtlSoundMessage import *  # noqa: F403 (it is fine)
from NtlSoundManager import *  # noqa: F403 (it is fine)
from NtlPLEntityBlend import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)
from NtlPLCharMeshRenderPipe import *  # noqa: F403 (it is fine)
from NtlPLCharMeshRenderPipe00 import *  # noqa: F403 (it is fine)
from NtlPLCharMeshRenderPipe01 import *  # noqa: F403 (it is fine)
from NtlPLCharMeshRenderPipeFarAway import *  # noqa: F403 (it is fine)
from ntlworlddi import *  # noqa: F403 (it is fine)
from NtlProfiler import *  # noqa: F403 (it is fine)
from NtlPLOccluder_Base import *  # noqa: F403 (it is fine)
from NtlPLCullingScheduling import *  # noqa: F403 (it is fine)
from NtlPostEffectCamera import *  # noqa: F403 (it is fine)

from NtlPLCharacter import *  # noqa: F403 (it is fine)
from NtlDynamicShadows import *  # noqa: F403 (it is fine)

RwBool CNtlPLCharacter.m_SkipAnimUpdate = True
RwBool CNtlPLCharacter.m_SkipSimpleMaterial = True
RwBool CNtlPLCharacter.m_SkipAdge = False
RwBool CNtlPLCharacter.m_bDeferHiddenBones = True

def new(size) -> "void* CNtlPLCharacter.operator":
    NTL_FUNCTION("CNtlPLCharacter::operator new")

    NTL_RETURN(CNtlPLEntityFreeList.Alloc(PLENTITY_CHARACTER))

def delete(pObj) -> "void CNtlPLCharacter.operator":
    CNtlPLEntityFreeList.Free(PLENTITY_CHARACTER, pObj)


def __init__(self):
    m_pResourceClump(None),
m_bAnimUpdate(False),
m_bAnimLOD(False),
m_pBaseHierarchy(None),
m_fAnimSpeed(1.),
m_pEquipItem(None),
m_bRunTimeAlpha(False),
m_SkipAnimUpdateTime(0.0),
m_SkipAnimUpdateElapsedTime(0.0),
m_bBoneMatricesStale(False),
m_fBoneMatricesStaleTime(0.0),
m_SimpleMaterial(False),
m_PetrifySkillActivated(False)
    SetLayer(PLENTITY_LAYER_RWWORLD)
    SetClassType(PLENTITY_CHARACTER)
    SetFlags(NTL_PLEFLAG_ATTACH | NTL_PLEFLAG_PICKING)

    m_vCurPos.x = 0.
    m_vCurPos.y = 0.
    m_vCurPos.z = 0.

    m_vScale.x = 1.
    m_vScale.y = 1.
    m_vScale.z = 1.

    m_vAngle.x = 0.
    m_vAngle.y = 0.
    m_vAngle.z = 0.

    m_sSkinColor.red = 255
    m_sSkinColor.green = 255
    m_sSkinColor.blue = 255
    m_sSkinColor.alpha = 255

    m_sHeadColor.red = 255
    m_sHeadColor.green = 255
    m_sHeadColor.blue = 255
    m_sHeadColor.alpha = 255

    m_sColor.red = 255
    m_sColor.green = 255
    m_sColor.blue = 255
    m_sColor.alpha = 255

    m_sAddColor.red = 0
    m_sAddColor.green = 0
    m_sAddColor.blue = 0
    m_sAddColor.alpha = 255

    m_sInkColor.red = 0
    m_sInkColor.green = 0
    m_sInkColor.blue = 0
    m_sInkColor.alpha = 255

    m_fFastMaxExtent = 1.0

    m_vBoneStretchTargetPos = ZeroAxis
    ZeroMemory(m_szBoneStretchAxisBone, len(m_szBoneStretchAxisBone))

    m_vecAtomicList.reserve(10)

    m_ToonEdgeVisibility = True

    m_pSEMTex = None

    # #ifndef dNTL_WORLD_CULLING_NEW  (preprocessor? i barely know her)
    GetNtlPLCullingScheduler().AddCulling(self)
    # #endif

def __del__(self):
    # #ifndef dNTL_WORLD_CULLING_NEW
    GetNtlPLCullingScheduler().RemoveCulling(GetClassType(), self)
    # #endif

    # Safety net: remove from world if Destroy() wasn't called
    RemoveWorld()

    if m_sScheduleResInfo.bPCFlag and (m_sScheduleResInfo.uiRace == RACE_NAMEK or m_sScheduleResInfo.uiRace == RACE_MAJIN):
        NTL_DELETE(m_pTypeBoneData)

def SetProperty(self, pData) -> "RwBool":
    return SetThreadSafeProperty(pData)

#
# Character 占쏙옙占쏙옙占쏙옙 호占쏙옙占쏙옙 占싫댐옙.
# \param pParam Character 占쏙옙占쏙옙占쏙옙 占십울옙占쏙옙(Head, Hair, SkinColor, HairColor占쏙옙占쏙옙 占쌨아억옙 占싼댐옙. Pc, Mob, Npc占쏙옙 占쏙옙占쏙옙 占쏙옙占싻듸옙)
# \return 占쏙옙占쏙옙 占쏙옙占쏙옙
def Create(self, pParam) -> "RwBool":
    NTL_ASSERTE(CNtlPLGlobal.m_pRpWorld)
    if CNtlPLGlobal.m_pRpWorld == None:
        return True

    m_pEquipItem = NTL_NEW CNtlPLEquipItem
    m_pEquipItem.SetOwner(self)

    if pParam:
        pCharParam = pParam
        SetSerialID(pCharParam.uiSerialId)
        m_sScheduleResInfo.bPCFlag = pCharParam.bPcFlag
        m_sScheduleResInfo.uiClass = pCharParam.uiClass
        m_sScheduleResInfo.uiRace = pCharParam.uiRace
        m_sScheduleResInfo.uiGender = pCharParam.uiGender
        m_sScheduleResInfo.uiHeadType = pCharParam.uiHeadType
        m_sScheduleResInfo.uiFaceType = pCharParam.uiFaceType
        m_sScheduleResInfo.uiSkinColorType = pCharParam.uiSkinColorType
        m_sScheduleResInfo.uiHeadColorType = pCharParam.uiHeadColorType
        m_sScheduleResInfo.uiSerialId = pCharParam.uiSerialId
        m_sScheduleResInfo.bNotShadingFlag = pCharParam.bNotShadingFlag
        m_sScheduleResInfo.bIsAdult = pCharParam.bIsAdult

        if GetCharScheduleResInfo().bPCFlag:
            m_pEquipItem.Create( m_sScheduleResInfo.uiClass, m_sScheduleResInfo.uiRace, m_sScheduleResInfo.uiGender, m_sScheduleResInfo.uiHeadType, m_sScheduleResInfo.uiFaceType, m_sScheduleResInfo.uiSkinColorType, m_sScheduleResInfo.uiHeadColorType, m_sScheduleResInfo.bIsAdult)

    # Namek has a skill that increases the bones. If you share Bone's information, other Namekes will also increase their patterns.
    # So Namekian does not share the Bone, but has a separate copy. (by agebreak October 20, 2008)
    if pParam and m_sScheduleResInfo.bPCFlag and (m_sScheduleResInfo.uiRace == RACE_NAMEK or m_sScheduleResInfo.uiRace == RACE_MAJIN):
        m_pTypeBoneData = NTL_NEW STypeBoneData()
        memcpy(m_pTypeBoneData, m_pProperty.GetBoneScaleData(), len(STypeBoneData))
    else:
        m_pTypeBoneData = m_pProperty.GetBoneScaleData()

    if not CreateScheduling(pParam):
        return False

    return True

def CallSchedulingResource(self, pResource) -> None:
    m_pResourceClump = pResource
    NTL_ASSERTE(m_pResourceClump)

    if m_pResourceClump == None:
        return

    CreateThreadSafe()

def CreateThreadSafe(self) -> "RwBool":
    NTL_ASSERTE( m_pResourceClump )

    m_pBaseHierarchy = Helper_GetHierarchyClump(m_pResourceClump.GetClump())
    NTL_ASSERTE(m_pBaseHierarchy)
    if m_pBaseHierarchy == None:
        return False


    # In case of PC, remove all Atomic.
    if GetCharScheduleResInfo().bPCFlag:
        Helper_DestroyAllAtomics(m_vecAtomicList)
        Helper_RemoveClumpAllAtomics(m_pResourceClump.GetClump())

    NTL_ASSERTE(m_pProperty)
    m_InstanceAnimTable.Create(m_pProperty.GetAnimTable())

    if m_sScheduleResInfo.uiAnimKey == NML_IDLE_LOOP:
        m_sScheduleResInfo.bAnimLoop = True

    if not CreateAnim(m_sScheduleResInfo.uiAnimKey, m_sScheduleResInfo.fAnimElapsedTime, m_sScheduleResInfo.bAnimLoop):
        return False

    if GetCharScheduleResInfo().bNotShadingFlag:
        #CreateToonData("smooth_white.png", "texture/toon/");
        CreateToonData("smooth.png", "texture/toon/")
    else:
        CreateToonData("smooth.png", "texture/toon/")

    Helper_SetToonClump(m_pResourceClump.GetClump(), m_ToonData)
    Helper_GetBoneList(m_pResourceClump.GetClump(), m_mapFrame)

    m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].SetCallBack(self, CNtlPLCharacter.CallBackBaseAnim)
    m_nBoneCount = m_pBaseHierarchy.numNodes

    if GetCharScheduleResInfo().bPCFlag:
        RpNtlClumpSetData( m_pResourceClump.GetClump(), self)
    else:
        Helper_SetClumpAllAtomics( m_pResourceClump.GetClump(), m_vecAtomicList)

        for i in range(0, m_vecAtomicList.size()):
            pAtomic = m_vecAtomicList[i].pData

            RpNtlAtomicSetRenderCallBack( pAtomic, RpAtomicGetRenderCallBack(pAtomic) )
            RpAtomicSetRenderCallBack(pAtomic, CNtlPLCharacter.RenderCallBack)

            RpNtlAtomicSetData(pAtomic, self)

        # NPC, MOB, VEHICLE spherical enviroment mapping
        EnvTexName = 0

        for i in range(0, m_vecAtomicList.size()):
            EnvTexName = RpNtlAtomicGetEnvTexName(m_vecAtomicList[i].pData)
            if EnvTexName:
                break

        if EnvTexName:
            szTmp = [0,]
            _itoa_s(EnvTexName, szTmp, 10)

            m_pSEMTex = GetNtlResourceManager().LoadTexture(szTmp, ".\\Texture\\EnvMap\\")

    m_sScheduleResInfo.bLoadComplete = True

    # Set the Link Effect (must be set after loadComplete is set).
    for i in range(0, m_pProperty.m_vLinkEffect.size()):
        pEventLinkEffect = m_pProperty.m_vLinkEffect[i]
        m_LinkEffectInstance.AttachLinkEffect(self, pEventLinkEffect)

    SetAnimUpdate(True)

    SetPosition(m_vCurPos)
    SetAngleY(m_vAngle.y)
    SetScale(m_vScale.x)

    SetColor(m_sColor.red, m_sColor.green, m_sColor.blue)
    SetAlpha(m_sColor.alpha)
    SetWeightAlpha( GetWeightAlpha() )

    SetSerialID( GetCharScheduleResInfo().uiSerialId)
    SetVisible( GetCharScheduleResInfo().bVisible )

    SetBaseAnimation( m_sScheduleResInfo.uiAnimKey, m_sScheduleResInfo.fAnimElapsedTime, m_sScheduleResInfo.bAnimLoop )

    CreateOccluderProxy()

    AddWorld()

    return True

def CreateOccluderProxy(self) -> "RwBool":
    # #ifdef dNTL_WORLD_CULLING_NEW
    return COccluderProxy.CreateOccluderProxy(0.5, m_vecAtomicList.size() + 1)
    # #else
    return COccluderProxy.CreateOccluderProxy(0.5, m_vecAtomicList.size())
    # #endif

def SetThreadSafeProperty(self, pData) -> "RwBool":
    NTL_ASSERTE( pData )
    if pData == None:
        return False

    m_pProperty = pData

    return True

def CreateScheduling(self, pParam) -> "RwBool":
    NTL_ASSERT( pParam != None, RWSTRING( "NULL Param" ) )
    if pParam == None:
        return False

    strClumpFileName = m_pProperty.GetBaseMeshFilePath()
    strClumpFileName += m_pProperty.GetBaseMeshFileName()

    strTexPath = "Texture\\character\\
    "
    strTexPath += "Texture\\item\\"

    CNtlPLResourceManager.GetInstance().LoadSchedulingClump( strClumpFileName.c_str(), strTexPath.c_str(), self )

    return True

def GetMaxExtent(self) -> "RwReal":
    fWidth = GetWidth()
    fHeight = GetHeight()
    fDepth = GetDepth()

    if fWidth > fHeight and fWidth > fDepth:
        return GetWidth()

    if fHeight > fWidth and fHeight > fDepth:
        return GetHeight()

    if fDepth > fHeight and fDepth > fWidth:
        return fDepth

    return fWidth

def GetFastMaxExtent(self) -> "RwReal":
    return m_fFastMaxExtent

def SetSkipAnimUpdate(self, _Skip=True*/) -> None:
    m_SkipAnimUpdate = _Skip

def SetSkipSimpleMaterial(self, _Skip=True*/) -> None:
    m_SkipSimpleMaterial = _Skip

def GetSkipSimpleMaterial(self) -> "RwBool":
    return m_SkipSimpleMaterial

def SetSkipEdge(self, _Skip=False*/) -> None:
    m_SkipAdge = _Skip

def GetSkipEdge(self) -> "RwBool":
    return m_SkipAdge

def Update(self, fElapsed) -> "RwBool":
    if 0. == fElapsed:
        return True

    #
    # static RwBool woody = FALSE;
    # if(dOKEY(DIK_I))
    # {
    # woody = !woody;
    # SetPetrifyMaterial(woody);
    # SetAnimUpdate(!woody);
    # }
    m_fFastMaxExtent = GetMaxExtent()

    bVisible = IsVisible()
    # If you do not see it, do not update it. (Map tool only)
    if not bVisible and CNtlPLGlobal.m_bCharacterUpdateVisible:
        return True

    if GetCharScheduleResInfo().bLoadComplete:
        # DISABLED BY DANEOS. IF WE DONT LOOK AT PLAYER, IT WILL FUCK THE ANIMATION
        # if(!bVisible)
        # {
        # m_SkipAnimUpdateElapsedTime += fElapsed;
        # m_SkipAnimUpdateTime = CNtlTimer::AdjustBestFpsToSec();
        # if(m_SkipAnimUpdateElapsedTime < m_SkipAnimUpdateTime)
        # return TRUE;
        #
        # fElapsed = m_SkipAnimUpdateElapsedTime;
        # }

        if m_pEquipItem:
            m_pEquipItem.Update(fElapsed)

        # get the distance from a camera to me
        vPos = GetPosition()
        pMatrix = RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))

        vDelta: "RwV3d" = None
        RwV3dSubMacro(vDelta, RwMatrixGetPos(pMatrix), vPos)
        fLen = RwV3dLength(vDelta)
        MaxExtent = GetFastMaxExtent()
        CharException = GetFlags() & NTL_PLEFLAG_DUMMY

        # simplify material when the distance is far enough away
        if fLen > 70.0 and MaxExtent < 4.0 and not CharException:
            SetSimpleMaterial(True)
        else:
            SetSimpleMaterial(False)

        # tw: only a character with the anim lod on skips updates. TW never sets it at creation (it
        # stays off), an off screen character skipping a second of animation jumped over its events
        # (the arm pull ended before it started).
        if m_SkipAnimUpdate and m_bAnimLOD:
            # Guard band clip test
            #
            # RwSphere sphere;
            # sphere.center = vPos;
            # sphere.radius = GetFastMaxExtent() * 0.5f;
            # sphere.center.y += (GetHeight() * 0.5f);
            #
            # // Big entities exceptions; dinosaurs
            # RwFrustumTestResult ret = RwCameraFrustumTestSphere(CNtlPLGlobal::m_RwCamera, &sphere);
            if /*ret == rwSPHEREOUTSIDE or */m_uiCullFlags:
                # one second delay 4 invisible chars
                m_SkipAnimUpdateTime = 1.0
            else:
                # 4 meters diameter 4 the big entities
                if MaxExtent > 4.0:
                    # 200 meters 4 distance visibility
                    # 0.1 sec 4 big entities
                    m_SkipAnimUpdateTime = fLen * 0.1 / 200.0
                else:
                    # 0.2 sec 4 the entities smaller than the big ones
                    m_SkipAnimUpdateTime = fLen * 0.2 / 200.0

            # GUI characters exceptions
            if CharException:
                m_SkipAnimUpdateTime = 0.001
        else:
            m_SkipAnimUpdateTime = 0.001

        m_SkipAnimUpdateElapsedTime += fElapsed

        # culled in the last rendered frame: run the animation but leave the bone matrices for later
        bDeferBones = CanDeferBoneMatrices(bVisible, CharException, fElapsed)

        if m_SkipAnimUpdateElapsedTime > m_SkipAnimUpdateTime:
            if m_bAnimUpdate:
                fFinalAnimSpeed = 0.
                if m_pProperty != None:
                    if m_sBaseAnimPlayInfo.m_uiAnimKey == RUN_FRONT:
                        fFinalAnimSpeed = m_fAnimSpeed * m_pProperty.GetInitRunFrontAnimSpeed()
                    elif m_sBaseAnimPlayInfo.m_uiAnimKey == WALK_FRONT:
                        fFinalAnimSpeed = m_fAnimSpeed * m_pProperty.GetInitWalkFrontAnimSpeed()
                    else:
                        fFinalAnimSpeed = m_fAnimSpeed
                else:
                    fFinalAnimSpeed = m_fAnimSpeed

                m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].Update(m_SkipAnimUpdateElapsedTime * fFinalAnimSpeed)
                #m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].Update(fElapsed * fFinalAnimSpeed);
            else:
                fCurTime = m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].GetCurrentAnimTime()
                m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].SetCurrentAnimTime(fCurTime)

            if bDeferBones:
                m_bBoneMatricesStale = True
            else:
                UpdateBoneMatrices()

            #CNtlPLAttach::Update(fElapsed);
            #CNtlPLAttach::Update(m_SkipAnimUpdateElapsedTime);

            m_SkipAnimUpdateElapsedTime = 0
        else:
            if GetCharScheduleResInfo().bPCFlag:
                fCurTime = m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].GetCurrentAnimTime()
                m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].SetCurrentAnimTime(fCurTime)

                if m_pTypeBoneData and m_pTypeBoneData.bBoneScale:
                    UpdatePreBoneScale()

                RpHAnimHierarchyUpdateMatrices(m_pBaseHierarchy)

                if m_pTypeBoneData and m_pTypeBoneData.bBoneScale:
                    UpdatePostBoneScale()
            else:
                RpHAnimHierarchyUpdateMatrices(m_pBaseHierarchy)

        CNtlPLAttach.Update(fElapsed)
        #
        # if(m_pEquipItem)
        # {
        # m_pEquipItem->Update(fElapsed);
        # }
        #
        # // Guard band clip test
        # RwSphere sphere;
        # sphere.center = vPos;
        # sphere.radius = GetFastMaxExtent() * 0.5f;
        # sphere.center.y += (GetHeight() * 0.5f);
        #
        # // Big entities exceptions; dinosaurs
        # RwFrustumTestResult ret = RwCameraFrustumTestSphere(CNtlPLGlobal::m_RwCamera, &sphere);
        #
        # if(m_bAnimUpdate)
        # {
        # float fFinalAnimSpeed = 0.f;
        # if(m_pProperty != NULL)
        # {
        # if(m_sBaseAnimPlayInfo.m_uiAnimKey == RUN_FRONT )
        # fFinalAnimSpeed = m_fAnimSpeed * m_pProperty->GetInitRunFrontAnimSpeed();
        # else if(m_sBaseAnimPlayInfo.m_uiAnimKey == WALK_FRONT )
        # fFinalAnimSpeed = m_fAnimSpeed * m_pProperty->GetInitWalkFrontAnimSpeed();
        # else
        # fFinalAnimSpeed = m_fAnimSpeed;
        # }
        # else
        # fFinalAnimSpeed = m_fAnimSpeed;
        #
        # m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].Update(fElapsed * fFinalAnimSpeed);
        #
        # if( m_pTypeBoneData && m_pTypeBoneData->bBoneScale)
        # UpdatePreBoneScale();
        #
        # RpHAnimHierarchyUpdateMatrices(m_pBaseHierarchy);
        #
        # if( m_pTypeBoneData && m_pTypeBoneData->bBoneScale)
        # UpdatePostBoneScale();
        # }
        # else
        # {
        # RwReal fCurTime = m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].GetCurrentAnimTime();
        # m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].SetCurrentAnimTime(fCurTime);
        #
        # if( m_pTypeBoneData && m_pTypeBoneData->bBoneScale)
        # UpdatePreBoneScale();
        #
        # RpHAnimHierarchyUpdateMatrices(m_pBaseHierarchy);
        #
        # if( m_pTypeBoneData && m_pTypeBoneData->bBoneScale)
        # UpdatePostBoneScale();
        # }
        # CNtlPLAttach::Update(fElapsed);
    else:
        m_sScheduleResInfo.fAnimElapsedTime += fElapsed

    return True

#
# Visula Manager占쏙옙占쏙옙 Render占쏙옙 占쏙옙占쏙옙占쏙옙 호占쏙옙占싹곤옙 占쌩댐옙.
# CallBack 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쌔억옙 占쌀듸옙 占싹댐옙.
# \return 占쏙옙占쏙옙 占쏙옙占쏙옙
def Render(self) -> "RwBool":
    return True

def RenderToTextureAtomic(pAtomic, pData) -> "RpAtomic":
    uiRenderFlags = RpNtlAtomicGetFlag(pAtomic)

    if uiRenderFlags & NTL_ALPHATEST:
        BeginNtlAotmicAlphaTestState()
    if uiRenderFlags & NTL_TWOSIDE:
        BeginNtlAtomicTwoSideState()

    if uiRenderFlags & NTL_ALPHA:
        UpdateAlphaState(True)

    pAtomic.renderCallBack(pAtomic)

    if uiRenderFlags & NTL_ALPHA:
        UpdateAlphaState(False)

    if uiRenderFlags & NTL_TWOSIDE:
        EndNtlAtomicTwoSideState()
    if uiRenderFlags & NTL_ALPHATEST:
        EndNtlAtomicAlphaTestState()

    return pAtomic

#
# Texture에 Rendering을 할 경우 쓰는 함수
# \return 占쏙옙占쏙옙 占쏙옙占쏙옙
def RenderToTexture(self) -> "RwBool":
    if not GetCharScheduleResInfo().bLoadComplete or m_pResourceClump == None:
        return False

    if m_pResourceClump.GetClump():
        RpClumpForAllAtomics(m_pResourceClump.GetClump(), RenderToTextureAtomic, None)

        #RpClumpRender(m_pResourceClump->GetClump());

    if m_pEquipItem:
        m_pEquipItem.RenderToTexture()

    return True

def UpdatePreBoneScale(self) -> None:
    nTotalBone = m_pBaseHierarchy.numNodes

    stack = [None] * MAX_NUM_SCALE_BONE>>1  # was RwUInt32[MAX_NUM_SCALE_BONE>>1]
    nStack = 0
    parentIndex = 0
    currentIndex: "RwUInt32" = None
    bTargetPosApply = False
    uiBone1 = 0
    pMatClavicle = None

    if strlen(m_szBoneStretchAxisBone) > 0:
        uiBone1 = GetBoneIndex(m_szBoneStretchAxisBone)
        bTargetPosApply = RwV3dLength(m_vBoneStretchTargetPos) > 0.0 ? True : False
        pMatClavicle = GetBoneMatrix(m_szBoneStretchAxisBone)

    for currentIndex in range(1, nTotalBone):
        flags: "RwUInt32" = None
        iFrame = (RpHAnimInterpFrame *)
        rtANIMGETINTERPFRAME(m_pBaseHierarchy.currentAnim, currentIndex)

        iFrame.t.x *= m_pTypeBoneData.BoneScale[parentIndex].fLength
        iFrame.t.y *= m_pTypeBoneData.BoneScale[parentIndex].fWidth
        iFrame.t.z *= m_pTypeBoneData.BoneScale[parentIndex].fWidth

        if bTargetPosApply and parentIndex == uiBone1:
            # ��� �����κ��� Ÿ���� ������ ����ؼ� �����Ѵ�.
            # 타占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占시몌옙占쏙옙 占쏙옙占쌔쇽옙占쏙옙. 占쏙옙占쏙옙크 占싫늘몌옙占쏙옙 占쏙옙킬占쏙옙 (by agebreak 08-10-23)
            vBonePos = pMatClavicle.pos
            vBonePos.x = GetPosition().x
            vBonePos.z = GetPosition().z
            vDir = m_vBoneStretchTargetPos - GetPosition()
            vDir.y = 0.0
            RwV3dNormalize(vDir, vDir)

            vTargetDir = m_vBoneStretchTargetPos - vBonePos
            RwV3dNormalize(vTargetDir, vTargetDir)
            fAngle = acos(RwV3dDotProduct(vDir, vTargetDir))

            # 왼쪽, 오른쪽 어깨에 따라서 휘어지는 각도가 다르다.
            if strstr(m_szBoneStretchAxisBone, " L ") > 0:
                fAngle = vBonePos.y <= m_vBoneStretchTargetPos.y ? fAngle : -fAngle
            elif strstr(m_szBoneStretchAxisBone, " R ") > 0:
                fAngle = vBonePos.y <= m_vBoneStretchTargetPos.y ? -fAngle : fAngle
            else:
                fAngle = 0.0


            RwMatrix matRot, matAnim
            RwMatrixSetIdentity(matRot)
            RwMatrixSetIdentity(matAnim)
            RtQuatConvertToMatrix(iFrame.q, matAnim)
            RwMatrixRotate(matRot, ZAxis, NTL_RAD2DEG(fAngle), rwCOMBINEPOSTCONCAT)
            RwMatrixMultiply(matAnim, matRot, matAnim)
            RtQuatConvertFromMatrix(iFrame.q, matAnim)

        flags = m_pBaseHierarchy.pNodeInfo[currentIndex].flags

        if flags & rpHANIMPUSHPARENTMATRIX:
            stack[nStack += 1] = parentIndex

        if flags & rpHANIMPOPPARENTMATRIX:
            parentIndex = stack[nStack -= 1]
            nStack = max(nStack, 0)
        else:
            parentIndex = currentIndex

def UpdatePostBoneScale(self) -> None:
    nTotalBone = m_pBaseHierarchy.numNodes
    uiBone1 = GetBoneIndex("Bip01 L UpperArm")

    matrix: "RwMatrix" = None
    matrix = RpHAnimHierarchyGetMatrixArray(m_pBaseHierarchy)

    for i in range(0, nTotalBone):
        vScale: "RwV3d" = None

        vScale.x = m_pTypeBoneData.BoneScale[i].fLength
        vScale.y = vScale.z = m_pTypeBoneData.BoneScale[i].fWidth
        RwMatrixScale(matrix, vScale, rwCOMBINEPRECONCAT)

        #if(uiBone1 == i)
        #{
        #    RwMatrixRotate(matrix, &XAxis, -45.0f, rwCOMBINEPOSTCONCAT);
        #}

        matrix += 1

#
# Toon Data占쏙옙 占쏙옙占쏙옙占쏙옙 占싼댐옙.
def CreateToonData(self, szTexName, szTexPath) -> None:
    NTL_FUNCTION("CNtlPLCharacter::CreateToonData()")

    m_ToonData.pTexture = CNtlPLResourceManager.GetInstance().LoadTexture(szTexName, szTexPath)
    m_ToonData.pToonInk = RpToonInkCreate()
    #RwTextureSetFilterMode(m_ToonData.pTexture, rwFILTERLINEARMIPLINEAR);

    SetInkThickness(DEFAULT_INK_THICKNESS)
    RpToonInkSetColor(m_ToonData.pToonInk, m_sInkColor)
    RpToonInkSetName(m_ToonData.pToonInk, "silhouette" )

    m_ToonData.pToonPaint = RpToonPaintCreate()
    RpToonPaintSetGradientTexture(m_ToonData.pToonPaint, m_ToonData.pTexture)

    NTL_RETURNVOID()

#
# Animation占쏙옙 占십울옙占쏙옙 占쏙옙占쏙옙占쏙옙 占싼댐옙.
# \param pAnim RtAnimAnimation Data
# \return 占쏙옙占쏙옙 占쏙옙占쏙옙
def CreateAnim(self, uiAnimKey, fStartTime, bLoop) -> "RwBool":
    NTL_ASSERTE(m_pResourceClump != None)

    pInstanceAnimData = m_InstanceAnimTable.Get(uiAnimKey)

    # CHECK IF ANIMATION EXIST
    if pInstanceAnimData == None:
        # LOGGING

        pStrAnimName = CNtlPLCharacterParser.GetInstance().GetPCMatchTable().GetString(uiAnimKey)

        if pStrAnimName == None:
            pStrAnimName = CNtlPLCharacterParser.GetInstance().GetMobMatchTable().GetString(uiAnimKey)

        if pStrAnimName == None:
            pStrAnimName = CNtlPLCharacterParser.GetInstance().GetNPCMatchTable().GetString(uiAnimKey)

        if pStrAnimName != None:
            DBO_WARNING_MESSAGE("Find not animation: " << "ModelName: " << GetName() << " AnimName: " << pStrAnimName.c_str() << " AnimID: " << uiAnimKey )

        if pStrAnimName == None:
            DBO_WARNING_MESSAGE("Find not animation: " << "ModelName: " << GetName() << "AnimID: " << uiAnimKey )

    if (pInstanceAnimData == None) or (pInstanceAnimData.pResource == None):
        return False


    RpHAnimHierarchySetCurrentAnim(m_pBaseHierarchy, pInstanceAnimData.pResource.GetAnimation())

    Helper_SetHierarchyClumpSkin(m_pResourceClump.GetClump(), m_pBaseHierarchy)

    RpHAnimHierarchySetFlags( m_pBaseHierarchy, (RpHAnimHierarchyGetFlags(m_pBaseHierarchy) | rpHANIMHIERARCHYUPDATELTMS | rpHANIMHIERARCHYUPDATEMODELLINGMATRICES))

    RpHAnimHierarchyAttach(m_pBaseHierarchy)
    RpHAnimUpdateHierarchyMatrices(m_pBaseHierarchy)

    if not m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].Create(m_pBaseHierarchy):
        return False

    m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].SetAllAnimation(pInstanceAnimData, fStartTime, bLoop)
    m_sBaseAnimPlayInfo.m_uiAnimKey = uiAnimKey

    return True

def IsExistAnim(self, uiAnimKey) -> "RwBool":
    pTypeAnimData = m_pProperty.GetAnimTable().Get(uiAnimKey)
    if pTypeAnimData == None:
        return False
    return True


#
# Animation Change를 한다. RUN_FRONT, RUN_BACK, ROTATE는 현재 Animation이 있을 경우 변경하지 않는다.
# \param uiAnimKey		AnimationKey
# \param fStartTime	Animation 占쏙옙占쌜시곤옙
# \param bLoop			Loop 占쏙옙占쏙옙
# \return 占쏙옙占쏙옙 占쏙옙占쏙옙
def SetBaseAnimation(self, uiAnimKey, fStartTime, bLoop) -> "RwBool":
    if not GetCharScheduleResInfo().bLoadComplete:
        m_sScheduleResInfo.uiAnimKey = uiAnimKey
        m_sScheduleResInfo.fAnimElapsedTime = 0.
        m_sScheduleResInfo.bAnimLoop = bLoop
        return False

    # if (!(*(int(**)(void))(*(_DWORD *)a1 + 20))() || !(*(int(__thiscall **)(int))(*(_DWORD *)v5 + 24))(v5))
    # return 0;

    # When the animation changes, all LoopEffects are destroyed.
    if m_sBaseAnimPlayInfo.m_uiAnimKey != uiAnimKey:
        ClearLoopEffect()
        ClearLoopSound()

    pInstanceAnimData = m_InstanceAnimTable.Get(uiAnimKey)
    if pInstanceAnimData == None:
        pStrAnimName = CNtlPLCharacterParser.GetInstance().GetPCMatchTable().GetString(uiAnimKey)

        if pStrAnimName == None:
            pStrAnimName = CNtlPLCharacterParser.GetInstance().GetMobMatchTable().GetString(uiAnimKey)

        if pStrAnimName == None:
            pStrAnimName = CNtlPLCharacterParser.GetInstance().GetNPCMatchTable().GetString(uiAnimKey)

        if pStrAnimName != None:
            DBO_WARNING_MESSAGE("Find not animation: " << "ModelName: " << GetName() << " AnimName: " << pStrAnimName.c_str() << " AnimID: " << uiAnimKey)

        if pStrAnimName == None:
            DBO_WARNING_MESSAGE("Find not animation : ModelName("<< GetName() << "), AnimID(" << uiAnimKey <<")")

        pInstanceAnimData = m_InstanceAnimTable.Get(NML_IDLE_LOOP)

    if (pInstanceAnimData == None) or (pInstanceAnimData.pResource == None):
        return False

    # to do
    # if (!**(_DWORD **)((*(int(__thiscall **)(int))(*(_DWORD *)v5 + 24))(v5) + 32))
    # {
    # v18 = *(_DWORD **)(*v8 + 36);
    # v19 = (*(int(__thiscall **)(int))(*(_DWORD *)v5 + 24))(v5);
    # sub_E88530(*(_DWORD *)(v19 + 32), v18);
    # v20 = (int *)(*(int(__thiscall **)(int))(*(_DWORD *)v5 + 24))(v5);
    # sub_E895E0(v20);
    # }

    m_sBaseAnimPlayInfo.m_uiAnimKey = uiAnimKey

    m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].SetAnimation(pInstanceAnimData, fStartTime, bLoop)

    return True

#
# Animation Blend를 하지 않고 Pre, Next 모두 Animation를 바꾼다.
# \param uiAnimKey		AnimationKey
# \param fStartTime	Animation 占쏙옙占쌜시곤옙
# \param bLoop			Loop 占쏙옙占쏙옙
# \return 占쏙옙占쏙옙 占쏙옙占쏙옙
def SetAllAnimation(self, uiAnimKey, fStartTime, bLoop) -> "RwBool":
    # if (!(*(int(**)(void))(*(_DWORD *)a1 + 20))() || !(*(int(__thiscall **)(int))(*(_DWORD *)v5 + 24))(v5))
    # return 0;

    # When the animation changes, all LoopEffects are destroyed.
    if m_sBaseAnimPlayInfo.m_uiAnimKey != uiAnimKey:
        ClearLoopEffect()
        ClearLoopSound()

    pInstanceAnimData = m_InstanceAnimTable.Get(uiAnimKey)
    if pInstanceAnimData == None:
        pStrAnimName = CNtlPLCharacterParser.GetInstance().GetPCMatchTable().GetString(uiAnimKey)

        if pStrAnimName == None:
            pStrAnimName = CNtlPLCharacterParser.GetInstance().GetMobMatchTable().GetString(uiAnimKey)

        if pStrAnimName == None:
            pStrAnimName = CNtlPLCharacterParser.GetInstance().GetNPCMatchTable().GetString(uiAnimKey)

        if pStrAnimName != None:
            DBO_WARNING_MESSAGE("Find not animation: " << "ModelName: " << GetName() << " AnimName: " << pStrAnimName.c_str() << " AnimID: " << uiAnimKey)

        if pStrAnimName == None:
            DBO_WARNING_MESSAGE("Find not animation : ModelName(" << GetName() << "), AnimID(" << uiAnimKey << ")")

        pInstanceAnimData = m_InstanceAnimTable.Get(NML_IDLE_LOOP)

    if (pInstanceAnimData == None) or (pInstanceAnimData.pResource == None):
        return False


    # to do
    # if (!**(_DWORD **)((*(int(__thiscall **)(int))(*(_DWORD *)v5 + 24))(v5) + 32))
    # {
    # v18 = *(_DWORD **)(*v8 + 36);
    # v19 = (*(int(__thiscall **)(int))(*(_DWORD *)v5 + 24))(v5);
    # sub_E88530(*(_DWORD *)(v19 + 32), v18);
    # v20 = (int *)(*(int(__thiscall **)(int))(*(_DWORD *)v5 + 24))(v5);
    # sub_E895E0(v20);
    # }

    m_sBaseAnimPlayInfo.m_uiAnimKey = uiAnimKey
    m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].SetAllAnimation(pInstanceAnimData, fStartTime, bLoop)

    return True

def SetBlend(self, eBlendType, fBlendAlpha, fBlendInterval) -> "RwBool":
    NTL_FUNCTION("CNtlPLCharacter::SetBlend()")

    m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].SetBlend(eBlendType, fBlendAlpha, fBlendInterval)

    NTL_RETURN(True)

#
# Animation占쏙옙占쏙옙占쏙옙 AnimHit
# \return SAnimHitParam
def GetBaseAnimPlayInfo(self) -> "SAnimPlayInfo":
    NTL_FUNCTION("CNtlPLCharacter::GetBaseAnimPlayInfo()")

    if not GetCharScheduleResInfo().bLoadComplete:
        return None

    m_sBaseAnimPlayInfo.vecAnimHit.clear()

    pInstanceAnimData = m_InstanceAnimTable.Get(m_sBaseAnimPlayInfo.m_uiAnimKey)
    if not pInstanceAnimData:
        return None

    uiCount = pInstanceAnimData.pTypeAnimData.vecAnimEvent.size()

    for i in range(0, uiCount):
        if pInstanceAnimData.pTypeAnimData.vecAnimEvent[i].eEventID == EVENT_ANIM_HIT:
            m_sBaseAnimPlayInfo.vecAnimHit.push_back( pInstanceAnimData.pTypeAnimData.vecAnimEvent[i] )

    NTL_RETURN(m_sBaseAnimPlayInfo)

def GetDurationAnimTime(self, uiAnimKey) -> "RwReal":
    if not GetCharScheduleResInfo().bLoadComplete:
        return 0.

    pInstanceAnimData = m_InstanceAnimTable.Get(uiAnimKey)
    if not pInstanceAnimData:
        return 0.

    NTL_ASSERTE(pInstanceAnimData.pResource)

    return pInstanceAnimData.pResource.GetAnimation().duration

def GetWidth(self) -> "RwReal":
    pbbBoxAnim = m_pProperty.GetAnimBBox()
    fWidth = pbbBoxAnim.sup.x - pbbBoxAnim.inf.x

    fWidth *= m_vScale.x
    return fWidth

def GetHeight(self) -> "RwReal":
    pbbBoxAnim = m_pProperty.GetAnimBBox()
    fHeight = pbbBoxAnim.sup.y - pbbBoxAnim.inf.y

    fHeight *= m_vScale.y
    return fHeight

def GetDepth(self) -> "RwReal":
    pbbBoxAnim = m_pProperty.GetAnimBBox()
    fDepth = pbbBoxAnim.sup.z - pbbBoxAnim.inf.z

    fDepth *= m_vScale.z
    return fDepth

def Destroy(self) -> None:
    RemoveWorld()
    for each(SPLAttachAttr* pPLAttachAttr in m_listAttachAttr)
        if not pPLAttachAttr.pPLEntity:
            continue

        if strcmp(pPLAttachAttr.pPLEntity.GetName(), EFFECT_NAME_TRACE) == 0:
            pPLAttachAttr.pPLEntity.SetAttachParent(None)
            GetSceneManager().DeleteEntity(pPLAttachAttr.pPLEntity)
            pPLAttachAttr.pPLEntity = None

    if m_pEquipItem:
        m_pEquipItem.Destroy()
        NTL_DELETE(m_pEquipItem)
        m_pEquipItem = None

    ClearLoopEffect()
    ClearLoopSound()

    if m_ToonData.pToonPaint:
        RpToonPaintDestroy(m_ToonData.pToonPaint)
    if m_ToonData.pToonInk:
        RpToonInkDestroy(m_ToonData.pToonInk)
    if m_ToonData.pTexture:
        CNtlPLResourceManager.GetInstance().UnLoadTexture(m_ToonData.pTexture)

    if m_pBaseHierarchy != None:
        RpHAnimHierarchyDestroy(m_pBaseHierarchy)

    CNtlPLResourceManager.GetInstance().UnLoadScheduling(self, m_pResourceClump )
    m_pResourceClump = None

    m_mapFrame.clear()
    m_InstanceAnimTable.Destroy()
    m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].Destroy()
    m_AnimLayer[CHARACTER_ANIM_LAYER_UPPER].Destroy()
    Helper_DestroyAllAtomics(m_vecAtomicList)

    DestroyOccluderProxy()


def AddWorld(self) -> None:
    if m_pResourceClump == None or CNtlPLGlobal.m_pRpWorld == None:
        return

    if RpClumpGetWorld( m_pResourceClump.GetClump() ) == None:
        RpWorldAddClump(CNtlPLGlobal.m_pRpWorld, m_pResourceClump.GetClump())

def RemoveWorld(self) -> None:
    if m_pResourceClump == None or CNtlPLGlobal.m_pRpWorld == None:
        return

    if RpClumpGetWorld( m_pResourceClump.GetClump() ) != None:
        RpWorldRemoveClump(CNtlPLGlobal.m_pRpWorld, m_pResourceClump.GetClump())

def IsExistWorld(self) -> "RwBool":
    if m_pResourceClump == None:
        return False

    if RpClumpGetWorld( m_pResourceClump.GetClump() ) != None:
        return True

    return False

def GetClump(self) -> "RpClump":
    if m_pResourceClump == None:
        return None

    return m_pResourceClump.GetClump()

def GetBaseHierarchy(self) -> "RpHAnimHierarchy":
    return m_pBaseHierarchy


def GetAtomic(self, strName) -> "RpAtomic":
    strAtomicName: "str" = None
    for each(SEntityAtomicData* pAtomicData in m_vecAtomicList)
        strAtomicName = Helper_AtomicName(pAtomicData.pData)
        if strName == strAtomicName:
            return pAtomicData.pData

    return None

#
# pPos占쏙옙치占쏙옙 Character占쏙옙 占쏙옙치 占쏙옙킨占쏙옙.
# \param pPos World占쏙옙占쏙옙占쏙옙 占쏙옙치
def SetPosition(self, pPos) -> None:
    memcpy(m_vCurPos, pPos, len(RwV3d))

    if not GetCharScheduleResInfo().bLoadComplete:
        return

    NTL_ASSERTE(m_pResourceClump)
    if m_pResourceClump == None:
        return

    pFrame: "RwFrame" = None
    pFrame = RpClumpGetFrame(m_pResourceClump.GetClump())

    RwFrameRotate(pFrame, CNtlPLGlobal.m_vXAxisV3, m_vAngle.x,rwCOMBINEREPLACE)
    RwFrameRotate(pFrame, CNtlPLGlobal.m_vYAxisV3, m_vAngle.y,rwCOMBINEPOSTCONCAT)
    if m_pTypeBoneData:
        if m_pTypeBoneData.bBaseScale:
            RwFrameScale(pFrame, m_pTypeBoneData.vBaseScale, rwCOMBINEPOSTCONCAT)

        RwFrameScale(pFrame, m_vScale, rwCOMBINEPOSTCONCAT)

        if m_pTypeBoneData.bBoneScale:
            RwFrameTranslate(pFrame, m_pTypeBoneData.vPosOffset, rwCOMBINEPOSTCONCAT)

    RwFrameTranslate(pFrame, m_vCurPos, rwCOMBINEPOSTCONCAT)

    RwFrameUpdateObjects( pFrame )

    # Update cloned atomics' world bounding spheres (their frames are separate from the clump hierarchy)
    for i in range(0, RwInt32( m_vecAtomicList.size() )):
        pAtomic = RpAtomic( m_vecAtomicList.at( i ).pData )
        if pAtomic:
            pLocalSphere = RpAtomicGetBoundingSphere( pAtomic )
            if pLocalSphere:
                # sphere is rotation-invariant: just entity pos + local offset
                pAtomic.worldBoundingSphere.center.x = m_vCurPos.x + pLocalSphere.center.x
                pAtomic.worldBoundingSphere.center.y = m_vCurPos.y + pLocalSphere.center.y
                pAtomic.worldBoundingSphere.center.z = m_vCurPos.z + pLocalSphere.center.z
                pAtomic.worldBoundingSphere.radius = pLocalSphere.radius

    # Sound占쏙옙 占쏙옙치占쏙옙 占쏙옙占쏙옙占싼댐옙.
    it = m_listLoopSound.begin()
    while True:  # was: for(; it != m_listLoopSound.end(); ++it)  TODO(snake): figure out what this loop does
        hSound = *it
        GetSoundManager().SetSoundPosition(hSound, m_vCurPos.x, m_vCurPos.y, m_vCurPos.z)

    # Position�� ������ �� ��쿡 ��ġ�� ������ ���� �ʴ´�.(�̰� Test�� �� �غ��� �� �� �ϴ� by HoDong)
    #CNtlPLAttach::Update(0.f);


#
# Base Scale占쏙옙 占쏙옙占쏙옙占쏙옙 占싼댐옙.
# \param fScale Default占쏙옙占쏙옙 1.f 占싱댐옙.
def SetScale(self, fScale) -> None:
    m_vScale.x = fScale
    m_vScale.y = fScale
    m_vScale.z = fScale

    if not GetCharScheduleResInfo().bLoadComplete:
        return

    NTL_ASSERTE(m_pResourceClump)
    if m_pResourceClump == None:
        return

    pFrame: "RwFrame" = None
    pFrame = RpClumpGetFrame(m_pResourceClump.GetClump())

    RwFrameRotate(pFrame, CNtlPLGlobal.m_vXAxisV3, m_vAngle.x,rwCOMBINEREPLACE)
    RwFrameRotate(pFrame, CNtlPLGlobal.m_vYAxisV3, m_vAngle.y,rwCOMBINEPOSTCONCAT)
    if m_pTypeBoneData:
        if m_pTypeBoneData.bBaseScale:
            RwFrameScale(pFrame, m_pTypeBoneData.vBaseScale, rwCOMBINEPOSTCONCAT)

        RwFrameScale(pFrame, m_vScale, rwCOMBINEPOSTCONCAT)

        if m_pTypeBoneData.bBoneScale:
            RwFrameTranslate(pFrame, m_pTypeBoneData.vPosOffset, rwCOMBINEPOSTCONCAT)
    RwFrameTranslate(pFrame, m_vCurPos, rwCOMBINEPOSTCONCAT)

def GetScale(self) -> "RwReal":
    return m_vScale.x


#
# Base Scale占쏙옙 占쏙옙占쏙옙占쏙옙 占싼댐옙.
# \param fScale Default占쏙옙占쏙옙 1.f 占싱댐옙.
def SetBaseScale(self, fBaseScale) -> None:
    if m_pTypeBoneData:
        m_pTypeBoneData.vBaseScale.x = fBaseScale
        m_pTypeBoneData.vBaseScale.y = fBaseScale
        m_pTypeBoneData.vBaseScale.z = fBaseScale

    if not GetCharScheduleResInfo().bLoadComplete:
        return

    NTL_ASSERTE(m_pResourceClump)
    if m_pResourceClump == None:
        return

    pFrame: "RwFrame" = None
    pFrame = RpClumpGetFrame(m_pResourceClump.GetClump())

    RwFrameRotate(pFrame, CNtlPLGlobal.m_vXAxisV3, m_vAngle.x,rwCOMBINEREPLACE)
    RwFrameRotate(pFrame, CNtlPLGlobal.m_vYAxisV3, m_vAngle.y,rwCOMBINEPOSTCONCAT)
    if m_pTypeBoneData:
        if m_pTypeBoneData.bBaseScale:
            RwFrameScale(pFrame, m_pTypeBoneData.vBaseScale, rwCOMBINEPOSTCONCAT)

        RwFrameScale(pFrame, m_vScale, rwCOMBINEPOSTCONCAT)

        if m_pTypeBoneData.bBoneScale:
            RwFrameTranslate(pFrame, m_pTypeBoneData.vPosOffset, rwCOMBINEPOSTCONCAT)
    RwFrameTranslate(pFrame, m_vCurPos, rwCOMBINEPOSTCONCAT)

#
# 占쏙옙占쏙옙占쏙옙티占쏙옙 占쏙옙占쏙옙占쏙옙 BaseScale占쏙옙 占쏙옙환占싼댐옙.
def GetBaseScale(self) -> "RwReal":
    if m_pTypeBoneData:
        return m_pTypeBoneData.vBaseScale.x
    else:
        return 1.0

#
# 발이 땅에서 떨어질 경우 위치값이다.
# \param pPos 占싱듸옙占쏙옙킬 占쏙옙치占싱댐옙.
def SetPosOffset(self, pPos) -> None:
    NTL_ASSERTE(pPos)
    NTL_ASSERTE(m_pTypeBoneData)

    m_pTypeBoneData.vPosOffset.x = pPos.x
    m_pTypeBoneData.vPosOffset.y = pPos.y
    m_pTypeBoneData.vPosOffset.z = pPos.z

    pFrame: "RwFrame" = None
    pFrame = RpClumpGetFrame(m_pResourceClump.GetClump())

    RwFrameRotate(pFrame, CNtlPLGlobal.m_vXAxisV3, m_vAngle.x,rwCOMBINEREPLACE)
    RwFrameRotate(pFrame, CNtlPLGlobal.m_vYAxisV3, m_vAngle.y,rwCOMBINEPOSTCONCAT)
    if m_pTypeBoneData:
        if m_pTypeBoneData.bBaseScale:
            RwFrameScale(pFrame, m_pTypeBoneData.vBaseScale, rwCOMBINEPOSTCONCAT)

        RwFrameScale(pFrame, m_vScale, rwCOMBINEPOSTCONCAT)

        if m_pTypeBoneData.bBoneScale:
            RwFrameTranslate(pFrame, m_pTypeBoneData.vPosOffset, rwCOMBINEPOSTCONCAT)

    RwFrameTranslate(pFrame, m_vCurPos, rwCOMBINEPOSTCONCAT)

    test = 0

#
# Character占쏙옙 회占쏙옙
# \param fAngleY 회占쏙옙占쏙옙
def SetAngleY(self, fAngleY) -> None:
    m_vAngle.y = fAngleY

    if not GetCharScheduleResInfo().bLoadComplete:
        return

    NTL_ASSERTE(m_pResourceClump)
    if m_pResourceClump == None:
        return

    pFrame: "RwFrame" = None
    pFrame = RpClumpGetFrame(m_pResourceClump.GetClump())
    RwFrameRotate(pFrame, CNtlPLGlobal.m_vXAxisV3, m_vAngle.x,rwCOMBINEREPLACE)
    RwFrameRotate(pFrame, CNtlPLGlobal.m_vYAxisV3, m_vAngle.y,rwCOMBINEPOSTCONCAT)

    if m_pTypeBoneData:
        if m_pTypeBoneData.bBaseScale:
            RwFrameScale(pFrame, m_pTypeBoneData.vBaseScale, rwCOMBINEPOSTCONCAT)

        RwFrameScale(pFrame, m_vScale, rwCOMBINEPOSTCONCAT)

        if m_pTypeBoneData.bBoneScale:
            RwFrameTranslate(pFrame, m_pTypeBoneData.vPosOffset, rwCOMBINEPOSTCONCAT)

    RwFrameTranslate(pFrame, m_vCurPos, rwCOMBINEPOSTCONCAT)

def SetAngleX(self, fAngleX) -> None:
    m_vAngle.x = fAngleX
    if not GetCharScheduleResInfo().bLoadComplete:
        return

    NTL_ASSERTE(m_pResourceClump)
    if m_pResourceClump == None:
        return

    pFrame: "RwFrame" = None
    pFrame = RpClumpGetFrame(m_pResourceClump.GetClump())
    RwFrameRotate(pFrame, CNtlPLGlobal.m_vXAxisV3, m_vAngle.x,rwCOMBINEREPLACE)
    RwFrameRotate(pFrame, CNtlPLGlobal.m_vYAxisV3, m_vAngle.y,rwCOMBINEPOSTCONCAT)


    if m_pTypeBoneData:
        if m_pTypeBoneData.bBaseScale:
            RwFrameScale(pFrame, m_pTypeBoneData.vBaseScale, rwCOMBINEPOSTCONCAT)

        RwFrameScale(pFrame, m_vScale, rwCOMBINEPOSTCONCAT)

        if m_pTypeBoneData.bBoneScale:
            RwFrameTranslate(pFrame, m_pTypeBoneData.vPosOffset, rwCOMBINEPOSTCONCAT)

    RwFrameTranslate(pFrame, m_vCurPos, rwCOMBINEPOSTCONCAT)

#
# 占쏙옙占쏙옙 Angle占쏙옙占쏙옙 fAngleDeltaY占쏙옙 占쏙옙큼占쏙옙 占쏙옙占싼댐옙.
# \param fAngleDeltaY Delta 회占쏙옙占쏙옙
def SetAngleDelta(self, fAngleDeltaY) -> None:
    m_vAngle.y = m_vAngle.y + fAngleDeltaY
    if not GetCharScheduleResInfo().bLoadComplete:
        return
    SetAngleY(m_vAngle.y)

#
# 특정 Bone의 Matrix 값을 얻는다.
# \param pBoneName Bone占쏙옙 占싱몌옙
def GetBoneMatrix(self, pBoneName) -> "RwMatrix":
    if not GetCharScheduleResInfo().bLoadComplete:
        return None

    pFrame = GetBoneByName(pBoneName)
    if pFrame != None:
        return RwFrameGetLTM(pFrame)  # tw: synced, the bones may have moved since the last render

    return None

def GetBoneByName(self, pBoneName) -> "RwFrame":
    if not GetCharScheduleResInfo().bLoadComplete:
        return None

    if m_mapFrame.find( pBoneName ) == m_mapFrame.end():
        return None

    # an off screen character may have deferred its bones: bring them up to date before they are read
    if m_bBoneMatricesStale:
        UpdateBoneMatrices()

    pFrame = m_mapFrame[pBoneName]

    if pFrame != None:
        return pFrame

    return None

def GetBoneIndex(self, pBoneName) -> "RwUInt32":
    strBoneName = pBoneName
    strMapBoneName: "str" = None
    for i in range(0, m_nBoneCount):
        strMapBoneName = GetBoneName(i)
        if strMapBoneName == strBoneName:
            return i

    return 0

def GetPosition(self) -> "RwV3d":
    if not GetCharScheduleResInfo().bLoadComplete:
        return m_vCurPos

    pFrame = RpClumpGetFrame(m_pResourceClump.GetClump())
    NTL_ASSERTE(pFrame)
    return pFrame.modelling.pos

def SetDirection(self, pDir) -> None:
    if not GetCharScheduleResInfo().bLoadComplete:
        return

    RwReal fAxisAngleX, fAxisAngleY
    CNtlMath.LineToAngleXY(pDir, fAxisAngleX, fAxisAngleY)

    m_vAngle.x = fAxisAngleX + m_vAngle.x
    m_vAngle.y = fAxisAngleY + m_vAngle.y

    SetAngleX(m_vAngle.x)
    SetAngleY(m_vAngle.y)

def GetDirection(self) -> "RwV3d":
    if not GetCharScheduleResInfo().bLoadComplete:
        return m_vCurPos

    pFrame = RpClumpGetFrame(m_pResourceClump.GetClump())
    NTL_ASSERTE(pFrame)
    return pFrame.modelling.at

def GetRight(self) -> "RwV3d":
    if not GetCharScheduleResInfo().bLoadComplete:
        return m_vCurPos

    pFrame = RpClumpGetFrame(m_pResourceClump.GetClump())
    NTL_ASSERTE(pFrame)
    return pFrame.modelling.right

def GetUp(self) -> "RwV3d":
    if not GetCharScheduleResInfo().bLoadComplete:
        return YAxis

    pFrame = RpClumpGetFrame(m_pResourceClump.GetClump())
    NTL_ASSERTE(pFrame)
    return pFrame.modelling.up

def GetFrame(self) -> "RwFrame":

    #NTL_ASSERTE(m_pResourceClump);
    if m_pResourceClump == None:
        return None

    return RpClumpGetFrame(m_pResourceClump.GetClump())

def GetMatrix(self) -> "RwMatrix":
    pFrame = GetFrame()

    if pFrame == None:
        return CNtlPLEntity.GetMatrix()

    return *RwFrameGetMatrix(pFrame)

def SetMatrix(self, matWorld) -> None:
    pFrame = GetFrame()
    if not pFrame:
        return

    pMatChar = RwFrameGetMatrix(pFrame)
    if not pMatChar:
        return

    RwMatrixCopy(pMatChar, matWorld)
    pMatChar.pos = ZeroAxis

    # Base Scale을 적용해줘야만 한다.
    RwFrameScale(pFrame, m_pTypeBoneData.vBaseScale, rwCOMBINEPOSTCONCAT)
    RwFrameTranslate(pFrame, RwMatrixGetPos(matWorld), rwCOMBINEPOSTCONCAT)

    RwFrameUpdateObjects(pFrame)

    # Update cloned atomics' world bounding spheres (same as SetPosition)
    for i in range(0, RwInt32( m_vecAtomicList.size() )):
        pAtomic = RpAtomic( m_vecAtomicList.at( i ).pData )
        if pAtomic:
            pLocalSphere = RpAtomicGetBoundingSphere( pAtomic )
            if pLocalSphere:
                pLtm = RwFrameGetLTM( RpAtomicGetFrame( pAtomic ) )
                if pLtm:
                    pAtomic.worldBoundingSphere.center.x =
                    pLocalSphere.center.x * pLtm.right.x +
                    pLocalSphere.center.y * pLtm.up.x +
                    pLocalSphere.center.z * pLtm.at.x +
                    m_vCurPos.x
                    pAtomic.worldBoundingSphere.center.y =
                    pLocalSphere.center.x * pLtm.right.y +
                    pLocalSphere.center.y * pLtm.up.y +
                    pLocalSphere.center.z * pLtm.at.y +
                    m_vCurPos.y
                    pAtomic.worldBoundingSphere.center.z =
                    pLocalSphere.center.x * pLtm.right.z +
                    pLocalSphere.center.y * pLtm.up.z +
                    pLocalSphere.center.z * pLtm.at.z +
                    m_vCurPos.z

                    fMaxScaleSq = 0
                    fLenSq = pLtm.right.x * pLtm.right.x + pLtm.right.y * pLtm.right.y + pLtm.right.z * pLtm.right.z
                    if fLenSq > fMaxScaleSq:
                        fMaxScaleSq = fLenSq
                    fLenSq = pLtm.up.x * pLtm.up.x + pLtm.up.y * pLtm.up.y + pLtm.up.z * pLtm.up.z
                    if fLenSq > fMaxScaleSq:
                        fMaxScaleSq = fLenSq
                    fLenSq = pLtm.at.x * pLtm.at.x + pLtm.at.y * pLtm.at.y + pLtm.at.z * pLtm.at.z
                    if fLenSq > fMaxScaleSq:
                        fMaxScaleSq = fLenSq
                    pAtomic.worldBoundingSphere.radius = pLocalSphere.radius * sqrtf( fMaxScaleSq )


def SetAnimSpeed(self, fSpeed) -> None:
    m_fAnimSpeed = fSpeed

def GetAnimSpeed(self) -> "RwReal":
    return m_fAnimSpeed

def SetAnimUpdate(self, bAnimUpdate) -> None:
    m_bAnimUpdate = bAnimUpdate


def GetAnimUpdate(self) -> "RwBool":
    return m_bAnimUpdate

def GetBaseCurrentAnimTime(self) -> "RwReal":
    return m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].GetCurrentAnimTime()

def GetBaseDurationAnimTime(self) -> "RwReal":
    return m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].GetDurationAnimTime()


def SetBaseCurrentAnimTime(self, fCurrTime) -> None:
    m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].SetCurrentAnimTime(fCurrTime)

def GetBaseCurrentAnimEnd(self) -> "RwBool":
    return m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].GetCurrentAnimEnd()

def SetChangeEquipCItem(self, _pItem, _bAttach, _CBitSet) -> "RwBool":
    if m_pEquipItem:
        m_pEquipItem.AddCItem(_pItem, _bAttach, _CBitSet)

        # Cz : Character Atomic List
        # 		DestroyOccluderProxy();
        #
        # 		if(m_pResourceClump)
        # 		{
        # 			Helper_DestroyAllAtomics(&m_vecAtomicList);
        # 			Helper_SetClumpAllAtomics(m_pResourceClump->GetClump(), &m_vecAtomicList);
        # 		}
        # 		CreateOccluderProxy();

        return True

    return False

def SetRemoveEquipCItem(self, _pItem, _CBitSet) -> "RwBool":
    if m_pEquipItem:
        m_pEquipItem.RemoveCItem(_pItem, _CBitSet)

        # Cz : Character Atomic List
        # 		DestroyOccluderProxy();
        # 		if(m_pResourceClump)
        # 		{
        # 			Helper_DestroyAllAtomics( &m_vecAtomicList );
        # 			Helper_SetClumpAllAtomics( m_pResourceClump->GetClump(), &m_vecAtomicList);
        # 		}
        # 		CreateOccluderProxy();

        return True

    return False

def SetChangeEquipItem(self, pItem, bAttach, _CBitSet=dCOSTUME_BITSET_INVALID*/) -> "RwBool":
    if _CBitSet != dCOSTUME_BITSET_INVALID:
        SetChangeEquipCItem(pItem, bAttach, _CBitSet)

        return True

    if m_pEquipItem != None:
        m_pEquipItem.AddItem(pItem, bAttach)

        # Cz : Character Atomic List
        # 		DestroyOccluderProxy();
        # 		if(m_pResourceClump)
        # 		{
        # 			Helper_DestroyAllAtomics( &m_vecAtomicList );
        # 			Helper_SetClumpAllAtomics( m_pResourceClump->GetClump(), &m_vecAtomicList);
        # 		}
        # 		CreateOccluderProxy();

        return True

    return False

def SetRemoveEquipItem(self, pItem, _CBitSet=dCOSTUME_BITSET_INVALID*/) -> "RwBool":
    if _CBitSet != dCOSTUME_BITSET_INVALID:
        SetRemoveEquipCItem(pItem, _CBitSet)

        return True

    if m_pEquipItem != None:
        m_pEquipItem.RemoveItem(pItem)

        # Cz : Character Atomic List
        # 		DestroyOccluderProxy();
        # 		if(m_pResourceClump)
        # 		{
        # 			Helper_DestroyAllAtomics( &m_vecAtomicList );
        # 			Helper_SetClumpAllAtomics( m_pResourceClump->GetClump(), &m_vecAtomicList);
        # 		}
        # 		CreateOccluderProxy();

        return True

    return False

def UpdateCharacterAtomicList(self) -> None:
    DestroyOccluderProxy()
    if m_pResourceClump:
        Helper_DestroyAllAtomics( m_vecAtomicList )
        Helper_SetClumpAllAtomics( m_pResourceClump.GetClump(), m_vecAtomicList)
    CreateOccluderProxy()

def SetToonEdgeVisibility4CurEquipItem(self, _Visibility) -> "VOID":
    if m_pEquipItem:
        m_pEquipItem.SetToonEdgeVisibility4CurEquipItem(_Visibility)

#
# CallBack function that is called when character is rendered
# Equip Item also calls this function.
# \ param pAtomic:
class Anonymous:  # namespace (namespaces are just classes if you squint)
    # Dynamic sun shadows: while the world pass asks for it, characters and their equipment write
    # stencil 1 so the screen-space shadow pass leaves them out (no self-shadow stripes on the toon
    # shading). Inactive (one bool read) unless the dynamic shadows are on and running.
    @dataclass  # was a struct
    class SShadowStencilScope:
        self.m_bOn: "bool" = None
        def __init__(self, NtlDynamicShadowsCharacterStencil):
            if not m_bOn:
                return
            RwRenderStateSet(rwRENDERSTATESTENCILENABLE, True)
            RwRenderStateSet(rwRENDERSTATESTENCILFUNCTION, rwSTENCILFUNCTIONALWAYS)
            RwRenderStateSet(rwRENDERSTATESTENCILFUNCTIONREF, (void*)1)
            RwRenderStateSet(rwRENDERSTATESTENCILFUNCTIONMASK, (void*)0xFF)
            RwRenderStateSet(rwRENDERSTATESTENCILFUNCTIONWRITEMASK, (void*)0xFF)
            RwRenderStateSet(rwRENDERSTATESTENCILFAIL, rwSTENCILOPERATIONKEEP)
            RwRenderStateSet(rwRENDERSTATESTENCILZFAIL, rwSTENCILOPERATIONKEEP)
            RwRenderStateSet(rwRENDERSTATESTENCILPASS, rwSTENCILOPERATIONREPLACE)
        def __del__(self):
            if m_bOn:
                RwRenderStateSet(rwRENDERSTATESTENCILENABLE, False)

def RenderCallBack(self, pAtomic) -> "RpAtomic":
    shadowStencil: "SShadowStencilScope" = None
    pEntity = RpNtlAtomicGetData(pAtomic)
    if pEntity:
        if pEntity.GetClassType() == PLENTITY_ITEM:
            pItemEntity = pEntity

            # No scouting options
            if CNtlPLGlobal.m_bRenderScouter == False and pItemEntity.GetEquipSlotType() == ITEM_EQUIP_R_EYE:
                return pAtomic

            pTexture = pItemEntity.GetBaseTexture()
            pUVTexture = pItemEntity.GetUVTexture()

            pItemEntity.SetEMUVController(True)
            pItemEntity.CreateSimpleMaterial()
            pItemEntity.CreatePetrifyMaterial()

            pGeom = RpAtomicGetGeometry(pAtomic)
            if pGeom:
                nMatCount = RpGeometryGetNumMaterials(pGeom)
                for i in range(0, nMatCount):
                    pMaterial = RpGeometryGetMaterial(pGeom, i)
                    if pMaterial:
                        pCharEntity = pItemEntity.GetOwner()

                        # get through the proper renderpipe
                        RpNtlMaterialSetRenderCB(pMaterial, CNtlPLCharacter.fpRenderCB)

                        if pTexture:
                            RpMaterialSetTexture(pMaterial, pTexture)

                        if pUVTexture:
                            RpNtlMaterialExtSetUVTransform(pMaterial, pItemEntity.GetUVMatrix() )
                            RpNtlMaterialExtSetUVTexture(pMaterial, pUVTexture)

                        # DOGI emblem
                        if (NtlMatExtGetFlag(pMaterial) & rpNTL_MATERIAL_EMBLEM) and not pCharEntity.GetPetrifyMaterial():
                            RpNtlMaterialExtSetEmblemTex(pMaterial, pItemEntity.GetDogiEmblem())
                            RpNtlMaterialExtSetDogiColor(pMaterial, pItemEntity.GetDogiEditedColor())

                        # DOGI pants
                        if (NtlMatExtGetFlag(pMaterial) & rpNTL_MATERIAL_DOGI_PANTS) and not pCharEntity.GetPetrifyMaterial():
                            RpNtlMaterialExtSetDogiColor(pMaterial, pItemEntity.GetDogiEditedColor())

                        # DOGI skirt
                        if (NtlMatExtGetFlag(pMaterial) & rpNTL_MATERIAL_DOGI_SKIRT) and not pCharEntity.GetPetrifyMaterial():
                            RpNtlMaterialExtSetDogiColor(pMaterial, pItemEntity.GetDogiEditedColor())

                        # COSTUME EMBLEM ( TO DO )
                        if (NtlMatExtGetFlag(pMaterial) & rpNTL_MATERIAL_COSTUME_EMBLEM) and not pCharEntity.GetPetrifyMaterial():
                            pass  # TODO(snake): port the rest of this


                        # color
                        sColorReal: "RwRGBAReal" = None
                        RwRGBARealFromRwRGBA(sColorReal, pItemEntity.GetColor())

                        pD3DCaps = RwD3D9GetCaps()
                        if pD3DCaps.MaxSimultaneousTextures <= 4:
                            sColorReal.red = 1.0
                            sColorReal.green = 1.0
                            sColorReal.blue = 1.0

                        if pCharEntity != None:
                            if NtlMatExtGetFlag(pMaterial) & rpNTL_MATERIAL_SKIN_COLOR:
                                sSkinColorReal: "RwRGBAReal" = None
                                RwRGBARealFromRwRGBA(sSkinColorReal, pCharEntity.GetSkinColor())

                                sColor: "RwRGBA" = None
                                sColor.red = RwUInt8((sSkinColorReal.red) * 255.)
                                sColor.green = RwUInt8((sSkinColorReal.green) * 255.)
                                sColor.blue = RwUInt8((sSkinColorReal.blue) * 255.)
                                sColor.alpha = pCharEntity.GetColor().alpha
                                RpNtlMaterialExtSetSkinColor(pMaterial, sColor)

                                sColorReal.alpha = pCharEntity.GetColor().alpha / 255.0
                            elif (NtlMatExtGetFlag(pMaterial) & rpNTL_MATERIAL_HEAD_COLOR) and not pCharEntity.GetPetrifyMaterial():
                                sHeadColorReal: "RwRGBAReal" = None
                                RwRGBARealFromRwRGBA(sHeadColorReal, pCharEntity.GetHeadColor())

                                sColorReal.red = sColorReal.red * sHeadColorReal.red
                                sColorReal.green = sColorReal.green * sHeadColorReal.green
                                sColorReal.blue = sColorReal.blue * sHeadColorReal.blue
                            elif (NtlMatExtGetFlag(pMaterial) & rpNTL_MATERIAL_BELT_COLOR) and not pCharEntity.GetPetrifyMaterial():
                                DogiClrReal: "RwRGBAReal" = None
                                RwRGBARealFromRwRGBA(DogiClrReal, pItemEntity.GetDogiBeltColor())

                                sColorReal.red = sColorReal.red * DogiClrReal.red
                                sColorReal.green = sColorReal.green * DogiClrReal.green
                                sColorReal.blue = sColorReal.blue * DogiClrReal.blue
                            else:
                                sColorReal.alpha = RwReal(pCharEntity.GetColor().alpha / 255.0)

                            # to highlight a character while selecting
                            RpNtlMaterialExtSetAddColor(pMaterial, pCharEntity.GetAddColor())
                        else:
                            # to highlight a character while selecting
                            RpNtlMaterialExtSetAddColor(pMaterial, pItemEntity.GetAddColor())

                        sColor: "RwRGBA" = None
                        sColor.red = RwUInt8((sColorReal.red) * 255.)
                        sColor.green = RwUInt8((sColorReal.green) * 255.)
                        sColor.blue = RwUInt8((sColorReal.blue) * 255.)
                        sColor.alpha = RwUInt8((sColorReal.alpha) * pItemEntity.GetWeightAlpha() * 255.)
                        RpMaterialSetColor(pMaterial, sColor)

            pTexture = pItemEntity.GetMultiTexture()
            if pTexture:
                if pGeom:
                    pMaterial = RpGeometryGetMaterial(pGeom, 0)

                    if pMaterial:
                        NtlMatExtSetMultiTexture(pMaterial, pTexture)

            # 占쏙옙占쏙옙 coding
            if m_SkipAdge:
                AtomicDefaultRenderCallBack(pAtomic)
            else:
                pToonData = pItemEntity.GetToonData()
                if pToonData.pToonInk:
                    Helper_SetToonAtomicRender(pAtomic, pToonData)

                if RpNtlAtomicGetFlag(pAtomic) & NTL_TOON_EDGE_OFF:
                    AtomicDefaultRenderCallBack(pAtomic)
                if RpNtlAtomicGetFlag(pAtomic) & NTL_TOON_DETAIL_EDGE:
                    RpNtlAtomicGetRenderCallBack(pAtomic)
                if RpNtlAtomicGetFlag(pAtomic) & NTL_TOON_NOT_EDGE:
                    RpNtlAtomicGetRenderCallBack(pAtomic)
                else:
                    RpNtlAtomicSetRenderCallBack(pAtomic, RpD3D9ToonFastSilhouetteAtomicRenderCallback)
                    RpD3D9ToonFastSilhouetteAtomicRenderCallback(pAtomic)

            pItemEntity.SetEMUVController(False)
            pItemEntity.RestoreSimpleMaterial()
            pItemEntity.RestorePetrifyMaterial()
        # render MOB, NPC; CNtlPLCharacter::m_pResourceClump
        elif pEntity.GetClassType() == PLENTITY_CHARACTER:
            pCharEntity = pEntity
            pGeom = RpAtomicGetGeometry(pAtomic)
            SEMActFlag = RpNtlAtomicGetEnvTexName(pAtomic)

            if pGeom:
                nMatCount = RpGeometryGetNumMaterials(pGeom)
                for i in range(0, nMatCount):
                    pMaterial = RpGeometryGetMaterial(pGeom, i)
                    if pMaterial:
                        # For MOB, NPC, VEHECLE spherical enviroment mapping
                        if SEMActFlag:
                            RpNtlMaterialExtSetEnvMapTexture(pMaterial, pCharEntity.GetSEM())

                        # simple material
                        if pCharEntity.GetSimpleMaterial():
                            RpNtlMaterialExtSetFlag(pMaterial, RpNtlMaterialExtGetFlag(pMaterial) | rpNTL_MATERIAL_SIMPLEMATERIAL)
                        else:
                            RpNtlMaterialExtSetFlag(pMaterial, RpNtlMaterialExtGetFlag(pMaterial) & ~rpNTL_MATERIAL_SIMPLEMATERIAL)

                        # petrify
                        if pCharEntity.GetPetrifyMaterial():
                            RpNtlMaterialExtSetFlag(pMaterial, RpNtlMaterialExtGetFlag(pMaterial) | rpNTL_MATERIAL_PETRIFY)
                        else:
                            RpNtlMaterialExtSetFlag(pMaterial, RpNtlMaterialExtGetFlag(pMaterial) & ~rpNTL_MATERIAL_PETRIFY)

                        # get through the proper renderpipe
                        RpNtlMaterialSetRenderCB(pMaterial, CNtlPLCharacter.fpRenderCB)

                        sColorReal: "RwRGBAReal" = None
                        RwRGBARealFromRwRGBA(sColorReal, pCharEntity.GetColor())

                        # Atomic占쏙옙 占쏙옙占쏙옙占쏙옙 Alpha 占쏙옙
                        fAtomicAlpha = RpNtlAtomicGetAlpha(pAtomic) / 255.0

                        sColor: "RwRGBA" = None
                        sColor.red = RwUInt8((sColorReal.red)*255.)
                        sColor.green = RwUInt8((sColorReal.green)*255.)
                        sColor.blue = RwUInt8((sColorReal.blue)*255.)
                        sColor.alpha = RwUInt8((sColorReal.alpha)*255.*fAtomicAlpha)

                        RpMaterialSetColor(pMaterial, sColor)
                        RpNtlMaterialExtSetAddColor(pMaterial, pCharEntity.GetAddColor())

                        pMaterial.color.alpha = sColor.alpha

                        if NtlMatExtGetFlag(pMaterial) & rpNTL_MATERIAL_SKIN_COLOR:
                            sSkinColorReal: "RwRGBAReal" = None
                            RwRGBARealFromRwRGBA(sSkinColorReal, pCharEntity.GetSkinColor())

                            sColor.red = RwUInt8((sSkinColorReal.red) * 255.)
                            sColor.green = RwUInt8((sSkinColorReal.green) * 255.)
                            sColor.blue = RwUInt8((sSkinColorReal.blue) * 255.)
                            sColor.alpha = pCharEntity.GetColor().alpha
                            RpNtlMaterialExtSetSkinColor(pMaterial, sColor)

            # 占쏙옙占쏙옙 coding
            if m_SkipAdge:
                AtomicDefaultRenderCallBack(pAtomic)
            else:
                pToonData = pCharEntity.GetToonData()
                if pToonData.pToonInk:
                    Helper_SetToonAtomicRender( pAtomic, pToonData)

                if RpNtlAtomicGetFlag(pAtomic) & NTL_TOON_EDGE_OFF:
                    AtomicDefaultRenderCallBack(pAtomic)
                else:
                    RpNtlAtomicGetRenderCallBack(pAtomic)

            # For MOB, NPC, VEHECLE spherical enviroment mapping
            if SEMActFlag:
                nMatCount = RpGeometryGetNumMaterials(pGeom)
                for i in range(0, nMatCount):
                    pMaterial = RpGeometryGetMaterial(pGeom, i)
                    if pMaterial:
                        RpNtlMaterialExtSetEnvMapTexture(pMaterial, None)

    return pAtomic

def CallBackBaseAnim(self, pEventData) -> "int":
    pEventAnim = pEventData

    match pEventAnim.eEventID:
        case EVENT_ANIM_END:
            OnEventAnimEnd(pEventData)
        break
        case EVENT_ANIM_HIT:
            OnEventHit(pEventData)
        break
        case EVENT_ANIM_WEIGHT_TIME:
            OnEventWeightTime(pEventData)
        break
        case EVENT_ANIM_FOOT_STEP:
            OnEventFootStep(pEventData)
        break
        case EVENT_ANIM_VISUAL_EFFECT:
            OnEventVisualEffect(pEventData)
        break
        case EVENT_ANIM_VISUAL_SOUND:
            OnEventVisualSound(pEventData)
        break
        case EVENT_ANIM_TRACE_EFFECT:
            OnEventTraceEffect(pEventData)
        break
        case EVENT_ANIM_SUB_WEAPON:
            OnEventSubWeapon(pEventData)
        break
        case EVENT_ANIM_POST_EFFECT:
            OnEventPostEffect(pEventData)
        break
        case EVENT_ANIM_SUMMON_PET:
            OnEventSummonPet(pEventData)
        break
        case EVENT_ANIM_ALPHA:
            OnEventAlphaFade(pEventData)
        break
        case EVENT_ANIM_DIRECT:
            OnEventDirect(pEventData)
        break
        case EVENT_ANIM_COLOR_CHANGE:
            OnEventColorChange(pEventData)
        break
        case EVENT_ANIM_STRETCH:
            if m_sScheduleResInfo.uiRace == RACE_NAMEK:  # by daneos: temp fix to avoid other than namek have pull skill.
                OnEventStretch(pEventData)
        break
        case EVENT_ANIM_TRIGGER:
            OnEventTrigger(pEventData)
        break
        case EVENT_ANIM_SKILL_CANCEL:
            OnEventSkillCancel(pEventData)
        break
        case _:
            NTL_ASSERT(True, "Not EventID")
        break
    return True

def OnEventTraceEffect(self, pEventTrace) -> None:
    if not pEventTrace:
        return

    if pEventTrace.eAttachType == SEventTrace.CHARACTER_BONE:
        pTraceSystem = NTL_NEW CNtlInstanceTraceSystem()
        pTraceSystem.Create(pEventTrace, self)

        pEffect = NTL_NEW CNtlInstanceEffect()
        pEffect.SetName(EFFECT_NAME_TRACE)
        pEffect.SetFlags(NTL_PLEFLAG_NOT_PROPERTY_USED)
        pEffect.AddComponentSystem(pTraceSystem)
        Attach(pEffect)

        GetSceneManager().AddPLEntity(pEffect)

    else:
        for each(CNtlPLItem* pItem in *(m_pEquipItem.GetEquipItemList()))
            if not pItem:
                continue

            pItem.ActiveTraceEffect(pEventTrace)

def OnEventVisualEffect(self, pEventVisualEffect) -> None:
    #Effect Name占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 Return占쏙옙 占싼댐옙.
    if strlen(pEventVisualEffect.chEffectName) <= 0:
        return

    if strlen(pEventVisualEffect.chBoneName) <= 0 and pEventVisualEffect.bAttachBone:
        return

    if not pEventVisualEffect.bAttach or pEventVisualEffect.eBoneType == BONE_CHARACTER:
        # 占쏙옙占쏙옙 LoopEffect 占쏙옙占쏙옙트占쏙옙 占쏙옙占쏙옙 占싱몌옙,Bone占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占십는댐옙.
        if IsExistLoopEffect(pEventVisualEffect.chEffectName, pEventVisualEffect.chBoneName):
            return

        pPLEntity = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pEventVisualEffect.chEffectName)
        NTL_ASSERT(pPLEntity, __FUNCTION__ << "pPLEntity == NULL")
        if pPLEntity == None:
            return

        pInstanceEffect = pPLEntity

        # 占쏙옙占쏙옙트占쏙옙 Scale 占쏙옙占쏙옙 占쏙옙占쏙옙 占시뤄옙占쌓몌옙 占쏙옙占쏙옙占싼댐옙.
        pInstanceEffect.SetApplyScale(pEventVisualEffect.bApplyScale)
        pPLEntity.SetScale(GetBaseScale() * m_vScale.x)

        #Effect에 Character의 Serial ID를 넣는다.(Client에서 사용을 하기 위해서)
        pPLEntity.SetSerialID(GetSerialID())

        pInstanceEffect.SetPlayAnimSpeed(m_fAnimSpeed)

        # AutoDelete가 아니면 LoopEffect라고 간주하고 리스트에 추가한다
        if not pPLEntity.IsAutoDelete():
            pLoopEffect = NTL_NEW SLoopEffect()
            pLoopEffect.pLoopEffectIntance = pInstanceEffect
            pLoopEffect.szBoneName = pEventVisualEffect.chBoneName

            AddLoopEffect(pLoopEffect)

        if not pEventVisualEffect.bAttach:
            vPos = GetPosition() + pEventVisualEffect.vOffSetPos
            pInstanceEffect.SetPosition(vPos)

            pInstanceEffect.SetVisible(IsVisible())
        elif pEventVisualEffect.bAttachBone:
            if pEventVisualEffect.bProjectileType:
                #  �߻�ü Ÿ���ΰ�쿡�� Attach ���� �ʴ´�.
                pMatBone = GetBoneMatrix(pEventVisualEffect.chBoneName)
                matEffect: "RwMatrix" = None
                RwMatrixSetIdentity(matEffect)
                *RwMatrixGetPos(matEffect) = *RwMatrixGetPos(pMatBone)
                *RwMatrixGetAt(matEffect) = GetDirection()
                *RwMatrixGetUp(matEffect) = GetUp()
                *RwMatrixGetRight(matEffect) = GetRight()
                RwMatrixUpdate(matEffect)

                pInstanceEffect.SetMatrix(matEffect)
            else:
                attachAttr: "SPLAttachAttr" = None
                attachAttr.vOffsetPos = pEventVisualEffect.vOffSetPos

                AttachBone(pPLEntity, pEventVisualEffect.chBoneName, attachAttr)
        else:
            AttachWorldPosAndRotate(pPLEntity, pEventVisualEffect.vOffSetPos)
    elif pEventVisualEffect.eBoneType == BONE_WEAPON:
        if m_pEquipItem:
            for each(CNtlPLItem* pItem in *(m_pEquipItem.GetEquipItemList()))
                if not pItem or pItem.GetProperty().GetResType() != ITEM_RES_EQUIP_MAIN:
                    continue

                pFrame = pItem.GetBoneByName(pEventVisualEffect.chBoneName)
                if pFrame:
                    pInstanceEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pEventVisualEffect.chEffectName)
                    if not pInstanceEffect:
                        return

                    pItem.AttachVisualEffect(pInstanceEffect, pEventVisualEffect)
                    break
    elif pEventVisualEffect.eBoneType == BONE_SUB_WEAPON:
        if m_pEquipItem:
            for each(CNtlPLItem* pItem in *(m_pEquipItem.GetEquipItemList()))
                if not pItem or pItem.GetProperty().GetResType() != ITEM_RES_EQUIP_SUB:
                    continue

                pFrame = pItem.GetBoneByName(pEventVisualEffect.chBoneName)
                if pFrame:
                    pInstanceEffect = GetSceneManager().CreateEntity(PLENTITY_EFFECT, pEventVisualEffect.chEffectName)
                    if not pInstanceEffect:
                        return

                    pItem.AttachVisualEffect(pInstanceEffect, pEventVisualEffect)
                    break


def OnEventSubWeapon(self, pEventSubWeapon) -> None:
    match pEventSubWeapon.eSubWeaponActiveFlag:
        case SUB_WEAPON_ACTIVE:
            CNtlPLEventGenerator.AnimEventSubWeaponActive(GetSerialID())
            break
        case SUB_WEAPON_DEACTIVE:
            CNtlPLEventGenerator.AnimEventSubWeaponDeActive(GetSerialID())
            break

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
    tSoundParam.pcFileName = soundFileName.c_str()
    tSoundParam.bLoop = pEventSound.bLoop
    tSoundParam.fVolume = pEventSound.fSoundVolume * 0.01
    tSoundParam.fPitch = fSoundPitch
    tSoundParam.fXPos = m_vCurPos.x
    tSoundParam.fYPos = m_vCurPos.y
    tSoundParam.fZPos = m_vCurPos.z
    tSoundParam.fMinDistance = pEventSound.fSoundDist
    tSoundParam.fMaxDistance = pEventSound.fSoundDecayDist

    # by daneos test
    iRet = GetSoundManager().Play(tSoundParam)

    # Loop Sound占쏙옙 占쏙옙占쏙옙트占쏙옙 占쌩곤옙占싼댐옙.
    if iRet == SOUNDRESULT_OK and pEventSound.bLoop and tSoundParam.hHandle != INVALID_SOUND_HANDLE:
        AddLoopSound(tSoundParam.hHandle)

def OnEventWeightTime(self, pEventTime) -> None:
    CNtlPLEventGenerator.AnimWeightTime(GetSerialID(), pEventTime)

def OnEventAnimEnd(self, pEventAnimEnd) -> None:
    if m_sBaseAnimPlayInfo.m_uiAnimKey == NML_SPAWN:
        SetBaseAnimation(NML_IDLE_LOOP)

    CNtlPLEventGenerator.AnimEnd(GetSerialID(), pEventAnimEnd.uiAnimKey, INVALID_GRAPHIC_ANIMATION_ID)

def OnEventHit(self, pEventHit) -> None:
    CNtlPLEventGenerator.AnimHit(GetSerialID(), pEventHit)

def OnEventPostEffect(self, pEventPostEffect) -> None:
    # 占쏙옙占쏙옙트 占쏙옙占쏙옙트占쏙옙 타占쏙옙占쏙옙 占실븝옙占싹곤옙, 占쌘쏙옙 占싱울옙占쏙옙 占쌕몌옙 캐占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙트占쏙옙 占쏙옙占쏙옙 占십깍옙 占쏙옙占쌔쇽옙 Simul 占쏙옙占싱어에占쏙옙 처占쏙옙占싼댐옙.
    CNtlPLEventGenerator.AnimEventPostEffect(GetSerialID(), pEventPostEffect)

def OnEventSummonPet(self, pEventSummonPet) -> None:
    CNtlPLEventGenerator.AnimEventSummonActive(GetSerialID())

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

def OnEventFootStep(self, pEventFootStep) -> None:
    CNtlPLEventGenerator.AnimFootStep(GetSerialID(), pEventFootStep)

def OnEventDirect(self, pEventDirect) -> None:
    CNtlPLEventGenerator.AnimEventDirect(GetSerialID(), pEventDirect)

def OnEventColorChange(self, pEventColorChange) -> None:
    CNtlPLEventGenerator.AnimEventColorChange(GetSerialID(), pEventColorChange)

def OnEventStretch(self, pEventStretch) -> None:
    CNtlPLEventGenerator.AnimEventStretch(GetSerialID(), pEventStretch)

def OnEventTrigger(self, pEventTrigger) -> None:
    CNtlPLEventGenerator.AnimEventTrigger(GetSerialID(), pEventTrigger)

def OnEventSkillCancel(self, pEventSkillCancel) -> None:
    CNtlPLEventGenerator.AnimEventSkillCancel(GetSerialID())

def SetSkinColor(self, byRed, byGreen, byBlue) -> None:
    m_sSkinColor.red = byRed
    m_sSkinColor.green = byGreen
    m_sSkinColor.blue = byBlue

def SetHeadColor(self, byRed, byGreen, byBlue) -> None:
    m_sHeadColor.red = byRed
    m_sHeadColor.green = byGreen
    m_sHeadColor.blue = byBlue

def SetInkColor(self, byRed, byGreen, byBlue) -> None:
    if m_ToonData.pToonInk:
        m_sInkColor.red = byRed
        m_sInkColor.green = byGreen
        m_sInkColor.blue = byBlue

    if not GetCharScheduleResInfo().bLoadComplete:
        return

    RpToonInkSetColor(m_ToonData.pToonInk, m_sInkColor)

def SetInkThickness(self, fThickness) -> None:
    if not GetCharScheduleResInfo().bLoadComplete:
        return

    # SSAA: the scene renders at a higher internal resolution, so the toon
    # outline would appear thinner after downsampling. Boost it by the SSAA
    # scale (2x -> 2x thickness, 4x -> 4x thickness).
    fAppliedThickness = fThickness
    nSSAAScale = CNtlPostEffectCamera.GetSSAAScale()
    if nSSAAScale > 1:
        fAppliedThickness = fThickness * nSSAAScale

    RpToonInkSetOverallThickness(m_ToonData.pToonInk, fAppliedThickness)

def ClearLoopEffect(self) -> None:
    for each(SLoopEffect* pLoopEffect in m_listLoopEffect)
        if pLoopEffect and pLoopEffect.pLoopEffectIntance:
            # 占쏙옙占쏙옙占쏙옙 占싣니띰옙 占쏙옙占써를 占쏙옙킨占쏙옙.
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
        if hListSound == INVALID_SOUND_HANDLE:
            continue

        if _strcmpi(GetSoundManager().GetSoundName(hListSound),szSoundName) == 0:
            return True

    return False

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

    if not GetCharScheduleResInfo().bLoadComplete:
        return

    if m_pEquipItem:
        m_pEquipItem.SetDefItemColor( byRed, byGreen, byBlue )

def SetAddColor(self, byRed, byGreen, byBlue) -> None:
    m_sAddColor.red = byRed
    m_sAddColor.green = byGreen
    m_sAddColor.blue = byBlue

    if not GetCharScheduleResInfo().bLoadComplete:
        return

    if m_pEquipItem:
        m_pEquipItem.SetDefItemAddColor( byRed, byGreen, byBlue )


def SetAlpha(self, byValue) -> None:
    m_sColor.alpha = byValue

    if not GetCharScheduleResInfo().bLoadComplete:
        return

    if m_pEquipItem:
        m_pEquipItem.SetDefItemAlpha(byValue)

    if not m_sScheduleResInfo.bPCFlag:
        if m_sColor.alpha >= 255 and GetWeightAlpha() >= 1.:
            if not m_bRunTimeAlpha:
                return
            m_bRunTimeAlpha = False
        else:
            if m_bRunTimeAlpha:
                return
            m_bRunTimeAlpha = True

        SetApplyRunTimeAlpha( m_bRunTimeAlpha )

        # RW's DXT1 Alpha Attr check
        SetDXT1AlphaCheck(m_sColor.alpha)

def SetWeightAlpha(self, fWeightValue) -> None:
    CNtlPLAttach.SetWeightAlpha(fWeightValue)

    if m_pEquipItem:
        m_pEquipItem.SetDefItemWeightAlpha(fWeightValue)

    if not m_sScheduleResInfo.bPCFlag:
        if m_sColor.alpha >= 255 and GetWeightAlpha() >= 1.:
            if not m_bRunTimeAlpha:
                return
            m_bRunTimeAlpha = False
        else:
            if m_bRunTimeAlpha:
                return
            m_bRunTimeAlpha = True

        SetApplyRunTimeAlpha( m_bRunTimeAlpha )

def SetAtomicWeightAlpha(self, pAtomicName, fWeightValue) -> None:
    for i in range(0, m_vecAtomicList.size()):
        if strcmp(Helper_AtomicName(m_vecAtomicList[i].pData), pAtomicName) == 0:
            byAlpha = (fWeightValue * 255.0)
            RpNtlAtomicSetAlpha(m_vecAtomicList[i].pData, byAlpha)
            break

def SetApplyRunTimeAlpha(self, bFlag) -> None:
    for i in range(0, m_vecAtomicList.size()):
        uiRenderFlag = RpNtlAtomicGetFlag(m_vecAtomicList[i].pData)

        if bFlag:
            RpNtlAtomicSetFlag(m_vecAtomicList[i].pData, uiRenderFlag | NTL_RUNTIME_ALPHA)
        else:
            RpNtlAtomicSetFlag(m_vecAtomicList[i].pData, uiRenderFlag & (~NTL_RUNTIME_ALPHA))

def SetVisible(self, bVisible) -> None:
    if not GetCharScheduleResInfo().bLoadComplete:
        m_sScheduleResInfo.bVisible = bVisible
        return

    if m_pEquipItem:
        m_pEquipItem.SetDefItemVisible( bVisible )


    m_LinkEffectInstance.SetVisible(bVisible)

    for each(SLoopEffect* pEffect in m_listLoopEffect)
        if pEffect and pEffect.pLoopEffectIntance:
            pEffect.pLoopEffectIntance.SetVisible(bVisible)

    CNtlPLAttach.SetVisible(bVisible)

def SetPicking(self, bPicking) -> None:
    if m_pEquipItem:
        pmapDefItem = m_pEquipItem.GetDefaultItemList()
        it: "DEFAULT_ITEM_MAP_ITER" = None
        for it in range(pmapDefItem.begin(), pmapDefItem.end()):
            (*it).second.SetPicking(bPicking)

        for each(CNtlPLItem* pItem in *(m_pEquipItem.GetEquipItemList()))
            if not pItem:
                continue

            pItem.SetPicking(bPicking)

    CNtlPLEntity.SetPicking(bPicking)

def SetItemGradeEffect(self, eGrade) -> "RwBool":
    if m_pEquipItem:
        for each(CNtlPLItem* pItem in *(m_pEquipItem.GetEquipItemList()))
            if not pItem:
                continue

            pItem.SetUpgradeEffect(eGrade)

    return True

def IsApplyGroundPitchAngle(self) -> "RwBool":
    if m_pProperty == None:
        return False

    return m_pProperty.IsApplyNormal()

# RwSphere* CNtlPLCharacter::GetBoundingSphere()
# {
# 	m_BSphereCur.center = GetPosition() + m_BSphere.center;
# 	m_BSphereCur.radius	= m_BSphere.radius;
#
# 	return &m_BSphereCur;
# }
#
# void CNtlPLCharacter::CalcBoundingSphere()
# {
# 	m_BSphere.center = GetPosition();
# 	m_BSphere.radius = 0.0f;
#
# 	for (RwInt32 iAtomicCnt = 0; iAtomicCnt < (RwInt32)m_vecAtomicList.size(); ++iAtomicCnt)
# 	{
# 		RpAtomic*	pAtomic		= m_vecAtomicList.at(iAtomicCnt)->pData;
# 		RwSphere*	pCurSphere	= const_cast<RwSphere*>(RpAtomicGetWorldBoundingSphere(pAtomic));
#
# 		m_BSphere.center = (m_BSphere.center + pCurSphere->center) * 0.5f;
# 		m_BSphere.radius = RwV3dLength(&((m_BSphere.center - pCurSphere->center) * 0.5f)) + (m_BSphere.radius < pCurSphere->radius ? pCurSphere->radius : m_BSphere.radius);
# 	}
#
# 	m_BSphere.center = m_BSphere.center - GetPosition();
# }

def GetBoundingSphere(self) -> "RwSphere":
    m_BSphereCur.center = GetPosition()
    m_BSphereCur.radius = GetMaxExtent() * 0.5
    m_BSphereCur.center.y += m_BSphereCur.radius

    return &m_BSphereCur

# #ifdef dNTL_WORLD_CULLING_NEW
##include "NtlPLRenderGeometry.h"
def CullingTest(self, pRwCamera, uiRenderFrame) -> "RwBool":
    if m_uiRenderFrame != uiRenderFrame:
        if not CNtlPLEntity.CullingTest(pRwCamera, uiRenderFrame):
            iNumAtomic = RwInt32(m_vecAtomicList.size())
            iFrustumCheck = 0
            iOccluderCheck = 0

            if GetCharScheduleResInfo().bLoadComplete and iNumAtomic > 0:
                if IsCullingTestAllAtomic():
                    for i in range(0, iNumAtomic):
                        # #ifdef _DEBUG
                        CNtlPLGlobal += 1.m_uiCullTestAtomicCnt
                        # #endif

                        pAtomic = RpAtomic(m_vecAtomicList.at(i).pData)

                        # Cloned atomics have stale frame LTMs. Use entity position + local radius instead.
                        pLocalSphere = RpAtomicGetBoundingSphere(pAtomic)
                        sphere: "RwSphere" = None
                        sphere.center = GetPosition()
                        sphere.radius = pLocalSphere ? pLocalSphere.radius : 1.0

                        if not CNtlPLGlobal.m_bCollObjVisible and (RpNtlAtomicGetFlag(pAtomic) & NTL_NOT_VISIBLE):
                            iFrustumCheck += 1
                        elif RwCameraFrustumTestSphere(pRwCamera, sphere) == rwSPHEREOUTSIDE:
                            iFrustumCheck += 1
                        elif OccluderQuery(EOCCLUDER_SPHERE, EPLOCCLUDER_FUNC_CHARACTER, (void*)&sphere, i):
                            iOccluderCheck += 1
                        else:
                            break
                else:
                    pSphere = GetBoundingSphere()

                    # #ifdef _DEBUG
                    CNtlPLGlobal += 1.m_uiCullTestAtomicCnt
                    # #endif

                    if RwCameraFrustumTestSphere(pRwCamera, pSphere) == rwSPHEREOUTSIDE:
                        iFrustumCheck = iNumAtomic
                    elif OccluderQuery(EOCCLUDER_SPHERE, EPLOCCLUDER_FUNC_CHARACTER, pSphere, iNumAtomic):
                        iOccluderCheck = iNumAtomic

            if iFrustumCheck >= iNumAtomic:
                m_uiCullFlags |= NTL_PLEFLAG_CULLED_CAMERA_FRUSTUM_OUT
            elif iFrustumCheck + iOccluderCheck >= iNumAtomic:
                # Frustum + Occluder 占쏙옙占쏙옙占쏙옙 Atomic 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쌕몌옙
                # OCCLUDER Flag�� ���� �Ѵ�. �� OccluderCheck ������ �����ؾ� �ϹǷ�, iFrustumCheck >= iNumAtomic�� ����ؾ߸� �����ϴ�.
                m_uiCullFlags |= NTL_PLEFLAG_CULLED_OCCLUDER
        SetCullFlags(m_uiCullFlags)

        # drawn this frame: the bones deferred while it was off screen are needed now
        if m_bBoneMatricesStale and not (m_uiCullFlags & (NTL_PLEFLAG_CULLED_CAMERA_FRUSTUM_OUT | NTL_PLEFLAG_CULLED_OCCLUDER)):
            UpdateBoneMatrices()
    return not IsVisible()
# #else
def CullingTest(self, pRwCamera) -> "RwBool":
    if not CNtlPLEntity.CullingTest(pRwCamera):
        iNumAtomic = RwInt32(m_vecAtomicList.size())

        if GetCharScheduleResInfo().bLoadComplete and iNumAtomic > 0:
            iFrustumCheck = 0
            iOccluderCheck = 0
            for i in range(0, iNumAtomic):
                # #ifdef _DEBUG
                CNtlPLGlobal += 1.m_uiCullTestAtomicCnt
                # #endif

                pCullScheduling = GetNtlPLCullingScheduler()
                if pCullScheduling:
                    pCullScheduling.IncAtomicOperator(PLENTITY_CHARACTER)

                pAtomic = RpAtomic(m_vecAtomicList.at(i).pData)
                pSphere = &pAtomic.worldBoundingSphere

                # #ifdef dNTL_WORLD_TOOL_MODE
                if not CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_VISIBILTITY_DIST):
                    rwObjectSetFlags(pAtomic, rwObjectGetFlags(pAtomic) | rpATOMICRENDER)
                    continue
                # #endif

                if RwCameraFrustumTestSphere(pRwCamera, pSphere) == rwSPHEREOUTSIDE:
                    rwObjectSetFlags(pAtomic, rwObjectGetFlags(pAtomic) & (~rpATOMICRENDER))
                    iFrustumCheck += 1
                elif OccluderQuery(EOCCLUDER_SPHERE, EPLOCCLUDER_FUNC_CHARACTER, pSphere, i):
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

    SetCullFlags(m_uiCullFlags)

    if m_bBoneMatricesStale and not (m_uiCullFlags & (NTL_PLEFLAG_CULLED_CAMERA_FRUSTUM_OUT | NTL_PLEFLAG_CULLED_OCCLUDER)):
        UpdateBoneMatrices()

    return RwBool(m_uiCullFlags)
# #endif

def UpdateBoneMatrices(self) -> None:
    # cleared first: the bone scale reads bones through GetBoneByName
    m_bBoneMatricesStale = False
    m_fBoneMatricesStaleTime = 0.0

    if m_pBaseHierarchy == None:
        return

    if m_pTypeBoneData and m_pTypeBoneData.bBoneScale:
        UpdatePreBoneScale()

    RpHAnimHierarchyUpdateMatrices(m_pBaseHierarchy)

    if m_pTypeBoneData and m_pTypeBoneData.bBoneScale:
        UpdatePostBoneScale()

def CanDeferBoneMatrices(self, bVisible, bException, fElapsed) -> "RwBool":
    if not m_bDeferHiddenBones or bVisible or bException or m_pBaseHierarchy == None:
        return False

    # refresh now and then anyway so weapons and the like stay near the character
    m_fBoneMatricesStaleTime += fElapsed
    if m_fBoneMatricesStaleTime >= 0.25:
        return False

    # an effect on a bone can be on screen while its owner is not
    if HasAttachedEffect():
        return False

    return True

def HasAttachedEffect(self) -> "RwBool":
    for r in :iterator it = m_listAttachAttr.begin(); it != m_listAttachAttr.end(); it += 1:
        pAttr = *it
        if pAttr and pAttr.pPLEntity and pAttr.pPLEntity.GetClassType() == PLENTITY_EFFECT:
            return True

    return False

def SetCullFlags(self, uiFlag, bCulled) -> None:
    CNtlPLAttach.SetCullFlags(uiFlag, bCulled)
    if m_pEquipItem:
        m_pEquipItem.SetCullFlags(uiFlag, bCulled)

def SetCullFlags(self, uiFlag) -> None:
    CNtlPLAttach.SetCullFlags(uiFlag)
    if m_pEquipItem:
        m_pEquipItem.SetCullFlags(uiFlag)

def GetAlphaDistance(self) -> "RwReal":
    # ������ �ȵǾ� ������ ������ 1.5�踦 ��ȯ�Ѵ�.
    return m_pProperty.GetAlphaDistance() == 0.0 ? GetHeight() * 1.5 : m_pProperty.GetAlphaDistance()

def SetDXT1AlphaCheck(self, _DXT1AlphaCheck) -> None:
    for i in range(0, m_vecAtomicList.size()):
        pGeom = RpAtomicGetGeometry(m_vecAtomicList[i].pData)
        if pGeom:
            nMatCount = RpGeometryGetNumMaterials(pGeom)

            for m in range(0, nMatCount):
                pMaterial = RpGeometryGetMaterial(pGeom, m)
                if pMaterial:
                    if _DXT1AlphaCheck:
                        RpNtlMaterialExtSetFlag(pMaterial, RpNtlMaterialExtGetFlag(pMaterial) | rpNTL_MATERIAL_DXT1_ALPHA_CHECK)
                    else:
                        RpNtlMaterialExtSetFlag(pMaterial, RpNtlMaterialExtGetFlag(pMaterial) & ~rpNTL_MATERIAL_DXT1_ALPHA_CHECK)

def SetPetrifyMaterial(self, _PetrifyFlag) -> "VOID":
    # NPC, MOB
    m_PetrifySkillActivated = _PetrifyFlag

    # Avatars
    if m_pEquipItem:
        m_pEquipItem.SetPetrifyMaterial(_PetrifyFlag)

    # Link Effects
    m_LinkEffectInstance.SetVisible(not _PetrifyFlag)

def SetSimpleMaterial(self, _SimpleMaterial) -> None:
    # NPC, MOB
    m_SimpleMaterial = _SimpleMaterial

    # Avatars
    if m_pEquipItem:
        m_pEquipItem.SetSimpleMaterial(_SimpleMaterial)

def fpRenderCB(self, _pParam) -> None:
    pParam = MatExtInfoTag(_pParam)

    if not m_SkipSimpleMaterial and (RpNtlMaterialExtGetFlag(pParam.pMaterial) & rpNTL_MATERIAL_SIMPLEMATERIAL):
        CNtlPLCharMeshRenderPipeFarAway.GetInstance().Execute(_pParam)
    else:
        pD3DCaps = RwD3D9GetCaps()
        if pD3DCaps.MaxSimultaneousTextures > 4:
            CNtlPLCharMeshRenderPipe01.GetInstance().Execute(_pParam)
        else:
            CNtlPLCharMeshRenderPipe00.GetInstance().Execute(_pParam)

def GetBoneName(self, nBoneIndex) -> "RwChar":
    if nBoneIndex < 0:
        return None

    pFrame = m_pBaseHierarchy.pNodeInfo[nBoneIndex].pFrame
    if not pFrame:
        return None

    sBoneName = Helper_BoneName(pFrame)

    return sBoneName

def SetSBoneStretchTargetPos(self, vTargetPos, szAxisBone) -> None:
    m_vBoneStretchTargetPos = vTargetPos
    sprintf_s(m_szBoneStretchAxisBone, "%s", szAxisBone)

def UpdateMaterialSkinInfo(self) -> None:
    for i in range(0, m_vecAtomicList.size()):
        pAtomic = m_vecAtomicList[i].pData
        Helper_SetAtomicAllMaterialSkinInfo(pAtomic)

def OnAfterAnimEventRun(self) -> None:
    m_AnimLayer[CHARACTER_ANIM_LAYER_BASE].OnAfterAnimEventRun()

def ToggleEMUVAni(self, _Visibility) -> "VOID":
    CNtlPLCharMeshRenderPipe.ToggleEMUVAni(_Visibility)

def IsCullingTestAllAtomic(self) -> "RwBool":
    pTypeAnimData = m_pProperty.GetAnimTable().Get(GetCurBaseAnimKey())
    if not pTypeAnimData:
        return True

    return pTypeAnimData.IsCullTestAllAtomic()
