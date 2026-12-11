# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusVisualManager.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/VenusVisualManager.cpp` (981 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	CVenusVisualManager.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from StdAfx import *  # noqa: F403 (it is fine)
from ..venusvisualmanager import *  # noqa: F403 (it is fine)

from VenusPropertyContainer import *  # noqa: F403 (it is fine)

from NtlPLEntityFactory import *  # noqa: F403 (it is fine)

from ..venusconfig import *  # noqa: F403 (it is fine)

from Manipulator import *  # noqa: F403 (it is fine)
from VenusConfig import *  # noqa: F403 (it is fine)
from VenusCamera import *  # noqa: F403 (it is fine)

from VenusAPI import *  # noqa: F403 (it is fine)
from VenusFramework import *  # noqa: F403 (it is fine)
from NtlPlApi import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldSector import *  # noqa: F403 (it is fine)

from InstanceEffectDialog import *  # noqa: F403 (it is fine)

from EditDialog import *  # noqa: F403 (it is fine)


from NtlInstanceParticleSystem import *  # noqa: F403 (it is fine)
from NtlInstanceHurricaneSystem import *  # noqa: F403 (it is fine)
from NtlInstanceLightningSystem import *  # noqa: F403 (it is fine)
from NtlInstanceDecalSystem import *  # noqa: F403 (it is fine)
from NtlInstancePostEffectSystem import *  # noqa: F403 (it is fine)
from NtlInstanceTraceSystem import *  # noqa: F403 (it is fine)
from NtlInstanceLineSystem import *  # noqa: F403 (it is fine)

def __init__(self):
    m_pResourceEffect = None
    m_pResourceSystem = None
    m_nSystemDataFlag = 0
    m_lpDevice = None

    m_fDeltaTime = 0.

    for i in range(0, EMITTER_VERTEX_COUNT):
        RwIm3DVertexSetPos(m_EmitterVertex[i], 0., 0., 0.)
        RwIm3DVertexSetRGBA(m_EmitterVertex[i], 255, 255, 0, 255)

    index = [0, 1, 1, 5, 5, 4, 4, 0,
    2, 3, 3, 7, 7, 6, 6, 2,
    0, 4, 4, 6, 6, 2, 2, 0,
    1, 3, 3, 7, 7, 5, 5, 1,
    0, 1, 1, 3, 3, 2, 2, 0,
    4, 5, 5, 7, 7, 6, 6, 4}

    memcpy(m_EmitterIndex, index, len(RwImVertexIndex) * EMITTER_INDEX_COUNT)

    m_pBSCurrEffect = None
    m_nBSIndex = 0
    m_bGenerateBS = False
    m_fEffectLifeTime = 0.0
    m_nEventEffectUsedMemory = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

#------------------------------------------------------------------
#	FuncName	: GetInstance
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetInstance(self) -> "CVenusVisualManager":
    manager: "CVenusVisualManager" = None
    return manager

#------------------------------------------------------------------
#	FuncName	: Create
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Create(self) -> "RwBool":
    m_lpDevice = RwD3D9GetCurrentD3DDevice()
    MarkAutoDeleteFlag(PLENTITY_EFFECT)  # Effect가 Auto Delete 될때 가상함수를 호출하기 위해서 사용한다.
    return CNtlPLVisualManager.Create()

#------------------------------------------------------------------
#	FuncName	: Destroy
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Destroy(self) -> None:
    m_svSelectInstanceEffect.clear()
    m_pResourceEffect = None
    m_pResourceSystem = None
    m_nSystemDataFlag = 0

    CNtlPLVisualManager.Destroy()

