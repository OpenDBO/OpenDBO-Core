# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlInstanceParticleSystem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlInstanceParticleSystem.cpp` (1035 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ..ntlinstanceparticlesystem import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

from ..ntleffectsystemfreelist import *  # noqa: F403 (it is fine)

from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)

def NtlStdParticleUpdateCB(emt, prtBatch, __RWUNUSED__) -> "RpPrtStdParticleBatch": ...

PARTICLEPROP = lambda _ptr, _offset: (((_ptr)) + (_offset))
RPPRTSTDPROP = lambda _ptr, _offset: (((_ptr)) + (_offset))

emtPTank = None
emtStd = None
g_nVelocityOffset = 0
g_fElapsedTime1 = 0
g_vOrbitPoint: "RwV3d" = None

def NtlValidParticleVector(v) -> "RwBool":
    return v.x == v.x and v.y == v.y and v.z == v.z and
    v.x > -1000000.0 and v.x < 1000000.0 and
    v.y > -1000000.0 and v.y < 1000000.0 and
    v.z > -1000000.0 and v.z < 1000000.0

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pEmitterPrtMatrix(NULL)
    m_pEmitter = None
    m_pEmitterStandard = None

    m_pEmitterClass = None
    m_pParticleClass = None

    m_pAtomic = None
    m_pTankProperties = None
    m_pTrailSystem = None


    ZeroMemory(m_vPosPrev, len(m_vPosPrev))
    ZeroMemory(m_vPosDelta, len(m_vPosDelta))

    Init()

def __del__(self):
    Delete()


def new(size) -> "void* CNtlInstanceParticleSystem.operator":
    NTL_FUNCTION("CNtlInstanceEffect::operator new")

    NTL_RETURN(CNtlEffectSystemFreeList.Alloc(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_PARTICLE))

def delete(pObj) -> "void CNtlInstanceParticleSystem.operator":
    CNtlEffectSystemFreeList.Free(CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_PARTICLE, pObj)

#------------------------------------------------------------------
#	FuncName	: Init
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Init(self) -> None:
    CNtlInstanceComponentSystem.Init()

    m_pResourceParticleSystem = None

    NTL_ASSERTE(m_pEmitterClass == None)
    NTL_ASSERTE(m_pParticleClass == None)

    NTL_ASSERTE(m_pAtomic == None)
    NTL_ASSERTE(m_pTankProperties == None)

    m_nVelocityOffset = 0

    m_fHurricaneLifeTime = 0.
    m_fHurricaneDeltaTime = 0.

    m_pStandardTexture = None

    m_uiMemoryUseSize += len(CNtlInstanceParticleSystem)

#------------------------------------------------------------------
#	FuncName	: Delete
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Reset(self) -> None:
    Delete()

#------------------------------------------------------------------
#	FuncName	: Delete
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Delete(self) -> None:
    NTL_DELETE(m_pTrailSystem)

    if m_pTankProperties != None:
        if m_pTankProperties.pTank != None:
            RpPTankAtomicSetTexture(m_pTankProperties.pTank, None)
    if m_pEmitterStandard != None:
        # NOTE: m_pEmitterStandard->texture is the SAME pointer as m_pStandardTexture
        # (both are set from CreateTexture() in Create()). It is released by
        # CNtlInstanceComponentSystem::Delete() below. Unloading it here double-frees
        # the texture once the atomic (tank) releases its own material reference.
        m_pEmitterStandard.texture = None

    if None != m_pAtomic:
        pFrame = RpAtomicGetFrame(m_pAtomic)
        if None != pFrame:
            RpAtomicSetFrame(m_pAtomic, None)
            RwFrameDestroy(pFrame)
        RpAtomicDestroy(m_pAtomic)
        m_pAtomic = None
    if None != m_pEmitterClass:
        RpPrtStdEClassDestroy(m_pEmitterClass)
        m_pEmitterClass = None
        m_pTankProperties = None
    if None != m_pParticleClass:
        RpPrtStdPClassDestroy(m_pParticleClass)
        m_pParticleClass = None
    m_pEmitter = None
    m_pEmitterStandard = None

    CNtlInstanceComponentSystem.Delete()

