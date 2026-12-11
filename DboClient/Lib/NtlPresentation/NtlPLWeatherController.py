# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWeatherController.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWeatherController.cpp` (2116 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

# core
from NtlAtomic import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlProfiler import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)

from NtlSoundManager import *  # noqa: F403 (it is fine)

from NtlPLVisualManager import *  # noqa: F403 (it is fine)

from NtlCollis import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlWorldCommon import *  # noqa: F403 (it is fine)

from NtlPLRenderState import *  # noqa: F403 (it is fine)

from NtlPLSceneManager import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLBloom import *  # noqa: F403 (it is fine)

from NtlDNController import *  # noqa: F403 (it is fine)

from NtlPLCollision import *  # noqa: F403 (it is fine)

from NtlPLWeatherController import *  # noqa: F403 (it is fine)

def CollisionWeatherTriangle(pInters, pRpColTri, fRatio, pData) -> "RpCollisionTriangle":
    def NTL_SPROFILE(arg0):

        if fRatio <= 0.0:
            def NTL_RPROFILE(pRpColTri):
                pass  # TODO(snake): port the rest of this
                #return pRpColTri;

        pWorldIntersect = pData

    # 연산을 줄인다. Dist 연산을 하지 않는다.
    if fRatio < pWorldIntersect.fMinDist:
        pLine = &pInters.t.line
        vCollPos = pLine.start + fRatio * (pLine.end - pLine.start)

        pWorldIntersect.fMinDist = fRatio
        pWorldIntersect.vCollPos = vCollPos
        pWorldIntersect.bCollision = True

    def NTL_RPROFILE(pRpColTri):
        pass  # TODO(snake): port the rest of this
        #return pRpColTri;


    def CollisionWeatherTriangleAttrCheck(pInters, pRpColTri, fRatio, pData) -> "RpCollisionTriangle":
        def NTL_SPROFILE(arg0):

            if fRatio <= 0.0:
                def NTL_RPROFILE(pRpColTri):
                    pass  # TODO(snake): port the rest of this
                    #return pRpColTri;

            pWorldIntersect = pData

        # 연산을 줄인다. Dist 연산을 하지 않는다.
        if fRatio < pWorldIntersect.fMinDist:
            pLine = &pInters.t.line
            vCollPos = pLine.start + fRatio * (pLine.end - pLine.start)

            if GetSceneManager().GetWorldAttribute(vCollPos) & dNMAP_TRANSPARENCY_TILE_FLAG:
                NTL_RPROFILE(pRpColTri)

            pWorldIntersect.fMinDist = fRatio
            pWorldIntersect.vCollPos = vCollPos
            pWorldIntersect.bCollision = True

        def NTL_RPROFILE(pRpColTri):
            pass  # TODO(snake): port the rest of this
            #return pRpColTri;

    def CollisionWeatherTerrainOutdoor(pIntersection, pRpWorldSector, pData) -> "RpWorldSector":
        pNtlSector = dNTL_WORLD_LOCAL(pRpWorldSector, pNtlSector)
        if pNtlSector and pNtlSector.pNtlWorldSector:
            pNtlWorldSector = pNtlSector.pNtlWorldSector
            pAtomic = pNtlWorldSector.m_pAtomic

            if pAtomic:
                if pIntersection.type == rpINTERSECTLINE and not NtlTestLineSphere(pIntersection.t.line.start, pIntersection.t.line.end, pAtomic.worldBoundingSphere):
                    return pRpWorldSector
                RpAtomicForAllIntersections(pAtomic, pIntersection, CollisionWeatherTriangleAttrCheck, pData)

        return pRpWorldSector

def CollisionWeatherWaterOutdoor(pIntersection, pRpWorldSector, pData) -> "RpWorldSector":
    pNtlSector = dNTL_WORLD_LOCAL(pRpWorldSector, pNtlSector)
    if pNtlSector and pNtlSector.pNtlWorldSector:
        pNtlWorldSector = pNtlSector.pNtlWorldSector

        if pNtlWorldSector.m_pWater:
            pAtomic = pNtlWorldSector.m_pWater._pAtom

            if pAtomic:
                if pIntersection.type == rpINTERSECTLINE and not NtlTestLineSphere(pIntersection.t.line.start, pIntersection.t.line.end, pAtomic.worldBoundingSphere):
                    return pRpWorldSector
                RpAtomicForAllIntersections(pAtomic, pIntersection, CollisionWeatherTriangle, pData)

    return pRpWorldSector

def CollisionWeatherTerrainIndoor(pInters, pRpWorldSector, pRpColTri, fRatio, pData) -> "RpCollisionTriangle":
    def NTL_SPROFILE(arg0):

        if fRatio <= 0.0:
            def NTL_RPROFILE(pRpColTri):
                pass  # TODO(snake): port the rest of this
                #return pRpColTri;

        pWorldIntersect = pData
    if fRatio < pWorldIntersect.fMinDist:
        pLine = &pInters.t.line
        vCollPos = pLine.start + fRatio * (pLine.end - pLine.start)

        if GetSceneManager().GetWorldAttribute(vCollPos) & dNMAP_TRANSPARENCY_TILE_FLAG:
            NTL_RPROFILE(pRpColTri)

        pWorldIntersect.fMinDist = fRatio
        pWorldIntersect.vCollPos = vCollPos
        pWorldIntersect.bCollision = True
    return pRpColTri

def CollisionWeatherWaterIndoor(pIntersection, pRpWorldSector, pData) -> "RpWorldSector":
    list vecNtlWorldSector
    GetSceneManager().GetWorld().GetWorldFieldMgr().GetSectopMap(pRpWorldSector, vecNtlWorldSector)

    for i in range(0, vecNtlWorldSector.size()):
        pNtlWorldSector = vecNtlWorldSector.at(i)

        if pNtlWorldSector.m_pWater:
            pAtomic = pNtlWorldSector.m_pWater._pAtom

            if pAtomic:
                if pIntersection.type == rpINTERSECTLINE and not NtlTestLineSphere(pIntersection.t.line.start, pIntersection.t.line.end, pAtomic.worldBoundingSphere):
                    return pRpWorldSector
                RpAtomicForAllIntersections(pAtomic, pIntersection, CollisionWeatherTriangle, pData)
    return pRpWorldSector

def CollisionWeatherAtomic(pIntersection, pWorldSector, pAtomic, fDistance, pData) -> "RpAtomic":
    def NTL_SPROFILE(arg0):

        pPLEntity = CNtlPLEntity(RpNtlAtomicGetData(pAtomic))
    if not (RpNtlAtomicGetFlag(pAtomic) & NTL_NOT_VISIBLE) and pPLEntity and pPLEntity.GetClassType() == PLENTITY_OBJECT and pPLEntity.IsVisible(0):
        pWorldIntersect = pData
        RpAtomicForAllIntersections(pAtomic, pWorldIntersect.Intersection, CollisionWeatherTriangle, pWorldIntersect)

    def NTL_RPROFILE(pAtomic):
        pass  # TODO(snake): port the rest of this
        #return pAtomic;

    def CollisionWeatherSectorAtomic(pSector, pWorldIntersect) -> "RpAtomic":
        def NTL_SPROFILE(arg0):

            if not pSector.m_pAtomic and RpAtomicGetGeometry(pSector.m_pAtomic):
                def NTL_RPROFILE(arg0):
                    pass  # TODO(snake): port the rest of this
                    #return NULL;

            pMorphTarget = RpGeometryGetMorphTarget(RpAtomicGetGeometry(pSector.m_pAtomic), 0)
        pVertices = RpMorphTargetGetVertices(pMorphTarget)

        pIndices = None
        pLine = &pWorldIntersect.Intersection.t.line
        vDelta = pLine.end - pLine.start



        pIndices = WORD(pSector.GetBodySystemIndexBuff(dGET_SECTOR_LOD()))
        if pIndices:
            for i in range(0, pSector.GetBodyPrimitiveNum(dGET_SECTOR_LOD())):
                dist: "RwReal" = None
                RwV3d *v0, *v1, *v2

                v0 = pVertices[pIndices[i * 3]]
                v1 = pVertices[pIndices[i * 3 + 1]]
                v2 = pVertices[pIndices[i * 3 + 2]]

                if RtIntersectionLineTriangle(pLine.start, vDelta, v0, v1, v2, dist):
                    rpColTri: "RpCollisionTriangle" = None
                    rpColTri.point = *(v0)
                    rpColTri.index = i
                    rpColTri.vertices[0] = v0
                    rpColTri.vertices[1] = v1
                    rpColTri.vertices[2] = v2

                    if not CollisionWeatherTriangle(pWorldIntersect.Intersection, rpColTri, dist, pWorldIntersect):
                        def NTL_RPROFILE(arg0):
                            pass  # TODO(snake): port the rest of this
                            #return NULL;

            for j in range(0, 5):
                pIndices = WORD(pSector.GetLinkSystemIndexBuff(dGET_SECTOR_LOD(), j))
                if pIndices:
                    for i in range(0, pSector.GetLinkPrimitiveNum(dGET_SECTOR_LOD(), j)):
                        dist: "RwReal" = None
                        RwV3d *v0, *v1, *v2

                        v0 = pVertices[pIndices[i * 3]]
                        v1 = pVertices[pIndices[i * 3 + 1]]
                        v2 = pVertices[pIndices[i * 3 + 2]]

                        if RtIntersectionLineTriangle(pLine.start, vDelta, v0, v1, v2, dist):
                            rpColTri: "RpCollisionTriangle" = None
                            rpColTri.point = *(v0)
                            rpColTri.index = i
                            rpColTri.vertices[0] = v0
                            rpColTri.vertices[1] = v1
                            rpColTri.vertices[2] = v2

                            if not CollisionWeatherTriangle(pWorldIntersect.Intersection, rpColTri, dist, pWorldIntersect):
                                def NTL_RPROFILE(arg0):
                                    pass  # TODO(snake): port the rest of this
                                    #return NULL;

            if pWorldIntersect.bCollision:
                pWorldIntersect.vCollPos.y = GetSceneManager().GetWorld().GetWorldSectorHeight(pWorldIntersect.vCollPos)

        def NTL_RPROFILE(m_pAtomic):
            pass  # TODO(snake): port the rest of this
            #return pSector->m_pAtomic;

    #////////////////////////////////////////////////////////////////////////
    # CNtlPLWeatherController
    #////////////////////////////////////////////////////////////////////////
    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_pWeatherEmitter(NULL)
        ,m_eWeatherUpdateFlag(None)