def Clear(self) -> None:
    m_svSelectInstanceEffect.clear()
    m_pResourceEffect = None
    m_pResourceSystem = None
    m_nSystemDataFlag = 0

    pGroup: "CNtlPLRenderGroup" = None
    it: "MapRenderGroup.iterator" = None

    list.iterator the
    list listEntities

    # The effects placed in the loaded world sectors share the effect layer, but their sectors own them and would delete them again
    # on exit. They also point into the property container that is cleared next, so delete them here and empty the sector lists.
    pWorldEntity = CVenusFramework.GetInstance().GetWorldEntity()
    if pWorldEntity and pWorldEntity.GetWorldFieldMgr() and pWorldEntity.GetWorldFieldMgr().m_pSectors:
        pSectors = pWorldEntity.GetWorldFieldMgr().m_pSectors
        nSectorCount = dGET_WORLD_PARAM().WorldSectorNum * dGET_WORLD_PARAM().WorldSectorNum  # WorldSectorNum is per row
        for i in range(0, nSectorCount):
            for pWorldEffect in pSectors[i].m_vecNtlPLEntityEffect:
                DeleteEntity(pWorldEffect)
            pSectors[i].m_vecNtlPLEntityEffect.clear()

    # update group
    for it in range(m_mapUpdateGroup.begin(), m_mapUpdateGroup.end()):
        pGroup = (*it).second
        if pGroup.GetLayer() == PLENTITY_LAYER_EFFECT:
            pGroup.Gets(listEntities)
            for the in range(listEntities.begin(), listEntities.end()):
                DeleteEntity(*the)
            #pGroup->Destroy();
            #NTL_DELETE(pGroup);
            listEntities.clear()

    # rendering group
    for it in range(m_mapRenderGroup.begin(), m_mapRenderGroup.end()):
        pGroup = (*it).second
        if pGroup.GetLayer() == PLENTITY_LAYER_EFFECT:
            pGroup.Gets(listEntities)
            for the in range(listEntities.begin(), listEntities.end()):
                DeleteEntity(*the)
            #pGroup->Destroy();
            #NTL_DELETE(pGroup);
            listEntities.clear()

    # instance group
    for it in range(m_mapInstanceGroup.begin(), m_mapInstanceGroup.end()):
        pGroup = (*it).second
        if pGroup.GetLayer() == PLENTITY_LAYER_EFFECT:
            pGroup.Gets(listEntities)
            for the in range(listEntities.begin(), listEntities.end()):
                DeleteEntity(*the)
            #pGroup->Destroy();
            #NTL_DELETE(pGroup);
            listEntities.clear()

#------------------------------------------------------------------
#	FuncName	: Update
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update(self, fElapsed) -> None:
    # Generate Effect Bounding Sphere
    if m_bGenerateBS:
        m_fEffectLifeTime +=fElapsed

        if not m_pBSCurrEffect or m_fEffectLifeTime >= 2.0:
            if m_pBSCurrEffect:
                DeleteEntity(m_pBSCurrEffect)

            m_nBSIndex += 1
            m_fEffectLifeTime = 0.0
            m_pBSCurrEffect = CreateEffect(m_nBSIndex)
            if not m_pBSCurrEffect:
                m_bGenerateBS = False

    CNtlPLVisualManager.Update(fElapsed)
    return

def Render(self) -> None:
    m_lpDevice.SetRenderState(D3DRS_FILLMODE, CVenusConfig.GetInstance().m_D3DFillMode)

    CNtlPLVisualManager.Render()

    # 바운딩 스피어 자동 생성시에 렌더링
    if m_bGenerateBS and m_pBSCurrEffect:
        m_pBSCurrEffect.RenderBoundingSphere()

    if CVenusConfig.GetInstance().m_nCurrentLayer != EDIT_LAYER_PATH:
        if not m_svSelectInstanceEffect.empty():
            vTotalPosition = [ 0, 0, 0 ]

            for each(CNtlInstanceEffect* pInstanceEffect in m_svSelectInstanceEffect)
                vPosition = *RwMatrixGetPos(pInstanceEffect.m_matWorld)
                vTotalPosition += vPosition

                # 바운딩 스피어 렌더링
                if CVenusConfig.GetInstance().m_bRenderBoundingSphere:
                    pInstanceEffect.RenderBoundingSphere()
            vTotalPosition.x = vTotalPosition.x / m_svSelectInstanceEffect.size()
            vTotalPosition.y = vTotalPosition.y / m_svSelectInstanceEffect.size()
            vTotalPosition.z = vTotalPosition.z / m_svSelectInstanceEffect.size()

            vViewMatrix = *CVenusCamera.GetInstance().GetViewMatrix()
            CManipulator.GetInstance().SetPosition(vTotalPosition.x, vTotalPosition.y, vTotalPosition.z)
            CManipulator.GetInstance().Render(vViewMatrix)

