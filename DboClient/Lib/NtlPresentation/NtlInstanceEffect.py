# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceEffect.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceEffect.cpp` (871 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlInstanceEffect.h
#	Desc		:
#	Begin		:	2005. 7.28
#                  2006. 8.17
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#                  HoDong
#	Update		:
#***********************************************************************************
from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ..ntlinstanceeffect import *  # noqa: F403 (it is fine)
from NtlWorldInterface import *  # noqa: F403 (it is fine)
from NtlInstanceParticleSystem import *  # noqa: F403 (it is fine)
from NtlInstanceMeshSystem import *  # noqa: F403 (it is fine)
from NtlInstanceBeamSystem import *  # noqa: F403 (it is fine)
from NtlPLEntityFreeList import *  # noqa: F403 (it is fine)
from NtlEffectSystemFreeList import *  # noqa: F403 (it is fine)
from NtlAtomic import *  # noqa: F403 (it is fine)
from NtlPLEntityRenderHelpers import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager4RWWorld import *  # noqa: F403 (it is fine)

from NtlPLCullingScheduling import *  # noqa: F403 (it is fine)
from NtlSoftParticles import *  # noqa: F403 (it is fine)

EFFECT_NOT_UPDATE_TIME_MAX = 0.5 ///< Not Visible이거나 컬링될때 업데이트 주기

RwBool CNtlInstanceEffect.m_bLowSpec = False
RwBool CNtlInstanceEffect.m_bRenderMeshSystem = True
RwBool CNtlInstanceEffect.m_bRenderDecalSystem = True
RwReal CNtlInstanceEffect.m_fLowSpecRatio = 0.5

def new(size) -> "void* CNtlInstanceEffect.operator":
    NTL_FUNCTION("CNtlInstanceEffect::operator new")

    NTL_RETURN(CNtlPLEntityFreeList.Alloc(PLENTITY_EFFECT))

def delete(pObj) -> "void CNtlInstanceEffect.operator":
    CNtlPLEntityFreeList.Free(PLENTITY_EFFECT, pObj)

def __init__(self):
    SetLayer(PLENTITY_LAYER_EFFECT)
    SetMinimapLayer(NTL_PLEFLAG_MINIMAP_LAYER_ONE)
    SetClassType(PLENTITY_EFFECT)

    NTL_ASSERTE(m_svSystem.empty())

    m_pResourceEffect = None
    m_fLifeTime = 0.

    m_bAutoDelete = True

    m_fAnimSpeed = 1.

    RwMatrixSetIdentity(m_matWorld)

    m_vModelScale.x = 1.
    m_vModelScale.y = 1.
    m_vModelScale.z = 1.

    m_vModelAngle.x = 0.
    m_vModelAngle.y = 0.
    m_vModelAngle.z = 0.

    m_vWorldPosition.x = 0.
    m_vWorldPosition.y = 0.
    m_vWorldPosition.z = 0.

    m_pVisibleBVClump = None
    m_bApplyScale = True
    m_bIsCulling = False
    m_fNotUpdateTime = 0.0

    ZeroMemory(m_BoundingSphere, len(m_BoundingSphere))

    # #ifndef dNTL_WORLD_CULLING_NEW  (preprocessor? i barely know her)
    GetNtlPLCullingScheduler().AddCulling(self)
    # #endif

def __del__(self):
    # #ifndef dNTL_WORLD_CULLING_NEW
    GetNtlPLCullingScheduler().RemoveCulling(GetClassType(), self)
    # #endif

#
# Effect 생성
def Create(self, pParam) -> "RwBool":
    #SetVisibleBoundingVolume(true);
    return True

#
# Effect Destroy
def Destroy(self) -> None:
    m_PLSound.Destroy()

    it: "svdef_InstanceComponentSystem.iterator" = None
    for it in range(m_svSystem.begin(), m_svSystem.end()):
        CNtlEffectSystemFreeList.DeleteSystem(*it)
    m_svSystem.clear()

    #m_pVisibleBVClump
    if m_pVisibleBVClump != None:
        RpWorldRemoveClump(CNtlPLGlobal.m_pRpWorld, m_pVisibleBVClump.GetClump())
        CNtlPLResourceManager.GetInstance().UnLoad(m_pVisibleBVClump)