#------------------------------------------------------------------
#	FuncName	: Create
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Create(self, pResourceEffect, pResourceComponentSystem, matWorld) -> "RwBool":
    CNtlInstanceComponentSystem.Create(pResourceEffect, pResourceComponentSystem, matWorld)

    m_pResourceParticleSystem = pResourceComponentSystem

    if not m_pResourceParticleSystem.CreateParticleClass(m_pEmitterClass, m_pParticleClass):
        return False

    m_pAtomic = RpPrtStdAtomicCreate(m_pEmitterClass, None)
    if None == m_pAtomic:
        return False

    nOffset = 0

    # Get the emitter Pointer
    m_pEmitter = RpPrtStdAtomicGetEmitter(m_pAtomic)

    # Set particle class and particle batch size
    RpPrtStdEmitterSetPClass(m_pEmitter, m_pParticleClass, m_pResourceParticleSystem.m_nParticleBatchMaxCount)

    # Get the Emitter Standard properties pointer
    nOffset = RpPrtStdPropTabGetPropOffset(m_pEmitterClass.propTab, rpPRTSTDPROPERTYCODEEMITTERSTANDARD)
    m_pEmitterStandard = ((m_pEmitter) + nOffset)
    # Standard Resource Data Copy
    memcpy(m_pEmitterStandard, m_pResourceParticleSystem.m_EmitterStandard, len(RpPrtStdEmitterStandard))


    if not m_pResourceParticleSystem.ResourceDataCopy(m_pEmitterClass, m_pEmitter):
        return False

    # rpPRTSTDEMITTERDATAFLAGPRTMATRIX It is an error to use attributes and Sub systems together.
    if not m_pResourceParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTMATRIX) and m_pResourceParticleSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGPRTEMITTER) and not m_pResourceParticleSystem.m_strSubSystem.empty():
        pSubSystem = pResourceEffect.GetResourceSystem(m_pResourceParticleSystem.m_strSubSystem.c_str())
        if pSubSystem != None:
            NTL_ASSERTE(pSubSystem)
            NTL_ASSERTE(pSubSystem.GetSystemType() == CNtlResourceComponentSystem.RESOURCE_SYSTEMTYPE_PARTICLE)

            subEmitter = SubEmitterCreate(pSubSystem)
            subEmitter.flag &= ~rpPRTSTDEMITTERFLAGEMIT
            m_pEmitter = RpPrtStdEmitterAddEmitter(subEmitter, m_pEmitter)

    nOffset = RpPrtStdPropTabGetPropOffset(m_pEmitterClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPTANK)
    m_pTankProperties = ((m_pEmitter) + nOffset)

    m_nVelocityOffset = RpPrtStdPropTabGetPropOffset(m_pParticleClass.propTab, rpPRTSTDPROPERTYCODEPARTICLEVELOCITY)


    # Setup a frame for the emitter
    #SetWorldMatrix(matWorld); // this crashes
    frame = RwFrameCreate()
    RwFrameTransform(frame, m_matRender, rwCOMBINEREPLACE)
    RpAtomicSetFrame(m_pAtomic, frame)

    # Put GetTickCount in the seed to make it random
    m_pEmitterStandard.seed = GetTickCount()

    if not m_pResourceParticleSystem.m_strTextureName.empty():
        m_pCurrentTexture = m_pStandardTexture = CreateTexture(m_pResourceParticleSystem.m_strTextureName)
        m_pEmitterStandard.texture = m_pCurrentTexture

    if m_pResourceParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTORBITPOINT):
        prtCB = [None] * 2  # was RpPrtStdParticleCallBackArray[2]
        for j in range(0, 2):
            for i in range(0, rpPRTSTDPARTICLECALLBACKMAX):
                prtCB[j][i] = None

        prtCB[1][rpPRTSTDPARTICLECALLBACKUPDATE] = RpPrtStdParticleStdUpdateCB
        prtCB[0][rpPRTSTDPARTICLECALLBACKUPDATE] = NtlStdParticleUpdateCB

        RpPrtStdPClassSetCallBack(m_pParticleClass, 2, prtCB)

    # Trail Action
    if m_pResourceParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGTRAIL):
        m_pTrailSystem = NTL_NEW CNtlInstanceTrailSystem()
        m_pTrailSystem.Create(self, m_pResourceParticleSystem.m_EmitterTrail)
        m_uiMemoryUseSize += m_pTrailSystem.GetMemoryUseSize()

    # Accept the Matrix pointer.
    if m_pResourceParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTMATRIX):
        nOffset = RpPrtStdPropTabGetPropOffset(m_pEmitterClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRTMATRIX)
        m_pEmitterPrtMatrix = ((m_pEmitter) + nOffset)
        m_vOrgAt = m_pEmitterPrtMatrix.prtPosMtxAt
        m_vOrgUp = m_pEmitterPrtMatrix.prtPosMtxUp

    # Low Spec
    if CNtlInstanceEffect.GetLowSpecEnable():
        m_pEmitterStandard.emtEmitGap *= 1.0 / CNtlInstanceEffect.GetLowSpecRatio()

    return True