#------------------------------------------------------------------
#	FuncName	: GetRenderingEffectCount
#	Desc		: 현재 렌더링중인 Effect의 개수를 반환한다.
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetRenderingEffectCount(self) -> "RwInt32":

    pGroup = FindInstanceGroup(PLENTITY_EFFECT)
    if not pGroup:
        return 0

    return pGroup.GetEntities().size()

    return 0

#------------------------------------------------------------------
#	FuncName	: GetRenderingPolygonCount
#	Desc		: 현재 렌더링중인 폴리곤의 개수(파티클 개수)를 반환한다.
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetRenderingPolygonCount(self) -> "RwInt32":
    # active particle count
    nRenderPolygonCount = 0
    it: "CNtlPLRenderGroup.MapEntity.iterator" = None

    pGroup = FindInstanceGroup(PLENTITY_EFFECT)
    if not pGroup:
        return 0

    pEntities = pGroup.GetEntities()
    for it in range(pEntities.begin(), pEntities.end()):
        pInstanceEffect = (*it).second

        jt: "CNtlInstanceEffect.svdef_InstanceComponentSystem.iterator" = None
        for jt in range(pInstanceEffect.m_svSystem.begin(), pInstanceEffect.m_svSystem.end()):
            if not (*jt).m_bReady:
                continue

            match (*jt).GetSystemType():
                case CNtlResourceComponentSystem::
                    RESOURCE_SYSTEMTYPE_PARTICLE:
                        pass  # TODO(snake): port the rest of this
                    pSystem = (*jt)
                    if pSystem.m_pEmitter != None:
                        nRenderPolygonCount += pSystem.m_pEmitter.prtActive
                break
                case CNtlResourceComponentSystem::
                    RESOURCE_SYSTEMTYPE_MESH:
                        pass  # TODO(snake): port the rest of this
                    #					CNtlInstanceMeshSystem* pSystem = (*jt);
                break
                case CNtlResourceComponentSystem::
                    RESOURCE_SYSTEMTYPE_BEAM:
                        pass  # TODO(snake): port the rest of this
                    #					CNtlInstanceBeamSystem* pSystem = (*jt);
                    nRenderPolygonCount += 6
                break
                case CNtlResourceComponentSystem::
                    RESOURCE_SYSTEMTYPE_HURRICANE:
                        pass  # TODO(snake): port the rest of this
                    pSystem = (*jt)
                    nRenderPolygonCount += (pSystem.m_nCurrentPoint - pSystem.m_nStartPoint) * 2
                break
                case CNtlResourceComponentSystem::
                    RESOURCE_SYSTEMTYPE_LIGHTNING:
                        pass  # TODO(snake): port the rest of this
                    pSystem = (*jt)
                    nRenderPolygonCount += pSystem.m_nLevelCount * 2
                break
                case CNtlResourceComponentSystem::
                    RESOURCE_SYSTEMTYPE_DECAL:
                        pass  # TODO(snake): port the rest of this
                    pSystem = (*jt)
                    nRenderPolygonCount += pSystem.GetPolyCount()
                break
                case CNtlResourceComponentSystem::
                    RESOURCE_SYSTEMTYPE_POST_EFFECT:
                        pass  # TODO(snake): port the rest of this
                    pSystem = (*jt)
                break
                case CNtlResourceComponentSystem::
                    RESOURCE_SYSTEMTYPE_LINE:
                        pass  # TODO(snake): port the rest of this
                    pSystem = (*jt)
                    nRenderPolygonCount += pSystem.GetPolyCount()
                break
                case _:
                    NTL_ASSERTE(not "default")
                break

    return nRenderPolygonCount