,m_hGlobalSound(INVALID_SOUND_HANDLE)
,m_iParticleSoundNum(0)
,m_CBParticleCollisionXRay(None)
,m_CBParticleCollisionTime(None)
,m_fCollisionLineScale(1.0)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pWeatherProperty, pWeatherEmitter) -> "RwBool":
    def NTL_SPROFILE(Create):

        if GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
            m_CBParticleCollisionTime = CNtlPLWeatherController.CalcParticleCollisionTimeIndoor
            m_CBParticleCollisionXRay = CNtlPLWeatherController.CalcParticleCollisionXRayIndoor
    else:
        m_CBParticleCollisionTime = CNtlPLWeatherController.CalcParticleCollisionTimeOutdoor
        m_CBParticleCollisionXRay = CNtlPLWeatherController.CalcParticleCollisionXRayOutdoor

    if pWeatherProperty and pWeatherEmitter:
        m_pWeatherEmitter = pWeatherEmitter

        if m_pWeatherEmitter.eParticleBillboardType == EPLWEATHER_PARTICLE_BILLBOARD_Y:
            m_eWeatherUpdateFlag |= EPLWEATHER_UPDATE_MATRIX

        if not (pWeatherEmitter.clrParticleStart.alpha == pWeatherEmitter.clrParticleCenter.alpha and pWeatherEmitter.clrParticleStart.alpha == pWeatherEmitter.clrParticleEnd.alpha and pWeatherEmitter.clrParticleStart.red == pWeatherEmitter.clrParticleCenter.red and pWeatherEmitter.clrParticleStart.red == pWeatherEmitter.clrParticleEnd.red and pWeatherEmitter.clrParticleStart.blue == pWeatherEmitter.clrParticleCenter.blue and pWeatherEmitter.clrParticleStart.blue == pWeatherEmitter.clrParticleEnd.blue and pWeatherEmitter.clrParticleStart.green == pWeatherEmitter.clrParticleCenter.green and pWeatherEmitter.clrParticleStart.green == pWeatherEmitter.clrParticleEnd.green):
            m_eWeatherUpdateFlag |= EPLWEATHER_UPDATE_COLOR

        m_fParticleSoundTime = m_pWeatherEmitter.fParticleSoundTime
        m_fCollisionLineScale = m_pWeatherEmitter.fCollisionLineScale

        if (m_pWeatherEmitter.eParticleUseFlag & EPLWEATHER_PARTICLE_USE_SOUND_GLOBAL):
            tSoundParam: "sNtlSoundPlayParameta" = None
            tSoundParam.iChannelGroup = CHANNEL_GROUP_WEATHER_MUSIC
            tSoundParam.pcFileName = m_pWeatherEmitter.strGlobalSound.c_str()

            # SOUNDRESULT_OK CHECK 해야 한다. eSoundResultType가 추가 되면 그 때 같이 넣자.
            if SOUNDRESULT_OK != GetSoundManager().Play(tSoundParam):
                pass  # TODO(snake): port the rest of this

            m_hGlobalSound = tSoundParam.hHandle

        m_vEmitterLerp.x = 0.0
        m_vEmitterLerp.y = 0.0
        m_vEmitterLerp.z = 0.0
        m_vErrorPos = *RwMatrixGetPos(RwFrameGetLTM(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))

        def NTL_RPROFILE(arg0):
            pass  # TODO(snake): port the rest of this
            #return TRUE;

        def NTL_RPROFILE(arg0):
            pass  # TODO(snake): port the rest of this
            #return FALSE;

        def Destroy(self) -> None:
            def NTL_SPROFILE(Destroy):

                for it in range(m_listParticle.begin(), m_listParticle.end()):
                    *it = DeleteParticle(*it)

            if m_hGlobalSound != INVALID_SOUND_HANDLE:
                GetSoundManager().Stop(m_hGlobalSound)

            m_listParticle.clear()

            def NTL_EPROFILE():
                pass  # TODO(snake): port the rest of this

    def Update(self, fElapsed, fFade) -> "RwBool":
        def NTL_SPROFILE(Update):

            UpdateEmitterPos()

        UpdateParticleCreate(fElapsed, fFade)

        if m_listParticle.size():
            it = m_listParticle.begin()
            itEnd = m_listParticle.end()

            iCollisionCalcMax = 100/*RwInt32(RwReal(m_pWeatherEmitter.iParticleCreateNum) * (1 / m_pWeatherEmitter.fParticleCreateTime) * fElapsed) + 1*/
            iCollisionCalcCount = 0

            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                pParticle = *it

                # UpdateParticleFrustom에서는 보이지 않는 객체에 대하여 임의적으로 가중치를 주어 업데이트를 시킨다.
                UpdateParticleFrustom(pParticle, fElapsed)
                UpdateParticleTime(pParticle, fElapsed)
                UpdateParticlePos(pParticle, fElapsed)

                if pParticle.fDist2dSquared < m_pWeatherEmitter.fParticleFrustumLengthSquared and m_pWeatherEmitter.eParticleCollisionFlag:
                    match m_pWeatherEmitter.eParticleMotionType:
                        case EPLWEATHER_PARTICLE_MOTION_STATIC:
                            # Static은 움직이지 않으므로 XRay 방식으로 딱 1번 충돌 체크 한다.
                            if not (pParticle.eCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_COMPLETE) and iCollisionCalcCount < iCollisionCalcMax:
                                (self.*m_CBParticleCollisionXRay)(pParticle)
                                iCollisionCalcCount += 1
                        break
                        case EPLWEATHER_PARTICLE_MOTION_TSNAP:
                            # Terrain Snap으로 동작하는 Particle은 충돌처리를 달리 해 준다.
                            # TSNAP은 계속 움직이므로 EPLWEATHER_PARTICLE_COLLISION_COMPLETE 비교하지 않는다.
                            (self.*m_CBParticleCollisionXRay)(pParticle)
                        break
                        case EPLWEATHER_PARTICLE_MOTION_LINE:
                            case EPLWEATHER_PARTICLE_MOTION_SPLINE:
                                # Line과 Spline은 Collision DeltaTime을 계산해 낸다. 딱 1번 충돌 체크 한다.
                                if not (pParticle.eCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_COMPLETE) and iCollisionCalcCount < iCollisionCalcMax:
                                    (self.*m_CBParticleCollisionTime)(pParticle)
                                    iCollisionCalcCount += 1
                        break

                # CollisionTime이나 ParticleTime을 연산한 후 지워야 하는 Particle일 경우 Effect나 Sound 처리를 같이 해 준다.
                if UpdateParticleDelete(pParticle, it):
                    continue

                # Particle의 기본적인 정보를을 업데이트 한다.
                if m_eWeatherUpdateFlag & EPLWEATHER_UPDATE_MATRIX:
                    UpdateParticleMatrix(pParticle, fElapsed)
                if m_eWeatherUpdateFlag & EPLWEATHER_UPDATE_COLOR:
                    UpdateParticleColor(pParticle, fElapsed)

                it += 1
            if not (it != itEnd): break  # end of do-while

        def NTL_RPROFILE(arg0):
            pass  # TODO(snake): port the rest of this

    def UpdateParticleCreate(self, fElapsed, fFade) -> "RwBool":
        NTL_SPROFILE("CNtlPLWeatherController::UpdateParticleCreate")

        iCreateNum = 0
        m_fCreateTime -= fElapsed
        if m_fCreateTime < 0.0:
            if RwInt32(m_listParticle.size()) < m_pWeatherEmitter.iParticleCreateMax:
                iCreateNum = RwInt32(fFade * (m_pWeatherEmitter.iParticleCreateNum + dPL_WEATHER_RANDOM(m_pWeatherEmitter.iParticleCreateNumGap)))

                for i in range(0, iCreateNum):
                    pParticle = CreateParticle(i, iCreateNum)

                    if pParticle:
                        if (m_pWeatherEmitter.eParticleUseFlag & EPLWEATHER_PARTICLE_USE_EFFECT_CREATE):
                            strParticleCreateEffect = m_pWeatherEmitter.vecParticleCreateEffect.at(NtlRandomNumber(0, m_pWeatherEmitter.vecParticleCreateEffect.size() - 1))
                            pPLEntity = GetSceneManager().CreateEntity(PLENTITY_EFFECT, strParticleCreateEffect.c_str())
                            DBO_ASSERT(pPLEntity, "Entity create failed.")

                            pPLEntity.SetPosition(pParticle.vPos)

                        m_listParticle.push_back(pParticle)

                        SendParticleEvent(pParticle, m_pWeatherEmitter.eParticleCreateEventType)
            m_fCreateTime = m_pWeatherEmitter.fParticleCreateTime + dPL_WEATHER_RANDOM(m_pWeatherEmitter.fParticleCreateTimeGap)

        if m_pWeatherEmitter.eParticleUseFlag & EPLWEATHER_PARTICLE_USE_SOUND_PARTICLE:
            m_iParticleSoundNum += iCreateNum
            m_fParticleSoundTime -= fElapsed
            if m_fParticleSoundTime < 0.0:
                if m_iParticleSoundNum > 0:
                    iIdx = RwInt32MAXVAL
                    iMin = RwInt32MAXVAL
                    for i in range(0, RwInt32(m_pWeatherEmitter.vecParticleSound.size())):
                        pairSound = m_pWeatherEmitter.vecParticleSound[i]

                        iDist = abs(m_iParticleSoundNum - pairSound.first)
                        if iDist < iMin:
                            iMin = iDist
                            iIdx = i
                    if iIdx != RwInt32MAXVAL and (m_pWeatherEmitter.eParticleUseFlag & EPLWEATHER_PARTICLE_USE_SOUND_PARTICLE):
                        tSoundParam: "sNtlSoundPlayParameta" = None
                        tSoundParam.iChannelGroup = CHANNEL_GROUP_WEATHER_EFFECT_SOUND
                        tSoundParam.pcFileName = m_pWeatherEmitter.vecParticleSound[iIdx].second.c_str()

                        GetSoundManager().Play(tSoundParam)

                m_iParticleSoundNum = 0
                m_fParticleSoundTime = m_pWeatherEmitter.fParticleSoundTime

        def NTL_RPROFILE(arg0):
            pass  # TODO(snake): port the rest of this
            #return TRUE;

    def SendParticleEvent(self, pParticle, eEvent) -> "RwBool":
        NTL_SPROFILE("CNtlPLWeatherController::SendParticleEvent")

        match eEvent:
            case EPLWATHER_PARTICLE_EVENT_NONE:
                pass  # TODO(snake): port the rest of this
            break
            case EPLWATHER_PARTICLE_EVENT_LIGHTNING:
                GetSceneManager().GetWorld().GetWorldFieldMgr().GetNtlPLBloom().RunableLightning(0.1, 2.0)
            break
            case EPLWATHER_PARTICLE_EVENT_LIGHTNING2:
                #GetDnController()->AddDNNode(0.1f, 2.0f, 64, 0);

                GetSceneManager().GetWorld().GetWorldFieldMgr().GetNtlPLBloom().RunableLightning(0.1, 2.0)

                GetSceneManager().GetSky().RunableLightning(0.1, 2.0)
            break

        def NTL_RPROFILE(arg0):
            pass  # TODO(snake): port the rest of this
            #return TRUE;

    def UpdateEmitterPos(self) -> "RwBool":
        NTL_SPROFILE("CNtlPLWeatherController::UpdateEmitterPos")

        pmatCamera = RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))
        matTemp: "RwMatrix" = None

        match m_pWeatherEmitter.eEmitterPlaceType:
            case EPLWEATHER_EMITTER_PLACE_CAMERA_POS:
                vTarget: "RwV3d" = None
                vTarget.x = RwMatrixGetPos(pmatCamera).x + (RwMatrixGetAt(pmatCamera).x * m_pWeatherEmitter.vEmitterSize.x)
                vTarget.y = RwMatrixGetPos(pmatCamera).y + (RwMatrixGetAt(pmatCamera).y * m_pWeatherEmitter.vEmitterSize.y)
                vTarget.z = RwMatrixGetPos(pmatCamera).z + (RwMatrixGetAt(pmatCamera).z * m_pWeatherEmitter.vEmitterSize.z)

                RwMatrixTranslate(matTemp, vTarget, rwCOMBINEREPLACE)
            break
            case EPLWEATHER_EMITTER_PLACE_CAMERA_AT:
                RwMatrixRotate(matTemp, CNtlPLGlobal.m_vYAxisV3, CNtlMath.LineToAngleY(RwMatrixGetAt(pmatCamera)), rwCOMBINEREPLACE)
                RwMatrixTranslate(matTemp, RwMatrixGetPos(pmatCamera), rwCOMBINEPOSTCONCAT)
            break

        RwV3dTransformPoint(m_vWeatherEmitter, m_pWeatherEmitter.vEmitterPos, matTemp)

        if m_vErrorPos != *RwMatrixGetPos(pmatCamera):
            vTemp = *RwMatrixGetPos(pmatCamera) - m_vErrorPos

            m_vEmitterLerp.x = vTemp.x * m_pWeatherEmitter.vEmitterSize.x + m_vEmitterLerp.x
            m_vEmitterLerp.y = vTemp.y * m_pWeatherEmitter.vEmitterSize.y + m_vEmitterLerp.y
            m_vEmitterLerp.z = vTemp.z * m_pWeatherEmitter.vEmitterSize.z + m_vEmitterLerp.z
            m_vErrorPos = *RwMatrixGetPos(pmatCamera)
        m_vEmitterLerp = m_vEmitterLerp * 0.9
        m_vWeatherEmitter = m_vEmitterLerp + m_vWeatherEmitter

        def NTL_RPROFILE(arg0):
            pass  # TODO(snake): port the rest of this
            #return TRUE;

    def UpdateParticleTime(self, pParticle, fElapsed) -> "RwBool":
        NTL_SPROFILE("CNtlPLWeatherController::UpdateParticleTime")

        pParticle.fTimeCur += fElapsed
        pParticle.fTimeDelta = pParticle.fTimeCur / pParticle.fTimeEnd

        # if (pParticle->fTimeDelta > 1.0f)
        # {
        # pParticle->fTimeDelta = 1.0f;
        # }

        def NTL_RPROFILE(arg0):
            pass  # TODO(snake): port the rest of this
            #return TRUE;

    def UpdateParticleMatrix(self, pParticle, fElapsed) -> "RwBool":
        NTL_SPROFILE("CNtlPLWeatherController::UpdateParticleMatrix")

        if m_pWeatherEmitter.eParticleBillboardType == EPLWEATHER_PARTICLE_BILLBOARD_Y:
            pmatCamera = RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))
            pParticleUp = RwMatrixGetUp(pParticle.mat)
            pParticleAt = RwMatrixGetAt(pParticle.mat)
            pParticleRight = RwMatrixGetRight(pParticle.mat)
            pParticlePos = RwMatrixGetPos(pParticle.mat)

            *pParticleUp = m_pWeatherEmitter.vParticleBillboard

            RwV3dSubMacro(pParticleAt, RwMatrixGetPos(pmatCamera), pParticle.vPos)
            RwV3dNormalize(pParticleAt, pParticleAt)

            RwV3dCrossProduct(pParticleRight, pParticleAt, pParticleUp)
            RwV3dNormalize(pParticleRight, pParticleRight)

            # SCALE
            RwV3dScale(pParticleRight, pParticleRight, m_pWeatherEmitter.vParticleSize.x)
            RwV3dScale(pParticleUp, pParticleUp, m_pWeatherEmitter.vParticleSize.y)

            # POS
            *pParticlePos = pParticle.vPos

            # UPDATE
            matTol: "RwMatrixTolerance" = None
            RwEngineGetMatrixTolerances(matTol)
            RwMatrixOptimize(pParticle.mat, matTol)

        def NTL_RPROFILE(arg0):
            pass  # TODO(snake): port the rest of this
            #return TRUE;


    def UpdateParticleFrustom(self, pParticle, fElapsed) -> "RwBool":
        NTL_SPROFILE("CNtlPLWeatherController::UpdateParticleFrustom")

        #	pParticle->fTimeFrustum -= fElapsed;
        # 	if (pParticle->fTimeFrustum < 0.0f)
        # 	{
        # 		RwMatrix* pmatCamera		= RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal::m_RwCamera));
        #
        # 		pParticle->vDist2d.x		= pParticle->vPos.x - RwMatrixGetPos(pmatCamera)->x;
        # 		pParticle->vDist2d.y		= pParticle->vPos.z - RwMatrixGetPos(pmatCamera)->z;
        #
        # 		pParticle->fDist2dSquared	= CNtlMath::MathRwV2dSquaredLength(&pParticle->vDist2d);
        #
        # 		RwSphere sphere;
        # 		sphere.center			= pParticle->vPos;
        # 		sphere.radius			= m_pWeatherEmitter->fParticleRadius;
        #
        # 		if (pParticle->fDist2dSquared >= m_pWeatherEmitter->fParticleFrustumLengthSquared || !RwCameraFrustumTestSphere(CNtlPLGlobal::m_RwCamera, &sphere))
        # 		{
        # 			pParticle->fDist2dSquared = m_pWeatherEmitter->fParticleFrustumLengthSquared;
        # 		}
        #
        # 		pParticle->fTimeFrustum = dPL_WEATHER_FRUSTUM_UPDATE_TIME;
        # 	}
        #
        # 	if (pParticle->fDist2dSquared >= m_pWeatherEmitter->fParticleFrustumLengthSquared)
        # 	{
        # 		RwReal fFakeTime			 = fElapsed * m_pWeatherEmitter->fParticleFrustumFast;
        # 		pParticle->fTimeCur			+= fFakeTime;
        #
        # 		if ((m_pWeatherEmitter->eParticleMotionType & EPLWEATHER_PARTICLE_MOTION_STATIC))
        # 		{
        # 			NTL_RPROFILE(TRUE)
        # 			//return TRUE;
        # 		}
        # 		RwV3dIncrementScaled(&pParticle->vPos, &pParticle->vVel, fFakeTime);
        # 	}

        pmatCamera = RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))

        sphere: "RwSphere" = None
        sphere.center = pParticle.vPos
        sphere.radius = m_pWeatherEmitter.fParticleRadius

        if RwCameraFrustumTestSphere(CNtlPLGlobal.m_RwCamera, sphere):
            pParticle.vDist2d.x = pParticle.vPos.x - RwMatrixGetPos(pmatCamera).x
            pParticle.vDist2d.y = pParticle.vPos.z - RwMatrixGetPos(pmatCamera).z

            pParticle.fDist2dSquared = CNtlMath.MathRwV2dSquaredLength(pParticle.vDist2d)
        else:
            pParticle.fDist2dSquared = m_pWeatherEmitter.fParticleFrustumLengthSquared

        if pParticle.fDist2dSquared >= m_pWeatherEmitter.fParticleFrustumLengthSquared:
            fFakeTime = fElapsed * m_pWeatherEmitter.fParticleFrustumFast
            pParticle.fTimeCur += fFakeTime

            if (m_pWeatherEmitter.eParticleMotionType == EPLWEATHER_PARTICLE_MOTION_STATIC):
                def NTL_RPROFILE(arg0):
                    pass  # TODO(snake): port the rest of this
                    #return TRUE;
                RwV3dIncrementScaled(pParticle.vPos, pParticle.vVel, fFakeTime)

        def NTL_RPROFILE(arg0):
            pass  # TODO(snake): port the rest of this
            #return TRUE;

    def UpdateParticlePos(self, pParticle, fElapsed) -> "RwBool":
        NTL_SPROFILE("CNtlPLWeatherController::UpdateParticlePos")

        if pParticle.fDist2dSquared >= m_pWeatherEmitter.fParticleFrustumLengthSquared:
            # UpdateParticleFrustom 먼저 위치가 이동되었다.
            def NTL_RPROFILE(arg0):
                pass  # TODO(snake): port the rest of this

            pFieldMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()

        match m_pWeatherEmitter.eParticleMotionType:
            # 	case EPLWEATHER_PARTICLE_MOTION_STATIC:
            # 		{
            # 		}
            # 		break;
            case EPLWEATHER_PARTICLE_MOTION_TSNAP:
                #
                # if (pParticle->fDist2dSquared >= m_pWeatherEmitter->fParticleFrustumLengthSquared)
                # {
                # pParticle->fTimeMoveCur = 0.0f;
                # pParticle->fTimeMoveEnd = 0.0f;
                # RwV3dIncrementScaled(&pParticle->vPos, &pParticle->vVel, fElapsed);
                # return TRUE;
                # }
                # else if (pParticle->fTimeMoveCur <= 0.0f)
                # {
                # RwReal fHeight;
                #
                # if (pParticle->fTimeMoveEnd <= 0.0f)
                # {
                # pParticle->fTimeMoveEnd = 0.25f;
                #
                # fHeight	= pFieldMgr->GetWorldSectorHeight(pParticle->vPos);
                # if (fHeight != -999.0f)
                # {
                # pParticle->vPos.y = fHeight;
                # }
                #
                # fHeight = pFieldMgr->GetWaterHeight(pParticle->vPos);
                # if (fHeight != -9999.0f && pParticle->vPos.y < fHeight)
                # {
                # pParticle->vPos.y = fHeight;
                # }
                #
                # pParticle->vPos.y += m_pWeatherEmitter->vParticleHalfSize.y;
                # }
                #
                # pParticle->vPosPrev = pParticle->vPos;
                # pParticle->vPosNext = pParticle->vPos;
                #
                # pParticle->fTimeMoveCur	+= pParticle->fTimeMoveEnd;
                #
                # RwV3dIncrementScaled(&pParticle->vPosNext, &pParticle->vVel, pParticle->fTimeMoveCur);
                #
                # fHeight	= pFieldMgr->GetWorldSectorHeight(pParticle->vPosNext);
                # if (fHeight != -999.0f)
                # {
                # pParticle->vPosNext.y = fHeight;
                # }
                #
                # fHeight = pFieldMgr->GetWaterHeight(pParticle->vPosNext);
                # if (fHeight != -9999.0f && pParticle->vPosNext.y < fHeight)
                # {
                # pParticle->vPosNext.y = fHeight;
                # }
                #
                # pParticle->vPosNext.y += m_pWeatherEmitter->vParticleHalfSize.y;
                # }
                #
                # pParticle->fTimeMoveCur -= fElapsed;
                # pParticle->vPos			= CNtlMath::Interpolation(pParticle->vPosNext, pParticle->vPosPrev, pParticle->fTimeMoveCur / pParticle->fTimeMoveEnd);

                RwV3dIncrementScaled(pParticle.vPos, pParticle.vVel, fElapsed)

                fHeight: "RwReal" = None

                fHeight = pFieldMgr.GetWorldSectorHeight(pParticle.vPos)
                if fHeight != -999.0:
                    pParticle.vPos.y = fHeight

                fHeight = pFieldMgr.GetWaterHeight(pParticle.vPos)
                if fHeight != -9999.0 and pParticle.vPos.y < fHeight:
                    pParticle.vPos.y = fHeight

                pParticle.vPos.y += m_pWeatherEmitter.vParticleHalfSize.y + m_pWeatherEmitter.vEmitterPos.y

                if pParticle.vPos.y > RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))).y + m_pWeatherEmitter.vEmitterSize.y:
                    pParticle.fDist2dSquared = m_pWeatherEmitter.fParticleFrustumLengthSquared
            break
            case EPLWEATHER_PARTICLE_MOTION_LINE:
                RwV3dIncrementScaled(pParticle.vPos, pParticle.vVel, fElapsed)
            break
            case EPLWEATHER_PARTICLE_MOTION_SPLINE:
                if pParticle.fDist2dSquared >= m_pWeatherEmitter.fParticleFrustumLengthSquared:
                    pParticle.fTimeMoveCur = 0.0
                    pParticle.fTimeMoveEnd = 0.0
                    RwV3dIncrementScaled(pParticle.vPos, pParticle.vVel, fElapsed)
                    def NTL_RPROFILE(arg0):
                        pass  # TODO(snake): port the rest of this
                        #return TRUE;
                    elif pParticle.fTimeMoveCur <= 0.0:
                        pParticle.vPosPrev = pParticle.vPos
                        if (pParticle.eCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_COMPLETE) and pParticle.fCollisionDelta < 1.0:
                            fTime = ((pParticle.fCollisionDelta - pParticle.fTimeDelta) * pParticle.fTimeEnd)
                            if fTime > m_pWeatherEmitter.fParticleSplineTime * 2.0:
                                pParticle.fTimeMoveEnd = fElapsed + pParticle.fTimeMoveCur + m_pWeatherEmitter.fParticleSplineTime
                                pParticle.vPosNext = pParticle.vPos + (pParticle.vVel * pParticle.fTimeMoveEnd)
                                pParticle.fSplinePower = -pParticle.fSplinePower
                            else:
                                pParticle.fTimeMoveEnd = fElapsed + pParticle.fTimeMoveCur + fTime
                                pParticle.vPosNext = pParticle.vCollisionPoint
                                pParticle.fSplinePower = -pParticle.fSplinePower * (fTime / (m_pWeatherEmitter.fParticleSplineTime * 2.0))
                        else:
                            pParticle.fTimeMoveEnd = fElapsed + pParticle.fTimeMoveCur + m_pWeatherEmitter.fParticleSplineTime
                            pParticle.vPosNext = pParticle.vPos + (pParticle.vVel * pParticle.fTimeMoveEnd)
                            pParticle.fSplinePower = -pParticle.fSplinePower


                        pParticle.vPosCtrl = ((pParticle.vPosNext - pParticle.vPosPrev) * 0.5 + pParticle.vPosPrev) + ((*RwMatrixGetRight(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))) * pParticle.fSplinePower)
                        pParticle.fTimeMoveCur = pParticle.fTimeMoveEnd

                pParticle.fTimeMoveCur -= fElapsed

                U = 1.0 - (pParticle.fTimeMoveCur / pParticle.fTimeMoveEnd)
                UM = 1.0 - U
                U2 = U * U
                UM2 = UM * UM

                pParticle.vPos.x = pParticle.vPosPrev.x * UM2 + 2.0 * pParticle.vPosCtrl.x * UM * U + pParticle.vPosNext.x * U2
                pParticle.vPos.y = pParticle.vPosPrev.y * UM2 + 2.0 * pParticle.vPosCtrl.y * UM * U + pParticle.vPosNext.y * U2
                pParticle.vPos.z = pParticle.vPosPrev.z * UM2 + 2.0 * pParticle.vPosCtrl.z * UM * U + pParticle.vPosNext.z * U2
            break

        def NTL_RPROFILE(arg0):
            pass  # TODO(snake): port the rest of this
            #return TRUE;

    def UpdateParticleColor(self, pParticle, fElapsed) -> "RwBool":
        NTL_SPROFILE("CNtlPLWeatherController::UpdateParticleColor")

        fTimeDelta = pParticle.fTimeDelta
        fTimeEnd = pParticle.fTimeEnd
        if pParticle.eCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_COMPLETE and pParticle.fCollisionDelta != 1.0:
            fTimeDelta = fTimeDelta / pParticle.fCollisionDelta
            fTimeEnd = fTimeEnd * pParticle.fCollisionDelta
        CLAMP(fTimeDelta, 0.0, 1.0)

        match m_pWeatherEmitter.eParticleBlendingType:
            case EPLWEATHER_PARTICLE_BLENDING_N:
                if fTimeDelta <= m_pWeatherEmitter.fParticleSColorTime:
                    pParticle.clr[0] = m_pWeatherEmitter.clrParticleStart
                elif fTimeDelta >= m_pWeatherEmitter.fParticleEColorTime:
                    pParticle.clr[0] = m_pWeatherEmitter.clrParticleEnd
                elif fTimeDelta <= m_pWeatherEmitter.fParticleCColorTime:
                    pParticle.clr[0] = CNtlMath.Interpolation(m_pWeatherEmitter.clrParticleStart, m_pWeatherEmitter.clrParticleCenter, (fTimeDelta - m_pWeatherEmitter.fParticleSColorTime) / (m_pWeatherEmitter.fParticleCColorTime - m_pWeatherEmitter.fParticleSColorTime))
                else:
                    pParticle.clr[0] = CNtlMath.Interpolation(m_pWeatherEmitter.clrParticleCenter, m_pWeatherEmitter.clrParticleEnd, (fTimeDelta - m_pWeatherEmitter.fParticleCColorTime) / (m_pWeatherEmitter.fParticleEColorTime - m_pWeatherEmitter.fParticleCColorTime))
            break
            case EPLWEATHER_PARTICLE_BLENDING_Y:
                if fTimeDelta <= m_pWeatherEmitter.fParticleSColorTime:
                    pParticle.clr[2] = pParticle.clr[3] = m_pWeatherEmitter.clrParticleStart
                elif fTimeDelta >= m_pWeatherEmitter.fParticleEColorTime:
                    pParticle.clr[2] = pParticle.clr[3] = m_pWeatherEmitter.clrParticleEnd
                elif fTimeDelta <= m_pWeatherEmitter.fParticleCColorTime:
                    pParticle.clr[2] = pParticle.clr[3] = CNtlMath.Interpolation(m_pWeatherEmitter.clrParticleStart, m_pWeatherEmitter.clrParticleCenter, (fTimeDelta - m_pWeatherEmitter.fParticleSColorTime) / (m_pWeatherEmitter.fParticleCColorTime - m_pWeatherEmitter.fParticleSColorTime))
                else:
                    pParticle.clr[2] = pParticle.clr[3] = CNtlMath.Interpolation(m_pWeatherEmitter.clrParticleCenter, m_pWeatherEmitter.clrParticleEnd, (fTimeDelta - m_pWeatherEmitter.fParticleCColorTime) / (m_pWeatherEmitter.fParticleEColorTime - m_pWeatherEmitter.fParticleCColorTime))

                fTimeDelta += (m_pWeatherEmitter.vParticleHalfSize.y / fabsf(pParticle.vVel.y)) / fTimeEnd
                CLAMP(fTimeDelta, 0.0, 1.0)

                if fTimeDelta <= m_pWeatherEmitter.fParticleSColorTime:
                    pParticle.clr[0] = pParticle.clr[1] = m_pWeatherEmitter.clrParticleStart
                elif fTimeDelta >= m_pWeatherEmitter.fParticleEColorTime:
                    pParticle.clr[0] = pParticle.clr[1] = m_pWeatherEmitter.clrParticleEnd
                elif fTimeDelta <= m_pWeatherEmitter.fParticleCColorTime:
                    pParticle.clr[0] = pParticle.clr[1] = CNtlMath.Interpolation(m_pWeatherEmitter.clrParticleStart, m_pWeatherEmitter.clrParticleCenter, (fTimeDelta - m_pWeatherEmitter.fParticleSColorTime) / (m_pWeatherEmitter.fParticleCColorTime - m_pWeatherEmitter.fParticleSColorTime))
                else:
                    pParticle.clr[0] = pParticle.clr[1] = CNtlMath.Interpolation(m_pWeatherEmitter.clrParticleCenter, m_pWeatherEmitter.clrParticleEnd, (fTimeDelta - m_pWeatherEmitter.fParticleCColorTime) / (m_pWeatherEmitter.fParticleEColorTime - m_pWeatherEmitter.fParticleCColorTime))
            break

        def NTL_RPROFILE(arg0):
            pass  # TODO(snake): port the rest of this
            #return TRUE;

    def UpdateParticleDelete(self, pParticle, itParticleList) -> "RwBool":
        NTL_SPROFILE("CNtlPLWeatherController::UpdateParticleDelete")

        if pParticle.eCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_COMPLETE:
            if pParticle.fTimeDelta >= pParticle.fCollisionDelta:
                if pParticle.fDist2dSquared < m_pWeatherEmitter.fEffectFrustumLengthSquared and (m_pWeatherEmitter.eParticleUseFlag & EPLWEATHER_PARTICLE_USE_EFFECT_COLLISION):
                    pPLEntity = None
                    if (m_pWeatherEmitter.eParticleUseFlag & EPLWEATHER_PARTICLE_USE_EFFECT_COLLISION_WATER) and (pParticle.eCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_WATER):
                        pPLEntity = GetSceneManager().CreateEntity(PLENTITY_EFFECT, m_pWeatherEmitter.strParticleCollisionEffectWater.c_str())
                    else:
                        pPLEntity = GetSceneManager().CreateEntity(PLENTITY_EFFECT, m_pWeatherEmitter.strParticleCollisionEffect.c_str())
                    DBO_ASSERT(pPLEntity, "Entity create failed.")

                    pPLEntity.SetPosition(pParticle.vCollisionPoint)
                if m_pWeatherEmitter.eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_DESTORY:
                    pParticle = DeleteParticle(pParticle)
                    itParticleList = m_listParticle.erase(itParticleList)

                    def NTL_RPROFILE(arg0):
                        pass  # TODO(snake): port the rest of this
                elif pParticle.fCollisionDelta <= 0.0:
                    pParticle = DeleteParticle(pParticle)
                    itParticleList = m_listParticle.erase(itParticleList)

                    def NTL_RPROFILE(arg0):
                        pass  # TODO(snake): port the rest of this

            if pParticle.fTimeDelta >= 1.0:
                if pParticle.fDist2dSquared < m_pWeatherEmitter.fEffectFrustumLengthSquared and (m_pWeatherEmitter.eParticleUseFlag & EPLWEATHER_PARTICLE_USE_EFFECT_DESTROY):
                    pPLEntity = GetSceneManager().CreateEntity(PLENTITY_EFFECT, m_pWeatherEmitter.strParticleDestroyEffect.c_str())
                    DBO_ASSERT(pPLEntity, "Entity create failed.")

                    pPLEntity.SetPosition(pParticle.vCollisionPoint)

                pParticle = DeleteParticle(pParticle)
                itParticleList = m_listParticle.erase(itParticleList)

                def NTL_RPROFILE(arg0):
                    pass  # TODO(snake): port the rest of this

            def NTL_RPROFILE(arg0):
                pass  # TODO(snake): port the rest of this

        def CalcParticleCollisionTimeOutdoor(self, pParticle) -> "RwBool":
            NTL_SPROFILE("CNtlPLWeatherController::CalcParticleCollisionTimeOutdoor")

            intersection: "SWorldIntersect" = None
            intersection.Intersection.type = rpINTERSECTLINE
            intersection.Intersection.t.line.start = pParticle.vPos + (pParticle.vVel * (-pParticle.fTimeCur + (-pParticle.fTimeEnd * (m_fCollisionLineScale - 1.0))))  # Start Pos
            intersection.Intersection.t.line.end = pParticle.vPos + (pParticle.vVel * -pParticle.fTimeCur) + (pParticle.vVel * pParticle.fTimeEnd)  # End Pos

            if (m_pWeatherEmitter.eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_TERRAIN):
                intersection.fMinDist = RwRealMAXVAL
                intersection.bCollision = False
                if RpWorldForAllWorldSectorIntersections(CNtlPLGlobal.m_pRpWorld, intersection.Intersection, CollisionWeatherTerrainOutdoor, intersection):
                    if intersection.bCollision:
                        intersection.fMinDist = intersection.fMinDist * m_fCollisionLineScale - (m_fCollisionLineScale - 1.0)
                        if pParticle.fCollisionDelta > intersection.fMinDist:
                            pParticle.fCollisionDelta = intersection.fMinDist
                            pParticle.vCollisionPoint = intersection.vCollPos
                            pParticle.eCollisionFlag |= EPLWEATHER_PARTICLE_COLLISION_TERRAIN

            if (m_pWeatherEmitter.eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_WATER):
                intersection.fMinDist = RwRealMAXVAL
                intersection.bCollision = False
                if RpWorldForAllWorldSectorIntersections(CNtlPLGlobal.m_pRpWorld, intersection.Intersection, CollisionWeatherWaterOutdoor, intersection):
                    if intersection.bCollision:
                        intersection.fMinDist = intersection.fMinDist * m_fCollisionLineScale - (m_fCollisionLineScale - 1.0)
                        if pParticle.fCollisionDelta > intersection.fMinDist:
                            pParticle.fCollisionDelta = intersection.fMinDist
                            pParticle.vCollisionPoint = intersection.vCollPos
                            pParticle.eCollisionFlag |= EPLWEATHER_PARTICLE_COLLISION_WATER

            if (m_pWeatherEmitter.eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_OBJECT):
                intersection.fMinDist = RwRealMAXVAL
                intersection.bCollision = False
                if RpWorldForAllAtomicIntersections(CNtlPLGlobal.m_pRpWorld, intersection.Intersection, CollisionWeatherAtomic, intersection):
                    if intersection.bCollision:
                        intersection.fMinDist = intersection.fMinDist * m_fCollisionLineScale - (m_fCollisionLineScale - 1.0)
                        if pParticle.fCollisionDelta > intersection.fMinDist:
                            pParticle.fCollisionDelta = intersection.fMinDist
                            pParticle.vCollisionPoint = intersection.vCollPos
                            pParticle.eCollisionFlag |= EPLWEATHER_PARTICLE_COLLISION_OBJECT

            pParticle.eCollisionFlag |= EPLWEATHER_PARTICLE_COLLISION_COMPLETE




            # 	CNtlWorldFieldManager*	pFieldMgr	= GetSceneManager()->GetWorld()->GetWorldFieldMgr();
            # 	CNtlWorldSector*		pSectors	= pFieldMgr->m_pSectors;
            #
            # 	RwInt32					iCheckSector= -1;
            # 	RwV3d					vCheckPos	= pParticle->vPos + (pParticle->vVel * -pParticle->fTimeCur);
            # 	RwReal					fCheckTime	= pParticle->fTimeEnd;
            #
            # 	SWorldIntersect	intersection;
            # 	intersection.Intersection.type			= rpINTERSECTLINE;
            # 	intersection.Intersection.t.line.start	= vCheckPos;
            # 	intersection.Intersection.t.line.end	= vCheckPos + pParticle->vVel * fCheckTime;
            #
            # 	do
            # 	{
            # 		RwInt32 iCurSector = pFieldMgr->GetSectorIdx(vCheckPos);
            # 		if (iCurSector != -1 && iCurSector != iCheckSector)
            # 		{
            # 			CNtlWorldSector* pSector = &pSectors[iCurSector];
            #
            # 			if ((m_pWeatherEmitter->eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_TERRAIN))
            # 			{
            # 				intersection.fMinDist	= RwRealMAXVAL;
            # 				intersection.bCollision = FALSE;
            # 				if (pSector->m_pAtomic && CollisionWeatherSectorAtomic(pSector, &intersection))
            # 				{
            # 					if (intersection.bCollision)
            # 					{
            # 						if (pParticle->fCollisionDelta > intersection.fMinDist)
            # 						{
            # 							pParticle->fCollisionDelta	= intersection.fMinDist;
            # 							pParticle->vCollisionPoint	= intersection.vCollPos;
            # 							pParticle->eCollisionFlag	= EPLWEATHER_PARTICLE_COLLISION_TERRAIN;
            # 						}
            # 					}
            # 				}
            # 			}
            #
            # 			if ((m_pWeatherEmitter->eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_WATER))
            # 			{
            # 				intersection.fMinDist	= RwRealMAXVAL;
            # 				intersection.bCollision = FALSE;
            #
            # 				if (pSector->m_pWater && RpAtomicForAllIntersections(pSector->m_pWater->_pAtom, &intersection.Intersection, CollisionWeatherTriangle, &intersection))
            # 				{
            # 					if (intersection.bCollision)
            # 					{
            # 						if (pParticle->fCollisionDelta > intersection.fMinDist)
            # 						{
            # 							pParticle->fCollisionDelta	= intersection.fMinDist;
            # 							pParticle->vCollisionPoint	= intersection.vCollPos;
            # 							pParticle->eCollisionFlag	= EPLWEATHER_PARTICLE_COLLISION_WATER;
            # 						}
            # 					}
            # 				}
            # 			}
            # 		}
            #
            # 		if (pParticle->eCollisionFlag)
            # 		{
            # 			break;
            # 		}
            #
            # 		fCheckTime	-= pParticle->fTimeEnd * 0.25f;
            # 		vCheckPos	+= pParticle->vVel;
            # 		iCheckSector = iCurSector;
            # 	} while (fCheckTime > 0.0f);
            #
            # 	if ((m_pWeatherEmitter->eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_OBJECT))
            # 	{
            # 		intersection.fMinDist	= RwRealMAXVAL;
            # 		intersection.bCollision = FALSE;
            # 		if (RpWorldForAllAtomicIntersections(CNtlPLGlobal::m_pRpWorld, &intersection.Intersection, CollisionWeatherAtomic, &intersection))
            # 		{
            # 			if (intersection.bCollision)
            # 			{
            # 				if (pParticle->fCollisionDelta > intersection.fMinDist)
            # 				{
            # 					pParticle->fCollisionDelta	= intersection.fMinDist;
            # 					pParticle->vCollisionPoint	= intersection.vCollPos;
            # 					pParticle->eCollisionFlag	= EPLWEATHER_PARTICLE_COLLISION_OBJECT;
            # 				}
            # 			}
            # 		}
            # 	}
            #
            # 	pParticle->eCollisionFlag |= EPLWEATHER_PARTICLE_COLLISION_COMPLETE;

            def NTL_RPROFILE(arg0):
                pass  # TODO(snake): port the rest of this
                #return TRUE;

    def CalcParticleCollisionTimeIndoor(self, pParticle) -> "RwBool":
        NTL_SPROFILE("CNtlPLWeatherController::CalcParticleCollisionTimeIndoor")

        intersection: "SWorldIntersect" = None
        intersection.Intersection.type = rpINTERSECTLINE
        intersection.Intersection.t.line.start = pParticle.vPos + (pParticle.vVel * (-pParticle.fTimeCur + (-pParticle.fTimeEnd * (m_fCollisionLineScale - 1.0))))  # Start Pos
        intersection.Intersection.t.line.end = pParticle.vPos + (pParticle.vVel * -pParticle.fTimeCur) + (pParticle.vVel * pParticle.fTimeEnd)  # End Pos

        if (m_pWeatherEmitter.eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_TERRAIN):
            intersection.fMinDist = RwRealMAXVAL
            intersection.bCollision = False
            if RpCollisionWorldForAllIntersections(CNtlPLGlobal.m_pRpWorld, intersection.Intersection, CollisionWeatherTerrainIndoor, intersection):
                if intersection.bCollision:
                    intersection.fMinDist = intersection.fMinDist * m_fCollisionLineScale - (m_fCollisionLineScale - 1.0)
                    if pParticle.fCollisionDelta > intersection.fMinDist:
                        pParticle.fCollisionDelta = intersection.fMinDist
                        pParticle.vCollisionPoint = intersection.vCollPos
                        pParticle.eCollisionFlag = EPLWEATHER_PARTICLE_COLLISION_TERRAIN

        if (m_pWeatherEmitter.eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_WATER):
            intersection.fMinDist = RwRealMAXVAL
            intersection.bCollision = False
            if RpWorldForAllWorldSectorIntersections(CNtlPLGlobal.m_pRpWorld, intersection.Intersection, CollisionWeatherWaterIndoor, intersection):
                if intersection.bCollision:
                    intersection.fMinDist = intersection.fMinDist * m_fCollisionLineScale - (m_fCollisionLineScale - 1.0)
                    if pParticle.fCollisionDelta > intersection.fMinDist:
                        pParticle.fCollisionDelta = intersection.fMinDist
                        pParticle.vCollisionPoint = intersection.vCollPos
                        pParticle.eCollisionFlag = EPLWEATHER_PARTICLE_COLLISION_WATER

        if (m_pWeatherEmitter.eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_OBJECT):
            intersection.fMinDist = RwRealMAXVAL
            intersection.bCollision = False
            if RpWorldForAllAtomicIntersections(CNtlPLGlobal.m_pRpWorld, intersection.Intersection, CollisionWeatherAtomic, intersection):
                if intersection.bCollision:
                    intersection.fMinDist = intersection.fMinDist * m_fCollisionLineScale - (m_fCollisionLineScale - 1.0)
                    if pParticle.fCollisionDelta > intersection.fMinDist:
                        pParticle.fCollisionDelta = intersection.fMinDist
                        pParticle.vCollisionPoint = intersection.vCollPos
                        pParticle.eCollisionFlag = EPLWEATHER_PARTICLE_COLLISION_OBJECT

        pParticle.eCollisionFlag |= EPLWEATHER_PARTICLE_COLLISION_COMPLETE

        # 	CNtlWorldFieldManager*	pFieldMgr	= GetSceneManager()->GetWorld()->GetWorldFieldMgr();
        # 	CNtlWorldSector*		pSectors	= pFieldMgr->m_pSectors;
        #
        # 	RwInt32					iCheckSector= -1;
        #  	RwV3d					vCheckPos	= pParticle->vPos + (pParticle->vVel * -pParticle->fTimeCur);
        # 	RwReal					fCheckTime	= pParticle->fTimeEnd;
        #
        # 	SWorldIntersect	intersection;
        # 	intersection.Intersection.type			= rpINTERSECTLINE;
        # 	intersection.Intersection.t.line.start	= vCheckPos;
        # 	intersection.Intersection.t.line.end	= vCheckPos + pParticle->vVel * fCheckTime;
        #
        # 	do
        # 	{
        # 		RwInt32 iCurSector = pFieldMgr->GetSectorIdx(vCheckPos);
        # 		if (iCurSector != -1 && iCurSector != iCheckSector)
        # 		{
        # 			CNtlWorldSector* pSector = &pSectors[iCurSector];
        #
        # 			if ((m_pWeatherEmitter->eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_WATER))
        # 			{
        # 				intersection.fMinDist	= RwRealMAXVAL;
        # 				intersection.bCollision = FALSE;
        #
        # 				if (pSector->m_pWater && RpAtomicForAllIntersections(pSector->m_pWater->_pAtom, &intersection.Intersection, CollisionWeatherTriangle, &intersection))
        # 				{
        # 					if (intersection.bCollision)
        # 					{
        # 						if (pParticle->fCollisionDelta > intersection.fMinDist)
        # 						{
        # 							pParticle->fCollisionDelta	= intersection.fMinDist;
        # 							pParticle->vCollisionPoint	= intersection.vCollPos;
        # 							pParticle->eCollisionFlag	= EPLWEATHER_PARTICLE_COLLISION_WATER;
        # 						}
        # 					}
        # 				}
        # 			}
        # 		}
        #
        # 		if (pParticle->eCollisionFlag)
        # 		{
        # 			break;
        # 		}
        #
        # 		fCheckTime	-= pParticle->fTimeEnd * 0.25f;
        # 		vCheckPos	+= pParticle->vVel;
        # 		iCheckSector = iCurSector;
        # 	} while (fCheckTime > 0.0f);
        #
        # 	if ((m_pWeatherEmitter->eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_TERRAIN))
        # 	{
        # 		intersection.fMinDist	= RwRealMAXVAL;
        # 		intersection.bCollision = FALSE;
        # 		if (RpCollisionWorldForAllIntersections(CNtlPLGlobal::m_pRpWorld, &intersection.Intersection, CollisionWeatherTerrainIndoor, &intersection))
        # 		{
        # 			if (intersection.bCollision)
        # 			{
        # 				if (pParticle->fCollisionDelta > intersection.fMinDist)
        # 				{
        # 					pParticle->fCollisionDelta	= intersection.fMinDist;
        # 					pParticle->vCollisionPoint	= intersection.vCollPos;
        # 					pParticle->eCollisionFlag	= EPLWEATHER_PARTICLE_COLLISION_TERRAIN;
        # 				}
        # 			}
        # 		}
        # 	}
        #
        # 	if ((m_pWeatherEmitter->eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_OBJECT))
        # 	{
        # 		intersection.fMinDist	= RwRealMAXVAL;
        # 		intersection.bCollision = FALSE;
        # 		if (RpWorldForAllAtomicIntersections(CNtlPLGlobal::m_pRpWorld, &intersection.Intersection, CollisionWeatherAtomic, &intersection))
        # 		{
        # 			if (intersection.bCollision)
        # 			{
        # 				if (pParticle->fCollisionDelta > intersection.fMinDist)
        # 				{
        # 					pParticle->fCollisionDelta	= intersection.fMinDist;
        # 					pParticle->vCollisionPoint	= intersection.vCollPos;
        # 					pParticle->eCollisionFlag	= EPLWEATHER_PARTICLE_COLLISION_OBJECT;
        # 				}
        # 			}
        # 		}
        # 	}
        #
        # 	pParticle->eCollisionFlag |= EPLWEATHER_PARTICLE_COLLISION_COMPLETE;

        def NTL_RPROFILE(arg0):
            pass  # TODO(snake): port the rest of this
            #return TRUE;

    def CalcParticleCollisionXRayIndoor(self, pParticle) -> "RwBool":
        NTL_SPROFILE("CNtlPLWeatherController::CalcParticleCollisionXRayIndoor")

        SWorldIntersect intersectionLTRB, intersectionRTLB
        RwV3d vRight, vUp
        intersectionLTRB.Intersection.type = rpINTERSECTLINE
        intersectionLTRB.fMinDist = RwRealMAXVAL
        intersectionLTRB.bCollision = False

        intersectionRTLB.Intersection.type = rpINTERSECTLINE
        intersectionRTLB.fMinDist = RwRealMAXVAL
        intersectionRTLB.bCollision = False

        if m_pWeatherEmitter.eParticleBillboardType == EPLWEATHER_PARTICLE_BILLBOARD_N:
            vRight = *RwMatrixGetRight(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))) * m_pWeatherEmitter.vParticleHalfSize.x
            vUp = *RwMatrixGetUp(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))) * m_pWeatherEmitter.vParticleHalfSize.y
        elif m_pWeatherEmitter.eParticleBillboardType == EPLWEATHER_PARTICLE_BILLBOARD_Y:
            vRight = *RwMatrixGetRight(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))) * m_pWeatherEmitter.vParticleHalfSize.x
            vUp = m_pWeatherEmitter.vParticleBillboard * m_pWeatherEmitter.vParticleHalfSize.y

        intersectionLTRB.Intersection.t.line.start = pParticle.vPos
        intersectionLTRB.Intersection.t.line.end = pParticle.vPos

        intersectionRTLB.Intersection.t.line.start = pParticle.vPos
        intersectionRTLB.Intersection.t.line.end = pParticle.vPos

        intersectionLTRB.Intersection.t.line.start += vRight
        intersectionLTRB.Intersection.t.line.start += vUp
        intersectionLTRB.Intersection.t.line.end -= vRight
        intersectionLTRB.Intersection.t.line.end -= vUp

        intersectionRTLB.Intersection.t.line.start -= vRight
        intersectionRTLB.Intersection.t.line.start += vUp
        intersectionRTLB.Intersection.t.line.end += vRight
        intersectionRTLB.Intersection.t.line.end -= vUp

        if (m_pWeatherEmitter.eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_TERRAIN):
            intersectionLTRB.fMinDist = RwRealMAXVAL
            intersectionLTRB.bCollision = False
            intersectionRTLB.fMinDist = RwRealMAXVAL
            intersectionRTLB.bCollision = False
            if RpCollisionWorldForAllIntersections(CNtlPLGlobal.m_pRpWorld, intersectionLTRB.Intersection, CollisionWeatherTerrainIndoor, intersectionLTRB):
                if intersectionLTRB.bCollision:
                    pParticle.fCollisionDelta = 0.0
                    pParticle.vCollisionPoint = intersectionLTRB.vCollPos
                    pParticle.eCollisionFlag = EPLWEATHER_PARTICLE_COLLISION_TERRAIN
            if not intersectionLTRB.bCollision:
                if RpCollisionWorldForAllIntersections(CNtlPLGlobal.m_pRpWorld, intersectionRTLB.Intersection, CollisionWeatherTerrainIndoor, intersectionRTLB):
                    if intersectionRTLB.bCollision:
                        pParticle.fCollisionDelta = 0.0
                        pParticle.vCollisionPoint = intersectionRTLB.vCollPos
                        pParticle.eCollisionFlag = EPLWEATHER_PARTICLE_COLLISION_TERRAIN

        if (m_pWeatherEmitter.eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_WATER):
            intersectionLTRB.fMinDist = RwRealMAXVAL
            intersectionLTRB.bCollision = False
            intersectionRTLB.fMinDist = RwRealMAXVAL
            intersectionRTLB.bCollision = False
            if RpWorldForAllWorldSectorIntersections(CNtlPLGlobal.m_pRpWorld, intersectionLTRB.Intersection, CollisionWeatherWaterIndoor, intersectionLTRB):
                if intersectionLTRB.bCollision:
                    pParticle.fCollisionDelta = 0.0
                    pParticle.vCollisionPoint = intersectionLTRB.vCollPos
                    pParticle.eCollisionFlag = EPLWEATHER_PARTICLE_COLLISION_WATER
            if not intersectionLTRB.bCollision:
                if RpWorldForAllWorldSectorIntersections(CNtlPLGlobal.m_pRpWorld, intersectionRTLB.Intersection, CollisionWeatherWaterOutdoor, intersectionRTLB):
                    if intersectionRTLB.bCollision:
                        pParticle.fCollisionDelta = 0.0
                        pParticle.vCollisionPoint = intersectionRTLB.vCollPos
                        pParticle.eCollisionFlag = EPLWEATHER_PARTICLE_COLLISION_WATER

        if (m_pWeatherEmitter.eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_OBJECT):
            intersectionLTRB.fMinDist = RwRealMAXVAL
            intersectionLTRB.bCollision = False
            intersectionRTLB.fMinDist = RwRealMAXVAL
            intersectionRTLB.bCollision = False

            if RpWorldForAllAtomicIntersections(CNtlPLGlobal.m_pRpWorld, intersectionLTRB.Intersection, CollisionWeatherAtomic, intersectionLTRB):
                if intersectionLTRB.bCollision:
                    pParticle.fCollisionDelta = 0.0
                    pParticle.vCollisionPoint = intersectionLTRB.vCollPos
                    pParticle.eCollisionFlag = EPLWEATHER_PARTICLE_COLLISION_OBJECT
            if not intersectionLTRB.bCollision:
                if RpWorldForAllAtomicIntersections(CNtlPLGlobal.m_pRpWorld, intersectionRTLB.Intersection, CollisionWeatherAtomic, intersectionRTLB):
                    if intersectionRTLB.bCollision:
                        pParticle.fCollisionDelta = 0.0
                        pParticle.vCollisionPoint = intersectionRTLB.vCollPos
                        pParticle.eCollisionFlag = EPLWEATHER_PARTICLE_COLLISION_OBJECT

        pParticle.eCollisionFlag |= EPLWEATHER_PARTICLE_COLLISION_COMPLETE

        # 	CNtlWorldFieldManager*	pFieldMgr	= GetSceneManager()->GetWorld()->GetWorldFieldMgr();
        # 	CNtlWorldSector*		pSectors	= pFieldMgr->m_pSectors;
        # 	RwInt32					iCurSector	= pFieldMgr->GetSectorIdx(pParticle->vPos);
        # 	CNtlWorldSector*		pSector		= &pSectors[iCurSector];
        #
        # 	if ((m_pWeatherEmitter->eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_TERRAIN))
        # 	{
        # 		intersectionLTRB.fMinDist	= RwRealMAXVAL;
        # 		intersectionLTRB.bCollision = FALSE;
        # 		intersectionRTLB.fMinDist	= RwRealMAXVAL;
        # 		intersectionRTLB.bCollision = FALSE;
        # 		if (RpCollisionWorldForAllIntersections(CNtlPLGlobal::m_pRpWorld, &intersectionLTRB.Intersection, CollisionWeatherTerrainIndoor, &intersectionLTRB))
        # 		{
        # 			if (intersectionLTRB.bCollision)
        # 			{
        # 				pParticle->fCollisionDelta	= 0.0f;
        # 				pParticle->vCollisionPoint	= intersectionLTRB.vCollPos;
        # 				pParticle->eCollisionFlag	= EPLWEATHER_PARTICLE_COLLISION_TERRAIN;
        # 			}
        # 		}
        # 		if (!intersectionLTRB.bCollision)
        # 		{
        # 			if (RpCollisionWorldForAllIntersections(CNtlPLGlobal::m_pRpWorld, &intersectionRTLB.Intersection, CollisionWeatherTerrainIndoor, &intersectionRTLB))
        # 			{
        # 				if (intersectionRTLB.bCollision)
        # 				{
        # 					pParticle->fCollisionDelta	= 0.0f;
        # 					pParticle->vCollisionPoint	= intersectionRTLB.vCollPos;
        # 					pParticle->eCollisionFlag	= EPLWEATHER_PARTICLE_COLLISION_TERRAIN;
        # 				}
        # 			}
        # 		}
        # 	}
        #
        # 	if ((m_pWeatherEmitter->eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_WATER))
        # 	{
        # 		intersectionLTRB.fMinDist	= RwRealMAXVAL;
        # 		intersectionLTRB.bCollision = FALSE;
        # 		intersectionRTLB.fMinDist	= RwRealMAXVAL;
        # 		intersectionRTLB.bCollision = FALSE;
        # 		if (pSector->m_pWater && RpAtomicForAllIntersections(pSector->m_pWater->_pAtom, &intersectionLTRB.Intersection, CollisionWeatherTriangle, &intersectionLTRB))
        # 		{
        # 			if (intersectionLTRB.bCollision)
        # 			{
        # 				pParticle->fCollisionDelta	= 0.0f;
        # 				pParticle->vCollisionPoint	= intersectionLTRB.vCollPos;
        # 				pParticle->eCollisionFlag	= EPLWEATHER_PARTICLE_COLLISION_WATER;
        # 			}
        # 		}
        # 		if (!intersectionLTRB.bCollision)
        # 		{
        # 			if (pSector->m_pWater && RpAtomicForAllIntersections(pSector->m_pWater->_pAtom, &intersectionRTLB.Intersection, CollisionWeatherTriangle, &intersectionRTLB))
        # 			{
        # 				if (intersectionRTLB.bCollision)
        # 				{
        # 					pParticle->fCollisionDelta	= 0.0f;
        # 					pParticle->vCollisionPoint	= intersectionRTLB.vCollPos;
        # 					pParticle->eCollisionFlag	= EPLWEATHER_PARTICLE_COLLISION_WATER;
        # 				}
        # 			}
        # 		}
        # 	}
        #
        # 	if ((m_pWeatherEmitter->eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_OBJECT))
        # 	{
        # 		intersectionLTRB.fMinDist	= RwRealMAXVAL;
        # 		intersectionLTRB.bCollision = FALSE;
        # 		intersectionRTLB.fMinDist	= RwRealMAXVAL;
        # 		intersectionRTLB.bCollision = FALSE;
        #
        # 		if (RpWorldForAllAtomicIntersections(CNtlPLGlobal::m_pRpWorld, &intersectionLTRB.Intersection, CollisionWeatherAtomic, &intersectionLTRB))
        # 		{
        # 			if (intersectionLTRB.bCollision)
        # 			{
        # 				pParticle->fCollisionDelta	= 0.0f;
        # 				pParticle->vCollisionPoint	= intersectionLTRB.vCollPos;
        # 				pParticle->eCollisionFlag	= EPLWEATHER_PARTICLE_COLLISION_OBJECT;
        # 			}
        # 		}
        # 		if (!intersectionLTRB.bCollision)
        # 		{
        # 			if (RpWorldForAllAtomicIntersections(CNtlPLGlobal::m_pRpWorld, &intersectionRTLB.Intersection, CollisionWeatherAtomic, &intersectionRTLB))
        # 			{
        # 				if (intersectionRTLB.bCollision)
        # 				{
        # 					pParticle->fCollisionDelta	= 0.0f;
        # 					pParticle->vCollisionPoint	= intersectionRTLB.vCollPos;
        # 					pParticle->eCollisionFlag	= EPLWEATHER_PARTICLE_COLLISION_OBJECT;
        # 				}
        # 			}
        # 		}
        # 	}
        #
        # 	pParticle->eCollisionFlag |= EPLWEATHER_PARTICLE_COLLISION_COMPLETE;

        def NTL_RPROFILE(arg0):
            pass  # TODO(snake): port the rest of this
            #return TRUE;

    def CalcParticleCollisionXRayOutdoor(self, pParticle) -> "RwBool":
        NTL_SPROFILE("CNtlPLWeatherController::CalcParticleCollisionXRayOutdoor")

        SWorldIntersect intersectionLTRB, intersectionRTLB
        RwV3d vRight, vUp
        intersectionLTRB.Intersection.type = rpINTERSECTLINE
        intersectionLTRB.fMinDist = RwRealMAXVAL
        intersectionLTRB.bCollision = False

        intersectionRTLB.Intersection.type = rpINTERSECTLINE
        intersectionRTLB.fMinDist = RwRealMAXVAL
        intersectionRTLB.bCollision = False

        if m_pWeatherEmitter.eParticleBillboardType == EPLWEATHER_PARTICLE_BILLBOARD_N:
            vRight = *RwMatrixGetRight(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))) * m_pWeatherEmitter.vParticleHalfSize.x
            vUp = *RwMatrixGetUp(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))) * m_pWeatherEmitter.vParticleHalfSize.y
        elif m_pWeatherEmitter.eParticleBillboardType == EPLWEATHER_PARTICLE_BILLBOARD_Y:
            vRight = *RwMatrixGetRight(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))) * m_pWeatherEmitter.vParticleHalfSize.x
            vUp = m_pWeatherEmitter.vParticleBillboard * m_pWeatherEmitter.vParticleHalfSize.y

        intersectionLTRB.Intersection.t.line.start = pParticle.vPos
        intersectionLTRB.Intersection.t.line.end = pParticle.vPos

        intersectionRTLB.Intersection.t.line.start = pParticle.vPos
        intersectionRTLB.Intersection.t.line.end = pParticle.vPos

        intersectionLTRB.Intersection.t.line.start += vRight
        intersectionLTRB.Intersection.t.line.start += vUp
        intersectionLTRB.Intersection.t.line.end -= vRight
        intersectionLTRB.Intersection.t.line.end -= vUp

        intersectionRTLB.Intersection.t.line.start -= vRight
        intersectionRTLB.Intersection.t.line.start += vUp
        intersectionRTLB.Intersection.t.line.end += vRight
        intersectionRTLB.Intersection.t.line.end -= vUp

        if (m_pWeatherEmitter.eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_TERRAIN):
            intersectionLTRB.fMinDist = RwRealMAXVAL
            intersectionLTRB.bCollision = False
            intersectionRTLB.fMinDist = RwRealMAXVAL
            intersectionRTLB.bCollision = False
            if RpWorldForAllWorldSectorIntersections(CNtlPLGlobal.m_pRpWorld, intersectionLTRB.Intersection, CollisionWeatherTerrainOutdoor, intersectionLTRB):
                if intersectionLTRB.bCollision:
                    pParticle.fCollisionDelta = 0.0
                    pParticle.vCollisionPoint = intersectionLTRB.vCollPos
                    pParticle.eCollisionFlag = EPLWEATHER_PARTICLE_COLLISION_TERRAIN
            if intersectionLTRB.bCollision:
                if RpWorldForAllWorldSectorIntersections(CNtlPLGlobal.m_pRpWorld, intersectionRTLB.Intersection, CollisionWeatherTerrainOutdoor, intersectionRTLB):
                    if intersectionRTLB.bCollision:
                        pParticle.fCollisionDelta = 0.0
                        pParticle.vCollisionPoint = intersectionRTLB.vCollPos
                        pParticle.eCollisionFlag = EPLWEATHER_PARTICLE_COLLISION_TERRAIN

        if (m_pWeatherEmitter.eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_WATER):
            intersectionLTRB.fMinDist = RwRealMAXVAL
            intersectionLTRB.bCollision = False
            intersectionRTLB.fMinDist = RwRealMAXVAL
            intersectionRTLB.bCollision = False
            if RpWorldForAllWorldSectorIntersections(CNtlPLGlobal.m_pRpWorld, intersectionLTRB.Intersection, CollisionWeatherWaterOutdoor, intersectionLTRB):
                if intersectionLTRB.bCollision:
                    pParticle.fCollisionDelta = 0.0
                    pParticle.vCollisionPoint = intersectionLTRB.vCollPos
                    pParticle.eCollisionFlag = EPLWEATHER_PARTICLE_COLLISION_WATER
            if not intersectionLTRB.bCollision:
                if RpWorldForAllWorldSectorIntersections(CNtlPLGlobal.m_pRpWorld, intersectionRTLB.Intersection, CollisionWeatherWaterOutdoor, intersectionRTLB):
                    if intersectionRTLB.bCollision:
                        pParticle.fCollisionDelta = 0.0
                        pParticle.vCollisionPoint = intersectionRTLB.vCollPos
                        pParticle.eCollisionFlag = EPLWEATHER_PARTICLE_COLLISION_WATER

        if (m_pWeatherEmitter.eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_OBJECT):
            intersectionLTRB.fMinDist = RwRealMAXVAL
            intersectionLTRB.bCollision = False
            intersectionRTLB.fMinDist = RwRealMAXVAL
            intersectionRTLB.bCollision = False

            if RpWorldForAllAtomicIntersections(CNtlPLGlobal.m_pRpWorld, intersectionLTRB.Intersection, CollisionWeatherAtomic, intersectionLTRB):
                if intersectionLTRB.bCollision:
                    pParticle.fCollisionDelta = 0.0
                    pParticle.vCollisionPoint = intersectionLTRB.vCollPos
                    pParticle.eCollisionFlag = EPLWEATHER_PARTICLE_COLLISION_OBJECT
            if not intersectionLTRB.bCollision:
                if RpWorldForAllAtomicIntersections(CNtlPLGlobal.m_pRpWorld, intersectionRTLB.Intersection, CollisionWeatherAtomic, intersectionRTLB):
                    if intersectionRTLB.bCollision:
                        pParticle.fCollisionDelta = 0.0
                        pParticle.vCollisionPoint = intersectionRTLB.vCollPos
                        pParticle.eCollisionFlag = EPLWEATHER_PARTICLE_COLLISION_OBJECT

        pParticle.eCollisionFlag |= EPLWEATHER_PARTICLE_COLLISION_COMPLETE

        # 	CNtlWorldFieldManager*	pFieldMgr	= GetSceneManager()->GetWorld()->GetWorldFieldMgr();
        # 	CNtlWorldSector*		pSectors	= pFieldMgr->m_pSectors;
        # 	RwInt32					iCurSector	= pFieldMgr->GetSectorIdx(pParticle->vPos);
        # 	CNtlWorldSector*		pSector		= &pSectors[iCurSector];
        #
        # 	if ((m_pWeatherEmitter->eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_TERRAIN))
        # 	{
        # 		intersectionLTRB.fMinDist	= RwRealMAXVAL;
        # 		intersectionLTRB.bCollision = FALSE;
        # 		intersectionRTLB.fMinDist	= RwRealMAXVAL;
        # 		intersectionRTLB.bCollision = FALSE;
        # 		if (pSector->m_pAtomic && CollisionWeatherSectorAtomic(pSector, &intersectionLTRB))
        # 		{
        # 			if (intersectionLTRB.bCollision)
        # 			{
        # 				pParticle->fCollisionDelta	= 0.0f;
        # 				pParticle->vCollisionPoint	= intersectionLTRB.vCollPos;
        # 				pParticle->eCollisionFlag	= EPLWEATHER_PARTICLE_COLLISION_TERRAIN;
        # 			}
        # 		}
        # 		if (!intersectionLTRB.bCollision)
        # 		{
        # 			if (pSector->m_pAtomic && CollisionWeatherSectorAtomic(pSector, &intersectionRTLB))
        # 			{
        # 				if (intersectionRTLB.bCollision)
        # 				{
        # 					pParticle->fCollisionDelta	= 0.0f;
        # 					pParticle->vCollisionPoint	= intersectionRTLB.vCollPos;
        # 					pParticle->eCollisionFlag	= EPLWEATHER_PARTICLE_COLLISION_TERRAIN;
        # 				}
        # 			}
        # 		}
        # 	}
        #
        # 	if ((m_pWeatherEmitter->eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_WATER))
        # 	{
        # 		intersectionLTRB.fMinDist	= RwRealMAXVAL;
        # 		intersectionLTRB.bCollision = FALSE;
        # 		intersectionRTLB.fMinDist	= RwRealMAXVAL;
        # 		intersectionRTLB.bCollision = FALSE;
        # 		if (pSector->m_pWater && RpAtomicForAllIntersections(pSector->m_pWater->_pAtom, &intersectionLTRB.Intersection, CollisionWeatherTriangle, &intersectionLTRB))
        # 		{
        # 			if (intersectionLTRB.bCollision)
        # 			{
        # 				pParticle->fCollisionDelta	= 0.0f;
        # 				pParticle->vCollisionPoint	= intersectionLTRB.vCollPos;
        # 				pParticle->eCollisionFlag	= EPLWEATHER_PARTICLE_COLLISION_WATER;
        # 			}
        # 		}
        # 		if (!intersectionLTRB.bCollision)
        # 		{
        # 			if (pSector->m_pWater && RpAtomicForAllIntersections(pSector->m_pWater->_pAtom, &intersectionRTLB.Intersection, CollisionWeatherTriangle, &intersectionRTLB))
        # 			{
        # 				if (intersectionRTLB.bCollision)
        # 				{
        # 					pParticle->fCollisionDelta	= 0.0f;
        # 					pParticle->vCollisionPoint	= intersectionRTLB.vCollPos;
        # 					pParticle->eCollisionFlag	= EPLWEATHER_PARTICLE_COLLISION_WATER;
        # 				}
        # 			}
        # 		}
        # 	}
        #
        #  	if ((m_pWeatherEmitter->eParticleCollisionFlag & EPLWEATHER_PARTICLE_COLLISION_OBJECT))
        # 	{
        # 		intersectionLTRB.fMinDist	= RwRealMAXVAL;
        # 		intersectionLTRB.bCollision = FALSE;
        # 		intersectionRTLB.fMinDist	= RwRealMAXVAL;
        # 		intersectionRTLB.bCollision = FALSE;
        #
        # 		if (RpWorldForAllAtomicIntersections(CNtlPLGlobal::m_pRpWorld, &intersectionLTRB.Intersection, CollisionWeatherAtomic, &intersectionLTRB))
        # 		{
        # 			if (intersectionLTRB.bCollision)
        # 			{
        # 				pParticle->fCollisionDelta	= 0.0f;
        # 				pParticle->vCollisionPoint	= intersectionLTRB.vCollPos;
        # 				pParticle->eCollisionFlag	= EPLWEATHER_PARTICLE_COLLISION_OBJECT;
        # 			}
        # 		}
        # 		if (!intersectionLTRB.bCollision)
        # 		{
        # 			if (RpWorldForAllAtomicIntersections(CNtlPLGlobal::m_pRpWorld, &intersectionRTLB.Intersection, CollisionWeatherAtomic, &intersectionRTLB))
        # 			{
        # 				if (intersectionRTLB.bCollision)
        # 				{
        # 					pParticle->fCollisionDelta	= 0.0f;
        # 					pParticle->vCollisionPoint	= intersectionRTLB.vCollPos;
        # 					pParticle->eCollisionFlag	= EPLWEATHER_PARTICLE_COLLISION_OBJECT;
        # 				}
        # 			}
        # 		}
        # 	}
        #
        # 	pParticle->eCollisionFlag |= EPLWEATHER_PARTICLE_COLLISION_COMPLETE;

        def NTL_RPROFILE(arg0):
            pass  # TODO(snake): port the rest of this
            #return TRUE;

    def CreateParticle(self, iIndex, iNum) -> "SPLWeatherParticle":
        NTL_SPROFILE("CNtlPLWeatherController::CreateParticle")

        pParticle = NTL_NEW SPLWeatherParticle

        pParticle.fTimeCur = 0.0
        pParticle.fTimeEnd = m_pWeatherEmitter.fParticleLifeTime
        pParticle.fTimeDelta = 0.0

        pParticle.fTimeMoveCur = 0.0
        pParticle.fTimeMoveEnd = 0.0

        # Collision Data
        pParticle.eCollisionFlag = EPLWEATHER_PARTICLE_COLLISION_NONE
        pParticle.fCollisionDelta = 1.0
        pParticle.vCollisionPoint = CNtlPLGlobal.m_vZeroV3

        fClose = (RwReal((iIndex+1) / iNum) < 0.5 ? 1.0 : 2.0)
        pParticle.vPos.x = dPL_WEATHER_RANDOM(m_pWeatherEmitter.vEmitterSize.x * fClose)
        pParticle.vPos.y = dPL_WEATHER_RANDOM(m_pWeatherEmitter.vEmitterSize.y * fClose)
        pParticle.vPos.z = dPL_WEATHER_RANDOM(m_pWeatherEmitter.vEmitterSize.z * fClose)
        pParticle.vPos += m_vWeatherEmitter

        pParticle.vVel = m_pWeatherEmitter.vParticleMotionDir * m_pWeatherEmitter.fParticleMotionVel

        pParticle.fSplinePower = (dPL_WEATHER_RANDOM(m_pWeatherEmitter.fParticleSplinePower) > 0 ? m_pWeatherEmitter.fParticleSplinePower : -m_pWeatherEmitter.fParticleSplinePower)
        pParticle.vPosCtrl = CNtlPLGlobal.m_vZeroV3
        pParticle.vPosPrev = CNtlPLGlobal.m_vZeroV3
        pParticle.vPosNext = CNtlPLGlobal.m_vZeroV3
        pParticle.mat = CNtlPLGlobal.m_matIden

        if m_pWeatherEmitter.eParticleMotionType != EPLWEATHER_PARTICLE_MOTION_TSNAP and m_pWeatherEmitter.fParticleCreateTerrainDist > 0.0:
            fY = pParticle.vPos.y - GetSceneManager().GetWorld().GetWorldSectorHeight(pParticle.vPos)
            if m_pWeatherEmitter.fParticleCreateTerrainDist > fY:
                #NTL_DELETE(pParticle);
                pParticle.vPos.y += m_pWeatherEmitter.fParticleCreateTerrainDist - fY

        def NTL_RPROFILE(pParticle):
            pass  # TODO(snake): port the rest of this
            #return pParticle;

    def DeleteParticle(self, pParticle) -> "SPLWeatherParticle":
        NTL_SPROFILE("CNtlPLWeatherController::DeleteParticle")

        NTL_DELETE(pParticle)

        def NTL_RPROFILE(pParticle):
            pass  # TODO(snake): port the rest of this
            #return pParticle;

    #////////////////////////////////////////////////////////////////////////
    # CNtlPLWeatherControllerPTank
    #////////////////////////////////////////////////////////////////////////
    def __init__(self):
        super().__init__()  # was a C++ initializer list: m_pAtmPTank(NULL)
        ,m_pFrmPTank(None)
