# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobDynamicObjectProxy.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobDynamicObjectProxy.cpp` (440 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlSobDynamicObjectProxy import *  # noqa: F403 (it is fine)

# shared
from DynamicObjectTable import *  # noqa: F403 (it is fine)
from NtlObject import *  # noqa: F403 (it is fine)

# core
from NtlMath import *  # noqa: F403 (it is fine)

#// presentation
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLHelpers import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSob import *  # noqa: F403 (it is fine)
from NtlSobDynamicObject import *  # noqa: F403 (it is fine)
from NtlSobDynamicObjectAttr import *  # noqa: F403 (it is fine)
from ItemMixMachineTable import *  # noqa: F403 (it is fine)
from NtlSLLogicDef import *  # noqa: F403 (it is fine)
from NtlSLVisualDeclear import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from DynamicObjectTable import *  # noqa: F403 (it is fine)
from NtlShareTargetMark import *  # noqa: F403 (it is fine)

def DEFINITION_MEMORY_POOL(arg0):

    def __init__(self):
        m_pPLDynamicObject = None
        m_pPLDynamicObjectName = None
        m_pTargetMark = None
        m_pShareTargetMark = None

        m_fObjectWidth = 1.0
        m_fObjectHeight = 1.0
        m_fObjectDepth = 1.0

        m_byMainState = eDYNAMIC_OBJECT_STATE_SPAWN

def __del__(self):
    DestroyPLObjectName()
    DestroyPLTargetMark()
    DestroyDynamicObject()

    NTL_DELETE(m_pShareTargetMark)

def Create(self, uiCompType) -> "RwBool":
    CNtlSobProxy.Create( uiCompType )

    return True

def Destroy(self) -> None:
    CNtlSobProxy.Destroy()

def Update(self, fElapsed) -> None:
    if m_pPLDynamicObjectName:
        pBox = m_pPLDynamicObject.GetBoundingBox()
        vPos = m_pPLDynamicObject.GetPosition()
        vPos.y += (pBox.sup.y - pBox.inf.y) + NTL_NAMEBOX_OFFSET

        m_pPLDynamicObjectName.SetPosition( vPos )

def HandleEvents(self, msg) -> None:
    if msg.Id == g_EventSobCreate:
        pSobCreate = SNtlEventSobDynamicObjectCreate(msg.pData)

        pDynamicObjectTbl = API_GetTableContainer().GetDynamicObjectTable()
        NTL_ASSERT(pDynamicObjectTbl, "CNtlSobDynamicObjectProxy::HandleEvents => Dynamic ObjectTable is null" )

        # Index 가져오기
        idxDynamicObject = INVALID_TBLIDX
        match pSobCreate.byType:
            case eDBO_DYNAMIC_OBJECT_TYPE_HOIPOI_MIX_MACHINE:
                pMachineTable = API_GetTableContainer().GetItemMixMachineTable()
                NTL_ASSERT( pMachineTable, "ItemMixMachine Table is null")

                pTblData = pMachineTable.FindData( pSobCreate.uiTableIndexForType )
                NTL_ASSERT( pTblData, "ItemMixMachine Table index is invalid." << pSobCreate.uiTableIndexForType )

                idxDynamicObject = pTblData.dynamicObjectTblidx
            break
            case _:
                NTL_ASSERTFAIL( "Invalid dynamic object type - " << pSobCreate.byType )
            break

        if idxDynamicObject == INVALID_TBLIDX:
            NTL_ASSERTFAIL( "Dynamic Object Create Failed - Table data is invalid" )
            return

        m_pPLDynamicObject = CreateDynamicObject( pSobCreate.vLoc, idxDynamicObject)
        m_pPLDynamicObject.SetSerialID( m_pSobObj.GetSerialID() )

        pBox = m_pPLDynamicObject.GetBoundingBox()
        if pBox:
            m_fObjectWidth = pBox.sup.x - pBox.inf.x
            m_fObjectHeight = pBox.sup.y - pBox.inf.y
            m_fObjectDepth = pBox.sup.z - pBox.inf.z

        UpdateState( pSobCreate.byState )

        #// 이름 생성
        CreatePLObjectName()
    elif msg.Id == g_EventSobTargetSelect:
        pSobTargetSelect = SNtlEventSobTargetSelect(msg.pData)
        if m_pSobObj.GetSerialID() == pSobTargetSelect.hSerialId:
            CreatePLTargetMark()
    elif msg.Id == g_EventSobTargetSelectRelease:
        DestroyPLTargetMark()
    elif msg.Id == g_EventSobGotFocus:
        m_pPLDynamicObject.SetAddColor( 40, 40, 40 )
    elif msg.Id == g_EventSobLostFocus:
        m_pPLDynamicObject.SetAddColor( 0, 0, 0 )
    elif msg.Id == g_EventAnimEnd:
        pData = msg.pData

        if pData.uiSerialId == m_pSobObj.GetSerialID():
            # Spawn 이후 애니메이션 상태가 업데이트 되지 않을 때
            pDynamicTbl = (m_pSobObj.GetSobAttr()).GetDynamicObjectTbl()

            if pData.uiBaseAnimKey == pDynamicTbl.spawnAnimation:
                m_pPLDynamicObject.SetTriggerAnimation( pDynamicTbl.idleAnimation, 0.0, True )
    elif msg.Id == g_EventDynamicObjectUpdateState:
        pState = SNtlEventDynamicObjectUpdateState(msg.pData)

        UpdateState( pState.pState.byState )
    elif msg.Id == g_EventShareTargetSelect:
        SobShareTargetSelectHandler(msg)
    elif msg.Id == g_EventShareTargetRelease:
        SobShareTargetReleaseHandler(msg)