#------------------------------------------------------------------
#	FuncName	: Stop
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Stop(self) -> None:
    # update 가 더 이상 필요 없으면 생성되는 파티클갯수를 0으로 해 버린다
    m_pEmitterStandard.emtPrtEmit = 0
    m_pEmitterStandard.emtPrtEmitBias = 0
    m_fFadeOutTime = 0.
    m_bUpdate = False
    m_bStart = False

def SubEmitterCreate(self, pResourceSystem) -> "RpPrtStdEmitter":
    if pResourceSystem == None:
        return None

    eClass: "RpPrtStdEmitterClass" = None
    pClass: "RpPrtStdParticleClass" = None
    emitter: "RpPrtStdEmitter" = None
    emtStd: "RpPrtStdEmitterStandard" = None

    if not pResourceSystem.CreateParticleClass(eClass, pClass):
        return None

    nOffset: "RwInt32" = None

    emitter = RpPrtStdEmitterCreate(eClass, None)

    # Set particle class and particle batch size
    RpPrtStdEmitterSetPClass(emitter, pClass, pResourceSystem.m_nParticleBatchMaxCount)

    nOffset = RpPrtStdPropTabGetPropOffset(eClass.propTab, rpPRTSTDPROPERTYCODEEMITTERSTANDARD)
    emtStd = ((emitter) + nOffset)

    if not pResourceSystem.ResourceDataCopy(eClass, emitter):
        return False

    memcpy(emtStd, pResourceSystem.m_EmitterStandard, len(RpPrtStdEmitterStandard))
    if not pResourceSystem.m_strTextureName.empty():
        emtStd.texture = CreateTexture(pResourceSystem.m_strTextureName)
    emtStd.seed = GetTickCount()

    return emitter


#------------------------------------------------------------------
#	FuncName	: Update
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update(self, fElapsedTime) -> "RwBool":
    CNtlInstanceComponentSystem.Update(fElapsedTime)

    if m_pResourceParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTORBITPOINT):
        emtStd = m_pEmitterStandard
        emtPTank = m_pTankProperties
        g_nVelocityOffset = m_nVelocityOffset
        g_fElapsedTime1 = fElapsedTime
        g_vOrbitPoint = m_pResourceParticleSystem.m_EmitterPrtOrbitPoint.point

    m_fLifeTime += fElapsedTime
    if m_bStart:
        if m_pResourceParticleSystem.m_fStartTime < m_fLifeTime:
            m_bStart = False
            m_bReady = True
            m_bUpdate = True

            # 스타트가 되면 라이프 타임을 초기화 한다.
            m_fLifeTime = fElapsedTime
        else:
            return True


    if m_bUpdate and m_pResourceParticleSystem.m_bEternity == False and m_fLifeTime >= m_pResourceParticleSystem.m_fLifeTime:
        Stop()


    if m_bReady:
        # spline
        if m_pSplinePath != None:
            SetWorldMatrix(m_matWorld)
            m_pSplinePath.FrameAnimation(m_fLifeTime, m_matPathWorld, m_pResourceParticleSystem.m_EmitterPrtSplinePath.loop, m_pResourceParticleSystem.m_EmitterPrtSplinePath.useRotate, GetScale())

            RwMatrixMultiply(m_matPathRender, m_matPathWorld, m_pResourceParticleSystem.m_matPathWorld)

            m_matTempRender = m_matRender
            RwMatrixMultiply(m_matRender, m_matPathRender, m_matTempRender)

            pFrame = RpAtomicGetFrame(m_pAtomic)
            RwFrameTransform(pFrame, m_matRender, rwCOMBINEREPLACE)

        # Hurricane
        elif m_pResourceParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTHURRICANE):
            m_fHurricaneDeltaTime += fElapsedTime
            fAngle = m_pResourceParticleSystem.m_EmitterPrtHurricane.revolutionAngle / 360.
            while m_fHurricaneDeltaTime > fAngle:
                m_fHurricaneLifeTime += fAngle
                m_fHurricaneDeltaTime -= fAngle
                vPosition: "RwV3d" = None
                BuildHurricanePoint(vPosition, m_fHurricaneLifeTime)

                SetWorldMatrix(m_matWorld)

                matHurricane: "RwMatrix" = None
                RwMatrixTranslate(matHurricane, vPosition, rwCOMBINEREPLACE)

                m_matTempRender = m_matRender
                RwMatrixMultiply(m_matRender, m_matTempRender, matHurricane)

                pFrame = RpAtomicGetFrame(m_pAtomic)
                RwFrameTransform(pFrame, m_matRender, rwCOMBINEREPLACE)

                RpPrtStdAtomicUpdate(m_pAtomic, fAngle)

        #// Follow Particles Update
        if m_pResourceParticleSystem.IsEmitterDataFlag(NTLrpPRTADVEMITTERDATAFLAGFOLLOW):
            UpdateFollow()


        if m_pResourceParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTMATRIX):
            if m_pResourceParticleSystem.IsEmitterDataFlag(NTLrpPRTSTDEMITTERDATAFLAGPRTYBILLBOARD) or m_pResourceParticleSystem.IsEmitterDataFlag(NTLrpPRTSTDEMITTERDATAFLAGPRTXBILLBOARD) or m_pResourceParticleSystem.IsEmitterDataFlag(NTLrpPRTSTDEMITTERDATAFLAGPRTZBILLBOARD):
                UpdateBillboard()

            #UpdateRotate();

        # Render Ware Paricle System Update
        RpPrtStdAtomicUpdate(m_pAtomic, fElapsedTime)

        if m_pResourceParticleSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTITEXTURES):
            if UpdateMultiTexture(fElapsedTime):
                RpPTankAtomicSetTexture(m_pTankProperties.pTank, m_pCurrentTexture)

        # Trail Aciton
        if m_pResourceParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGTRAIL):
            if m_pTrailSystem:
                m_pTrailSystem.Update(fElapsedTime)

    if m_bUpdate == False:
        if m_pEmitter.prtActive <= 0:
            m_bReady = False
            return False

    # 바운딩 박스 계산
    if CNtlResourceEffect.m_bUpdateBoundingSphere:
        m_pResourceParticleSystem.SetBoundingSphereRadius(RpAtomicGetWorldBoundingSphere(m_pAtomic).radius)

    return m_bReady