#
# Property를 Effect에 적용을 한다.
# \param pData Property Data
def SetProperty(self, pData) -> "RwBool":
    pResourceEffect = pData

    m_pResourceEffect = pResourceEffect
    m_fLifeTime = 0.

    m_bReady = True
    m_bShow = True

    CreateSystem(pResourceEffect, m_matWorld)

    m_bAutoDelete = pResourceEffect.IsAutoDelete()

    # Sound를 Play한다.
    if strlen(pResourceEffect.m_EffectSound.chSoundName) > 0:
        nCnt = 1
        strSoundFileName: "str" = None

        if strlen(pResourceEffect.m_EffectSound.chSoundName4) > 0:
            nCnt = 4
        elif strlen(pResourceEffect.m_EffectSound.chSoundName3) > 0:
            nCnt = 3
        elif strlen(pResourceEffect.m_EffectSound.chSoundName2) > 0:
            nCnt = 2

        match NtlRandomNumber(1, nCnt):
            case 1:
                strSoundFileName = pResourceEffect.m_EffectSound.chSoundName
            break
            case 2:
                strSoundFileName = pResourceEffect.m_EffectSound.chSoundName2
            break
            case 3:
                strSoundFileName = pResourceEffect.m_EffectSound.chSoundName3
            break
            case 4:
                strSoundFileName = pResourceEffect.m_EffectSound.chSoundName4
            break

        fSoundPitch = CNtlMath.Interpolation(pResourceEffect.m_EffectSound.fSoundPitchMin, pResourceEffect.m_EffectSound.fSoundPitchMax, NtlRandomNumber(0.0, 1.0))

        m_PLSound.PlayEffectSound(strSoundFileName.c_str(), pResourceEffect.m_EffectSound.bLoop, pResourceEffect.m_EffectSound.fSoundVolume, pResourceEffect.m_EffectSound.fSoundDist, pResourceEffect.m_EffectSound.fSoundDecayDist, fSoundPitch)

    # Bounding sphere calculation
    CalcBoundingSphere()

    return True

#
# Effect를 생성을 한다.
# \param matRender: Effect Local Matrix
def CreateSystem(self, pResourceEffect, matRender) -> None:
    if not pResourceEffect:
        return

    if not pResourceEffect.m_svResourceSystem.empty():
        it: "CNtlResourceEffect.svdef_ResourceComponentSystem.iterator" = None

        for it in range(pResourceEffect.m_svResourceSystem.begin(), pResourceEffect.m_svResourceSystem.end()):
            pResourceComponentSystem = (*it)

            if not pResourceComponentSystem.m_bSubSystem:
                pInstanceComponentSystem = CNtlEffectSystemFreeList.CreateSystem(pResourceComponentSystem.GetSystemType())

                NTL_ASSERTE(pInstanceComponentSystem)

                if not pInstanceComponentSystem.Create(pResourceEffect, pResourceComponentSystem, matRender):
                    pInstanceComponentSystem.Reset()
                    CNtlEffectSystemFreeList.DeleteSystem(pInstanceComponentSystem)
                    continue

                m_svSystem.push_back(pInstanceComponentSystem)

            # FadeOut System 연결 하기
            it: "svdef_InstanceComponentSystem.iterator" = None
            for it in range(m_svSystem.begin(), m_svSystem.end()):
                pSystem = (*it)
                if pSystem.m_pResourceComponentSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTFADEOUT):
                    jt: "svdef_InstanceComponentSystem.iterator" = None
                    for jt in range(m_svSystem.begin(), m_svSystem.end()):
                        pSrcSystem = (*jt)
                        if _stricmp(pSystem.m_pResourceComponentSystem.m_EmitterPrtFadeOut.strFollowSystem, pSrcSystem.m_pResourceComponentSystem.GetSystemName()) == 0:
                            pSystem.m_pFadeOutSystem = pSrcSystem
                            break

                if pSystem.GetSystemType() == CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_BEAM:
                    pBeamSystem = pSystem
                    if strlen(pBeamSystem.m_pResourceBeamSystem.m_EmitterStandard.strHeadSystem) > 0:
                        jt: "svdef_InstanceComponentSystem.iterator" = None
                        for jt in range(m_svSystem.begin(), m_svSystem.end()):
                            pSrcSystem = (*jt)
                            if _stricmp(pBeamSystem.m_pResourceBeamSystem.m_EmitterStandard.strHeadSystem, pSrcSystem.m_pResourceComponentSystem.GetSystemName()) == 0:
                                pBeamSystem.m_pHeadSystem = pSrcSystem
                                break