def SetPosition(self, pPos) -> None:
    if m_pPLDynamicObject:
        m_pPLDynamicObject.SetPosition( pPos )

def SetDirection(self, pDir) -> None:
    if m_pPLDynamicObject:
        fAngle = CNtlMath.LineToAngleY( pDir )
        m_pPLDynamicObject.SetRotate( 0.0, fAngle, 0.0 )

def GetDirection(self) -> "RwV3d":
    if m_pPLDynamicObject:
        return m_pPLDynamicObject.GetDirection()

    return CNtlSobProxy.GetDirection()

def SetAngleY(self, fAngle) -> None:
    if m_pPLDynamicObject:
        m_pPLDynamicObject.SetRotate( 0.0, fAngle, 0.0 )

def GetPLEntityWidth(self) -> "RwReal":
    return m_fObjectWidth

def GetPLEntityHeight(self) -> "RwReal":
    return m_fObjectHeight

def GetPLEntityDepth(self) -> "RwReal":
    return m_fObjectDepth

def EnableNameVisible(self, bVisible) -> None:
    if m_pPLDynamicObjectName:
        m_pPLDynamicObjectName.SetVisible( bVisible )

def SetNameColor(self, pwcName, color) -> None:
    if m_pPLDynamicObjectName:
        m_pPLDynamicObjectName.SetNameColor( pwcName, color )

def CreateDynamicObject(self, vLoc, uiDynamicObjectTblIdx) -> "CNtlPLObject":
    pObject = None

    pTblDat = API_GetTableContainer().GetDynamicObjectTable().FindData( uiDynamicObjectTblIdx )
    if None == pTblDat:
        return None

    sParam: "SPLObjectCreateParam" = None
    sParam.bLoadMap = False
    sParam.pPos = vLoc

    # 스케쥴 로딩을 끈다.
    GetNtlResourceManager().SetLoadScheduling(False)

    # 프로퍼티가 없어서 임시로 하드코딩된 모델 데이타를 체크인한다.
    pObject = (GetSceneManager().CreateEntity( PLENTITY_OBJECT, pTblDat.szModelName, sParam ))

    GetNtlResourceManager().SetLoadScheduling(True)

    NTL_ASSERT( pObject, "Creating the PLEntity of a dynamic object is failed  : " << pTblDat.szModelName )

    pObject.SetSerialID( m_pSobObj.GetSerialID() )

    return pObject

def DestroyDynamicObject(self) -> None:
    if m_pPLDynamicObject:
        GetSceneManager().DeleteEntity( m_pPLDynamicObject )
        m_pPLDynamicObject = None

def CreatePLObjectName(self) -> None:
    DestroyPLObjectName()

    if not m_pSobObj:
        return

    pSobAttr = CNtlSobDynamicObjectAttr(m_pSobObj.GetSobAttr())

    pBox = m_pPLDynamicObject.GetBoundingBox()
    if pBox == None:
        return

    if not pSobAttr.IsNameCreate():
        return

    pName = pSobAttr.GetName()

    m_pPLDynamicObjectName = Helper_CreatePlayerName( None, NTL_OBJ_NAME_COLOR, pName )

    vPos = m_pPLDynamicObject.GetPosition()
    vPos.y += (pBox.sup.y - pBox.inf.y) + NTL_NAMEBOX_OFFSET

    m_pPLDynamicObjectName.SetPosition( vPos )