#------------------------------------------------------------------
#	FuncName	: Render
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Render(self) -> "RwBool":
    if not m_bReady or not m_bVisible:
        return True

    if m_pResourceParticleSystem.m_bAlphaBlend:
        RpPTankAtomicSetVertexAlpha(m_pTankProperties.pTank, True)
        RpPTankAtomicSetBlendModes(m_pTankProperties.pTank, m_pResourceParticleSystem.m_nSrcBlend, m_pResourceParticleSystem.m_nDestBlend)
        BeginEffectParticleSystemState()

    # 2Side
    if m_pResourceParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTMATRIX):
        BeginNtlAtomicTwoSideState()

    # Z Write
    if m_pResourceParticleSystem.IsEmitterDataFlag(NTLrpPRTSTDEMITTERDATAFLAGPRTZWRITE):
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)
        RwD3D9SetRenderState(D3DRS_DEPTHBIAS, *((DWORD*)&m_pResourceParticleSystem.m_fDepthBias))

    RpAtomicRender(m_pAtomic)

    if m_pResourceParticleSystem.IsEmitterDataFlag(NTLrpPRTSTDEMITTERDATAFLAGPRTZWRITE):
        RwD3D9SetRenderState(D3DRS_DEPTHBIAS, 0x00000000)

    # 2Side
    if m_pResourceParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTMATRIX):
        EndNtlAtomicTwoSideState()

    if m_pResourceParticleSystem.m_bAlphaBlend:
        EndEffectParticleSystemState()
        RpPTankAtomicSetVertexAlpha(m_pTankProperties.pTank, False)
        RpPTankAtomicSetBlendModes(m_pTankProperties.pTank, rwBLENDSRCALPHA, rwBLENDINVSRCALPHA)


    # Trail Action Render
    if m_pResourceParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGTRAIL):
        if m_pTrailSystem:
            m_pTrailSystem.Render()

    return True

#------------------------------------------------------------------
#	FuncName	: SetWorldMatrix
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetWorldMatrix(self, matWorld) -> None:
    CNtlInstanceComponentSystem.SetWorldMatrix(matWorld)

    if m_pAtomic != None:
        pFrame = RpAtomicGetFrame(m_pAtomic)


        RwFrameTransform(pFrame, m_matRender, rwCOMBINEREPLACE)

        UpdateRotate()
        RwFrameUpdateObjects(pFrame)