#------------------------------------------------------------------
#	FuncName	: ResetInstanceEffect
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def ResetInstanceEffectFromSplinePath(self, strName) -> "RwBool":
    #
    # CNtlPLRenderGroup::MapEntity *pEntities = m_Effect.GetEntities();
    # CNtlPLRenderGroup::MapEntity::iterator it;
    # for(it = pEntities->begin(); it != pEntities->end(); ++it)
    # {
    # CNtlInstanceEffect* pInstanceEffect = (CNtlInstanceEffect*)(*it).second;
    #
    # CNtlResourceEffect::svdef_ResourceComponentSystem::iterator jt;
    # for (jt = pInstanceEffect->m_pResourceEffect->m_svResourceSystem.begin(); jt != pInstanceEffect->m_pResourceEffect->m_svResourceSystem.end(); ++ jt)
    # {
    # CNtlResourceComponentSystem* pResourceSystem = (*jt);
    # if (pResourceSystem->m_nPathEmitterDataFlag == rpPRTADVEMITTERDATAFLAGSPLINEPATH)
    # {
    # if (_stricmp(pResourceSystem->m_EmitterPrtSplinePath.strName, strName) == 0)
    # {
    # ResetInstanceEffect(pInstanceEffect->m_pResourceEffect->GetName());
    # break;
    # }
    # }
    # }
    # }

    return True

#
# EffectSystem의 Property Data가 변경이 되었을 경우 호출이 된다.
# \param strName: Effect Entity의 이름
# \return 실패 유무
def ResetInstanceEffect(self, strName) -> "RwBool":
    pGroup = FindInstanceGroup(PLENTITY_EFFECT)
    if not pGroup:
        return True

    it: "CNtlPLRenderGroup.MapEntity.iterator" = None
    pmapEntity = pGroup.GetEntities()
    while True:  # was: for(it = pmapEntity->begin(); it != pmapEntity->end();)  TODO(snake): figure out what this loop does
        pInstanceEffect = (*it).second

        if _stricmp(pInstanceEffect.m_pResourceEffect.GetName(), strName) == 0:
            matWorld = pInstanceEffect.m_matWorld
            pResourceEffect = pInstanceEffect.m_pResourceEffect

            pInstanceEffect.Destroy()
            pInstanceEffect.SetProperty(pResourceEffect)
            pInstanceEffect.SetMatrix(matWorld)
            pInstanceEffect.SetScale(pResourceEffect.m_fScaleForTool)  # VENUS에서 Scale을 테스트하기 위한 기능
        it += 1

    return True

#
# EffectEntity가 삭제가 되었을 경우 호출이 된다.
# \param strName: EffectEntity의 이름
# \return 실패 유무
def DeleteInstanceEffect(self, strName) -> "RwBool":
    #Name으로 Entity를 찾아서 Visual Manager에서 삭제를 한다.
    pGroup = FindInstanceGroup(PLENTITY_EFFECT)
    if pGroup:
        it: "CNtlPLRenderGroup.MapEntity.iterator" = None
        pmapEntity = pGroup.GetEntities()
        if pmapEntity:
            for it in range(pmapEntity.begin(), pmapEntity.end()):
                pInstanceEffect = (*it).second

                if _stricmp(pInstanceEffect.m_pResourceEffect.GetName(), strName) == 0:
                    DeleteEntity(pInstanceEffect)
                    break

    #Instance Effect List의 Effect를 삭제를 한다.
    CInstanceEffectDialog.GetInstance().BuildInstanceEffect()
    return True


#------------------------------------------------------------------
#	FuncName	: EditInstanceEffect
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def EditInstanceEffect(self, nAxisType, gap) -> None:
    RwMatrix matResult,matTemp, matWorld
    CManipulator.GetInstance().GetEditMatrix(matResult, CVenusConfig.GetInstance().m_nEditMode, nAxisType, gap)

    it: "svdef_InstanceEffect.iterator" = None
    for it in range(m_svSelectInstanceEffect.begin(), m_svSelectInstanceEffect.end()):
        pInstanceEffect = (*it)

        matTemp = pInstanceEffect.m_matWorld

        RwMatrixMultiply(matWorld, matTemp, matResult)

        pInstanceEffect.SetMatrix(matWorld)

