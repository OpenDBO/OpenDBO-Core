# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTSCTAgency.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTSCTAgency.cpp` (1479 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from DboTSCTAgency import *  # noqa: F403 (it is fine)
from DboTSCTCtrl import *  # noqa: F403 (it is fine)
from DboTSCTRecv import *  # noqa: F403 (it is fine)
from DboTSCMain import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from DboTSDefine import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from ObjectTable import *  # noqa: F403 (it is fine)
from NtlObject import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobMonster import *  # noqa: F403 (it is fine)
from NtlSobMonsterAttr import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from NtlSobTriggerObject import *  # noqa: F403 (it is fine)
from NtlSobTriggerObjectAttr import *  # noqa: F403 (it is fine)
from ObjectTable import *  # noqa: F403 (it is fine)
from QuestNarrationTable import *  # noqa: F403 (it is fine)
from DboUnifiedQuestNarration import *  # noqa: F403 (it is fine)
from ResultCodeString import *  # noqa: F403 (it is fine)

from NtlSLLogic import *  # noqa: F403 (it is fine)


#
# Client trigger agency


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        m_TriggerInfo.QuestInfoList.reserve( 10 )

        m_pUnifiedQuestNarration = None

        LinkMsg( g_EventDoQuest )
        LinkMsg( g_EventQuestProposalDialog_Res )
        LinkMsg( g_EventQuestUserSelectDialog_Res )
        LinkMsg( g_EventQuestNarrationUserSelectDialog_Res )
        LinkMsg( g_EventQuestRewardDialog_Res )
        LinkMsg( g_EventQuestNarrationDialog_Res )

        LinkMsg( g_EventQuestNPCDialog_Res )
        LinkMsg( g_EventQuestObjDialog_Res )

        LinkMsg( g_EventTSItemUse )
        LinkMsg( g_EventTSItemGet )
        LinkMsg( g_EventTSItemEquip )
        LinkMsg( g_EventTSScoutUse )
        LinkMsg( g_EventTSSkillUse )
        LinkMsg( g_EventTSRankBattle )
        LinkMsg( g_EventTSColTriggerObject )

        LinkMsg( g_EventTSMudosaTeleport_Res )

        LinkMsg( g_EventSobTargetSelect )
        LinkMsg( g_EventSobAttackSelect )

        LinkMsg( g_EventTSBindStone )
        LinkMsg( g_EventTSSearchQuest )
        LinkMsg( g_EventTSItemUpgrade )
        LinkMsg( g_EventTSTeleport )
        LinkMsg( g_EventTSBudokai )
        LinkMsg( g_EventTSSlotMachine )
        LinkMsg( g_EventTSHoipoiMix )
        LinkMsg( g_EventTSPrivateShop )
        LinkMsg( g_EventTSFreeBattle )
        LinkMsg( g_EventTSItemIdentity )
        LinkMsg( g_EventTSUseMail )
        LinkMsg( g_EventTSParty )
        LinkMsg( g_EventTSClickSideIcon )
        LinkMsg( g_EventTSDialogOpen )

def __del__(self):
    it = m_defCurTList.begin()
    while True:  # was: for(; it != m_defCurTList.end(); ++it)  TODO(snake): figure out what this loop does
        pObj = it.second
        m_pParent.GetControlFactory().DeleteObj( pObj )
    m_defCurTList.clear()

    UnLinkMsg( g_EventDoQuest )
    UnLinkMsg( g_EventQuestProposalDialog_Res )
    UnLinkMsg( g_EventQuestUserSelectDialog_Res )
    UnLinkMsg( g_EventQuestNarrationUserSelectDialog_Res )
    UnLinkMsg( g_EventQuestRewardDialog_Res )
    UnLinkMsg( g_EventQuestNarrationDialog_Res )

    UnLinkMsg( g_EventQuestNPCDialog_Res )
    UnLinkMsg( g_EventQuestObjDialog_Res )

    UnLinkMsg( g_EventTSItemUse )
    UnLinkMsg( g_EventTSItemGet )
    UnLinkMsg( g_EventTSItemEquip )
    UnLinkMsg( g_EventTSScoutUse )
    UnLinkMsg( g_EventTSSkillUse )
    UnLinkMsg( g_EventTSRankBattle )
    UnLinkMsg( g_EventTSColTriggerObject )

    UnLinkMsg( g_EventTSMudosaTeleport_Res )

    UnLinkMsg( g_EventSobTargetSelect )
    UnLinkMsg( g_EventSobAttackSelect )

    UnLinkMsg( g_EventTSBindStone )
    UnLinkMsg( g_EventTSSearchQuest )
    UnLinkMsg( g_EventTSItemUpgrade )
    UnLinkMsg( g_EventTSTeleport )
    UnLinkMsg( g_EventTSBudokai )
    UnLinkMsg( g_EventTSSlotMachine )
    UnLinkMsg( g_EventTSHoipoiMix )
    UnLinkMsg( g_EventTSPrivateShop )
    UnLinkMsg( g_EventTSFreeBattle )
    UnLinkMsg( g_EventTSItemIdentity )
    UnLinkMsg( g_EventTSUseMail )
    UnLinkMsg( g_EventTSParty )
    UnLinkMsg( g_EventTSClickSideIcon )
    UnLinkMsg( g_EventTSDialogOpen )