#------------------------------------------------------------------
#	FuncName	: BuildHurricanePoint
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def BuildHurricanePoint(self, vPosition, fLifeTime) -> None:
    constant = (2.0 * rwPI) * (fLifeTime * m_pResourceParticleSystem.m_EmitterPrtHurricane.revolutionCount)

    vPosition.x = RwCos(constant) * m_pResourceParticleSystem.m_EmitterPrtHurricane.radius
    vPosition.y = RwSin(constant) * m_pResourceParticleSystem.m_EmitterPrtHurricane.radius
    vPosition.z = fLifeTime * m_pResourceParticleSystem.m_EmitterPrtHurricane.fSpeed

#
# Follow 파티클의 위치를 갱신한다.
def UpdateFollow(self) -> None:
    if not (m_vPosPrev.x == 0.0 and m_vPosPrev.y == 0.0 and m_vPosPrev.z == 0.0):
        m_vPosDelta = m_matRender.pos - m_vPosPrev

    m_vPosPrev = m_matRender.pos

    if not m_pTankProperties.pTank:
        return

    if m_vPosDelta.x != 0.0 or m_vPosDelta.y != 0.0 or m_vPosDelta.z != 0.0:
        posLock: "RpPTankLockStruct" = None
        if RpPTankAtomicLock(m_pTankProperties.pTank, posLock, rpPTANKLFLAGPOSITION, rpPTANKLOCKWRITE):
            for i in range(0, m_pTankProperties.numPrt):
                pos = posLock.data

                *pos += m_vPosDelta

                posLock.data += posLock.stride

            m_vPosDelta.x = 0.0
            m_vPosDelta.y = 0.0
            m_vPosDelta.z = 0.0
            RpPTankAtomicUnlock(m_pTankProperties.pTank)