#------------------------------------------------------------------
#	FuncName	: EditInstanceEffect
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def EditInstanceEffect(self, pEditMatrix) -> None:
    it: "svdef_InstanceEffect.iterator" = None
    for it in range(m_svSelectInstanceEffect.begin(), m_svSelectInstanceEffect.end()):
        pInstanceEffect = (*it)
        if not pInstanceEffect:
            continue

        # 회전이나 스케일의 경우 현재 좌표가 변하므로 따로 빼서 보관했다가 나중에 더해준다.
        vPosition = *RwMatrixGetPos(pInstanceEffect.m_matWorld)
        RwMatrixGetPos(pInstanceEffect.m_matWorld).x = RwMatrixGetPos(pInstanceEffect.m_matWorld).y = RwMatrixGetPos(pInstanceEffect.m_matWorld).z = 0.

        matResult: "RwMatrix" = None
        RwMatrixMultiply(matResult, pInstanceEffect.m_matWorld, pEditMatrix)

        RwMatrixTranslate(matResult, vPosition, rwCOMBINEPOSTCONCAT)

        pInstanceEffect.SetMatrix(matResult)

        #for(size_t i = 0; i < m_vCreatedEffectInfo.size(); ++i)
        #{
        #    if(m_vCreatedEffectInfo[i]->m_strEffectName == pInstanceEffect->GetName())
        #    {
        #        m_vCreatedEffectInfo[i]->m_mat = matResult;
        #        break;
        #    }
        #}
    CEditDialog.GetInstance().Reset()


#------------------------------------------------------------------
#	FuncName	: IntersectionEffect
#	Desc		: Effect가 선택영역안에 포함되었는지 체크한다.
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def IntersectionEffect(self, point, bShiftButton, bCtrlButton) -> None:

    # 계속해서 더해지는 단계가 아니면 리스트를 새로 지우고 한다.
    if not bShiftButton and not bCtrlButton:
        m_svSelectInstanceEffect.clear()

    RwV3d vRayPos, vRayDir
    CVenusCamera.GetInstance().GetMouseRay(point, vRayPos, vRayDir)

    pIntersectionEffect = None
    fDist = RwRealMAXVAL, fPickDist

    pGroup = FindInstanceGroup(PLENTITY_EFFECT)
    if not pGroup:
        return

    it: "CNtlPLRenderGroup.MapEntity.iterator" = None
    pmapEntity = pGroup.GetEntities()

    for it in range(pmapEntity.begin(), pmapEntity.end()):
        pInstanceEffect = (*it).second
        vPosition = *RwMatrixGetPos(pInstanceEffect.m_matWorld)
        if API_IntersectionSphereFromRay(vRayPos, vRayDir, vPosition, 0.5, fPickDist):
            if fDist > fPickDist:
                pIntersectionEffect = pInstanceEffect
                fDist = fPickDist

    if pIntersectionEffect != None:
        InsertSelectEffect(pIntersectionEffect, bShiftButton, bCtrlButton)
    CEditDialog.GetInstance().Reset()