#
# Update the effect.
# \ param fElapsedTime The time from the previous frame to the current time
def Update(self, fElapsedTime) -> "RwBool":
    m_fLifeTime += fElapsedTime

    strname = GetName()

    if m_bShow == False or IsCulling():
        # NOTE: If it is not visible or culled, it should be updated regularly.
        m_fNotUpdateTime += fElapsedTime
        if m_fNotUpdateTime < EFFECT_NOT_UPDATE_TIME_MAX:
            return True
        else:
            fElapsedTime = m_fNotUpdateTime
            m_fNotUpdateTime = 0.0

    bRunning = False
    it: "svdef_InstanceComponentSystem.iterator" = None
    for it in range(m_svSystem.begin(), m_svSystem.end()):
        # The ComponentSystem should return False, but the Effect returns False.
        bRunning |= (*it).Update(fElapsedTime * m_fAnimSpeed)

    return bRunning

def RenderToTexture(self) -> "RwBool":
    Render()

    return CNtlPLAttach.RenderToTexture()

#
# Rendering the effect.
def Render(self) -> "RwBool":
    if not m_pResourceEffect:
        return True

    if not m_bShow or m_bIsCulling:
        return True

    # #ifdef dNTL_WORLD_CULLING_NEW
    fVisibleDistance = GetVisibleCullingDistance()
    if not CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_VISIBILTITY_DIST):
        fVisibleDistance = 512.0
    if RpNtlCameraFrustumTestSphere(RwCameraGetCurrentCamera(), m_BoundingSphere, fVisibleDistance) == rwSPHEREOUTSIDE:
        return True
    # #endif

    it: "svdef_InstanceComponentSystem.iterator" = None
    for it in range(m_svSystem.begin(), m_svSystem.end()):

        if (m_pResourceEffect and (*it).m_pResourceComponentSystem.m_bShow) or not m_pResourceEffect:
            # Soft particles: sprites fade where they meet the scene (option off: never begins).
            bSoft = NtlSoftParticles.BeginEffect((*it).GetSystemType())
            (*it).Render()
            if bSoft:
                NtlSoftParticles.EndEffect()

    # Test
    #RenderBoundingSphere();

    return True

#
# Effect World에 위치 시킨다.
# Matrix가 적용 되고 Position이 넘어오는 경우가 있다.
# Matrix에서 Positon은 크게 문제가 없으나 Scale 하고 Rotation
# Matirx와 임시 변수(Scale, Angle)과 어떻게 동기화를 시킬까?
# \param matWorld Effect를 World에 위치 시키는 Model Matrix
def SetMatrix(self, matWorld) -> None:
    RwMatrixCopy(m_matWorld, matWorld)

    # NOTE: Attached Mesh Systems receive a matrix of scaled bones for each update,
    # False, we need to convert it to the original scale.
    if not m_bApplyScale:
        RwMatrixScale(m_matWorld, CNtlMath.RwV3dInverse(m_vModelScale), rwCOMBINEPRECONCAT)

    it: "svdef_InstanceComponentSystem.iterator" = None
    for it in range(m_svSystem.begin(), m_svSystem.end()):
        (*it).SetWorldMatrix(m_matWorld)

    m_vWorldPosition = m_matWorld.pos
    m_BoundingSphere.center = m_vWorldPosition
    m_PLSound.SetPosition(m_vWorldPosition)

def GetMatrix(self) -> "RwMatrix":
    return m_matWorld