def GetQuestInfoList(self, eEvtGenType, uiOwnerId, pParameter=None*/) -> "SGET_QUEST_INFO":
    m_TriggerInfo.dwType = 0
    m_TriggerInfo.QuestInfoList.clear()

    #////////////////////////////////////////////////////////////////////////
    #
    # 현재 Object trigger에서는 바인드 및 포탈 가능 여부만 검사 함
    #
    #////////////////////////////////////////////////////////////////////////

    match eEvtGenType:
        case eEVENT_GEN_TYPE_COL_OBJECT:
            case eEVENT_GEN_TYPE_CLICK_OBJECT:
                pObjTable = API_GetTableContainer().GetObjectTable( GetNtlSLGlobal().GetAvatarInfo().sWorldInfo.tblidx )
                if pObjTable:
                    pTblData = pObjTable.FindData( uiOwnerId /* 이벤트 타입이 오브젝트 관련 이므로 uiOwnerId는 오브젝트 테이블 인덱스가 된다*/ )

                    if pTblData:
                        m_TriggerInfo.dwType = pTblData.dwFunction
        break

    sTriggerInfo: "sQUEST_INFO" = None

    # 1. 현재 진행 중인 트리거가 해당 오브젝트 아이디를 진행 이벤트로 사용할 수 있는지 검사한다
    itCPT = m_defCurTList.begin()
    while True:  # was: for(; itCPT != m_defCurTList.end(); ++itCPT)  TODO(snake): figure out what this loop does
        bCan = False
        pTCtrl = itCPT.second

        if eEVENT_GEN_TYPE_CLICK_NPC == eEvtGenType:
            bCan = pTCtrl.CanProgressClickNPC( uiOwnerId )
        elif eEVENT_GEN_TYPE_CLICK_OBJECT == eEvtGenType:
            bCan = pTCtrl.CanProgressClickObject( uiOwnerId )
        elif eEVENT_GEN_TYPE_COL_OBJECT == eEvtGenType:
            bCan = pTCtrl.CanProgressCollisionObject( uiOwnerId )
        elif eEVENT_GEN_TYPE_ITEM_USE == eEvtGenType:
            bCan = pTCtrl.CanProgressItemUse( uiOwnerId, pParameter )
        elif eEVENT_GEN_TYPE_ITEM_GET == eEvtGenType:
            bCan = pTCtrl.CanProgressItemGet( uiOwnerId )
        elif eEVENT_GEN_TYPE_ITEM_EQUIP == eEvtGenType:
            bCan = pTCtrl.CanProgressItemEquip( uiOwnerId )
        elif eEVENT_GEN_TYPE_SCOUT_USE == eEvtGenType:
            bCan = pTCtrl.CanProgressScoutUse( uiOwnerId, pParameter )
        elif eEVENT_GEN_TYPE_RCV_SVR_EVT == eEvtGenType:
            bCan = pTCtrl.CanProgressRcvSvrEvt( uiOwnerId )
        elif eEVENT_GEN_TYPE_SKILL_USE == eEvtGenType:
            bCan = pTCtrl.CanProgressSkillUse( uiOwnerId, pParameter )
        elif eEVENT_GEN_TYPE_COL_REGION == eEvtGenType:
            bCan = pTCtrl.CanProgressColRgn( pParameter )
        elif eEVENT_GEN_TYPE_RB == eEvtGenType:
            bCan = pTCtrl.CanProgressRB( uiOwnerId, pParameter )
        elif eEVENT_GEN_TYPE_CLICK_MOB == eEvtGenType:
            bCan = pTCtrl.CanProgressClickMob( uiOwnerId, pParameter )
        elif eEVENT_GEN_TYPE_BIND_STONE == eEvtGenType:
            bCan = pTCtrl.CanProgressBindStone()
        elif eEVENT_GEN_TYPE_SEARCH_QUEST == eEvtGenType:
            bCan = pTCtrl.CanProgressSearchQuest()
        elif eEVENT_GEN_TYPE_ITEM_UPGRADE == eEvtGenType:
            bCan = pTCtrl.CanProgressItemUpgrade()
        elif eEVENT_GEN_TYPE_TELEPORT == eEvtGenType:
            bCan = pTCtrl.CanProgressTeleport()
        elif eEVENT_GEN_TYPE_BUDOKAI == eEvtGenType:
            bCan = pTCtrl.CanProgressBudokai()
        elif eEVENT_GEN_TYPE_SLOTMACHINE == eEvtGenType:
            bCan = pTCtrl.CanProgressSlotMachine()
        elif eEVENT_GEN_TYPE_HOIPOIMIX == eEvtGenType:
            bCan = pTCtrl.CanProgressHoipoiMix()
        elif eEVENT_GEN_TYPE_PRIVATESHOP == eEvtGenType:
            bCan = pTCtrl.CanProgressPrivateShop()
        elif eEVENT_GEN_TYPE_FREEBATTLE == eEvtGenType:
            bCan = pTCtrl.CanProgressFreeBattle()
        elif eEVENT_GEN_TYPE_ITEMIDENTITY == eEvtGenType:
            bCan = pTCtrl.CanProgressItemIdentity()
        elif eEVENT_GEN_TYPE_USEMAIL == eEvtGenType:
            bCan = pTCtrl.CanProgressUseMail()
        elif eEVENT_GEN_TYPE_PARTY == eEvtGenType:
            bCan = pTCtrl.CanProgressParty()

        elif eEVENT_GEN_TYPE_FLINK == eEvtGenType:
            bCan = pTCtrl.CanProgressFLink()
        elif eEVENT_GEN_TYPE_CLICK_SIDEICON == eEvtGenType:
            bCan = pTCtrl.CanProgressClickSideIcon()
        elif eEVENT_GEN_TYPE_LEVELCHECK == eEvtGenType:
            bCan = pTCtrl.CanProgressLevelCheck()
        elif eEVENT_GEN_TYPE_QUEST == eEvtGenType:
            bCan = pTCtrl.CanProgressQuest()
        elif eEVENT_GEN_TYPE_DIALOGOPEN == eEvtGenType:
            bCan = pTCtrl.CanProgressDialogOpen(uiOwnerId)


        else:
            return &m_TriggerInfo

        if bCan:
            sTriggerInfo.sKey.Init()

            sTriggerInfo.sKey.byTSType = TS_TYPE_PC_TRIGGER_CS
            sTriggerInfo.sKey.tID = pTCtrl.GetTrigger().GetID()
            sTriggerInfo.sKey.tcID = pTCtrl.GetCurTSP().GetID()
            sTriggerInfo.dwQuestTitle = pTCtrl.GetTrigger().GetTitle()
            sTriggerInfo.dwQuestStartDialog = 0xffffffff
            sTriggerInfo.eProgType = eQUEST_PROGRESS_TYPE_PROGRESS  # PC Trigger인 경우 무조건 진행 상태로 표현한다

            m_TriggerInfo.QuestInfoList.push_back( sTriggerInfo )

    # 2. 해당 오브젝트 아이디로 시작 할 수 있는 트러거가 존재하면 시작한다
    pEvtMapper = 0

    if eEVENT_GEN_TYPE_CLICK_NPC == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper( "CDboTSEMNPC" )
    elif eEVENT_GEN_TYPE_CLICK_OBJECT == eEvtGenType or eEVENT_GEN_TYPE_COL_OBJECT == eEvtGenType:
        sprintf_s( g_NtlTSString, "CDboTSEMObject_%d", GetNtlSLGlobal().GetAvatarInfo().sWorldInfo.tblidx )
        pEvtMapper = GetParent().FindEventMapper( g_NtlTSString )
    elif eEVENT_GEN_TYPE_ITEM_USE == eEvtGenType or eEVENT_GEN_TYPE_ITEM_GET == eEvtGenType or eEVENT_GEN_TYPE_ITEM_EQUIP == eEvtGenType or eEVENT_GEN_TYPE_SCOUT_USE == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper( "CDboTSEMItem" )
    elif eEVENT_GEN_TYPE_RCV_SVR_EVT == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper( "CDboTSEMSvrEvt" )
    elif eEVENT_GEN_TYPE_SKILL_USE == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper( "CDboTSEMSkill" )
    elif eEVENT_GEN_TYPE_COL_REGION == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper( "CDboTSEMColRgn" )
    elif eEVENT_GEN_TYPE_RB == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper( "CDboTSEMRB" )
    elif eEVENT_GEN_TYPE_CLICK_MOB == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper( "CDboTSEMMob" )
    elif eEVENT_GEN_TYPE_BIND_STONE == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper( "CDboTSEMBindStone" )
    elif eEVENT_GEN_TYPE_SEARCH_QUEST == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper( "CDboTSEMSearchQuest" )
    elif eEVENT_GEN_TYPE_ITEM_UPGRADE == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper( "CDboTSEMItemUpgrade" )
    elif eEVENT_GEN_TYPE_TELEPORT == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper( "CDboTSEMTeleport" )
    elif eEVENT_GEN_TYPE_BUDOKAI == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper( "CDboTSEMBudokai" )
    elif eEVENT_GEN_TYPE_SLOTMACHINE == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper( "CDboTSEMSlotMachine" )
    elif eEVENT_GEN_TYPE_HOIPOIMIX == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper( "CDboTSEMHoipoiMix" )
    elif eEVENT_GEN_TYPE_PRIVATESHOP == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper( "CDboTSEMPrivateShop" )
    elif eEVENT_GEN_TYPE_FREEBATTLE == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper( "CDboTSEMFreeBattle" )
    elif eEVENT_GEN_TYPE_ITEMIDENTITY == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper( "CDboTSEMItemIdentity" )
    elif eEVENT_GEN_TYPE_USEMAIL == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper( "CDboTSEMUseMail" )
    elif eEVENT_GEN_TYPE_PARTY == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper( "CDboTSEMParty" )

    elif eEVENT_GEN_TYPE_FLINK == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper("CDboTSEMFLink")
    elif eEVENT_GEN_TYPE_CLICK_SIDEICON == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper("CDboTSEMSideIcon")
    elif eEVENT_GEN_TYPE_LEVELCHECK == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper("CDboTSEMLevelCheck")
    elif eEVENT_GEN_TYPE_QUEST == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper("CDboTSEMQuest")
    elif eEVENT_GEN_TYPE_DIALOGOPEN == eEvtGenType:
        pEvtMapper = GetParent().FindEventMapper("CDboTSEMDialogOpen")

    else:
        return &m_TriggerInfo

    pSTrigList = pEvtMapper.FindTSList( uiOwnerId, "pctrigger" )
    if None == pSTrigList or pSTrigList.empty():
        return &m_TriggerInfo

    sRunParam: "sCTRUN_PARAM" = None
    sRunParam.SetAgency( self )

    itSQ: "list.const_iterator" = None

    for itSQ in range(pSTrigList.begin(), pSTrigList.end()):
        # 현재 진행중인 퀘스트이면 더 이상 진행 할 수 없다
        if m_defCurTList.find( *itSQ ) != m_defCurTList.end():
            continue

        pTrig = (m_pParent).FindTriggerFromTS( *itSQ )
        if 0 == pTrig:
            continue

        pTCtrl = MakeTriggerController( pTrig )

        # Main group의 start container(시작 컨테이너)를 만족하면 퀘스트 진행

        sRunParam.SetControl( pTCtrl )

        pTCtrl.SetEventGenType( eEvtGenType )
        pTCtrl.SetEventGenId( uiOwnerId )
        if eEVENT_GEN_TYPE_SKILL_USE == eEvtGenType:
            pTCtrl.SetEventGenSkillUseInfo( pParameter )
        elif eEVENT_GEN_TYPE_ITEM_USE == eEvtGenType:
            pTCtrl.SetEventGenItemTargetInfo( pParameter )
        elif eEVENT_GEN_TYPE_SCOUT_USE == eEvtGenType:
            pTCtrl.SetEventGenScouterUseTargetInfo( pParameter )
        elif eEVENT_GEN_TYPE_COL_REGION == eEvtGenType:
            pTCtrl.SetEventGenColRgnInfo( pParameter )
        elif eEVENT_GEN_TYPE_RB == eEvtGenType:
            pTCtrl.SetEventGenRBData( pParameter )

        tsResult = pTCtrl.RunTarget( NTL_TS_MAIN_GROUP_ID, START_CONTAINER_ID, m_pRecv, sRunParam )

        pTCtrl.ClearAllEventGenInfo()

        if NTL_TSRESULT_TYPE_SUCCESS == tsResult:
            sTriggerInfo.sKey.Init()

            sTriggerInfo.sKey.byTSType = TS_TYPE_PC_TRIGGER_CS
            sTriggerInfo.sKey.tID = pTrig.GetID()
            sTriggerInfo.eProgType = eQUEST_PROGRESS_TYPE_NEW
            sTriggerInfo.dwQuestTitle = pTrig.GetTitle()
            pStartCont = pTrig.GetGroup( NTL_TS_MAIN_GROUP_ID ).GetChildCont( START_CONTAINER_ID )
            sTriggerInfo.dwQuestStartDialog = pStartCont ? pStartCont.GetSTDiag() : 0xffffffff

            m_TriggerInfo.QuestInfoList.push_back( sTriggerInfo )

        GetParent().GetControlFactory().DeleteObj( (CNtlTSControlObject*&)pTCtrl )

    return &m_TriggerInfo