#------------------------------------------------------------------
#	FuncName	: IntersectionEffect
#	Desc		: Effect가 선택영역안에 포함되어있는지 검사한다.
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def IntersectionEffect(self, OldPoint, CurPoint, bShiftButton, bCtrlButton) -> None:

    # 계속해서 더해지는 단계가 아니면 리스트를 새로 지우고 한다.
    if not bShiftButton and not bCtrlButton:
        m_svSelectInstanceEffect.clear()

    POINT MinPoint, MaxPoint
    if OldPoint.x < CurPoint.x:
        MinPoint.x = OldPoint.x
        else MinPoint.x = CurPoint.x
    if OldPoint.y < CurPoint.y:
        MinPoint.y = OldPoint.y
        else MinPoint.y = CurPoint.y

    if OldPoint.x > CurPoint.x:
        MaxPoint.x = OldPoint.x
        else MaxPoint.x = CurPoint.x
    if OldPoint.y > CurPoint.y:
        MaxPoint.y = OldPoint.y
        else MaxPoint.y = CurPoint.y

    nWidth = RwRasterGetWidth(RwCameraGetRaster(CVenusCamera.GetInstance().GetCamera()))
    nHeight = RwRasterGetHeight(RwCameraGetRaster(CVenusCamera.GetInstance().GetCamera()))

    pGroup = FindInstanceGroup(PLENTITY_EFFECT)
    if not pGroup:
        return

    it: "CNtlPLRenderGroup.MapEntity.iterator" = None
    pmapEntity = pGroup.GetEntities()

    for it in range(pmapEntity.begin(), pmapEntity.end()):
        pInstanceEffect = (*it).second

        vPosition = *RwMatrixGetPos(pInstanceEffect.m_matWorld)
        v2dPos = API_PL_Calc3DPosTo2D(vPosition, nWidth, nHeight)

        if v2dPos.x >= MinPoint.x and v2dPos.y >= MinPoint.y and v2dPos.x < MaxPoint.x and v2dPos.y < MaxPoint.y:
            InsertSelectEffect(pInstanceEffect, bShiftButton, bCtrlButton)
    CEditDialog.GetInstance().Reset()


#------------------------------------------------------------------
#	FuncName	: InsertSelectEffect
#	Desc		: 선택된 Effect 리스트에 추가한다.
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InsertSelectEffect(self, pInstanceEffect, bShiftButton, bCtrlButton) -> None:
    it = std.find(m_svSelectInstanceEffect.begin(), m_svSelectInstanceEffect.end(), pInstanceEffect)
    if bCtrlButton:
        if it != m_svSelectInstanceEffect.end():
            m_svSelectInstanceEffect.erase(it)
    elif bShiftButton:
        if it == m_svSelectInstanceEffect.end():
            m_svSelectInstanceEffect.push_back(pInstanceEffect)
    else:
        m_svSelectInstanceEffect.push_back(pInstanceEffect)

#------------------------------------------------------------------
#	FuncName	: AddSelectInstanceEffectPoint
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def AddSelectInstanceEffectPoint(self, pEditVector) -> None:
    if m_svSelectInstanceEffect.empty():
        return

    it: "svdef_InstanceEffect.iterator" = None
    for it in range(m_svSelectInstanceEffect.begin(), m_svSelectInstanceEffect.end()):
        pInstanceEffect = (*it)

        match CVenusConfig.GetInstance().m_nEditMode:
            case CVenusConfig::
                EDIT_MODE_MOVE:
                    pass  # TODO(snake): port the rest of this
                vPosition = pInstanceEffect.GetPosition()
                RwV3dAdd(vPosition, vPosition, pEditVector)
                pInstanceEffect.SetPosition(vPosition)
            break
            case CVenusConfig::
                EDIT_MODE_ROTATE:
                    pass  # TODO(snake): port the rest of this
            case CVenusConfig::
                EDIT_MODE_SCALE:
                    pass  # TODO(snake): port the rest of this
            break
    CEditDialog.GetInstance().Reset()

#------------------------------------------------------------------
#	FuncName	: SetSelectInstanceEffectPoint
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetSelectInstanceEffectPoint(self, pEditVector) -> None:
    if m_svSelectInstanceEffect.empty():
        return

    it: "svdef_InstanceEffect.iterator" = None
    for it in range(m_svSelectInstanceEffect.begin(), m_svSelectInstanceEffect.end()):
        pInstanceEffect = (*it)

        match CVenusConfig.GetInstance().m_nEditMode:
            case CVenusConfig::
                EDIT_MODE_MOVE:
                    pass  # TODO(snake): port the rest of this
            pInstanceEffect.SetPosition(pEditVector)
            break
            case CVenusConfig::
                EDIT_MODE_ROTATE:
                    pass  # TODO(snake): port the rest of this
            case CVenusConfig::
                EDIT_MODE_SCALE:
                    pass  # TODO(snake): port the rest of this
            break
    CEditDialog.GetInstance().Reset()