#
# ModelScale, ModelAngle, WorldPostion으로 Matrix을 구한다.
def SetTransform(self) -> None:
    RwMatrixScale( m_matWorld, m_vModelScale, rwCOMBINEREPLACE )

    RwMatrixRotate( m_matWorld, CNtlPLGlobal.m_vXAxisV3, m_vModelAngle.x, rwCOMBINEPOSTCONCAT )
    RwMatrixRotate( m_matWorld, CNtlPLGlobal.m_vYAxisV3, m_vModelAngle.y, rwCOMBINEPOSTCONCAT )
    RwMatrixRotate( m_matWorld, CNtlPLGlobal.m_vZAxisV3, m_vModelAngle.z, rwCOMBINEPOSTCONCAT )

    RwMatrixTranslate( m_matWorld, m_vWorldPosition, rwCOMBINEPOSTCONCAT )

    it: "svdef_InstanceComponentSystem.iterator" = None
    for it in range(m_svSystem.begin(), m_svSystem.end()):
        (*it).SetWorldMatrix(m_matWorld)

#
# Effect World에 위치 시킨다. m_matWorld에 위치 좌표를 넣는다.
# 그리고 임시 변수인 m_vWorldPosition도 값을 갱신 시킨다.
# \param pPos Effect가 위치 할 World의 좌표
def SetPosition(self, pPos) -> None:
    pvOldPos = RwMatrixGetPos(m_matWorld)
    vSubDist: "RwV3d" = None
    RwV3dSubMacro(vSubDist, pPos, pvOldPos)
    RwMatrixTranslate(m_matWorld, vSubDist, rwCOMBINEPOSTCONCAT)

    it: "svdef_InstanceComponentSystem.iterator" = None
    for it in range(m_svSystem.begin(), m_svSystem.end()):
        (*it).SetWorldMatrix(m_matWorld)


    m_vWorldPosition = *pPos

    #Visible Bounding Volume
    if m_pVisibleBVClump:
        pClump = m_pVisibleBVClump.GetClump()

        pFrame = RpClumpGetFrame(pClump)

        RwFrameTranslate (pFrame, m_vWorldPosition, rwCOMBINEREPLACE)

    m_PLSound.SetPosition(pPos)

    # Bounding Sphere
    m_BoundingSphere.center = m_vWorldPosition

#
# Effect의 World에서의 위치를 얻는다.
# \return RwV3d World에서의 위치
def GetPosition(self) -> "RwV3d":
    return m_matWorld.pos

#
# Effect를 Model 공간에서 회전을 시킨다.
# \param fXAngle X축 각도, Y축 각도, Z축 각도 모두(Degree -360 - 360)
def SetRotate(self, fXAngle, fYAngle, fZAngle) -> None:
    m_vModelAngle.x = fXAngle
    m_vModelAngle.y = fYAngle
    m_vModelAngle.z = fZAngle

    SetTransform()

    #Visible Bounding Volume
    if m_pVisibleBVClump:
        pClump = m_pVisibleBVClump.GetClump()
        pFrame = RpClumpGetFrame(pClump)
        pMatrix = RwFrameGetMatrix(pFrame)
        Matrix: "RwMatrix" = None

        RwMatrixSetIdentity(Matrix)
        RwMatrixRotate(Matrix, CNtlPLGlobal.m_vYAxisV3, m_vModelAngle.y, rwCOMBINEREPLACE)
        RwMatrixTranslate(Matrix, m_vWorldPosition, rwCOMBINEPOSTCONCAT)

        *pMatrix = Matrix
        RwFrameUpdateObjects(pFrame)

#
# Effect를 Model 공간에서의 회전값을 얻는다.
# \return RwV3d 각축에 대한 회전값(Degree -360 - 360)
def GetRotate(self) -> "RwV3d":
    return &m_vModelAngle

#
# Effect의 Model 공간에서의 Scale을 적용한다.
def SetScale(self, fScale) -> None:
    m_vModelScale.x = fScale
    m_vModelScale.y = fScale
    m_vModelScale.z = fScale

    m_BoundingSphere.radius *= fScale

    if m_bApplyScale:
        it: "svdef_InstanceComponentSystem.iterator" = None
        for it in range(m_svSystem.begin(), m_svSystem.end()):
            # Sets the scale of each effect system, which is overridden only in the Particle System.
            # Other effect systems can be scaled only by setting the Matrix of SetTransform (). (2007.7.19 by agebreak)
            (*it).SetScale(fScale)

#
# Effect의 Model 공간에서의 Scale 값을 얻는다.
def GetScale(self) -> "RwReal":
    return m_vModelScale.x