def Update(self) -> None:
    CDboTSTAgency.Update()

    if m_pUnifiedQuestNarration:
        m_pUnifiedQuestNarration.Update()

    uiCurTime = GetTickCount()

    it = m_defColTrigObjCache.begin()
    while True:  # was: for(; it != m_defColTrigObjCache.end();)  TODO(snake): figure out what this loop does
        sInfo = it.second

        if (uiCurTime - sInfo.uiStandTime) > sInfo.uiEraseTime:
            it = m_defColTrigObjCache.erase( it )
        else:
            it += 1

def HandleEvents(self, Msg) -> None:
    if Msg.Id == g_EventDoQuest:
        pEventData = Msg.pData
        if TS_TYPE_PC_TRIGGER_CS != pEventData.sQuestInfo.sKey.byTSType:
            return

        UT_EventDoTrigger( pEventData.sQuestInfo, pEventData.eEventGenType, pEventData.uiOwnerID )
    elif Msg.Id == g_EventQuestProposalDialog_Res:
        pEventData = Msg.pData
        if TS_TYPE_PC_TRIGGER_CS != pEventData.sTSKey.byTSType:
            return

        UT_ShowProposalDialog( pEventData.sTSKey, pEventData.bResult )
    elif Msg.Id == g_EventQuestUserSelectDialog_Res:
        pEventData = Msg.pData
        if TS_TYPE_PC_TRIGGER_CS != pEventData.sTSKey.byTSType:
            return

        UT_ShowUserSelectionDialog( pEventData.sTSKey, pEventData.tcSelID, not pEventData.bResult )
    elif Msg.Id == g_EventQuestNarrationUserSelectDialog_Res:
        pEventData = Msg.pData
        if TS_TYPE_PC_TRIGGER_CS != pEventData.sTSKey.byTSType:
            return

        UT_ShowUserSelectionDialog( pEventData.sTSKey, pEventData.tcSelID, not pEventData.bResult )
    elif Msg.Id == g_EventQuestRewardDialog_Res:
        pEventData = Msg.pData
        if TS_TYPE_PC_TRIGGER_CS != pEventData.sTSKey.byTSType:
            return

        UT_ShowRewardDialog( pEventData.sTSKey, pEventData.nSelRwdIdx, not pEventData.bResult )
    elif Msg.Id == g_EventQuestNarrationDialog_Res:
        pEventData = Msg.pData
        if TS_TYPE_PC_TRIGGER_CS != pEventData.sTSKey.byTSType:
            return

        pTCtrl = FindProgressTrigger( pEventData.sTSKey.tID )

        if pTCtrl and pTCtrl.GetCurTSP().GetEntityType() == DBO_CONT_TYPE_ID_CONT_UNIFIED_NARRATION:
            UT_ShowUnifiedNarrationDialog( pEventData.sTSKey, not pEventData.bResult )
        else:
            UT_ShowNarrationDialog( pEventData.sTSKey, not pEventData.bResult )
    elif Msg.Id == g_EventQuestNPCDialog_Res:
        pEventData = Msg.pData
        if TS_TYPE_PC_TRIGGER_CS != pEventData.sTSKey.byTSType:
            return

        UT_ShowNPCConv( pEventData.sTSKey )
    elif Msg.Id == g_EventQuestObjDialog_Res:
        pEventData = Msg.pData
        if TS_TYPE_PC_TRIGGER_CS != pEventData.sTSKey.byTSType:
            return

        UT_ShowObjConv( pEventData.sTSKey )
    elif Msg.Id == g_EventTSItemUse:
        pEventData = Msg.pData
        pServerData = pEventData.pItemAction

        sItemUseTargetInfo: "SItemUseTargetInfo" = None
        defItemTargetList: "vecdef_ItemTargetList" = None

        for i in range(0, pServerData.bySkillResultCount):
            if ConvertItemUseTargetHandleToInfo( pServerData.aSkillResult[i].hTarget, sItemUseTargetInfo ):
                defItemTargetList.push_back( sItemUseTargetInfo )

        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_ITEM_USE, pServerData.itemTblidx, defItemTargetList )

        nCnt = pQuestInfo.QuestInfoList.size()
        for i in range(0, nCnt):
            Info = pQuestInfo.QuestInfoList[i]
            UT_EventDoTrigger( Info, eEVENT_GEN_TYPE_ITEM_USE, pServerData.itemTblidx, defItemTargetList )
    elif Msg.Id == g_EventTSItemGet:
        pEventData = Msg.pData

        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_ITEM_GET, pEventData.uiItemIdx )

        nCnt = pQuestInfo.QuestInfoList.size()
        for i in range(0, nCnt):
            Info = pQuestInfo.QuestInfoList[i]
            UT_EventDoTrigger( Info, eEVENT_GEN_TYPE_ITEM_GET, pEventData.uiItemIdx )
    elif Msg.Id == g_EventTSItemEquip:
        pEventData = Msg.pData

        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_ITEM_EQUIP, pEventData.uiItemIdx )

        nCnt = pQuestInfo.QuestInfoList.size()
        for i in range(0, nCnt):
            Info = pQuestInfo.QuestInfoList[i]
            UT_EventDoTrigger( Info, eEVENT_GEN_TYPE_ITEM_EQUIP, pEventData.uiItemIdx )
    elif Msg.Id == g_EventTSScoutUse:
        pEventData = Msg.pData

        sScoutTargetInfo: "SScouterUseTargetInfo" = None
        sScoutTargetInfo.uiClassID = pEventData.uiTargetClassID
        sScoutTargetInfo.tblIdx = pEventData.uiTargetIdx

        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_SCOUT_USE, pEventData.uiItemIdx, sScoutTargetInfo )

        nCnt = pQuestInfo.QuestInfoList.size()
        for i in range(0, nCnt):
            sScoutTargetInfo2: "SScouterUseTargetInfo" = None
            sScoutTargetInfo2.uiClassID = pEventData.uiTargetClassID
            sScoutTargetInfo2.tblIdx = pEventData.uiTargetIdx

            Info = pQuestInfo.QuestInfoList[i]
            UT_EventDoTrigger( Info, eEVENT_GEN_TYPE_SCOUT_USE, pEventData.uiItemIdx, sScoutTargetInfo2 )
    elif Msg.Id == g_EventTSSkillUse:
        pEventData = Msg.pData

        sSkillUseInfo: "SSkillUseInfo" = None
        sSkillUseInfo.eSkillType = pEventData.uiSkillType
        sSkillUseInfo.byRpBonusType = pEventData.byRpBonusType

        sSkillUseTargetInfo: "SSkillUseTargetInfo" = None
        defSkillTargetList: "vecdef_SkillTargetList" = None
        for i in range(0, NTL_MAX_NUMBER_OF_SKILL_TARGET):
            if ConvertSkillUseTargetHandleToInfo( pEventData.arhTargetHandle[i], sSkillUseTargetInfo ):
                defSkillTargetList.push_back( sSkillUseTargetInfo )
        sSkillUseInfo.defSkillTargetList = defSkillTargetList

        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_SKILL_USE, pEventData.uiSkillIdx, sSkillUseInfo )

        nCnt = pQuestInfo.QuestInfoList.size()
        for i in range(0, nCnt):
            Info = pQuestInfo.QuestInfoList[i]
            UT_EventDoTrigger( Info, eEVENT_GEN_TYPE_SKILL_USE, pEventData.uiSkillIdx, sSkillUseInfo )
    elif Msg.Id == g_EventTSRankBattle:
        pEventData = Msg.pData

        sRBData: "SRB_DATA" = None
        sRBData.eRBCondFlag = pEventData.eRBCondFlag

        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_RB, pEventData.uiRBTblIdx, sRBData )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoTrigger( sQuestInfo, eEVENT_GEN_TYPE_RB, pEventData.uiRBTblIdx, sRBData )
    elif Msg.Id == g_EventTSColTriggerObject:
        pEventData = Msg.pData

        if None == FindColTrigObj( pEventData.hTriggerObject ):
            AttachColTrigObj( pEventData.hTriggerObject )

            pColliSobObj = GetNtlSobManager().GetSobObject( pEventData.hTriggerObject )
            if pColliSobObj and pColliSobObj.GetClassID() == SLCLASS_TRIGGER_OBJECT:
                tblIdx = ((pColliSobObj).GetSobAttr()).GetTriggerObjectTbl().tblidx

                pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_COL_OBJECT, tblIdx )

                if not pQuestInfo.QuestInfoList.empty():
                    sQuestInfo = pQuestInfo.QuestInfoList[0]
                    UT_EventDoTrigger( sQuestInfo, eEVENT_GEN_TYPE_COL_OBJECT, tblIdx )
    elif Msg.Id == g_EventTSMudosaTeleport_Res:
        pEventData = Msg.pData
        if TS_TYPE_PC_TRIGGER_CS != pEventData.sTSKey.byTSType:
            return

        UT_TelMudosa( pEventData.sTSKey, pEventData.byMudosaIndex, pEventData.bCancel )
    elif Msg.Id == g_EventSobTargetSelect:
        pEventData = Msg.pData

        pSobObj = GetNtlSobManager().GetSobObject( pEventData.hSerialId )
        if None == pSobObj or pSobObj.GetClassID() != SLCLASS_MONSTER:
            return

        dwMobGroup = ((pSobObj).GetSobAttr()).GetMobTbl().dwMobGroup

        sMobTargetInfo: "SMobTargetInfo" = None
        sMobTargetInfo.hTarget = pEventData.hSerialId

        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_CLICK_MOB, dwMobGroup, sMobTargetInfo )

        nCnt = pQuestInfo.QuestInfoList.size()
        for i in range(0, nCnt):
            Info = pQuestInfo.QuestInfoList[i]
            UT_EventDoTrigger( Info, eEVENT_GEN_TYPE_CLICK_MOB, dwMobGroup, sMobTargetInfo )
    elif Msg.Id == g_EventSobAttackSelect:
        pEventData = Msg.pData

        pSobObj = GetNtlSobManager().GetSobObject( pEventData.hSerialId )
        if None == pSobObj or pSobObj.GetClassID() != SLCLASS_MONSTER:
            return

        dwMobGroup = ((pSobObj).GetSobAttr()).GetMobTbl().dwMobGroup

        sMobTargetInfo: "SMobTargetInfo" = None
        sMobTargetInfo.hTarget = pEventData.hSerialId

        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_CLICK_MOB, dwMobGroup, sMobTargetInfo )

        nCnt = pQuestInfo.QuestInfoList.size()
        for i in range(0, nCnt):
            Info = pQuestInfo.QuestInfoList[i]
            UT_EventDoTrigger( Info, eEVENT_GEN_TYPE_CLICK_MOB, dwMobGroup, sMobTargetInfo )
    elif Msg.Id == g_EventTSBindStone:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_BIND_STONE, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoTrigger( sQuestInfo, eEVENT_GEN_TYPE_BIND_STONE, 0 )
    elif Msg.Id == g_EventTSSearchQuest:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_SEARCH_QUEST, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoTrigger( sQuestInfo, eEVENT_GEN_TYPE_SEARCH_QUEST, 0 )
    elif Msg.Id == g_EventTSItemUpgrade:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_ITEM_UPGRADE, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoTrigger( sQuestInfo, eEVENT_GEN_TYPE_ITEM_UPGRADE, 0 )
    elif Msg.Id == g_EventTSTeleport:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_TELEPORT, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoTrigger( sQuestInfo, eEVENT_GEN_TYPE_TELEPORT, 0 )
    elif Msg.Id == g_EventTSBudokai:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_BUDOKAI, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoTrigger( sQuestInfo, eEVENT_GEN_TYPE_BUDOKAI, 0 )
    elif Msg.Id == g_EventTSSlotMachine:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_SLOTMACHINE, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoTrigger( sQuestInfo, eEVENT_GEN_TYPE_SLOTMACHINE, 0 )
    elif Msg.Id == g_EventTSHoipoiMix:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_HOIPOIMIX, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoTrigger( sQuestInfo, eEVENT_GEN_TYPE_HOIPOIMIX, 0 )
    elif Msg.Id == g_EventTSPrivateShop:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_PRIVATESHOP, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoTrigger( sQuestInfo, eEVENT_GEN_TYPE_PRIVATESHOP, 0 )
    elif Msg.Id == g_EventTSFreeBattle:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_FREEBATTLE, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoTrigger( sQuestInfo, eEVENT_GEN_TYPE_FREEBATTLE, 0 )
    elif Msg.Id == g_EventTSItemIdentity:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_ITEMIDENTITY, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoTrigger( sQuestInfo, eEVENT_GEN_TYPE_ITEMIDENTITY, 0 )
    elif Msg.Id == g_EventTSUseMail:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_USEMAIL, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoTrigger( sQuestInfo, eEVENT_GEN_TYPE_USEMAIL, 0 )
    elif Msg.Id == g_EventTSParty:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_PARTY, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoTrigger( sQuestInfo, eEVENT_GEN_TYPE_PARTY, 0 )

    elif Msg.Id == g_EventTSClickSideIcon:
        pData = SNtlEventTSClickSideIcon(Msg.pData)

        pQuestInfo = GetQuestInfoList(eEVENT_GEN_TYPE_CLICK_SIDEICON, pData.bySideIconType)

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoTrigger(sQuestInfo, eEVENT_GEN_TYPE_CLICK_SIDEICON, pData.bySideIconType)
    elif Msg.Id == g_EventTSLevelCheck:
        pQuestInfo = GetQuestInfoList(eEVENT_GEN_TYPE_LEVELCHECK, 0)

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoTrigger(sQuestInfo, eEVENT_GEN_TYPE_LEVELCHECK, 0)
    elif Msg.Id == g_EventTSQuest:
        pQuestInfo = GetQuestInfoList(eEVENT_GEN_TYPE_QUEST, 0)

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoTrigger(sQuestInfo, eEVENT_GEN_TYPE_QUEST, 0)
    elif Msg.Id == g_EventTSDialogOpen:
        pData = SNtlEventTSDialogOpen(Msg.pData)

        # the dialog open type is passed as the owner id, quests only progress for their own type
        pQuestInfo = GetQuestInfoList(eEVENT_GEN_TYPE_DIALOGOPEN, pData.byDialogOpenType)

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoTrigger(sQuestInfo, eEVENT_GEN_TYPE_DIALOGOPEN, pData.byDialogOpenType)