,m_pTexPTank(None)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pWeatherProperty, pWeatherEmitter) -> "RwBool":
    NTL_SPROFILE("CNtlPLWeatherControllerPTank::Create")

    if not CNtlPLWeatherController.Create(pWeatherProperty, pWeatherEmitter):
        def NTL_RPROFILE(arg0):
            pass  # TODO(snake): port the rest of this
            #return FALSE;

        iDataFlag = rpPTANKDFLAGCNSVTX2TEXCOORDS | rpPTANKDFLAGARRAY

    if m_eWeatherUpdateFlag & EPLWEATHER_UPDATE_MATRIX:
        iDataFlag |= rpPTANKDFLAGMATRIX
    else:
        iDataFlag |= rpPTANKDFLAGPOSITION

    if m_eWeatherUpdateFlag & EPLWEATHER_UPDATE_COLOR:
        match m_pWeatherEmitter.eParticleBlendingType:
            case EPLWEATHER_PARTICLE_BLENDING_N:
                iDataFlag |= rpPTANKDFLAGCOLOR
            break
            case EPLWEATHER_PARTICLE_BLENDING_Y:
                iDataFlag |= rpPTANKDFLAGVTXCOLOR
            break

    m_pAtmPTank = RpPTankAtomicCreate(pWeatherEmitter.iParticleRenderMax, iDataFlag, 0)
    m_pFrmPTank = RwFrameCreate(); RwMatrixSetIdentity(RwFrameGetMatrix(m_pFrmPTank))
    m_pTexPTank = CNtlPLResourceManager.GetInstance().LoadTexture(m_pWeatherEmitter.strParticleTextureName.c_str(), pWeatherProperty.GetTexturePath())
    DBO_ASSERT(m_pTexPTank, "Texture load failed.")

    RpAtomicSetFrame(m_pAtmPTank, m_pFrmPTank)
    RpPTankAtomicSetActiveParticlesCount(m_pAtmPTank, 0)

    # UV
    uv = [ [ 0.0, 0.0 ] , [ 1.0, 1.0 ] ]
    RpPTankAtomicSetConstantVtx2TexCoords(m_pAtmPTank, uv)

    # SIZE
    RpPTankAtomicSetConstantSize(m_pAtmPTank, m_pWeatherEmitter.vParticleSize)

    # COLOR
    if not (m_eWeatherUpdateFlag & EPLWEATHER_UPDATE_COLOR):
        RpPTankAtomicSetConstantColor(m_pAtmPTank, m_pWeatherEmitter.clrParticleStart)

    RpPTankAtomicSetTexture(m_pAtmPTank, m_pTexPTank)
    RpPTankAtomicSetVertexAlpha(m_pAtmPTank, True)
    RpPTankAtomicSetBlendModes(m_pAtmPTank, rwBLENDSRCALPHA, rwBLENDINVSRCALPHA)

    def NTL_RPROFILE(arg0):
        pass  # TODO(snake): port the rest of this
        #return TRUE;

    def Destroy(self) -> None:
        NTL_SPROFILE("CNtlPLWeatherControllerPTank::Destroy")

        CNtlPLWeatherController.Destroy()

        if m_pAtmPTank:
            if RpAtomicGetFrame(m_pAtmPTank):
                RpAtomicSetFrame(m_pAtmPTank, None)
            RpAtomicDestroy(m_pAtmPTank)
            m_pAtmPTank = None

        if m_pFrmPTank:
            RwFrameDestroy(m_pFrmPTank)
            m_pFrmPTank = None

        if m_pTexPTank:
            CNtlPLResourceManager.GetInstance().UnLoadTexture(m_pTexPTank)
            m_pTexPTank = None

        NTL_EPROFILE()