def UpdateBillboard(self) -> None:
    if not m_pTankProperties.pTank:
        return

    posLock: "RpPTankLockStruct" = None
    if RpPTankAtomicLock(m_pTankProperties.pTank, posLock, rpPTANKLFLAGMATRIX, rpPTANKLOCKWRITE):
        matCamera = *RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))

        for i in range(0, m_pTankProperties.numPrt):
            vCameraPos = *RwMatrixGetPos(matCamera)
            pMatParticle = posLock.data

            vParticlePos = *RwMatrixGetPos(pMatParticle)
            vAtParticle = *RwMatrixGetAt(pMatParticle)

            if not NtlValidParticleVector(vParticlePos) or not NtlValidParticleVector(vAtParticle):
                posLock.data += posLock.stride
                continue

            fRightScale = RwV3dLength(RwMatrixGetRight(pMatParticle))
            fUpScale = RwV3dLength(RwMatrixGetUp(pMatParticle))
            if fRightScale != fRightScale or fUpScale != fUpScale or fRightScale > 1000.0 or fUpScale > 1000.0:
                RwMatrixSetIdentity(pMatParticle)
                *RwMatrixGetPos(pMatParticle) = vParticlePos
                posLock.data += posLock.stride
                continue

            RwMatrix matParticle, matBillboard

            if m_pResourceParticleSystem.IsEmitterDataFlag(NTLrpPRTSTDEMITTERDATAFLAGPRTYBILLBOARD):
                vAtParticle.y = 0.0
                if not NtlValidParticleVector(vAtParticle) or RwV3dLength(vAtParticle) <= 0.0001:
                    posLock.data += posLock.stride
                    continue


                RwV3dNormalize(vAtParticle, vAtParticle)
                vRightParticle: "RwV3d" = None
                RwV3dCrossProduct(vRightParticle, vAtParticle, YAxis)
                RwV3dNormalize(vRightParticle, vRightParticle)

                # 파티클의 At 방향을 가지고 파티클의 기본축 행렬을 만든다.
                matParticle = *pMatParticle
                *RwMatrixGetAt(matParticle) = vAtParticle
                *RwMatrixGetRight(matParticle) = vRightParticle
                *RwMatrixGetUp(matParticle) = YAxis
                *RwMatrixGetPos(matParticle) = ZeroAxis

                vCameraPos.y = 0.0
                vParticlePosTemp = vParticlePos
                vParticlePosTemp.y = 0.0
                vAt = vCameraPos - vParticlePosTemp
                if not NtlValidParticleVector(vAt) or RwV3dLength(vAt) <= 0.0001:
                    posLock.data += posLock.stride
                    continue
                RwV3dNormalize(vAt, vAt)

                vRight: "RwV3d" = None
                RwV3dCrossProduct(vRight, vAt, YAxis)
                RwV3dNormalize(vRight, vRight)

                matBillboard = *pMatParticle
                *RwMatrixGetAt(matBillboard) = vAt
                *RwMatrixGetRight(matBillboard) = vRight
                *RwMatrixGetUp(matBillboard) = YAxis
                *RwMatrixGetPos(matBillboard) = ZeroAxis
            elif m_pResourceParticleSystem.IsEmitterDataFlag(NTLrpPRTSTDEMITTERDATAFLAGPRTXBILLBOARD):
                vAtParticle.x = 0.0
                if not NtlValidParticleVector(vAtParticle) or RwV3dLength(vAtParticle) <= 0.0001:
                    posLock.data += posLock.stride
                    continue


                RwV3dNormalize(vAtParticle, vAtParticle)
                vRightParticle: "RwV3d" = None
                RwV3dCrossProduct(vRightParticle, vAtParticle, XAxis)
                RwV3dNormalize(vRightParticle, vRightParticle)

                # 파티클의 At 방향을 가지고 파티클의 기본축 행렬을 만든다.
                matParticle = *pMatParticle
                *RwMatrixGetAt(matParticle) = vAtParticle
                *RwMatrixGetRight(matParticle) = vRightParticle
                *RwMatrixGetUp(matParticle) = XAxis
                *RwMatrixGetPos(matParticle) = ZeroAxis

                vCameraPos.x = 0.0
                vParticlePosTemp = vParticlePos
                vParticlePosTemp.x = 0.0
                vAt = vCameraPos - vParticlePosTemp
                if not NtlValidParticleVector(vAt) or RwV3dLength(vAt) <= 0.0001:
                    posLock.data += posLock.stride
                    continue
                RwV3dNormalize(vAt, vAt)

                vRight: "RwV3d" = None
                RwV3dCrossProduct(vRight, vAt, XAxis)
                RwV3dNormalize(vRight, vRight)

                matBillboard = *pMatParticle
                *RwMatrixGetAt(matBillboard) = vAt
                *RwMatrixGetRight(matBillboard) = vRight
                *RwMatrixGetUp(matBillboard) = XAxis
                *RwMatrixGetPos(matBillboard) = ZeroAxis
            elif m_pResourceParticleSystem.IsEmitterDataFlag(NTLrpPRTSTDEMITTERDATAFLAGPRTZBILLBOARD):
                vAtParticle.z = 0.0
                if not NtlValidParticleVector(vAtParticle) or RwV3dLength(vAtParticle) <= 0.0001:
                    posLock.data += posLock.stride
                    continue


                RwV3dNormalize(vAtParticle, vAtParticle)
                vRightParticle: "RwV3d" = None
                RwV3dCrossProduct(vRightParticle, vAtParticle, ZAxis)
                RwV3dNormalize(vRightParticle, vRightParticle)

                # 파티클의 At 방향을 가지고 파티클의 기본축 행렬을 만든다.
                matParticle = *pMatParticle
                *RwMatrixGetAt(matParticle) = vAtParticle
                *RwMatrixGetRight(matParticle) = vRightParticle
                *RwMatrixGetUp(matParticle) = ZAxis
                *RwMatrixGetPos(matParticle) = ZeroAxis

                vCameraPos.z = 0.0
                vParticlePosTemp = vParticlePos
                vParticlePosTemp.z = 0.0
                vAt = vCameraPos - vParticlePosTemp
                if not NtlValidParticleVector(vAt) or RwV3dLength(vAt) <= 0.0001:
                    posLock.data += posLock.stride
                    continue
                RwV3dNormalize(vAt, vAt)

                vRight: "RwV3d" = None
                RwV3dCrossProduct(vRight, vAt, ZAxis)
                RwV3dNormalize(vRight, vRight)

                matBillboard = *pMatParticle
                *RwMatrixGetAt(matBillboard) = vAt
                *RwMatrixGetRight(matBillboard) = vRight
                *RwMatrixGetUp(matBillboard) = ZAxis
                *RwMatrixGetPos(matBillboard) = ZeroAxis
            else:
                break

            # A * M = B
            # M = A(-1) * B
            # 기본축 행렬을 빌보드 행렬로 변환하는 변환행렬을 구한다.
            matTemp = matParticle
            # NOTE: the axes above are unit vectors, but the flags were copied
            # from the PTank buffer (garbage from RwMalloc). RwMatrixInvert/
            # RwMatrixMultiply branch on those flags; a stale identity bit set
            # makes them skip the actual math and the billboard ends up with a
            # wrongly-rotated, huge quad that depends on the camera angle.
            # Set the type explicitly so the inversion is always exact.
            rwMatrixSetFlags(matParticle, rwMATRIXTYPEORTHONORMAL)
            rwMatrixSetFlags(matBillboard, rwMATRIXTYPEORTHONORMAL)
            rwMatrixSetFlags(matTemp, rwMATRIXTYPEORTHONORMAL)
            if RwMatrixInvert(matParticle, matTemp) == None:
                posLock.data += posLock.stride
                continue
            matResult: "RwMatrix" = None
            RwMatrixMultiply(matResult, matParticle, matBillboard)
            rwMatrixSetFlags(matResult, rwMATRIXTYPEORTHONORMAL)

            # 변환행렬을 원래 파티클의 행렬에 적용한다.
            matTemp = *pMatParticle
            rwMatrixSetFlags(matTemp, 0)
            RwMatrixMultiply(pMatParticle, matTemp, matResult)
            *RwMatrixGetPos(pMatParticle) = vParticlePos
            # The result carries scale (right/up lengths), so clear the type
            # flags - otherwise the next frame's invert would take the
            # orthonormal fast path on a scaled matrix.
            rwMatrixSetFlags(pMatParticle, 0)
            if not NtlValidParticleVector(*RwMatrixGetRight(pMatParticle)) or not NtlValidParticleVector(*RwMatrixGetUp(pMatParticle)) or not NtlValidParticleVector(*RwMatrixGetAt(pMatParticle)):
                RwMatrixSetIdentity(pMatParticle)
                *RwMatrixGetPos(pMatParticle) = vParticlePos

            posLock.data += posLock.stride

        RpPTankAtomicUnlock(m_pTankProperties.pTank)