def MakeTriggerController(self, pTrig) -> "CDboTSTCtrl":
    # Trigger controller 를 생성한다
    pCtrlObj = GetParent().GetControlFactory().CreateObj( "CDboTSCTCtrl" )
    if not pCtrlObj.IsDerivedClass( "CDboTSCTCtrl" ):
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSCTCtrl. Info[%s]. [%s]", pCtrlObj.GetClassName(), TS_CODE_TRACE() )
        m_pParent.GetControlFactory().DeleteObj( pCtrlObj )
        return 0

    # TS trigger 와 Trigger를 연결 및 저장한다
    (pCtrlObj).SetTrigger( pTrig )
    (pCtrlObj).SetParent( self )

    return pCtrlObj

def FindColTrigObj(self, hHandle) -> "CDboTSCTAgency.sCOL_TRIG_OBJ_INFO":
    it = m_defColTrigObjCache.find( hHandle )
    if it == m_defColTrigObjCache.end():
        return None
    return &it.second

def AttachColTrigObj(self, hHandle) -> None:
    if None == FindColTrigObj( hHandle ):
        sInfo: "sCOL_TRIG_OBJ_INFO" = None

        sInfo.hHandle = hHandle
        sInfo.uiStandTime = GetTickCount()

        m_defColTrigObjCache[hHandle] = sInfo