def Update(self, fElapsed, fFade) -> "RwBool":
    NTL_SPROFILE("CNtlPLWeatherControllerPTank::Update")

    if CNtlPLWeatherController.Update(fElapsed, fFade):
        *RwMatrixGetPos(RwFrameGetMatrix(m_pFrmPTank)) = m_vWeatherEmitter
        RwMatrixUpdate(RwFrameGetMatrix(m_pFrmPTank))
        RwFrameUpdateObjects(m_pFrmPTank)

        pmatCamera = RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera))
        iNumParticle = 0
        if m_listParticle.size():
            it = m_listParticle.begin()
            itEnd = m_listParticle.end()

            RpPTankLockStruct sLockPos, sLockMat, sLockClr, sLockVClr
            RpPTankAtomicLock(m_pAtmPTank, sLockPos, rpPTANKLFLAGPOSITION, rpPTANKLOCKWRITE)
            RpPTankAtomicLock(m_pAtmPTank, sLockMat, rpPTANKLFLAGMATRIX, rpPTANKLOCKWRITE)
            RpPTankAtomicLock(m_pAtmPTank, sLockClr, rpPTANKLFLAGCOLOR, rpPTANKLOCKWRITE)
            RpPTankAtomicLock(m_pAtmPTank, sLockVClr, rpPTANKLFLAGVTXCOLOR, rpPTANKLOCKWRITE)

            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                pParticle = *it
                if pParticle.fDist2dSquared >= m_pWeatherEmitter.fParticleFrustumLengthSquared:
                    it += 1
                    continue

                # PTank Update
                # POSITION
                if sLockPos.data:
                    *sLockPos.data = pParticle.vPos
                    sLockPos.data += sLockPos.stride

                # MATRIX
                if sLockMat.data:
                    RwMatrixCopy(sLockMat.data, pParticle.mat)
                    sLockMat.data += sLockMat.stride

                # COLOR
                if sLockClr.data:
                    *sLockClr.data = pParticle.clr[0]
                    sLockClr.data += sLockClr.stride
                elif sLockVClr.data:
                    (sLockVClr.data)[0] = pParticle.clr[0]
                    (sLockVClr.data)[1] = pParticle.clr[1]
                    (sLockVClr.data)[2] = pParticle.clr[2]
                    (sLockVClr.data)[3] = pParticle.clr[3]
                    sLockVClr.data += sLockVClr.stride

                iNumParticle += 1
                it += 1
            if not (it != itEnd and iNumParticle < m_pWeatherEmitter.iParticleRenderMax): break  # end of do-while

            RpPTankAtomicUnlock(m_pAtmPTank)

        RpPTankAtomicSetActiveParticlesCount(m_pAtmPTank, iNumParticle)

        def NTL_RPROFILE(arg0):
            pass  # TODO(snake): port the rest of this
            #return TRUE;
        def NTL_RPROFILE(arg0):
            pass  # TODO(snake): port the rest of this
            #return FALSE;


        def Render(self) -> "RwBool":
            NTL_SPROFILE("CNtlPLWeatherControllerPTank::Render")

            BeginWeatherPTankRenderState((m_pWeatherEmitter.eParticleRenderStateFlag & EPLWEATHER_PARTICLE_RENDER_STATE_ZTEST), (m_pWeatherEmitter.eParticleRenderStateFlag & EPLWEATHER_PARTICLE_RENDER_STATE_FOG), (m_pWeatherEmitter.eParticleRenderStateFlag & EPLWEATHER_PARTICLE_RENDER_STATE_LIGHT))

            RpAtomicRender(m_pAtmPTank)

            EndWeatherPTankRenderState((m_pWeatherEmitter.eParticleRenderStateFlag & EPLWEATHER_PARTICLE_RENDER_STATE_ZTEST), (m_pWeatherEmitter.eParticleRenderStateFlag & EPLWEATHER_PARTICLE_RENDER_STATE_FOG), (m_pWeatherEmitter.eParticleRenderStateFlag & EPLWEATHER_PARTICLE_RENDER_STATE_LIGHT))

            def NTL_RPROFILE(arg0):
                pass  # TODO(snake): port the rest of this
                #return TRUE;