#
# Effect AnimSpeed를 조정한다.
def SetPlayAnimSpeed(self, fAnimSpeed) -> "RwBool":
    if fAnimSpeed < 0.:
        return False
    m_fAnimSpeed = fAnimSpeed

    return True

def SetVisibleBoundingVolume(self, bVisible) -> None:
    if bVisible:
        if m_pVisibleBVClump == None:
            m_pVisibleBVClump = CNtlPLResourceManager.GetInstance().LoadClump("Tool/SABER/Mesh/Effect_Dummy.dff", None)
            if m_pVisibleBVClump:
                RpNtlClumpSetData( m_pVisibleBVClump.GetClump(), self )
                RpWorldAddClump(CNtlPLGlobal.m_pRpWorld, m_pVisibleBVClump.GetClump())


                if m_pVisibleBVClump:
                    pClump = m_pVisibleBVClump.GetClump()

                    pFrame = RpClumpGetFrame(pClump)

                    RwFrameTranslate (pFrame, m_vWorldPosition, rwCOMBINEREPLACE)

    else:
        if m_pVisibleBVClump:
            RpWorldRemoveClump(CNtlPLGlobal.m_pRpWorld, m_pVisibleBVClump.GetClump())
            CNtlPLResourceManager.GetInstance().UnLoad(m_pVisibleBVClump)
            m_pVisibleBVClump = None

def SetAlpha(self, byValue) -> None:
    it: "svdef_InstanceComponentSystem.iterator" = None
    for it in range(m_svSystem.begin(), m_svSystem.end()):
        (*it).SetAlpha(byValue)

def AddComponentSystem(self, pComponentSystem) -> None:
    if not pComponentSystem:
        return

    m_svSystem.push_back(pComponentSystem)

def Finish(self) -> None:
    # 내부적으로는 ComponentSystem들의 Stop을 호출한다.

    it: "svdef_InstanceComponentSystem.iterator" = None
    for it in range(m_svSystem.begin(), m_svSystem.end()):
        # 모두 False를 반환하면 설정된 Finish 동작이 없다는 것이다.
        (*it).Finish()

def SetVisible(self, bVisible) -> None:
    m_bShow = bVisible

# 스케일 적용 유무를 설정한다
def SetApplyScale(self, bApply) -> None:
    m_bApplyScale = bApply

def SetPostEffect_CenterFixEnable(self, bEnable) -> None:
    for each(CNtlInstanceComponentSystem* pSystem in m_svSystem)
        if pSystem and pSystem.GetSystemType() == CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_POST_EFFECT:
            pPostEffect = pSystem
            pPostEffect.SetCenterFixEnable(bEnable)

def SetAttachParent(self, pPLAttachEntity) -> None:
    for each(CNtlInstanceComponentSystem* pSystem in m_svSystem)
        if pSystem:
            pSystem.m_pAttachParent = pPLAttachEntity

    CNtlPLAttach.SetAttachParent(pPLAttachEntity)

def RenderBoundingSphere(self) -> None:
    CalcBoundingSphere()
    Helper_ClumpWorldBoundingSphereRender(m_BoundingSphere)

def CalcBoundingSphere(self) -> None:
    m_BoundingSphere.center = GetPosition()

    if m_pResourceEffect.m_EffectBoundingSphere.bDisableAuto:
        # 정의된 바운딩 스피어 사용
        m_BoundingSphere.radius = m_pResourceEffect.m_EffectBoundingSphere.fRadius
    else:
        # Use auto-generated bounding sphere
        pBoundingSphere = None
        vLength = ZeroAxis

        for each(CNtlInstanceComponentSystem* pSystem in m_svSystem)
            pBoundingSphere = pSystem.GetBoundingSphere()
            if not pBoundingSphere:
                continue

            vLength = m_BoundingSphere.center - pBoundingSphere.center
            m_BoundingSphere.radius = RwV3dLength(vLength)
            m_BoundingSphere.radius += pBoundingSphere.radius