def UpdateRotate(self) -> None:
    # Matrix Action이 적용되어 있지 않거나, 빌보드가 적용되어 있으면 Rotate를 먹지 않는다.
    if not m_pEmitterPrtMatrix or m_pResourceParticleSystem.IsEmitterDataFlag(NTLrpPRTSTDEMITTERDATAFLAGPRTYBILLBOARD) or m_pResourceParticleSystem.IsEmitterDataFlag(NTLrpPRTSTDEMITTERDATAFLAGPRTXBILLBOARD) or m_pResourceParticleSystem.IsEmitterDataFlag(NTLrpPRTSTDEMITTERDATAFLAGPRTZBILLBOARD):
        return

    matRender = m_matRender
    *RwMatrixGetPos(matRender) = ZeroAxis

    RwV3dTransformVector(m_pEmitterPrtMatrix.prtPosMtxUp, m_vOrgUp, matRender)
    RwV3dTransformVector(m_pEmitterPrtMatrix.prtPosMtxAt, m_vOrgAt, matRender)

def SetScale(self, fScale) -> None:
    fFinalScale = fScale / m_fScale  # Scale의 누적을 막기위해, 현재 스케일값을 나눈후에 다시 곱해준다.

    # 기본 Size
    m_pEmitterStandard.emtSize *= fFinalScale
    m_pEmitterStandard.prtSize *= fFinalScale

    # size Action
    if m_pResourceParticleSystem.IsEmitterDataFlag(rpPRTSTDEMITTERDATAFLAGPRTSIZE):
        nOffset = RpPrtStdPropTabGetPropOffset(m_pEmitterClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRTSIZE)
        pEmitterPrtSize = ((m_pEmitter) + nOffset)

        memcpy(pEmitterPrtSize, m_pResourceParticleSystem.m_EmitterPrtSize, len(RpPrtStdEmitterPrtSize))
        pEmitterPrtSize.prtStartSize *= fFinalScale
        pEmitterPrtSize.prtStartSizeBias *= fFinalScale
        pEmitterPrtSize.prtEndSize *= fFinalScale
        pEmitterPrtSize.prtEndSizeBias *= fFinalScale

    # multi size Action
    if m_pResourceParticleSystem.IsEmitterDataFlag(rpPRTADVEMITTERDATAFLAGMULTISIZE):
        nOffset = RpPrtStdPropTabGetPropOffset(m_pEmitterClass.propTab, rpPRTADVPROPERTYCODEEMITTERPRTMULTISIZE)
        pEmitterMultiSize = ((m_pEmitter) + nOffset)

        memcpy(pEmitterMultiSize.list, m_pResourceParticleSystem.m_EmitterPrtMultiSize.list, len(RpPrtAdvEmtPrtSizeItem) * pEmitterMultiSize.numSize)
        for i in range(0, pEmitterMultiSize.numSize):
            pEmitterMultiSize.list[i].midSize *= fFinalScale
            pEmitterMultiSize.list[i].midSizeBias *= fFinalScale

    CNtlInstanceComponentSystem.SetScale(fScale)