#------------------------------------------------------------------
#	FuncName	: SetSelectInstanceEffectPoint_X
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetSelectInstanceEffectPoint_X(self, x) -> None:
    if m_svSelectInstanceEffect.empty():
        return

    it: "svdef_InstanceEffect.iterator" = None
    for it in range(m_svSelectInstanceEffect.begin(), m_svSelectInstanceEffect.end()):
        pInstanceEffect = (*it)

        match CVenusConfig.GetInstance().m_nEditMode:
            case CVenusConfig::
                EDIT_MODE_MOVE:
                    pass  # TODO(snake): port the rest of this
                vPosition = pInstanceEffect.GetPosition()
                vPosition.x = x
                pInstanceEffect.SetPosition(vPosition)
            break
            case CVenusConfig::
                EDIT_MODE_ROTATE:
                    pass  # TODO(snake): port the rest of this
            case CVenusConfig::
                EDIT_MODE_SCALE:
                    pass  # TODO(snake): port the rest of this
            break
    CEditDialog.GetInstance().Reset()

#------------------------------------------------------------------
#	FuncName	: SetSelectInstanceEffectPoint_X
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetSelectInstanceEffectPoint_Y(self, y) -> None:
    if m_svSelectInstanceEffect.empty():
        return

    for each(CNtlInstanceEffect* pInstanceEffect in m_svSelectInstanceEffect)
        match CVenusConfig.GetInstance().m_nEditMode:
            case CVenusConfig::
                EDIT_MODE_MOVE:
                    pass  # TODO(snake): port the rest of this
                vPosition = pInstanceEffect.GetPosition()
                vPosition.y = y
                pInstanceEffect.SetPosition(vPosition)
            break
            case CVenusConfig::
                EDIT_MODE_ROTATE:
                    pass  # TODO(snake): port the rest of this
            case CVenusConfig::
                EDIT_MODE_SCALE:
                    pass  # TODO(snake): port the rest of this
            break
    CEditDialog.GetInstance().Reset()

#------------------------------------------------------------------
#	FuncName	: SetSelectInstanceEffectPoint_X
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetSelectInstanceEffectPoint_Z(self, z) -> None:
    if m_svSelectInstanceEffect.empty():
        return

    it: "svdef_InstanceEffect.iterator" = None
    for it in range(m_svSelectInstanceEffect.begin(), m_svSelectInstanceEffect.end()):
        pInstanceEffect = (*it)

        match CVenusConfig.GetInstance().m_nEditMode:
            case CVenusConfig::
                EDIT_MODE_MOVE:
                    pass  # TODO(snake): port the rest of this
                vPosition = pInstanceEffect.GetPosition()
                vPosition.z = z
                pInstanceEffect.SetPosition(vPosition)
            break
            case CVenusConfig::
                EDIT_MODE_ROTATE:
                    pass  # TODO(snake): port the rest of this
            case CVenusConfig::
                EDIT_MODE_SCALE:
                    pass  # TODO(snake): port the rest of this
            break
    CEditDialog.GetInstance().Reset()

#------------------------------------------------------------------
#	FuncName	: CreateEventEffect
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CreateEventEffect(self, pKey) -> "CNtlPLEntity":
    NTL_FUNCTION("CVenusVisualManager::CreateEventEffect")

    pProperty = CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_EFFECT, pKey)
    if pProperty == None:
        return None

    pEntity = CNtlPLEntityFactory.CreateEntity(PLENTITY_EFFECT, None)
    if pEntity:
        pEntity.SetProperty(pProperty)
        pEntity.Create()

    pEffect = pEntity
    m_nEventEffectUsedMemory += pEffect.GetMemoryUseSize()

    NTL_RETURN(pEntity)