# #ifndef dNTL_WORLD_CULLING_NEW
def CullingTest(self, pCamera) -> "RwBool":
    pCullScheduling = GetNtlPLCullingScheduler()
    if pCullScheduling:
        pCullScheduling.IncAtomicOperator(PLENTITY_EFFECT)

    # #ifdef dNTL_WORLD_TOOL_MODE
    if not CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_VISIBILTITY_DIST):
        if RwCameraFrustumTestSphere(pCamera, m_BoundingSphere) == rwSPHEREOUTSIDE:
            m_bIsCulling = True
        else:
            m_bIsCulling = False
        return m_bIsCulling
    # #endif
    if RpNtlCameraFrustumTestSphere(pCamera, m_BoundingSphere, m_fVisibleCullingDistance) == rwSPHEREOUTSIDE:
        m_bIsCulling = True
    else:
        m_bIsCulling = False

    return m_bIsCulling
# #endif

def IsVisible(self, uiFlags=0xFFFFFFFF*/) -> "RwBool":
    bReturn = __super.IsVisible(uiFlags)

    if uiFlags & NTL_PLEFLAG_CULLED_CAMERA_FRUSTUM_OUT:
        bReturn &= not IsCulling()

    return bReturn

def GetMemoryUseSize(self) -> "RwUInt32":
    uiMemoryUseSize = len(CNtlInstanceEffect)

    for each(CNtlInstanceComponentSystem* pSystem in m_svSystem)
        if pSystem:
            uiMemoryUseSize += pSystem.GetMemoryUseSize()

    return uiMemoryUseSize

# #ifdef dNTL_WORLD_TOOL_MODE

def SaveSwapFile(self, x, y, z) -> None:
    vSectorPos: "RwV3d" = None

    vSectorPos.x = x
    vSectorPos.y = y
    vSectorPos.z = z

    iSectorIdx = GetSceneManager().GetWorld().GetWorldFieldMgr().GetSectorIdx(vSectorPos)
    if iSectorIdx != -1:
        pSector = &GetSceneManager().GetWorld().GetWorldFieldMgr().m_pSectors[iSectorIdx]

        _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
        if _chdir("swap") == -1:
            _mkdir("swap")
            _chdir("swap")

        if _chdir("eff") == -1:
            _mkdir("eff")
            _chdir("eff")

        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.eff", iSectorIdx)

        pFile: "FILE" = None
        if fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
            DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            return

        iNum = RwInt32(pSector.m_vecNtlPLEntityEffect.size())

        fwrite(iNum, len(RwInt32), 1, pFile)
        for i in range(0, iNum):
            pEffect = CNtlInstanceEffect(pSector.m_vecNtlPLEntityEffect.at(i))

            uiMinimapLayer = pEffect.GetMinimapLayer()
            fwrite(uiMinimapLayer, len(RwUInt32), 1, pFile)

        fclose(pFile)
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
        _chdir("eff")

        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.eff", iSectorIdx)

        pFile: "FILE" = None
        if fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "rb"):
            DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
            _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
            return

        iNum: "RwInt32" = None

        fread(iNum, len(RwInt32), 1, pFile)

        for i in range(0, iNum):
            pEffect = CNtlInstanceEffect(pSector.m_vecNtlPLEntityEffect.at(i))

            uiMinimapLayer = 0x00000000
            fread(uiMinimapLayer, len(RwUInt32), 1, pFile)
            pEffect.SetMinimapLayer(uiMinimapLayer)

        fclose(pFile)
        _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
# #endif

def LoadFromFile(self, pFile) -> "RwBool":
    fVisibilityDistance: "RwReal" = None
    fread(fVisibilityDistance, len(RwReal), 1, pFile)
    SetVisibleCullingDistance(fVisibilityDistance)

    return True

def SaveIntoFile(self, pFile) -> "RwBool":
    fVisibilityDistance = GetVisibleCullingDistance()
    fwrite(fVisibilityDistance, len(RwReal), 1, pFile)

    return True

def SkipToFile(self, pFile) -> "RwInt32":
    .fseek(pFile, len(RwReal), SEEK_CUR)  # visibility distance

    return .ftell(pFile)
def SaveIntoFileFromFileMem(self, pFile, pFileMem) -> "BYTE":
    fwrite(pFileMem, len(RwReal), 1, pFile)
    pFileMem += len(RwReal)

    return pFileMem

def SkipToFileMem(self, pFileMem) -> "BYTE":
    pFileMem += len(RwReal)

    return pFileMem