def UG_Avatar_TS_Confirm_Step(self, tId, tcCurId, tcNextId, uiParam, byEventType, uiEventData) -> None:
    OUT_QMSG_6( "[Trigger] User -> GameServer : Confirm 처리중 [%d,%d,%d,%d,%d,%d]", tId, tcCurId, tcNextId, uiParam, byEventType, uiEventData )

    # 서버에게 메시지를 보낸다
    API_GetSLPacketGenerator().SendTSConfirmStepReq( TS_TYPE_PC_TRIGGER_CS, tId, tcCurId, tcNextId, uiParam, byEventType, uiEventData )

def GU_Avatar_TS_Confirm_Step(self, wResultCode, tId, tcCurId, tcNextId) -> None:
    OUT_QMSG_3( "[Trigger] GameServer -> User : Confirm 처리중 [%d,%d,%d]", tId, tcCurId, tcNextId )

    if RESULT_SUCCESS != wResultCode:
        CNtlSLEventGenerator.SysMsg( INVALID_SERIAL_ID, Logic_GetResultCodeString(wResultCode, "").c_str())

    pTCtrl = FindProgressTrigger( tId )

    if pTCtrl:
        pTCtrl.GU_Avatar_TS_Confirm_Step( wResultCode, tcCurId, tcNextId )

def GU_TS_Update_State(self, tId, byType, wTSState, uiParam) -> None:
    OUT_QMSG_4( "[Trigger] GameServer -> User : Update TS state message 처리중 [%d, %d, %d, %d]", tId, byType, wTSState, uiParam )

    pTCtrl = FindProgressTrigger( tId )

    if pTCtrl:
        pTCtrl.GU_TS_Update_State( byType, wTSState, uiParam )

def UG_TS_Update_State(self, tId, byType, wTSState, uiParam) -> None:
    OUT_QMSG_4( "[Trigger] User -> GameServer : Update TS state message 처리중 [%d, %d, %d, %d]", tId, byType, wTSState, uiParam )

    # 서버에게 상태 업데이트 메시지를 전송한다
    API_GetSLPacketGenerator().SendTSUpdateState( tId, TS_TYPE_PC_TRIGGER_CS, byType, wTSState, uiParam )

def GU_TS_Update_Event_Nfy(self, eID) -> None:
    OUT_QMSG_1( "[Trigger] GameServer -> User : Update TS Event 처리중 [%d]", eID )

    pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_RCV_SVR_EVT, eID )

    nCnt = pQuestInfo.QuestInfoList.size()
    for i in range(0, nCnt):
        Info = pQuestInfo.QuestInfoList[i]
        UT_EventDoTrigger( Info, eEVENT_GEN_TYPE_RCV_SVR_EVT, eID )

def UT_UpdateAvatarPos(self, uiWorldIdx, fPosX, fPosZ) -> None:
    if 0xffffffff == uiWorldIdx:
        return

    # World 가 교체된 경우
    if m_sAvatarCurPos.uiWorldIx != uiWorldIdx:
        sColRgnData: "sCOL_RGN_DATA" = None

        # Leave 처리
        if 0xffffffff != m_sAvatarCurPos.uiWorldIx:
            sColRgnData.eWorldChangeType = sCOL_RGN_DATA.eWORLD_CHANGE_TYPE_LEAVE
            sColRgnData.uiWorldIdx = m_sAvatarCurPos.uiWorldIx
            sColRgnData.fBeginX = m_sAvatarCurPos.fPosX
            sColRgnData.fBeginZ = m_sAvatarCurPos.fPosZ
            sColRgnData.fEndX = m_sAvatarCurPos.fPosX
            sColRgnData.fEndZ = m_sAvatarCurPos.fPosZ

            pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_COL_REGION, 0, sColRgnData )

            if not pQuestInfo.QuestInfoList.empty():
                sQuestInfo = pQuestInfo.QuestInfoList[0]
                UT_EventDoTrigger( sQuestInfo, eEVENT_GEN_TYPE_COL_REGION, 0, sColRgnData )

            # 바로 Enter 처리가 이뤄지는 것을 막고
            # 다음 프레임에 처리되도록 한다
            m_sAvatarCurPos.uiWorldIx = 0xffffffff
        else:
            sColRgnData.eWorldChangeType = sCOL_RGN_DATA.eWORLD_CHANGE_TYPE_ENTER
            sColRgnData.uiWorldIdx = uiWorldIdx
            sColRgnData.fBeginX = fPosX
            sColRgnData.fBeginZ = fPosZ
            sColRgnData.fEndX = fPosX
            sColRgnData.fEndZ = fPosZ

            pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_COL_REGION, 0, sColRgnData )

            if not pQuestInfo.QuestInfoList.empty():
                sQuestInfo = pQuestInfo.QuestInfoList[0]
                UT_EventDoTrigger( sQuestInfo, eEVENT_GEN_TYPE_COL_REGION, 0, sColRgnData )

            m_sAvatarCurPos.uiWorldIx = uiWorldIdx
            m_sAvatarCurPos.fPosX = fPosX
            m_sAvatarCurPos.fPosZ = fPosZ
    # World 가 교체되지 않은 경우
    else:
        # 같은 월드에서 이동을 한 경우
        if abs( fPosX - m_sAvatarCurPos.fPosX ) > 0.0001 or abs( fPosZ - m_sAvatarCurPos.fPosZ ) > 0.0001:
            sColRgnData: "sCOL_RGN_DATA" = None

            sColRgnData.eWorldChangeType = sCOL_RGN_DATA.eWORLD_CHANGE_TYPE_NO
            sColRgnData.uiWorldIdx = uiWorldIdx
            sColRgnData.fBeginX = m_sAvatarCurPos.fPosX
            sColRgnData.fBeginZ = m_sAvatarCurPos.fPosZ
            sColRgnData.fEndX = fPosX
            sColRgnData.fEndZ = fPosZ

            pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_COL_REGION, 0, sColRgnData )

            if not pQuestInfo.QuestInfoList.empty():
                sQuestInfo = pQuestInfo.QuestInfoList[0]
                UT_EventDoTrigger( sQuestInfo, eEVENT_GEN_TYPE_COL_REGION, 0, sColRgnData )

            m_sAvatarCurPos.uiWorldIx = uiWorldIdx
            m_sAvatarCurPos.fPosX = fPosX
            m_sAvatarCurPos.fPosZ = fPosZ