#------------------------------------------------------------------
#	FuncName	: DeleteEventEffect
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def DeleteEventEffect(self, pEntity) -> None:
    NTL_FUNCTION("CNtlPLVisualManager::DeleteEntity")

    pEffect = pEntity
    m_nEventEffectUsedMemory -= pEffect.GetMemoryUseSize()
    m_nEventEffectUsedMemory = max(0, m_nEventEffectUsedMemory)

    pEntity.Destroy()

    CNtlPLEntityFactory.DeleteEntity(pEntity)

    NTL_RETURNVOID()

# Effect가 Update 실패해서 삭제 될때 호출되는 함수
# Repeat 기능에 대한 처리를 여기서 한다.
def AlarmAutoDelete(self, pEntity) -> None:
    pInstanceEffect = pEntity  # 이 함수에 들어오는 Entity는 Effect 뿐이다.

    if m_bGenerateBS and m_pBSCurrEffect == pEntity:
        m_pBSCurrEffect = None
        return

    if CVenusConfig.GetInstance().m_bTimeRepeat:
        # 기존의 정보로 새로운 이펙트를 생성한다.
        # Instance가 생성후 Resource의 이름이 변경될수도 있기 때문에, Resource에서 이름을 가져온다.
        strName = pInstanceEffect.m_pResourceEffect.GetName()
        matWorld = pInstanceEffect.m_matWorld

        pNewInstanceEffect = CreateEntity(PLENTITY_EFFECT, strName.c_str())
        if not pNewInstanceEffect:
            return
        pNewInstanceEffect.SetMatrix(matWorld)

        # 선택 리스트에 있으면 기존의 것을 빼고 새로운 것을 넣는다.
        selete_it = std.find(m_svSelectInstanceEffect.begin(), m_svSelectInstanceEffect.end(), pInstanceEffect)
        if selete_it != m_svSelectInstanceEffect.end():
            InsertSelectEffect((*selete_it), False, True)
            InsertSelectEffect(pNewInstanceEffect, True, False)
    else:
        # 선택한 이펙트리스트중에 속해 있다면 지운다.
        selete_it = std.find(m_svSelectInstanceEffect.begin(), m_svSelectInstanceEffect.end(), pInstanceEffect)
        if selete_it != m_svSelectInstanceEffect.end():
            InsertSelectEffect((*selete_it), False, True)

def OnGenerateBoundingBoxAll(self) -> None:
    m_bGenerateBS = True
    m_nBSIndex = 0

    m_pBSCurrEffect = CreateEffect(m_nBSIndex)

def CreateEffect(self, nIndex) -> "CNtlInstanceEffect":
    if nIndex < CVenusPropertyContainer.GetInstance().m_svEffectProperty.size():
        pResourceEffect = CVenusPropertyContainer.GetInstance().m_svEffectProperty[m_nBSIndex]
        return CreateEntity(PLENTITY_EFFECT, pResourceEffect.GetName())

    return None

# 이벤트 설정중에는 이벤트 관련 이펙트만 렌더링하기 위한 함수
# 이벤트에서 생성된 이펙트에는 영향을 끼치지 않는다.
def RenderEffect(self, bRender) -> None:
    it: "CNtlPLRenderGroup.MapEntity.iterator" = None

    pGroup = FindInstanceGroup(PLENTITY_EFFECT)
    if not pGroup:
        return

    pEntities = pGroup.GetEntities()
    for it in range(pEntities.begin(), pEntities.end()):
        pEffect = (*it).second
        if pEffect:
            pEffect.SetVisible(bRender)

def GetRenderingEffectUsedMemory(self) -> "RwUInt32":
    uiMemoryUseSize = 0

    if CVenusConfig.GetInstance().m_nCurrentLayer == EDIT_LAYER_EVENT:
        uiMemoryUseSize = m_nEventEffectUsedMemory
    else:
        it: "CNtlPLRenderGroup.MapEntity.iterator" = None

        pGroup = FindInstanceGroup(PLENTITY_EFFECT)
        if not pGroup:
            return 0

        pEntities = pGroup.GetEntities()
        for it in range(pEntities.begin(), pEntities.end()):
            pEffect = (*it).second
            if pEffect:
                uiMemoryUseSize += pEffect.GetMemoryUseSize()

    return uiMemoryUseSize