def SetAlpha(self, byValue) -> None:
    if m_pEmitterStandard:
        m_pEmitterStandard.prtColor.alpha = byValue

def NtlStdParticleUpdateCB(emt, prtBatch, __RWUNUSED__) -> "RpPrtStdParticleBatch":
    if not emtPTank or not emtStd:
        return prtBatch

    pTankPosIn = None
    pTankPosOut = None
    nTankPosStride = 0

    prtIn: "RwChar" = None
    prtOut: "RwChar" = None

    i: "RwInt32" = None
    numPrtIn: "RwInt32" = None
    numPrtOut: "RwInt32" = None
    prtStride: "RwInt32" = None

    prtVelIn: "RwV3d" = None

    # emPTank는 인스턴스의 EmitterPTank 포인터이다.
    # Static 메소드 이기때문에 Static 변수에다 할당해서 사용한다.
    if emtPTank:
        i = 0

        if emtPTank.dataFlags & rpPTANKDFLAGPOSITION:
            pTankPosIn = emtPTank.dataInPtrs[i]
            pTankPosOut = emtPTank.dataOutPtrs[i]

            if emtPTank.updateFlags & rpPTANKDFLAGPOSITION:
                nTankPosStride = emtPTank.dataStride[i]
            i += 1


    emtPos: "RwV3d" = None
    if emtStd.ltm:
        RwV3dAdd(emtPos, emtStd.ltm.pos, g_vOrbitPoint)
    else:
        emtPos = g_vOrbitPoint

    prtStride = emt.prtClass.objSize
    prtIn = (prtBatch) + prtBatch.offset
    prtOut = prtIn

    numPrtIn = prtBatch.numPrt
    numPrtOut = 0

    while numPrtIn -= 1 > 0:
        if (prtIn).currTime < (prtIn).endTime:
            prtVelIn = RPPRTSTDPROP(prtIn, g_nVelocityOffset)

            if emtPTank:
                if emtPTank.dataFlags & emtPTank.updateFlags & rpPTANKDFLAGPOSITION:
                    pInPos = pTankPosIn
                    pOutPos = pTankPosOut

                    if g_nVelocityOffset >= 0:
                        dir = emtPos - *pInPos

                        RwV3dNormalize(dir, dir)

                        # velocity v = u + at
                        *prtVelIn = *prtVelIn + (dir * g_fElapsedTime1)

                    pTankPosOut += nTankPosStride

            prtOut += prtStride
            numPrtOut += 1

        prtIn += prtStride
        pTankPosIn += nTankPosStride

    # 전역 변수들인데 Update할때마다 새로 갱신되기 때문에
    # 처리가 끝난후에 NULL을 넣어준다.
    emtPTank = None
    emtStd = None

    return (prtBatch)

#static RpPrtStdParticleBatch* NtlStdParticleBillboardCB(RpPrtStdEmitter *emt, RpPrtStdParticleBatch *prtBatch, void * data __RWUNUSED__)
#{
#
#    int     nOffsetMat = RpPrtStdPropTabGetPropOffset(prtBatch->prtClass->propTab, rpPRTSTDPROPERTYCODEPARTICLEMATRIX);
#
#    RwChar*						prtIn;
#
#    RwInt32                     numPrtIn;
#    RwInt32                     prtStride;
#
#    prtStride = prtBatch->prtClass->objSize;
#    prtIn = ((RwChar *)prtBatch) + prtBatch->offset;
#
#    numPrtIn = prtBatch->numPrt;
#
#    RwMatrix matCamera = *RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal::m_RwCamera));
#    RwV3d* pvCameraPos = RwMatrixGetPos(&matCamera);
#
#    while (numPrtIn-- > 0)
#    {
#        if (((RpPrtStdParticleStandard *)prtIn)->currTime < ((RpPrtStdParticleStandard *)prtIn)->endTime)
#        {
#            RwMatrix* pMatPaticle = (RwMatrix*) RPPRTSTDPROP(prtIn, nOffsetMat);
#            RwV3d* pAt = RwMatrixGetAt(pMatPaticle);
#            pAt->x = 1.0f;
#        }
#
#        prtIn += prtStride;
#    }
#
#    return (prtBatch);
#}