def TU_FinishQuest(self, byTSType, tID) -> None:
    CNtlSLEventGenerator.TSFinished( byTSType, tID )

def UT_EventDoTrigger(self, sQuestInfo, eEvtGenType, uiOwnerId, pParameter=None*/) -> None:
    OUT_QMSG_3( "[Trigger] User -> Trigger : Do trigger message 처리중 [%d, %d, %d]", sQuestInfo.sKey.tID, eEvtGenType, uiOwnerId )

    if eQUEST_PROGRESS_TYPE_NEW == sQuestInfo.eProgType:
        if m_defCurTList.size() >= eMAX_CAN_PROGRESS_TRIGGER_NUM:
            return

        # 진행 중에 있는 트리거는 새로이 진행할 수 없다
        pProgress = FindProgressTrigger( sQuestInfo.sKey.tID )
        if pProgress:
            return

        pTrig = (m_pParent).FindTriggerFromTS( sQuestInfo.sKey.tID )
        if 0 == pTrig:
            return

        pTCtrl = MakeTriggerController( pTrig )

        sRunParam: "sCTRUN_PARAM" = None
        sRunParam.SetControl( pTCtrl )
        sRunParam.SetAgency( self )

        # Main group의 start container(시작 컨테이너)를 만족하면 퀘스트 진행

        pTCtrl.SetEventGenType( eEvtGenType )
        pTCtrl.SetEventGenId( uiOwnerId )
        if eEVENT_GEN_TYPE_SKILL_USE == eEvtGenType:
            pTCtrl.SetEventGenSkillUseInfo( pParameter )
        elif eEVENT_GEN_TYPE_ITEM_USE == eEvtGenType:
            pTCtrl.SetEventGenItemTargetInfo( pParameter )
        elif eEVENT_GEN_TYPE_SCOUT_USE == eEvtGenType:
            pTCtrl.SetEventGenScouterUseTargetInfo( pParameter )
        elif eEVENT_GEN_TYPE_COL_REGION == eEvtGenType:
            pTCtrl.SetEventGenColRgnInfo( pParameter )
        elif eEVENT_GEN_TYPE_RB == eEvtGenType:
            pTCtrl.SetEventGenRBData( pParameter )

        tsResult = pTrig.RunTarget( NTL_TS_MAIN_GROUP_ID, START_CONTAINER_ID, m_pRecv, sRunParam )

        pTCtrl.ClearAllEventGenInfo()

        if NTL_TSRESULT_TYPE_SUCCESS == tsResult:
            m_defCurTList[pTrig.GetID()] = pTCtrl

            if eEVENT_GEN_TYPE_CLICK_NPC == eEvtGenType:
                pTCtrl.UT_ClickNPC( uiOwnerId )
            elif eEVENT_GEN_TYPE_CLICK_OBJECT == eEvtGenType:
                pTCtrl.UT_ClickObject( uiOwnerId )
            elif eEVENT_GEN_TYPE_COL_OBJECT == eEvtGenType:
                pTCtrl.UT_CollisionObject( uiOwnerId )
            elif eEVENT_GEN_TYPE_ITEM_USE == eEvtGenType:
                pTCtrl.UT_ItemUse( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_ITEM_GET == eEvtGenType:
                pTCtrl.UT_ItemGet( uiOwnerId )
            elif eEVENT_GEN_TYPE_ITEM_EQUIP == eEvtGenType:
                pTCtrl.UT_ItemEquip( uiOwnerId )
            elif eEVENT_GEN_TYPE_SCOUT_USE == eEvtGenType:
                pTCtrl.UT_ScoutUse( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_RCV_SVR_EVT == eEvtGenType:
                pTCtrl.UT_RcvSvrEvt( uiOwnerId )
            elif eEVENT_GEN_TYPE_SKILL_USE == eEvtGenType:
                pTCtrl.UT_SkillUse( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_COL_REGION == eEvtGenType:
                pTCtrl.UT_ColRgn( pParameter )
            elif eEVENT_GEN_TYPE_RB == eEvtGenType:
                pTCtrl.UT_RB( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_CLICK_MOB == eEvtGenType:
                pTCtrl.UT_ClickMob( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_BIND_STONE == eEvtGenType:
                pTCtrl.UT_BindStone()
            elif eEVENT_GEN_TYPE_SEARCH_QUEST == eEvtGenType:
                pTCtrl.UT_SearchQuest()
            elif eEVENT_GEN_TYPE_ITEM_UPGRADE == eEvtGenType:
                pTCtrl.UT_ItemUpgrade()
            elif eEVENT_GEN_TYPE_TELEPORT == eEvtGenType:
                pTCtrl.UT_Teleport()
            elif eEVENT_GEN_TYPE_BUDOKAI == eEvtGenType:
                pTCtrl.UT_Budokai()
            elif eEVENT_GEN_TYPE_SLOTMACHINE == eEvtGenType:
                pTCtrl.UT_SlotMachine()
            elif eEVENT_GEN_TYPE_HOIPOIMIX == eEvtGenType:
                pTCtrl.UT_HoipoiMix()
            elif eEVENT_GEN_TYPE_PRIVATESHOP == eEvtGenType:
                pTCtrl.UT_PrivateShop()
            elif eEVENT_GEN_TYPE_FREEBATTLE == eEvtGenType:
                pTCtrl.UT_FreeBattle()
            elif eEVENT_GEN_TYPE_ITEMIDENTITY == eEvtGenType:
                pTCtrl.UT_ItemIdentity()
            elif eEVENT_GEN_TYPE_USEMAIL == eEvtGenType:
                pTCtrl.UT_UseMail()
            elif eEVENT_GEN_TYPE_PARTY == eEvtGenType:
                pTCtrl.UT_Party()

            elif eEVENT_GEN_TYPE_CLICK_SIDEICON == eEvtGenType:
                pTCtrl.UT_ClickSideIcon()
            elif eEVENT_GEN_TYPE_LEVELCHECK == eEvtGenType:
                pTCtrl.UT_LevelCheck()
            elif eEVENT_GEN_TYPE_QUEST == eEvtGenType:
                pTCtrl.UT_Quest()
            elif eEVENT_GEN_TYPE_DIALOGOPEN == eEvtGenType:
                pTCtrl.UT_DialogOpen(uiOwnerId)

            pTCtrl = None

        if pTCtrl:
            GetParent().GetControlFactory().DeleteObj( (CNtlTSControlObject*&)pTCtrl )
    else:
        pTCtrl = FindProgressTrigger( sQuestInfo.sKey.tID )

        if pTCtrl.GetCurTSP().GetID() == sQuestInfo.sKey.tcID:
            if eEVENT_GEN_TYPE_CLICK_NPC == eEvtGenType:
                pTCtrl.UT_ClickNPC( uiOwnerId )
            elif eEVENT_GEN_TYPE_CLICK_OBJECT == eEvtGenType:
                pTCtrl.UT_ClickObject( uiOwnerId )
            elif eEVENT_GEN_TYPE_COL_OBJECT == eEvtGenType:
                pTCtrl.UT_CollisionObject( uiOwnerId )
            elif eEVENT_GEN_TYPE_ITEM_USE == eEvtGenType:
                pTCtrl.UT_ItemUse( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_ITEM_GET == eEvtGenType:
                pTCtrl.UT_ItemGet( uiOwnerId )
            elif eEVENT_GEN_TYPE_ITEM_EQUIP == eEvtGenType:
                pTCtrl.UT_ItemEquip( uiOwnerId )
            elif eEVENT_GEN_TYPE_SCOUT_USE == eEvtGenType:
                pTCtrl.UT_ScoutUse( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_RCV_SVR_EVT == eEvtGenType:
                pTCtrl.UT_RcvSvrEvt( uiOwnerId )
            elif eEVENT_GEN_TYPE_SKILL_USE == eEvtGenType:
                pTCtrl.UT_SkillUse( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_COL_REGION == eEvtGenType:
                pTCtrl.UT_ColRgn( pParameter )
            elif eEVENT_GEN_TYPE_RB == eEvtGenType:
                pTCtrl.UT_RB( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_CLICK_MOB == eEvtGenType:
                pTCtrl.UT_ClickMob( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_BIND_STONE == eEvtGenType:
                pTCtrl.UT_BindStone()
            elif eEVENT_GEN_TYPE_SEARCH_QUEST == eEvtGenType:
                pTCtrl.UT_SearchQuest()
            elif eEVENT_GEN_TYPE_ITEM_UPGRADE == eEvtGenType:
                pTCtrl.UT_ItemUpgrade()
            elif eEVENT_GEN_TYPE_TELEPORT == eEvtGenType:
                pTCtrl.UT_Teleport()
            elif eEVENT_GEN_TYPE_BUDOKAI == eEvtGenType:
                pTCtrl.UT_Budokai()
            elif eEVENT_GEN_TYPE_SLOTMACHINE == eEvtGenType:
                pTCtrl.UT_SlotMachine()
            elif eEVENT_GEN_TYPE_HOIPOIMIX == eEvtGenType:
                pTCtrl.UT_HoipoiMix()
            elif eEVENT_GEN_TYPE_PRIVATESHOP == eEvtGenType:
                pTCtrl.UT_PrivateShop()
            elif eEVENT_GEN_TYPE_FREEBATTLE == eEvtGenType:
                pTCtrl.UT_FreeBattle()
            elif eEVENT_GEN_TYPE_ITEMIDENTITY == eEvtGenType:
                pTCtrl.UT_ItemIdentity()
            elif eEVENT_GEN_TYPE_USEMAIL == eEvtGenType:
                pTCtrl.UT_UseMail()
            elif eEVENT_GEN_TYPE_PARTY == eEvtGenType:
                pTCtrl.UT_Party()

            elif eEVENT_GEN_TYPE_CLICK_SIDEICON == eEvtGenType:
                pTCtrl.UT_ClickSideIcon()
            elif eEVENT_GEN_TYPE_LEVELCHECK == eEvtGenType:
                pTCtrl.UT_LevelCheck()
            elif eEVENT_GEN_TYPE_QUEST == eEvtGenType:
                pTCtrl.UT_Quest()
            elif eEVENT_GEN_TYPE_DIALOGOPEN == eEvtGenType:
                pTCtrl.UT_DialogOpen(uiOwnerId)

def TU_ShowProposalDialog(self, sKey, pCont, pActRwd) -> None:
    OUT_QMSG_1( "[Trigger] Trigger -> User : Show proposal dialog message 처리중 [%d]", sKey.tID )

    if pActRwd:
        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
        NTL_ASSERT(pSobAvatar != None, "Not exist avatar instance")

        byAvatarClass = Logic_GetPlayerClass(pSobAvatar)

        pActRwd.GetContRewardFinal(API_GetTableContainer(), byAvatarClass)

    pDefRwd = pActRwd ? pActRwd.GetDefRewardInfo() : None
    pSelRwd = pActRwd ? pActRwd.GetSelRewardInfo() : None

    CNtlSLEventGenerator.QuestProposalDialog_Req( sKey, pCont.GetDisplaySummary(), pCont.GetTitle(), pCont.GetGoal(), pCont.GetSort(), pCont.GetGrade(), pCont.GetGradeType(), pCont.GetContents(), pDefRwd, pSelRwd, pActRwd.GetRewardExp(), pActRwd.GetRewardZeny())

def UT_ShowProposalDialog(self, sKey, bAccept) -> None:
    OUT_QMSG_2( "[Trigger] User -> Trigger : Show proposal dialog message 처리중 [%d, %d]", sKey.tID, bAccept )

    pTCtrl = FindProgressTrigger( sKey.tID )

    if pTCtrl:
        pTCtrl.UT_ShowProposalDialog( sKey, bAccept )

def TU_ShowRewardDialog(self, sKey, pTCtrl, pContRwd) -> None:
    OUT_QMSG_1( "[Trigger] Trigger -> User : Show reward dialog message 처리중 [%d]", sKey.tID )

    if pContRwd:
        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
        NTL_ASSERT(pSobAvatar != None, "Not exist avatar instance")

        byAvatarClass = Logic_GetPlayerClass(pSobAvatar)

        pContRwd.GetContRewardFinal(API_GetTableContainer(), byAvatarClass)

        pDefRwd = pContRwd.GetDefRewardInfo()
        pSelRwd = pContRwd.GetSelRewardInfo()

        CNtlSLEventGenerator.QuestRewardDialog_Req( sKey, pContRwd.GetRewardContType(), pContRwd.GetLimitTime(), pTCtrl.GetTrigger().GetTitle(), 0xffffffff, 0xffffffff, 0xffffffff, eGRADE_TYPE_INVALID, pContRwd.GetDesc(), pDefRwd, pSelRwd, pContRwd.GetRewardExp(), pContRwd.GetRewardZeny())

def UT_ShowRewardDialog(self, sKey, nSelIdx, bCancel) -> None:
    OUT_QMSG_3( "[Trigger] User -> Trigger : Show reward dialog message 처리중 [%d, %d, %d]", sKey.tID, nSelIdx, bCancel )

    pTCtrl = FindProgressTrigger( sKey.tID )

    if pTCtrl:
        pTCtrl.UT_ShowRewardDialog( sKey, nSelIdx, bCancel )

def TU_ShowUserSelectionDialog(self, sKey, pTCtrl, pCont) -> None:
    OUT_QMSG_1( "[Trigger] Trigger -> User : Show user selection dialog message 처리중 [%d]", sKey.tID )

    nCnt: "int" = None
    sBranchInfo = [None] * eBRANCH_INFO_MAX  # was sTS_BRANCH_INFO[eBRANCH_INFO_MAX]
    cit = pCont.GetNextLinkBegin()
    citEnd = pCont.GetNextLinkEnd()
    while True:  # was: for(nCnt = 0; cit != citEnd; ++cit)  TODO(snake): figure out what this loop does
        if nCnt >= eBRANCH_INFO_MAX:
            break

        sBranchInfo[nCnt].tcID = cit.first
        sBranchInfo[nCnt].uiBranchText = cit.second
        nCnt += 1

    eUSType = pCont.GetUserSelType()

    match eUSType:
        case eUSER_SEL_TYPE_GENERAL:
            CNtlSLEventGenerator.QuestUserSelectDialog_Req( sKey, pCont.GetTargetType(), pCont.GetTargetTblIdx(), pTCtrl.GetTrigger().GetTitle(), pCont.GetDesc(), nCnt, sBranchInfo )
        break

        case eUSER_SEL_TYPE_NARRATION:
            CNtlSLEventGenerator.QuestNarrationUserSelectDialog_Req( sKey, pCont.GetUserSelProgState(), pCont.GetDesc(), nCnt, sBranchInfo )
        break

        case _:
            CNtlTSLog.Log( "Trigger user select window type mismatch. Info[%d,%d]. [%s]", sKey.tID, sKey.tcID, TS_CODE_TRACE() )

            UT_ShowUserSelectionDialog( sKey, NTL_TS_TC_ID_INVALID, True )
        break

def UT_ShowUserSelectionDialog(self, sKey, tcSelId, bCancel) -> None:
    OUT_QMSG_3( "[Trigger] User -> Trigger : Show user selection dialog message 처리중 [%d, %d, %d]", sKey.tID, tcSelId, bCancel )

    pTCtrl = FindProgressTrigger( sKey.tID )

    if pTCtrl:
        pTCtrl.UT_ShowUserSelectionDialog( sKey, tcSelId, bCancel )

def TU_ShowNarrationDialog(self, sKey, pCont) -> None:
    OUT_QMSG_1( "[Trigger] Trigger -> User : Show narration dialog message 처리중 [%d]", sKey.tID )

    CNtlSLEventGenerator.QuestNarrationDialog_Req( sKey, pCont.GetProgressState(), pCont.GetOwnerType(), pCont.GetOwnerIdx(), pCont.GetOwnerState(), pCont.GetDialogDirType(), pCont.GetDialog(), pCont.GetGUIType(), pCont.GetMaxLifeTime() )

def UT_ShowNarrationDialog(self, sKey, bCancel) -> None:
    OUT_QMSG_2( "[Trigger] User -> Trigger : Show narration dialog message 처리중 [%d, %d]", sKey.tID, bCancel )

    pTCtrl = FindProgressTrigger( sKey.tID )

    if pTCtrl:
        pTCtrl.UT_ShowNarrationDialog( sKey, bCancel )

def TU_ShowUnifiedNarrationDialog(self, sKey, pCont) -> None:
    OUT_QMSG_1( "[Trigger] Trigger -> User : Show unified narration dialog message 처리중 [%d]", sKey.tID )

    pQuestNarrationTbl = API_GetTableContainer().GetQuestNarrationTable()
    pData = pQuestNarrationTbl.FindData( pCont.GetNarrationTblIdx() )
    if None == pData or pData.bType == True:
        UT_ShowUnifiedNarrationDialog( sKey, True )
        return

    if m_pUnifiedQuestNarration:
        CNtlTSLog.Log( "Overlapped unified quest narration. Info[%d, %d]. [%s]", sKey.tID, m_pUnifiedQuestNarration.GetTSKey().tID, TS_CODE_TRACE() )

        NTL_DELETE( m_pUnifiedQuestNarration )

    m_pUnifiedQuestNarration = NTL_NEW CDboUnifiedQuestNarration

    if not m_pUnifiedQuestNarration.Build( sKey, pData ):
        CNtlTSLog.Log( "Building Unified quest narration failed . Info[%d, %d]. [%s]", sKey.tID, m_pUnifiedQuestNarration.GetTSKey().tID, TS_CODE_TRACE() )

        UT_ShowUnifiedNarrationDialog( sKey, True )

        NTL_DELETE( m_pUnifiedQuestNarration )

def UT_ShowUnifiedNarrationDialog(self, sKey, bCancel) -> None:
    OUT_QMSG_2( "[Trigger] User -> Trigger : Show unified narration dialog message 처리중 [%d, %d]", sKey.tID, bCancel )

    if m_pUnifiedQuestNarration and (m_pUnifiedQuestNarration.GetTSKey().tID == sKey.tID) and m_pUnifiedQuestNarration.IsUsing():
        m_pUnifiedQuestNarration.NextState( sKey )
    else:
        NTL_DELETE( m_pUnifiedQuestNarration )

        pTCtrl = FindProgressTrigger( sKey.tID )

        if pTCtrl:
            pTCtrl.UT_ShowUnifiedNarrationDialog( sKey, bCancel )

def TU_ShowNPCConv(self, sKey, pAct) -> None:
    OUT_QMSG_1( "[Trigger] Trigger -> User : Show npc conversation message 처리중 [%d]", sKey.tID )

    CNtlSLEventGenerator.QuestNPCDialog_Req( sKey, pAct.GetNPCConvType(), pAct.GetNPCIdx(), pAct.GetNPCConv() )

def UT_ShowNPCConv(self, sKey) -> None:
    OUT_QMSG_1( "[Trigger] User -> Trigger : Show npc conversation message 처리중 [%d]", sKey.tID )

    pTCtrl = FindProgressTrigger( sKey.tID )

    if pTCtrl:
        pTCtrl.UT_ShowNPCConv( sKey )

def TU_CameraDirection(self, sKey, pAct) -> None:
    OUT_QMSG_1( "[Trigger] Trigger -> User : Camera message 처리중 [%d]", sKey.tID )

    UT_CameraDirection( sKey )

def UT_CameraDirection(self, sKey) -> None:
    OUT_QMSG_1( "[Trigger] User -> Trigger : Camera message 처리중 [%d]", sKey.tID )

    pTCtrl = FindProgressTrigger( sKey.tID )

    if pTCtrl:
        pTCtrl.UT_CameraDirection( sKey )


def TU_ShowObjConv(self, sKey, pAct) -> None:
    OUT_QMSG_1( "[Trigger] Trigger -> User : Show object conversation message 처리중 [%d]", sKey.tID )

    CNtlSLEventGenerator.QuestObjDialog_Req( sKey, pAct.GetObjConvType(), pAct.GetWorldTblIdx(), pAct.GetObjIdx(), pAct.GetObjConv() )

def UT_ShowObjConv(self, sKey) -> None:
    OUT_QMSG_1( "[Trigger] User -> Trigger : Show object conversation message 처리중 [%d]", sKey.tID )

    pTCtrl = FindProgressTrigger( sKey.tID )

    if pTCtrl:
        pTCtrl.UT_ShowObjConv( sKey )


def TU_Hint(self, sKey, pAct) -> None:
    OUT_QMSG_1( "[Trigger] Trigger -> User : Hint message 처리중 [%d]", sKey.tID )

    CNtlSLEventGenerator.RegSideHintIcon( pAct.GetHintType(), pAct.GetTableIndex() )

    UT_Hint( sKey )

def UT_Hint(self, sKey) -> None:
    OUT_QMSG_1( "[Trigger] User -> Trigger : Hint message 처리중 [%d]", sKey.tID )

    pTCtrl = FindProgressTrigger( sKey.tID )

    if pTCtrl:
        pTCtrl.UT_Hint( sKey )

def TU_Open_Window(self, sKey, pAct) -> None:
    OUT_QMSG_1( "[Trigger] Trigger -> User : Open Window message 처리중 [%d]", sKey.tID )

    match pAct.GetWindowType():
        case eWINDOW_TYPE_TUTORIALHINT:
            CNtlSLEventGenerator.TutorialNfy( TUTORIAL_HINT, pAct.IsShow(), pAct.GetTableIdx() )
        break
        case eWINDOW_TYPE_HELP:
            CNtlSLEventGenerator.TutorialNfy( TUTORIAL_HELP_DIALOG_SWITCH, pAct.IsShow() )
        break
        case eWINDOW_TYPE_INVENTORY:
            CNtlSLEventGenerator.TutorialNfy( TUTORIAL_BAG_SWITCH, pAct.IsShow() )
        break
        case eWINDOW_TYPE_SKILL:
            CNtlSLEventGenerator.TutorialNfy( TUTORIAL_SKILL_DIALOG_SWITCH, pAct.IsShow() )
        break
        case eWINDOW_TYPE_CHARINFO:
            CNtlSLEventGenerator.TutorialNfy( TUTORIAL_CHARINFO_DIALOG_SWITCH, pAct.IsShow() )
        break

    UT_Open_Window( sKey )

def UT_Open_Window(self, sKey) -> None:
    OUT_QMSG_1( "[Trigger] User -> Trigger : Open Window message 처리중 [%d]", sKey.tID )

    pTCtrl = FindProgressTrigger( sKey.tID )

    if pTCtrl:
        pTCtrl.UT_Open_Window( sKey )

def TU_PC_ConvNfy(self, sKey, pAct) -> None:
    OUT_QMSG_1( "[Trigger] User -> Trigger : PC conversation message 처리중 [%d]", sKey.tID )

    CNtlSLEventGenerator.TSPCDialog_Nfy( pAct.GetConvTblIdx() )

def TU_TelMudosa(self, sKey, pAct) -> None:
    OUT_QMSG_1( "[Trigger] Trigger -> User : Teleport Mudosa message 처리중 [%d]", sKey.tID )

    CNtlSLEventGenerator.TSMudosaTeleport_Req( sKey )

def UT_TelMudosa(self, sKey, byMudosaIndex, bCancel) -> None:
    OUT_QMSG_1( "[Trigger] User -> Trigger : Teleport Mudosa message 처리중 [%d]", sKey.tID )

    pTCtrl = FindProgressTrigger( sKey.tID )

    if pTCtrl:
        pTCtrl.UT_TelMudosa( sKey, byMudosaIndex, bCancel )