def DestroyPLObjectName(self) -> None:
    if m_pPLDynamicObjectName:
        GetSceneManager().DeleteEntity( m_pPLDynamicObjectName )
        m_pPLDynamicObjectName = None

def CreatePLTargetMark(self) -> None:
    DestroyPLTargetMark()

    # SobObj 가 존재하면 타겟마크를 생성해주고 아니라면 생성하지 않는다.

    pAttrObj = CNtlSobDynamicObjectAttr( m_pSobObj.GetSobAttr() )
    if None == pAttrObj:
        return

    if m_pShareTargetMark and m_pShareTargetMark.IsShareTargeting():
        # 공유 타겟 설정이 되어 있으면 일반 마크는 뜨지 않는다.
        CreateShareTargetMark(m_pShareTargetMark.GetSlot(), CNtlShareTargetMark.SHARE_TARGET_TARGET)
        return

    if None == m_pTargetMark:
        pBox = m_pPLDynamicObject.GetBoundingBox()
        if pBox == None:
            return

        vPos = m_pPLDynamicObject.GetPosition()
        vPos.y += (pBox.sup.y - pBox.inf.y)+NTL_NAMEBOX_OFFSET

        m_pTargetMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, NTL_VID_MARK_TARGET)
        m_pTargetMark.SetPosition(vPos)

def DestroyPLTargetMark(self) -> None:
    if m_pShareTargetMark and m_pShareTargetMark.IsShareTargeting():
        m_pShareTargetMark.CreateShareTargetMark(m_pShareTargetMark.GetSlot(), CNtlShareTargetMark.SHARE_TARGET_NORMAL)
    elif m_pTargetMark:
        GetSceneManager().DeleteEntity(m_pTargetMark)
        m_pTargetMark = None

def UpdateState(self, byState) -> None:
    m_byMainState = byState

    # State에 알맞은 Animation을 적용한다.
    pDynamicTbl = (m_pSobObj.GetSobAttr()).GetDynamicObjectTbl()

    uiAniKey = pDynamicTbl.idleAnimation
    match byState:
        case eDYNAMIC_OBJECT_STATE_SPAWN:
            uiAniKey = pDynamicTbl.spawnAnimation
        m_pPLDynamicObject.SetTriggerAnimation( uiAniKey, 0.0, False )
        break
        case eDYNAMIC_OBJECT_STATE_IDLE:
            uiAniKey = pDynamicTbl.idleAnimation
        m_pPLDynamicObject.SetTriggerAnimation( uiAniKey, 0.0, True )
        break
        case eDYNAMIC_OBJECT_STATE_DESPAWN:
            uiAniKey = pDynamicTbl.despawnAnimation
        m_pPLDynamicObject.SetTriggerAnimation( uiAniKey, 0.0, False )
        break
        case _:
            break

def CreateShareTargetMark(self, bySlot, type) -> None:
    if not m_pShareTargetMark:
        m_pShareTargetMark = NTL_NEW CNtlShareTargetMark(m_pSobObj)

    m_pShareTargetMark.CreateShareTargetMark(bySlot, type)

def DeleteShareTargetMark(self) -> None:
    if not m_pShareTargetMark:
        return

    m_pShareTargetMark.DeleteShareTargetMark()

def SobShareTargetSelectHandler(self, pMsg) -> None:
    pData = pMsg.pData
    if pData.hSerialId == m_pSobObj.GetSerialID():
        # 기존 타겟 마크를 삭제하기 전에 현재 상태를 저장해둔다
        bTargetMode = m_pTargetMark ? True : False

        DestroyPLTargetMark()

        if bTargetMode:
            CreateShareTargetMark(pData.bySlot, CNtlShareTargetMark.SHARE_TARGET_TARGET)
        else:
            CreateShareTargetMark(pData.bySlot, CNtlShareTargetMark.SHARE_TARGET_NORMAL)

def SobShareTargetReleaseHandler(self, pMsg) -> None:
    pData = pMsg.pData
    if pData.hSerialId == m_pSobObj.GetSerialID():
        DeleteShareTargetMark()
