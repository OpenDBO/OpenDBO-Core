# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/DboTSCQAgency.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlSimulation/DboTSCQAgency.cpp` (2987 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from DboTSCQAgency import *  # noqa: F403 (it is fine)
from DboTSCQCtrl import *  # noqa: F403 (it is fine)
from DboTSCQRecv import *  # noqa: F403 (it is fine)
from DboTSCMain import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from DboTSDefine import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from QuestTextDataTable import *  # noqa: F403 (it is fine)
from gui_precomp import *  # noqa: F403 (it is fine)
from guicore_precomp import *  # noqa: F403 (it is fine)
from GuiUtil import *  # noqa: F403 (it is fine)
from DboTSEntityFastFinder import *  # noqa: F403 (it is fine)
from NtlSobMonster import *  # noqa: F403 (it is fine)
from NtlSobMonsterAttr import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from QuestDropTable import *  # noqa: F403 (it is fine)
from NtlSobNpc import *  # noqa: F403 (it is fine)
from NtlSobNpcAttr import *  # noqa: F403 (it is fine)
from NPCTable import *  # noqa: F403 (it is fine)
from NtlSobTriggerObject import *  # noqa: F403 (it is fine)
from NtlSobTriggerObjectAttr import *  # noqa: F403 (it is fine)
from ObjectTable import *  # noqa: F403 (it is fine)
from QuestNarrationTable import *  # noqa: F403 (it is fine)
from DboUnifiedQuestNarration import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobQuestItem import *  # noqa: F403 (it is fine)
from NtlSobQuestItemAttr import *  # noqa: F403 (it is fine)
from QuestItemTable import *  # noqa: F403 (it is fine)
from ResultCodeString import *  # noqa: F403 (it is fine)

#
# Client quest agency


def NTL_TS_IMPLEMENT_RTTI(arg0, arg1):


    def __init__(self):
        m_QuestInfo.QuestInfoList.reserve( 10 )

        m_pUnifiedQuestNarration = None

        LinkMsg( g_EventShowQuestWindow )

        LinkMsg( g_EventShowIndicator )
        LinkMsg( g_EventGiveUpQuest )

        LinkMsg( g_EventDoQuest )
        LinkMsg( g_EventQuestProposalDialog_Res )
        LinkMsg( g_EventQuestUserSelectDialog_Res )
        LinkMsg( g_EventQuestNarrationUserSelectDialog_Res )
        LinkMsg( g_EventQuestRewardDialog_Res )
        LinkMsg( g_EventQuestNarrationDialog_Res )

        LinkMsg( g_EventQuestShare_Nfy )

        LinkMsg( g_EventQuestNPCDialog_Res )
        LinkMsg( g_EventQuestObjDialog_Res )

        LinkMsg( g_EventTSItemUse )
        LinkMsg( g_EventTSItemGet )
        LinkMsg( g_EventTSItemEquip )
        LinkMsg( g_EventTSScoutUse )
        LinkMsg( g_EventTSSkillUse )
        LinkMsg( g_EventTSRankBattle )
        LinkMsg( g_EventTSColTriggerObject )

        LinkMsg( g_EventTLExcuteQuest )

        LinkMsg( g_EventTSMudosaTeleport_Res )

        LinkMsg( g_EventSobTargetSelect )
        LinkMsg( g_EventSobAttackSelect )

        LinkMsg( g_EventTSSkipContainer )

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

    UnLinkMsg( g_EventShowQuestWindow )
    UnLinkMsg( g_EventShowIndicator )
    UnLinkMsg( g_EventGiveUpQuest )

    UnLinkMsg( g_EventDoQuest )
    UnLinkMsg( g_EventQuestProposalDialog_Res )
    UnLinkMsg( g_EventQuestUserSelectDialog_Res )
    UnLinkMsg( g_EventQuestNarrationUserSelectDialog_Res )
    UnLinkMsg( g_EventQuestRewardDialog_Res )
    UnLinkMsg( g_EventQuestNarrationDialog_Res )

    UnLinkMsg( g_EventQuestShare_Nfy )

    UnLinkMsg( g_EventQuestNPCDialog_Res )
    UnLinkMsg( g_EventQuestObjDialog_Res )

    UnLinkMsg( g_EventTSItemUse )
    UnLinkMsg( g_EventTSItemGet )
    UnLinkMsg( g_EventTSItemEquip )
    UnLinkMsg( g_EventTSScoutUse )
    UnLinkMsg( g_EventTSSkillUse )
    UnLinkMsg( g_EventTSRankBattle )
    UnLinkMsg( g_EventTSColTriggerObject )

    UnLinkMsg( g_EventTLExcuteQuest )

    UnLinkMsg( g_EventTSMudosaTeleport_Res )

    UnLinkMsg( g_EventSobTargetSelect )
    UnLinkMsg( g_EventSobAttackSelect )

    UnLinkMsg( g_EventTSSkipContainer )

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
    m_QuestInfo.dwType = 0
    m_QuestInfo.QuestInfoList.clear()

    sQuestInfo: "sQUEST_INFO" = None

    # 1. 현재 진행 중인 퀘스트가 해당 오브젝트 아이디를 진행 이벤트로 사용할 수 있는지 검사한다
    itCPQ = m_defCurTList.begin()
    while True:  # was: for(; itCPQ != m_defCurTList.end(); ++itCPQ)  TODO(snake): figure out what this loop does
        bCan = False
        bVisit = False
        uiVisitTitleText = 0xffffffff
        uiVisitDLGText = 0xffffffff

        pQCtrl = itCPQ.second

        if eSTOC_EVT_DATA_TYPE_VISIT == pQCtrl.GetServerEvtDataType() and not pQCtrl.IsCompletedServerEvt():
            if pQCtrl.IsCSComunication() or pQCtrl.IsClientWait() or pQCtrl.IsSvrWait() or pQCtrl.IsError() or pQCtrl.IsExitState() or pQCtrl.IsTimeWait() or pQCtrl.IsSvrComAfterClientWait() or not pQCtrl.IsContSyncQueueEmpty() or (None == pQCtrl.GetCurTSP() ) or not ( pQCtrl.GetCurTSP().GetEntityType() == DBO_CONT_TYPE_ID_CONT_START or pQCtrl.GetCurTSP().GetEntityType() == DBO_CONT_TYPE_ID_CONT_GCOND or pQCtrl.GetCurTSP().GetEntityType() == DBO_CONT_TYPE_ID_CONT_REWARD ):
                continue

            uEvtData = pQCtrl.GetServerEvtData()
            for i in range(0, uSTOC_EVT_DATA.MAX_VISIT_EVT):
                if 0xff == uEvtData.sVisitEvt[i].byObjType:
                    continue

                if uEvtData.sVisitEvt[i].bCompleted:
                    continue

                nSum = 0

                if 0xffffffff != uEvtData.sVisitEvt[i].uiItemTblIdx:
                    pQuestInventory = GetNtlSLGlobal().GetSobAvatar().GetQuestInventory()
                    for j in range(0, MAX_QUEST_INVENTORY_SLOT):
                        pSobQItem = pQuestInventory.GetQuestItemFromIdx( j )
                        if pSobQItem:
                            pSobQItemAttr = CNtlSobQuestItemAttr( pSobQItem.GetSobAttr() )
                            if pSobQItemAttr and (pSobQItemAttr.GetQuestItemTbl().tblidx == uEvtData.sVisitEvt[i].uiItemTblIdx):
                                nSum += pSobQItemAttr.GetStackNum()
                else:
                    nSum = 1

                match eEvtGenType:
                    case eEVENT_GEN_TYPE_CLICK_NPC:
                        if Logic_GetActiveWorldTableId() == uEvtData.sVisitEvt[i].uiWorldTblIdx and uEvtData.sVisitEvt[i].byObjType == OBJTYPE_NPC and uEvtData.sVisitEvt[i].uiObjTblIdx == uiOwnerId and nSum > 0:
                            bCan = True
                            bVisit = True
                            uiVisitTitleText = uEvtData.sVisitEvt[i].uiIndicatorQText
                            uiVisitDLGText = uEvtData.sVisitEvt[i].uiDialogText
                    break

                    case eEVENT_GEN_TYPE_CLICK_OBJECT:
                        if Logic_GetActiveWorldTableId() == uEvtData.sVisitEvt[i].uiWorldTblIdx and uEvtData.sVisitEvt[i].byObjType == OBJTYPE_TOBJECT and uEvtData.sVisitEvt[i].uiObjTblIdx == uiOwnerId and nSum > 0:
                            bCan = True
                            bVisit = True
                            uiVisitTitleText = uEvtData.sVisitEvt[i].uiIndicatorQText
                            uiVisitDLGText = uEvtData.sVisitEvt[i].uiDialogText
                    break

        if not bCan:
            if eEVENT_GEN_TYPE_CLICK_NPC == eEvtGenType:
                bCan = pQCtrl.CanProgressClickNPC( uiOwnerId )
            elif eEVENT_GEN_TYPE_CLICK_OBJECT == eEvtGenType:
                bCan = pQCtrl.CanProgressClickObject( uiOwnerId )
            elif eEVENT_GEN_TYPE_COL_OBJECT == eEvtGenType:
                bCan = pQCtrl.CanProgressCollisionObject( uiOwnerId )
            elif eEVENT_GEN_TYPE_ITEM_USE == eEvtGenType:
                bCan = pQCtrl.CanProgressItemUse( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_ITEM_GET == eEvtGenType:
                bCan = pQCtrl.CanProgressItemGet( uiOwnerId )
            elif eEVENT_GEN_TYPE_ITEM_EQUIP == eEvtGenType:
                bCan = pQCtrl.CanProgressItemEquip( uiOwnerId )
            elif eEVENT_GEN_TYPE_SCOUT_USE == eEvtGenType:
                bCan = pQCtrl.CanProgressScoutUse( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_RCV_SVR_EVT == eEvtGenType:
                bCan = pQCtrl.CanProgressRcvSvrEvt( uiOwnerId )
            elif eEVENT_GEN_TYPE_SKILL_USE == eEvtGenType:
                bCan = pQCtrl.CanProgressSkillUse( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_COL_REGION == eEvtGenType:
                bCan = pQCtrl.CanProgressColRgn( pParameter )
            elif eEVENT_GEN_TYPE_RB == eEvtGenType:
                bCan = pQCtrl.CanProgressRB( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_CLICK_MOB == eEvtGenType:
                bCan = pQCtrl.CanProgressClickMob( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_BIND_STONE == eEvtGenType:
                bCan = pQCtrl.CanProgressBindStone()
            elif eEVENT_GEN_TYPE_SEARCH_QUEST == eEvtGenType:
                bCan = pQCtrl.CanProgressSearchQuest()
            elif eEVENT_GEN_TYPE_ITEM_UPGRADE == eEvtGenType:
                bCan = pQCtrl.CanProgressItemUpgrade()
            elif eEVENT_GEN_TYPE_TELEPORT == eEvtGenType:
                bCan = pQCtrl.CanProgressTeleport()
            elif eEVENT_GEN_TYPE_BUDOKAI == eEvtGenType:
                bCan = pQCtrl.CanProgressBudokai()
            elif eEVENT_GEN_TYPE_SLOTMACHINE == eEvtGenType:
                bCan = pQCtrl.CanProgressSlotMachine()
            elif eEVENT_GEN_TYPE_HOIPOIMIX == eEvtGenType:
                bCan = pQCtrl.CanProgressHoipoiMix()
            elif eEVENT_GEN_TYPE_PRIVATESHOP == eEvtGenType:
                bCan = pQCtrl.CanProgressPrivateShop()
            elif eEVENT_GEN_TYPE_FREEBATTLE == eEvtGenType:
                bCan = pQCtrl.CanProgressFreeBattle()
            elif eEVENT_GEN_TYPE_ITEMIDENTITY == eEvtGenType:
                bCan = pQCtrl.CanProgressItemIdentity()
            elif eEVENT_GEN_TYPE_USEMAIL == eEvtGenType:
                bCan = pQCtrl.CanProgressUseMail()
            elif eEVENT_GEN_TYPE_PARTY == eEvtGenType:
                bCan = pQCtrl.CanProgressParty()

            elif eEVENT_GEN_TYPE_FLINK == eEvtGenType:
                bCan = pQCtrl.CanProgressFLink()
            elif eEVENT_GEN_TYPE_CLICK_SIDEICON == eEvtGenType:
                bCan = pQCtrl.CanProgressClickSideIcon()
            elif eEVENT_GEN_TYPE_LEVELCHECK == eEvtGenType:
                bCan = pQCtrl.CanProgressLevelCheck()
            elif eEVENT_GEN_TYPE_QUEST == eEvtGenType:
                bCan = pQCtrl.CanProgressQuest()
            elif eEVENT_GEN_TYPE_DIALOGOPEN == eEvtGenType:
                bCan = pQCtrl.CanProgressDialogOpen(uiOwnerId)

            else:
                return &m_QuestInfo

        if bCan:
            sQuestInfo.sKey.Init()

            sQuestInfo.sKey.byTSType = TS_TYPE_QUEST_CS
            sQuestInfo.sKey.tID = pQCtrl.GetTrigger().GetID()
            sQuestInfo.sKey.tcID = pQCtrl.GetCurTSP().GetID()
            sQuestInfo.bVisitOP = bVisit
            sQuestInfo.uiVisitTitle = uiVisitTitleText
            sQuestInfo.uiVisitDiag = uiVisitDLGText
            sQuestInfo.eProgType = pQCtrl.IsCleared() ? eQUEST_PROGRESS_TYPE_REWARD : eQUEST_PROGRESS_TYPE_PROGRESS
            sQuestInfo.dwQuestTitle = pQCtrl.GetTitle()
            sQuestInfo.dwQuestStartDialog = 0xffffffff

            m_QuestInfo.QuestInfoList.push_back( sQuestInfo )

    # 2. 해당 오브젝트 아이디로 시작 할 수 있는 퀘스트가 존재하면 시작한다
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
        return &m_QuestInfo

    pSTrigList = pEvtMapper.FindTSList( uiOwnerId, "quest" )
    if None == pSTrigList or pSTrigList.empty():
        return &m_QuestInfo

    sRunParam: "sCQRUN_PARAM" = None
    sRunParam.SetAgency( self )

    itSQ: "list.const_iterator" = None

    for itSQ in range(pSTrigList.begin(), pSTrigList.end()):
        # 현재 진행중인 퀘스트이면 더 이상 진행 할 수 없다
        if m_defCurTList.find( *itSQ ) != m_defCurTList.end():
            continue

        pTrig = (m_pParent).FindQuestFromTS( *itSQ )
        if 0 == pTrig:
            continue

        # 반복 가능 퀘스트인지 검사한다
        if not pTrig.IsRepeatQuest() and GetCompletedQInfo().HasBeenClearQuest( *itSQ ):
            continue

        pQCtrl = MakeTriggerController( pTrig )

        # Main group의 start container(시작 컨테이너)를 만족하면 퀘스트 진행

        sRunParam.SetControl( pQCtrl )

        pQCtrl.SetEventGenType( eEvtGenType )
        pQCtrl.SetEventGenId( uiOwnerId )
        if eEVENT_GEN_TYPE_SKILL_USE == eEvtGenType:
            pQCtrl.SetEventGenSkillUseInfo( pParameter )
        elif eEVENT_GEN_TYPE_ITEM_USE == eEvtGenType:
            pQCtrl.SetEventGenItemTargetInfo( pParameter )
        elif eEVENT_GEN_TYPE_SCOUT_USE == eEvtGenType:
            pQCtrl.SetEventGenScouterUseTargetInfo( pParameter )
        elif eEVENT_GEN_TYPE_COL_REGION == eEvtGenType:
            pQCtrl.SetEventGenColRgnInfo( pParameter )
        elif eEVENT_GEN_TYPE_RB == eEvtGenType:
            pQCtrl.SetEventGenRBData( pParameter )

        tsResult = pQCtrl.RunTarget( NTL_TS_MAIN_GROUP_ID, START_CONTAINER_ID, m_pRecv, sRunParam )

        pQCtrl.ClearAllEventGenInfo()

        if NTL_TSRESULT_TYPE_SUCCESS == tsResult:
            sQuestInfo.sKey.Init()

            sQuestInfo.sKey.byTSType = TS_TYPE_QUEST_CS
            sQuestInfo.sKey.tID = pTrig.GetID()
            sQuestInfo.bVisitOP = False
            sQuestInfo.uiVisitTitle = 0xffffffff
            sQuestInfo.uiVisitDiag = 0xffffffff
            sQuestInfo.eProgType = eQUEST_PROGRESS_TYPE_NEW
            sQuestInfo.dwQuestTitle = pTrig.GetTitle()
            pStartCont = pTrig.GetGroup( NTL_TS_MAIN_GROUP_ID ).GetChildCont( START_CONTAINER_ID )
            sQuestInfo.dwQuestStartDialog = pStartCont ? pStartCont.GetSTDiag() : 0xffffffff

            m_QuestInfo.QuestInfoList.push_back( sQuestInfo )

        GetParent().GetControlFactory().DeleteObj( (CNtlTSControlObject*&)pQCtrl )

    return &m_QuestInfo


def GetQuestInfoList_ForQuestSerarch(self, uiWorldTblIdx, fX, fZ, fRadius) -> "SGET_QUEST_INFO":
    m_QuestInfo.dwType = 0
    m_QuestInfo.QuestInfoList.clear()

    pEntityFastFinder = (m_pParent).GetEntityFastFinder()

    if None == pEntityFastFinder:
        return &m_QuestInfo

    pWorldMng = pEntityFastFinder.FindWorldMng( uiWorldTblIdx )

    if None == pWorldMng:
        return &m_QuestInfo

    list FindEntityList
    pWorldMng.FindEntity( fX, fZ, fRadius, FindEntityList )

    if FindEntityList.empty():
        return &m_QuestInfo

    pEvtMapper = GetParent().FindEventMapper( "CDboTSEMNPC" )
    if None == pEvtMapper:
        return &m_QuestInfo

    sRunParam: "sCQRUN_PARAM" = None
    sRunParam.SetAgency( self )

    sQuestInfo: "sQUEST_INFO" = None

    pTSEntity: "sTSEntity" = None
    list.iterator it = FindEntityList.begin()
    while True:  # was: for(; it != FindEntityList.end(); ++it)  TODO(snake): figure out what this loop does
        pTSEntity = *it

        pSTrigList = pEvtMapper.FindTSList( pTSEntity.uiTSEntityID, "quest" )
        if None == pSTrigList or pSTrigList.empty():
            continue

        itSQ = pSTrigList.begin()
        while True:  # was: for(; itSQ != pSTrigList->end(); ++itSQ)  TODO(snake): figure out what this loop does
            if m_defCurTList.find( *itSQ ) != m_defCurTList.end():
                continue

            pTrig = (m_pParent).FindQuestFromTS( *itSQ )
            if 0 == pTrig:
                continue

            if not pTrig.IsRepeatQuest() and GetCompletedQInfo().HasBeenClearQuest( *itSQ ):
                continue

            pQCtrl = MakeTriggerController( pTrig )

            sRunParam.SetControl( pQCtrl )

            pQCtrl.SetEventGenType( eEVENT_GEN_TYPE_CLICK_NPC )
            pQCtrl.SetEventGenId( pTSEntity.uiTSEntityID )

            tsResult = pQCtrl.RunTarget( NTL_TS_MAIN_GROUP_ID, START_CONTAINER_ID, m_pRecv, sRunParam )

            pQCtrl.ClearAllEventGenInfo()

            if NTL_TSRESULT_TYPE_SUCCESS == tsResult:
                sQuestInfo.sKey.Init()

                sQuestInfo.sKey.byTSType = TS_TYPE_QUEST_CS
                sQuestInfo.sKey.tID = pTrig.GetID()
                sQuestInfo.bVisitOP = False
                sQuestInfo.uiVisitTitle = 0xffffffff
                sQuestInfo.uiVisitDiag = 0xffffffff
                sQuestInfo.eProgType = eQUEST_PROGRESS_TYPE_NEW
                sQuestInfo.dwQuestTitle = pTrig.GetTitle()
                pStartCont = pTrig.GetGroup( NTL_TS_MAIN_GROUP_ID ).GetChildCont( START_CONTAINER_ID )
                sQuestInfo.dwQuestStartDialog = pStartCont ? pStartCont.GetSTDiag() : 0xffffffff
                sQuestInfo.uiNPCTblIdx = pTSEntity.uiTSEntityID
                sQuestInfo.fXPos = pTSEntity.fX
                sQuestInfo.fZPos = pTSEntity.fZ

                m_QuestInfo.QuestInfoList.push_back( sQuestInfo )

            GetParent().GetControlFactory().DeleteObj( (CNtlTSControlObject*&)pQCtrl )

    return &m_QuestInfo


def HasEventNPCInProgressQuest(self, uiNPCIdx) -> "bool":
    it = m_defCurTList.begin()
    while True:  # was: for(; it != m_defCurTList.end(); ++it)  TODO(snake): figure out what this loop does
        pQuest = it.second

        if pQuest.HasEventNPCInProgressQuest( uiNPCIdx ):
            return True

    return False

# tw (CQuestProgressInfo): a mob is a quest mob while a progressing quest still has to kill its mob group,
# or still has to loot a quest item its quest drop table can drop
def IsQuestMob(self, pMobTbl) -> "bool":
    if None == pMobTbl:
        return False

    # the client only has the quest drop table when it is in its table load list (NtlSLApi.cpp)
    pQuestDrop = None
    pQuestDropTable = API_GetTableContainer().GetQuestDropTable()
    if pQuestDropTable and INVALID_TBLIDX != pMobTbl.dropQuestTblidx:
        pQuestDrop = sQUEST_DROP_TBLDAT( pQuestDropTable.FindData( pMobTbl.dropQuestTblidx ) )

    it = m_defCurTList.begin()
    while True:  # was: for(; it != m_defCurTList.end(); ++it)  TODO(snake): figure out what this loop does
        pQuest = it.second

        if pQuest.IsFailed() or pQuest.IsError():
            continue

        uEvtData = pQuest.GetServerEvtData()

        match pQuest.GetServerEvtDataType():
            case eSTOC_EVT_DATA_TYPE_MOB_KILL_CNT:
                for i in range(0, uSTOC_EVT_DATA.MAX_MOB_KILL):
                    sKill = uEvtData.sMobKillCnt[i]

                    if 0xffffffff == sKill.uiMobIdx:
                        continue

                    if sKill.uiMobIdx == pMobTbl.dwMobGroup and sKill.nCurMobCnt < sKill.nMobCnt:
                        return True
            break

            case eSTOC_EVT_DATA_TYPE_MOB_KILL_ITEM_CNT:
                if None == pQuestDrop:
                    break

                for i in range(0, uSTOC_EVT_DATA.MAX_MOB_KILL_ITEM):
                    sKillItem = uEvtData.sMobKillItemCnt[i]

                    if 0xffffffff == sKillItem.uiMobLIIdx or sKillItem.nCurMobLICnt >= sKillItem.nMobLICnt:
                        continue

                    for j in range(0, QUEST_ITEM_DROP_MAX_COUNT):
                        if pQuestDrop.aQuestItemTblidx[j] == sKillItem.uiMobLIIdx:
                            return True
            break

    return False

def HandleEvents(self, Msg) -> None:
    if Msg.Id == g_EventQuestShare_Nfy:
        pEventData = Msg.pData
        UG_Quest_Share( pEventData.sTSKey.tID )
    elif Msg.Id == g_EventSobCreate:
        GU_Avatar_TS_Completed_Info( (sQUEST_COMPLETE_INFO&)GetNtlSLGlobal().GetAvatarInfo().sQuestCompleteInfo )

        nCnt = GetNtlSLGlobal().GetAvatarInfo().byQuestProgressInfoCount
        for i in range(0, nCnt):
            GU_Avatar_TS_Progress_Info( (sQUEST_PROGRESS_INFO&)GetNtlSLGlobal().GetAvatarInfo().sQuestProgressInfo[i] )
    elif Msg.Id == g_EventShowQuestWindow:
        pEventData = Msg.pData
        if TS_TYPE_QUEST_CS != pEventData.sTSKey.byTSType:
            return

        TU_ShowQuestWindowNfy( pEventData.sTSKey.tID )

        it = m_defCurTList.find( pEventData.sTSKey.tID )
        if it != m_defCurTList.end():
            (it.second).MatchTimingData_QTitleClick()
    elif Msg.Id == g_EventShowIndicator:
        pEventData = Msg.pData
        if TS_TYPE_QUEST_CS != pEventData.sTSKey.byTSType:
            return

        TU_ShowQuestIndicatorNfy( pEventData.sTSKey.tID, pEventData.bAuto ? True : False )
    elif Msg.Id == g_EventGiveUpQuest:
        pEventData = Msg.pData
        if TS_TYPE_QUEST_CS != pEventData.sTSKey.byTSType:
            return

        UT_GiveUpQuest( pEventData.sTSKey.tID )
    elif Msg.Id == g_EventDoQuest:
        pEventData = Msg.pData
        if TS_TYPE_QUEST_CS != pEventData.sQuestInfo.sKey.byTSType:
            return

        UT_EventDoQuest( pEventData.sQuestInfo, pEventData.eEventGenType, pEventData.uiOwnerID, None, pEventData.bTransCameraCtrlRight )
    elif Msg.Id == g_EventQuestProposalDialog_Res:
        pEventData = Msg.pData
        if TS_TYPE_QUEST_CS != pEventData.sTSKey.byTSType:
            return

        UT_ShowProposalDialog( pEventData.sTSKey, pEventData.bResult )
    elif Msg.Id == g_EventQuestUserSelectDialog_Res:
        pEventData = Msg.pData
        if TS_TYPE_QUEST_CS != pEventData.sTSKey.byTSType:
            return

        UT_ShowUserSelectionDialog( pEventData.sTSKey, pEventData.tcSelID, not pEventData.bResult )
    elif Msg.Id == g_EventQuestNarrationUserSelectDialog_Res:
        pEventData = Msg.pData
        if TS_TYPE_QUEST_CS != pEventData.sTSKey.byTSType:
            return

        UT_ShowUserSelectionDialog( pEventData.sTSKey, pEventData.tcSelID, not pEventData.bResult )
    elif Msg.Id == g_EventQuestRewardDialog_Res:
        pEventData = Msg.pData
        if TS_TYPE_QUEST_CS != pEventData.sTSKey.byTSType:
            return

        UT_ShowRewardDialog( pEventData.sTSKey, pEventData.nSelRwdIdx, not pEventData.bResult )
    elif Msg.Id == g_EventQuestNarrationDialog_Res:
        pEventData = Msg.pData
        if TS_TYPE_QUEST_CS != pEventData.sTSKey.byTSType:
            return

        pQCtrl = FindProgressTrigger( pEventData.sTSKey.tID )

        if pQCtrl and pQCtrl.GetCurTSP().GetEntityType() == DBO_CONT_TYPE_ID_CONT_UNIFIED_NARRATION:
            UT_ShowUnifiedNarrationDialog( pEventData.sTSKey, not pEventData.bResult )
        else:
            UT_ShowNarrationDialog( pEventData.sTSKey, not pEventData.bResult )
    elif Msg.Id == g_EventQuestNPCDialog_Res:
        pEventData = Msg.pData
        if TS_TYPE_QUEST_CS != pEventData.sTSKey.byTSType:
            return

        UT_ShowNPCConv( pEventData.sTSKey )
    elif Msg.Id == g_EventQuestObjDialog_Res:
        pEventData = Msg.pData
        if TS_TYPE_QUEST_CS != pEventData.sTSKey.byTSType:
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

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_ITEM_USE, pServerData.itemTblidx, defItemTargetList )
    elif Msg.Id == g_EventTSItemGet:
        pEventData = Msg.pData

        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_ITEM_GET, pEventData.uiItemIdx )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_ITEM_GET, pEventData.uiItemIdx )
    elif Msg.Id == g_EventTSItemEquip:
        pEventData = Msg.pData

        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_ITEM_EQUIP, pEventData.uiItemIdx )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_ITEM_EQUIP, pEventData.uiItemIdx )
    elif Msg.Id == g_EventTSScoutUse:
        pEventData = Msg.pData

        sScoutTargetInfo: "SScouterUseTargetInfo" = None
        sScoutTargetInfo.uiClassID = pEventData.uiTargetClassID
        sScoutTargetInfo.tblIdx = pEventData.uiTargetIdx

        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_SCOUT_USE, pEventData.uiItemIdx, sScoutTargetInfo )

        if not pQuestInfo.QuestInfoList.empty():
            sScoutTargetInfo2: "SScouterUseTargetInfo" = None
            sScoutTargetInfo2.uiClassID = pEventData.uiTargetClassID
            sScoutTargetInfo2.tblIdx = pEventData.uiTargetIdx

            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_SCOUT_USE, pEventData.uiItemIdx, sScoutTargetInfo2 )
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

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_SKILL_USE, pEventData.uiSkillIdx, sSkillUseInfo )
    elif Msg.Id == g_EventTSRankBattle:
        pEventData = Msg.pData

        sRBData: "SRB_DATA" = None
        sRBData.eRBCondFlag = pEventData.eRBCondFlag

        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_RB, pEventData.uiRBTblIdx, sRBData )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_RB, pEventData.uiRBTblIdx, sRBData )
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
                    UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_COL_OBJECT, pEventData.hTriggerObject )
    elif Msg.Id == g_EventTLExcuteQuest:
        pData = Msg.pData

        UT_DoTutorialQuest( pData.tQuestID )
    elif Msg.Id == g_EventTSMudosaTeleport_Res:
        pEventData = Msg.pData
        if TS_TYPE_QUEST_CS != pEventData.sTSKey.byTSType:
            return

        UT_TelMudosa( pEventData.sTSKey, pEventData.byMudosaIndex, pEventData.bCancel )
    elif Msg.Id == g_EventSobTargetSelect:
        pEventData = Msg.pData

        pSobObj = GetNtlSobManager().GetSobObject( pEventData.hSerialId )
        if None == pSobObj:
            return

        uiClassID = pSobObj.GetClassID()
        if SLCLASS_MONSTER == uiClassID:
            dwMobGroup = ((pSobObj).GetSobAttr()).GetMobTbl().dwMobGroup

            sMobTargetInfo: "SMobTargetInfo" = None
            sMobTargetInfo.hTarget = pEventData.hSerialId

            pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_CLICK_MOB, dwMobGroup, sMobTargetInfo )

            if not pQuestInfo.QuestInfoList.empty():
                sQuestInfo = pQuestInfo.QuestInfoList[0]
                UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_CLICK_MOB, dwMobGroup, sMobTargetInfo )

            it = m_defCurTList.begin()
            while True:  # was: for(; it != m_defCurTList.end(); ++it)  TODO(snake): figure out what this loop does
                (it.second).MatchTimingData_MobClick( dwMobGroup )
        elif SLCLASS_NPC == uiClassID:
            dwNPCIdx = ((pSobObj).GetSobAttr()).GetNpcTbl().tblidx

            it = m_defCurTList.begin()
            while True:  # was: for(; it != m_defCurTList.end(); ++it)  TODO(snake): figure out what this loop does
                (it.second).MatchTimingData_NpcClick( dwNPCIdx )
        elif SLCLASS_TRIGGER_OBJECT == uiClassID:
            dwTObjIdx = ((pSobObj).GetSobAttr()).GetTriggerObjectTbl().tblidx

            it = m_defCurTList.begin()
            while True:  # was: for(; it != m_defCurTList.end(); ++it)  TODO(snake): figure out what this loop does
                (it.second).MatchTimingData_ObjClick( GetNtlSLGlobal().GetAvatarInfo().sWorldInfo.tblidx, dwTObjIdx )
    elif Msg.Id == g_EventSobAttackSelect:
        pEventData = Msg.pData

        pSobObj = GetNtlSobManager().GetSobObject( pEventData.hSerialId )
        if None == pSobObj:
            return

        uiClassID = pSobObj.GetClassID()
        if SLCLASS_MONSTER == uiClassID:
            dwMobGroup = ((pSobObj).GetSobAttr()).GetMobTbl().dwMobGroup

            sMobTargetInfo: "SMobTargetInfo" = None
            sMobTargetInfo.hTarget = pEventData.hSerialId

            pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_CLICK_MOB, dwMobGroup, sMobTargetInfo )

            if not pQuestInfo.QuestInfoList.empty():
                sQuestInfo = pQuestInfo.QuestInfoList[0]
                UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_CLICK_MOB, dwMobGroup, sMobTargetInfo )

            it = m_defCurTList.begin()
            while True:  # was: for(; it != m_defCurTList.end(); ++it)  TODO(snake): figure out what this loop does
                (it.second).MatchTimingData_MobClick( dwMobGroup )
        elif SLCLASS_NPC == uiClassID:
            dwNPCIdx = ((pSobObj).GetSobAttr()).GetNpcTbl().tblidx

            it = m_defCurTList.begin()
            while True:  # was: for(; it != m_defCurTList.end(); ++it)  TODO(snake): figure out what this loop does
                (it.second).MatchTimingData_NpcClick( dwNPCIdx )
        elif SLCLASS_TRIGGER_OBJECT == uiClassID:
            dwTObjIdx = ((pSobObj).GetSobAttr()).GetTriggerObjectTbl().tblidx

            it = m_defCurTList.begin()
            while True:  # was: for(; it != m_defCurTList.end(); ++it)  TODO(snake): figure out what this loop does
                (it.second).MatchTimingData_ObjClick( GetNtlSLGlobal().GetAvatarInfo().sWorldInfo.tblidx, dwTObjIdx )
    elif Msg.Id == g_EventSobQuestItemAdd:
        pEventData = Msg.pData

        it = m_defCurTList.begin()
        while True:  # was: for(; it != m_defCurTList.end(); ++it)  TODO(snake): figure out what this loop does
            (it.second).MatchTimingData_GetQItem( pEventData.uiQuestItemTblId )
    elif Msg.Id == g_EventTSSkipContainer:
        pEventData = Msg.pData

        pCurQuest = FindProgressTrigger( pEventData.tID )

        if pCurQuest:
            pCurQuest.SkipContainer( pEventData.tcID )
    elif Msg.Id == g_EventTSBindStone:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_BIND_STONE, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_BIND_STONE, 0 )
    elif Msg.Id == g_EventTSSearchQuest:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_SEARCH_QUEST, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_SEARCH_QUEST, 0 )
    elif Msg.Id == g_EventTSItemUpgrade:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_ITEM_UPGRADE, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_ITEM_UPGRADE, 0 )
    elif Msg.Id == g_EventTSTeleport:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_TELEPORT, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_TELEPORT, 0 )
    elif Msg.Id == g_EventTSBudokai:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_BUDOKAI, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_BUDOKAI, 0 )
    elif Msg.Id == g_EventTSSlotMachine:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_SLOTMACHINE, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_SLOTMACHINE, 0 )
    elif Msg.Id == g_EventTSHoipoiMix:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_HOIPOIMIX, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_HOIPOIMIX, 0 )
    elif Msg.Id == g_EventTSPrivateShop:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_PRIVATESHOP, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_PRIVATESHOP, 0 )
    elif Msg.Id == g_EventTSFreeBattle:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_FREEBATTLE, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_FREEBATTLE, 0 )
    elif Msg.Id == g_EventTSItemIdentity:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_ITEMIDENTITY, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_ITEMIDENTITY, 0 )
    elif Msg.Id == g_EventTSUseMail:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_USEMAIL, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_USEMAIL, 0 )
    elif Msg.Id == g_EventTSParty:
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_PARTY, 0 )

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_PARTY, 0 )

    elif Msg.Id == g_EventTSClickSideIcon:
        pData = SNtlEventTSClickSideIcon(Msg.pData)

        pQuestInfo = GetQuestInfoList(eEVENT_GEN_TYPE_CLICK_SIDEICON, pData.bySideIconType)

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest(sQuestInfo, eEVENT_GEN_TYPE_CLICK_SIDEICON, pData.bySideIconType)
    elif Msg.Id == g_EventTSLevelCheck:
        pQuestInfo = GetQuestInfoList(eEVENT_GEN_TYPE_LEVELCHECK, 0)

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest(sQuestInfo, eEVENT_GEN_TYPE_LEVELCHECK, 0)
    elif Msg.Id == g_EventTSQuest:
        pQuestInfo = GetQuestInfoList(eEVENT_GEN_TYPE_QUEST, 0)

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest(sQuestInfo, eEVENT_GEN_TYPE_QUEST, 0)
    elif Msg.Id == g_EventTSDialogOpen:
        pData = SNtlEventTSDialogOpen(Msg.pData)

        # the dialog open type is passed as the owner id, quests only progress for their own type
        pQuestInfo = GetQuestInfoList(eEVENT_GEN_TYPE_DIALOGOPEN, pData.byDialogOpenType)

        if not pQuestInfo.QuestInfoList.empty():
            sQuestInfo = pQuestInfo.QuestInfoList[0]
            UT_EventDoQuest(sQuestInfo, eEVENT_GEN_TYPE_DIALOGOPEN, pData.byDialogOpenType)

def Update(self) -> None:
    CDboTSQAgency.Update()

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

def IsSameKeyTSKeyWithQMKey(self, sKey, QMKey) -> "bool":
    return (sKey.tID == QMKey.tId ? True : False)

def GetTIDFromQuestMarkKey(self, Key) -> "NTL_TS_T_ID":
    return Key.tId

def MakeQuestMarkKey(self, byQProgType, tId, tcId, byType=0xff*/, uiUserData1=0xffffffff*/, uiUserData2=0xffffffff*/) -> "QM_KEY":
    QMKey: "QM_KEY" = None

    QMKey.byQProgType = byQProgType
    QMKey.tId = tId
    QMKey.tcId = tcId
    QMKey.byType = byType
    QMKey.uiUserData1 = uiUserData1
    QMKey.uiUserData2 = uiUserData2

    return QMKey

def SplitQuestMarkKey(self, Key, byQProgType, tId, tcId, byType, uiUserData1, uiUserData2) -> None:
    byQProgType = Key.byQProgType
    tId = Key.tId
    tcId = Key.tcId
    byType = Key.byType
    uiUserData1 = Key.uiUserData1
    uiUserData2 = Key.uiUserData2

def GetQuestText(self, tID) -> "wchar_t":
    strQuestTitle: "str" = None

    strQuestTitle.clear()

    pTrig = (m_pParent).FindQuestFromTS( tID )

    if pTrig:
        uiQTextTblIdx = pTrig.GetTitle()
        pQuestText = sQUEST_TEXT_DATA_TBLDAT( API_GetTableContainer().GetQuestTextDataTable().FindData( uiQTextTblIdx ) )
        if pQuestText:
            strQuestTitle = gui.GetHtmlFromMemoryString( pQuestText.wstrText.c_str(), pQuestText.wstrText.size() )

    return strQuestTitle.c_str()

def MakeTriggerController(self, pTrig) -> "CDboTSTCtrl":
    # Quest controller 를 생성한다
    pCtrlObj = GetParent().GetControlFactory().CreateObj( "CDboTSCQCtrl" )
    if not pCtrlObj.IsDerivedClass( "CDboTSCQCtrl" ):
        CNtlTSLog.Log( "Can not do type cast from CNtlTSControlObject to CDboTSCQCtrl. Info[%s]. [%s]", pCtrlObj.GetClassName(), TS_CODE_TRACE() )
        m_pParent.GetControlFactory().DeleteObj( pCtrlObj )
        return 0

    # TS trigger 와 Quest trigger를 연결 및 저장한다
    (pCtrlObj).SetTrigger( pTrig )
    (pCtrlObj).SetParent( self )

    (pCtrlObj).Build()

    return pCtrlObj

def FindColTrigObj(self, hHandle) -> "CDboTSCQAgency.sCOL_TRIG_OBJ_INFO":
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

def GetStarterOrRewardEventInfo(self, tID, uiEventType, uiEventID, bIsEventStarter) -> None:
    bIsEventStarter = True
    uiEventType = eEVENT_GEN_TYPE_INVALID
    uiEventID = 0xffffffff

    pQCtrl = FindProgressTrigger( tID )

    if 0 == pQCtrl:
        return

    pCurCont = pQCtrl.GetCurTSP()

    if None == pCurCont:
        return

    match pCurCont.GetEntityType():
        case DBO_CONT_TYPE_ID_CONT_GCOND:
            if (pCurCont).IsRewardMark():
                pEvtEntity = pCurCont.GetEventEntity()

                if pEvtEntity:
                    if pEvtEntity.GetEntityType() == DBO_EVENT_TYPE_ID_CLICK_NPC:
                        bIsEventStarter = False
                        uiEventType = eEVENT_GEN_TYPE_CLICK_NPC
                        uiEventID = (pEvtEntity).GetNPCIdx()

                return
        break

        case DBO_CONT_TYPE_ID_CONT_REWARD:
            pEvtEntity = pCurCont.GetEventEntity()

            if pEvtEntity:
                if pEvtEntity.GetEntityType() == DBO_EVENT_TYPE_ID_CLICK_NPC:
                    bIsEventStarter = False
                    uiEventType = eEVENT_GEN_TYPE_CLICK_NPC
                    uiEventID = (pEvtEntity).GetNPCIdx()

            return
        break

    pStartCont = pQCtrl.GetTrigger().GetGroup( NTL_TS_MAIN_GROUP_ID ).GetChildCont( START_CONTAINER_ID )

    if pStartCont and pStartCont.GetEntityType() == DBO_CONT_TYPE_ID_CONT_START:
        pEvtEntity = pStartCont.GetEventEntity()

        if pEvtEntity and pEvtEntity.GetEntityType() == DBO_EVENT_TYPE_ID_CLICK_NPC:
            bIsEventStarter = True
            uiEventType = eEVENT_GEN_TYPE_CLICK_NPC
            uiEventID = (pEvtEntity).GetNPCIdx()

def UG_Quest_Share(self, tId) -> None:
    # 서버에게 퀘스트 공유 메시지를 전송한다
    API_GetSLPacketGenerator().SendQuestShare( tId )

    # MSG 출력
    pQuestText = GetQuestText( tId )
    CNtlSLEventGenerator.FormatSysMsg( INVALID_SERIAL_ID, "DST_QUEST_SHARE_TRY", False, pQuestText )

def GU_Quest_Share_Nfy(self, wResultCode, hActor, tId) -> None:
    if RESULT_SUCCESS == wResultCode:
        # 1. Check that the quest is already in progress.
        if FindProgressTrigger( tId ):
            # MSG 출력
            pQuestText = GetQuestText( tId )
            CNtlSLEventGenerator.FormatSysMsg( INVALID_SERIAL_ID, "DST_QUEST_SHARE_ALREADY_PROGRESS", False, pQuestText )
            return

        # 2. If it does not exist in the quest list, check.
        pTrig = (m_pParent).FindQuestFromTS( tId )
        if 0 == pTrig:
            return

        # 3. Check that the quest has not progressed as it was not a recurring quest.
        if not pTrig.IsRepeatQuest() and GetCompletedQInfo().HasBeenClearQuest( tId ):
            # MSG 출력
            pQuestText = GetQuestText( tId )
            CNtlSLEventGenerator.FormatSysMsg( INVALID_SERIAL_ID, "DST_QUEST_SHARE_HAS_BEEN", False, pQuestText )
            return

        # 4. If you can not share according to the progress of other quests, check.
        it = m_defCurTList.begin()
        while True:  # was: for(; it != m_defCurTList.end(); ++it)  TODO(snake): figure out what this loop does
            pCtrl = it.second
            pCont = pCtrl.GetCurTSP()

            if pCtrl and pCont:
                # Failed or error status quests are in a pending state
                # Does not affect quest sharing
                if pCtrl.IsFailed() or pCtrl.IsError():
                    continue

                # 서버와 통신 중이면 퀘스트 공유 불가
                # ( 퀘스트 진행을 위해 서버와 통신중인 경우 )
                if pCtrl.IsCSComunication():
                    # MSG 출력
                    pQuestText = GetQuestText( it.first )
                    CNtlSLEventGenerator.FormatSysMsg( INVALID_SERIAL_ID, "DST_QUEST_SHARE_OTHER_QUEST_PROGRESS", False, pQuestText )
                    return

                # 클라이언트와 통신 중이면 퀘스트 공유 불가
                # ( 클라이언트에서 퀘스트 관련 UI ( NPC 대화창 제외 )를 출력 중인 경우 )
                if pCtrl.IsClientWait():
                    # MSG 출력
                    pQuestText = GetQuestText( it.first )
                    CNtlSLEventGenerator.FormatSysMsg( INVALID_SERIAL_ID, "DST_QUEST_SHARE_OTHER_QUEST_PROGRESS", False, pQuestText )
                    return

                # 서버와 통신후 대기중이면 퀘스트 공유 불가
                # ( NPC 대화창 출력 중인 경우 )
                if pCtrl.IsSvrComAfterClientWait():
                    # MSG 출력
                    pQuestText = GetQuestText( it.first )
                    CNtlSLEventGenerator.FormatSysMsg( INVALID_SERIAL_ID, "DST_QUEST_SHARE_OTHER_QUEST_PROGRESS", False, pQuestText )
                    return

                # Quest can not be shared if it is not a condition container, a compensation container, a branch container, or a termination container.
                if pCont.GetEntityType() != DBO_CONT_TYPE_ID_CONT_GCOND and pCont.GetEntityType() != DBO_CONT_TYPE_ID_CONT_REWARD and pCont.GetEntityType() != DBO_CONT_TYPE_ID_CONT_SWITCH and pCont.GetEntityType() != DBO_CONT_TYPE_ID_CONT_END:
                    # MSG 출력
                    pQuestText = GetQuestText( it.first )
                    CNtlSLEventGenerator.FormatSysMsg( INVALID_SERIAL_ID, "DST_QUEST_SHARE_OTHER_QUEST_PROGRESS", False, pQuestText )
                    return

        # 5. Check if the number of progressable quests is exceeded.
        nGeneralQuestCnt = 0, nSpecialQuestCnt = 0
        for it in range(m_defCurTList.begin(), m_defCurTList.end()):
            tCurId = it.first

            if eQUEST_ID_RANGE_GENERAL_QUEST_MIN <= tCurId and tCurId < eQUEST_ID_RANGE_GENERAL_QUEST_MAX:
                nGeneralQuestCnt += 1
            elif eQUEST_ID_RANGE_SPECIAL_QUEST_MIN <= tCurId and tCurId < eQUEST_ID_RANGE_SPECIAL_QUEST_MAX:
                nSpecialQuestCnt += 1
            else:
                CNtlTSLog.Log( "Wrong quest id. Info[%d]. [%s]", tCurId, TS_CODE_TRACE() )

        if eQUEST_ID_RANGE_GENERAL_QUEST_MIN <= tId and tId < eQUEST_ID_RANGE_GENERAL_QUEST_MAX:
            if nGeneralQuestCnt >= eMAX_CAN_PROGRESS_GENERAL_QUEST_NUM:
                # MSG 출력
                CNtlSLEventGenerator.SysMsg( INVALID_SERIAL_ID, "DST_QUEST_SHARE_MAX_OVERFLOW", False )
                return
        elif eQUEST_ID_RANGE_SPECIAL_QUEST_MIN <= tId and tId < eQUEST_ID_RANGE_SPECIAL_QUEST_MAX:
            if nSpecialQuestCnt >= eMAX_CAN_PROGRESS_SPECIAL_QUEST_NUM:
                # MSG 출력
                CNtlSLEventGenerator.SysMsg( INVALID_SERIAL_ID, "DST_QUEST_SHARE_MAX_OVERFLOW", False )
                return
        else:
            return

        # 6.Check if the quest condition is met.

        pQCtrl = MakeTriggerController( pTrig )
        pQCtrl.SetQuestShareMode( True )

        sRunParam: "sCQRUN_PARAM" = None
        sRunParam.SetControl( pQCtrl )
        sRunParam.SetAgency( self )
        sRunParam.SetQuestShare( True )
        sRunParam.SetQuestShareOutMsg( True )

        tsResult = pTrig.RunTarget( NTL_TS_MAIN_GROUP_ID, START_CONTAINER_ID, m_pRecv, sRunParam )

        if NTL_TSRESULT_TYPE_SUCCESS == tsResult:
            m_defCurTList[pTrig.GetID()] = pQCtrl
            pQCtrl.Update()
        else:
            GetParent().GetControlFactory().DeleteObj( (CNtlTSControlObject*&)pQCtrl )
    else:
        CNtlSLEventGenerator.SysMsg( INVALID_SERIAL_ID, Logic_GetResultCodeString(wResultCode, "").c_str() )

def GU_Avatar_TS_Completed_Info(self, sInfo) -> None:
    OUT_QMSG_0( "[Quest] 퀘스트 완료 정보 처리중..." )

    LoadCompletedQInfo( sInfo )

def GU_Avatar_TS_Progress_Info(self, sInfo) -> None:
    OUT_QMSG_0( "[Quest] 퀘스트 진행 정보 처리중..." )

    match sInfo.byVer:
        case 0:
            LoadQuestProgressInfo_V0( (m_pParent).FindQuestFromTS( sInfo.tId ), sInfo )
        break
        case _:
            CNtlTSLog.Log( "The progress quest info version mismatch. Info[%d]. [%s]", sInfo.byVer, TS_CODE_TRACE() )
        break

def UG_Avatar_TS_Confirm_Step(self, tId, tcCurId, tcNextId, uiParam, byEventType, uiEventData) -> None:
    OUT_QMSG_9( "[Quest] User -> GameServer : Confirm 처리중 [%d,%d,%d,%d,%d,%d,%d,%d,%d]", tId, tcCurId, tcNextId, uiParam[1], uiParam[2], uiParam[3], uiParam[4], byEventType, uiEventData )

    # 서버에게 메시지를 보낸다
    API_GetSLPacketGenerator().SendTSConfirmStepReq( TS_TYPE_QUEST_CS, tId, tcCurId, tcNextId, uiParam, byEventType, uiEventData )

def GU_Avatar_TS_Confirm_Step(self, wResultCode, tId, tcCurId, tcNextId) -> None:
    OUT_QMSG_3( "[Quest] GameServer -> User : Confirm 처리중 [%d,%d,%d]", tId, tcCurId, tcNextId )

    if RESULT_SUCCESS != wResultCode:
        CNtlSLEventGenerator.SysMsg( INVALID_SERIAL_ID, Logic_GetResultCodeString(wResultCode, "").c_str())

    pQCtrl = FindProgressTrigger( tId )

    if pQCtrl:
        pQCtrl.GU_Avatar_TS_Confirm_Step( wResultCode, tcCurId, tcNextId )

def UG_Avatar_TS_GiveUp_Quest(self, tId) -> None:
    OUT_QMSG_1( "[Quest] User -> GameServer : Give up 처리중 [%d]", tId )

    # 서버에게 퀘스트 포기 메시지를 전송한다
    API_GetSLPacketGenerator().SendQuestGiveUpReq( tId )

def GU_Avatar_TS_GiveUp_Quest(self, wResultCode, tId) -> None:
    OUT_QMSG_2( "[Quest] GameServer -> User : Give up 처리중 [%d, %d]", wResultCode, tId )

    if RESULT_SUCCESS != wResultCode:
        CNtlSLEventGenerator.SysMsg( INVALID_SERIAL_ID, Logic_GetResultCodeString(wResultCode, "").c_str())

    pQCtrl = FindProgressTrigger( tId )

    if pQCtrl:
        pQCtrl.GU_Avatar_TS_GiveUp_Quest( wResultCode )

def GU_Avatar_TS_SToC_Event_Start_NFY(self, tId, tcId, taId) -> None:
    OUT_QMSG_3( "[Quest] GameServer -> User : Server event start message 처리중 [%d, %d, %d]", tId, tcId, taId )

    pQCtrl = FindProgressTrigger( tId )
    if pQCtrl:
        pQCtrl.GU_Avatar_TS_SToC_Event_Start_NFY( tcId, taId )

def GU_Avatar_TS_SToC_Event_End_NFY(self, tId, tcId, taId) -> None:
    OUT_QMSG_3( "[Quest] GameServer -> User : Server event end message 처리중 [%d, %d, %d]", tId, tcId, taId )

    pQCtrl = FindProgressTrigger( tId )
    if pQCtrl:
        pQCtrl.GU_Avatar_TS_SToC_Event_End_NFY( tcId, taId )

def GU_Avatar_TS_SToC_Event_Update_NFY(self, tId, tcId, taId, bySvrEvtType, bySlot, uEvtData) -> None:
    OUT_QMSG_4( "[Quest] GameServer -> User : Server event update message 처리중 [%d, %d, %d, %d]", tId, tcId, taId, bySvrEvtType )

    pQCtrl = FindProgressTrigger( tId )
    if pQCtrl:
        pQCtrl.GU_Avatar_TS_SToC_Event_Update_NFY( tcId, taId, bySvrEvtType, bySlot, uEvtData )

def GU_TS_Update_State(self, tId, byType, wTSState, uiParam) -> None:
    OUT_QMSG_4( "[Quest] GameServer -> User : Update TS state message 처리중 [%d, %d, %d, %d]", tId, byType, wTSState, uiParam )

    pQCtrl = FindProgressTrigger( tId )

    if pQCtrl:
        pQCtrl.GU_TS_Update_State( byType, wTSState, uiParam )

def UG_TS_Update_State(self, tId, byType, wTSState, uiParam) -> None:
    OUT_QMSG_4( "[Quest] User -> GameServer : Update TS state message 처리중 [%d, %d, %d, %d]", tId, byType, wTSState, uiParam )

    # 서버에게 상태 업데이트 메시지를 전송한다
    API_GetSLPacketGenerator().SendTSUpdateState( tId, TS_TYPE_QUEST_CS, byType, wTSState, uiParam )

def GU_TS_Update_Event_Nfy(self, eID) -> None:
    OUT_QMSG_1( "[Quest] GameServer -> User : Update TS Event 처리중 [%d]", eID )

    # 해당 이벤트 아이디로 퀘스트가 시작하는 경우에 한해서는 바로 처리한다
    if True:  # scoped block (python does not have those, so here is an if)
        pQuestInfo = GetQuestInfoList( eEVENT_GEN_TYPE_RCV_SVR_EVT, eID )

        if not pQuestInfo.QuestInfoList.empty():
            it = pQuestInfo.QuestInfoList.begin()
            while True:  # was: for(; it != pQuestInfo->QuestInfoList.end(); ++it)  TODO(snake): figure out what this loop does
                sQuestInfo = *it

                if eQUEST_PROGRESS_TYPE_NEW == sQuestInfo.eProgType:
                    UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_RCV_SVR_EVT, eID )

    # 현재 진행중인 퀘스트에 한해서는 이벤트 등록후 해당 이벤트가 준비된 상황에서 동작시킨다
    if True:  # scoped block (python does not have those, so here is an if)
        it = m_defCurTList.begin()
        while True:  # was: for(; it != m_defCurTList.end(); ++it)  TODO(snake): figure out what this loop does
            pQCtrl = it.second

            pQCtrl.AttachSvrEventID( eID )

def GU_TS_Excute_Trigger(self, tID) -> None:
    #////////////////////////////////////////////////////////////////////////
    # Execute unconditionally because the server already checks the condition
    #////////////////////////////////////////////////////////////////////////

    pTrig = (m_pParent).FindQuestFromTS( tID )
    if 0 == pTrig:
        return

    pQCtrl = MakeTriggerController( pTrig )
    if 0 == pQCtrl:
        return

    m_defCurTList[pTrig.GetID()] = pQCtrl

def GU_TS_RemoveTMQQuest(self, tMin, tMax) -> None:
    OUT_QMSG_0( "[Quest] GameServer -> User : Remove TMQ Quest 처리중" )

    # 현재 진행 중인 퀘스트 제거
    it = m_defCurTList.begin()
    while True:  # was: for(; it != m_defCurTList.end();)  TODO(snake): figure out what this loop does
        tId = it.first
        pCtrl = it.second

        if tMin <= tId and tId < tMax:
            it = m_defCurTList.erase( it )

            # 퀘스트 제거
            GetParent().GetControlFactory().DeleteObj( (CNtlTSControlObject*&)pCtrl )

            # 클라이언트에게 해당 퀘스트가 지워져야 함을 알림
            CNtlSLEventGenerator.RemovingTMQQuest_Nfy( tId )
        else:
            it += 1

    # 완료된 퀘스트 제거
    GetCompletedQInfo().InitQuest( tMin, tMax )

def GU_Qeust_Force_Completion(self, tID) -> None:
    GetCompletedQInfo().SetClearQuest( tID, True )

#////////////////////////////////////////////////////////////////////////
#
#	호출되는 시점.
#
#	1. 퀘스트 등록 액션이 실행되는 시점에 호출된다.
#	2. DB로 부터 퀘스트 정보를 로딩하는 시점에 호출된다.
#
#////////////////////////////////////////////////////////////////////////
def TU_RegQuestInfoNfy(self, tId, tcId, taId, bNewRegister, bQuestShare, uiQAreaName, uiQState, uiQTitle, uiQGoal, eQSortType) -> None:
    OUT_QMSG_3( "[Quest] Trigger -> User : Regist quest info nfy message 처리중 [%d, %d, %d]", tId, tcId, taId )

    key: "sTS_KEY" = None
    key.byTSType = TS_TYPE_QUEST_CS
    key.tID = tId
    key.tgID = NTL_TS_MAIN_GROUP_ID
    key.tcID = tcId
    key.taID = taId

    CNtlSLEventGenerator.RegQuest_Nfy( key, bNewRegister, bQuestShare, uiQAreaName, uiQState, uiQTitle, uiQGoal, eQSortType )

#////////////////////////////////////////////////////////////////////////
#
#	호출되는 시점.
#
#	1. 퀘스트가 제거 되는 시점에서 호출된다.
#
#////////////////////////////////////////////////////////////////////////
def TU_UnregQuestInfoNfy(self, tId) -> None:
    OUT_QMSG_1( "[Quest] Trigger -> User : Unregist quest info nfy message 처리중 [%d]", tId )

    key: "sTS_KEY" = None
    key.byTSType = TS_TYPE_QUEST_CS
    key.tID = tId
    key.tgID = NTL_TS_TG_ID_INVALID
    key.tcID = NTL_TS_TC_ID_INVALID
    key.taID = NTL_TS_TA_ID_INVALID

    CNtlSLEventGenerator.UnregQuest_Nfy( key )

#////////////////////////////////////////////////////////////////////////
#
#	When it is called.
#
#	1. g_EventShowQuestWindow Called when an event occurs.
#
#////////////////////////////////////////////////////////////////////////
def TU_ShowQuestWindowNfy(self, tId) -> None:
    OUT_QMSG_1( "[Quest] Trigger -> User : Show quest window nfy message 처리중 [%d]", tId )

    pQCtrl = FindProgressTrigger( tId )
    if 0 == pQCtrl:
        return

    key: "sTS_KEY" = None
    key.byTSType = TS_TYPE_QUEST_CS
    key.tID = tId
    key.tgID = NTL_TS_TG_ID_INVALID
    key.tcID = NTL_TS_TC_ID_INVALID
    key.taID = NTL_TS_TA_ID_INVALID

    RwUInt32 uiEventType, uiEventID
    bIsEventStarter: "RwBool" = None

    GetStarterOrRewardEventInfo( tId, uiEventType, uiEventID, bIsEventStarter )

    CNtlSLEventGenerator.ShowQuestWindow_Nfy( key, pQCtrl.GetArea(), pQCtrl.GetTitle(), pQCtrl.GetSort(), pQCtrl.GetGrade(), pQCtrl.GetGradeType(), pQCtrl.GetGoal(), pQCtrl.GetContents(), pQCtrl.GetDefRwd(), pQCtrl.GetSelRwd(), pQCtrl.GetRewardExp(), pQCtrl.GetRewardZeny(), pQCtrl.GetServerEvtDataType(), pQCtrl.GetServerEvtData(), pQCtrl.GetLimitTime(), uiEventType, uiEventID, bIsEventStarter)

#////////////////////////////////////////////////////////////////////////
#
#	호출되는 시점.
#
#	1. g_EventShowIndicator 이벤트가 발생했을 경우 호출된다.
#
#////////////////////////////////////////////////////////////////////////
def TU_ShowQuestIndicatorNfy(self, tId, bAuto) -> None:
    OUT_QMSG_1( "[Quest] Trigger -> User : Show quest indicator nfy message 처리중 [%d]", tId )

    pQCtrl = FindProgressTrigger( tId )
    if 0 == pQCtrl:
        return

    key: "sTS_KEY" = None
    key.byTSType = TS_TYPE_QUEST_CS
    key.tID = tId
    key.tgID = NTL_TS_TG_ID_INVALID
    key.tcID = NTL_TS_TC_ID_INVALID
    key.taID = NTL_TS_TA_ID_INVALID

    CNtlSLEventGenerator.ShowIndicator_Nfy( key, pQCtrl.GetCurState(), pQCtrl.GetTitle(), pQCtrl.GetGoal(), pQCtrl.GetServerEvtDataType(), pQCtrl.GetServerEvtData(), pQCtrl.GetLimitTime(), bAuto, pQCtrl.GetTargetPosition(), pQCtrl.GetTargetWorldID(), pQCtrl.GetNpcTblidx(), pQCtrl.GetGradeType())

#////////////////////////////////////////////////////////////////////////
#
#	호출되는 시점.
#
#	1. Failed or Error 상태로 전이 될 때 호출된다.
#	2. DB로 부터 퀘스트 정보를 로딩하는 시점에 호출된다.
#
#////////////////////////////////////////////////////////////////////////
def TU_UpdateQuestStateNfy(self, tId, bOutStateMsg, uiUpdatedQState, uiQState, uiQuestTitle, eEvtInfoType, uEvtInfoData) -> None:
    OUT_QMSG_3( "[Quest] Trigger -> User : Update quest state nfy message 처리중 [%d, %d, %d]", tId, uiUpdatedQState, uiQState )
    pQCtrl = FindProgressTrigger(tId)

    key: "sTS_KEY" = None
    key.byTSType = TS_TYPE_QUEST_CS
    key.tID = tId
    key.tgID = NTL_TS_TG_ID_INVALID
    key.tcID = NTL_TS_TC_ID_INVALID
    key.taID = NTL_TS_TA_ID_INVALID

    indicatorTargetPos = [ 0.0, 0.0, 0.0 ]
    indicatorTargetWorldID = 0xffffffff
    indicatorNpcTblidx = 0xffffffff
    RwUInt32 uiEventType, uiEventID
    bIsEventStarter: "RwBool" = None

    GetStarterOrRewardEventInfo( tId, uiEventType, uiEventID, bIsEventStarter )

    if (uiUpdatedQState & eTS_PROG_STATE_CLEARED) or (uiQState & eTS_PROG_STATE_CLEARED):

        activeWorldID = Logic_GetActiveWorldId()
        npcPos = GetTSCMain().FindNPCPosition(activeWorldID, uiEventID)

        if npcPos:
            indicatorTargetPos.x = npcPos.x
            indicatorTargetPos.y = npcPos.y
            indicatorTargetPos.z = npcPos.z
            if pQCtrl:
                pQCtrl.SetTargetPosition(indicatorTargetPos)
            indicatorTargetWorldID = activeWorldID

        indicatorNpcTblidx = uiEventID
        if pQCtrl:
            pQCtrl.SetNpcTblidx(indicatorNpcTblidx)
            pQCtrl.SetTargetWorldID(indicatorTargetWorldID)
    elif pQCtrl:
        indicatorTargetPos = pQCtrl.GetTargetPosition()
        indicatorTargetWorldID = pQCtrl.GetTargetWorldID()
        indicatorNpcTblidx = pQCtrl.GetNpcTblidx()

    CNtlSLEventGenerator.UpdateQuestState_Nfy(key, bOutStateMsg, uiUpdatedQState, uiQState, uiQuestTitle, eEvtInfoType, uEvtInfoData, uiEventType, uiEventID, bIsEventStarter, indicatorTargetPos, indicatorTargetWorldID, indicatorNpcTblidx)

#////////////////////////////////////////////////////////////////////////
#
#	호출되는 시점.
#
#	1. 시간 제한 퀘스트의 경우 시간의 흐름에 따라서 주기적으로 호출된다.
#	2. DB로 부터 퀘스트 정보를 로딩하는 시점에 호출된다.
#	3. 서버로 부터 서버 이벤트 정보를 수신 할 때마다 호출된다.
#	4. 서버 이벤트가 종료될 때 호출된다.
#
#////////////////////////////////////////////////////////////////////////
def TU_UpdateQuestProgressInfoNfy(self, tId, eEvtInfoType, uEvtInfoData, uiTimeLimit) -> None:
    OUT_QMSG_3( "[Quest] Trigger -> User : Update quest progress info nfy message 처리중 [%d, %d, %d]", tId, eEvtInfoType, uiTimeLimit )

    key: "sTS_KEY" = None
    key.byTSType = TS_TYPE_QUEST_CS
    key.tID = tId
    key.tgID = NTL_TS_TG_ID_INVALID
    key.tcID = NTL_TS_TC_ID_INVALID
    key.taID = NTL_TS_TA_ID_INVALID

    CNtlSLEventGenerator.UpdateQuestProgressInfo_Nfy( key, eEvtInfoType, uEvtInfoData, uiTimeLimit )

def TU_AcceptProposal(self, tId, tgId, tcId) -> None:
    OUT_QMSG_3( "[Quest] Trigger -> User : Accept proposal quest nfy message 처리중 [%d, %d, %d]", tId, tgId, tcId )

    key: "sTS_KEY" = None
    key.byTSType = TS_TYPE_QUEST_CS
    key.tID = tId
    key.tgID = tgId
    key.tcID = tcId
    key.taID = NTL_TS_TA_ID_INVALID

    CNtlSLEventGenerator.QuestAcceptProposal_Nfy( key )

def TU_AcceptReward(self, tId, tgId, tcId, uiQTitle, bOutStateMsg) -> None:
    OUT_QMSG_3( "[Quest] Trigger -> User : Accept reward nfy message 처리중 [%d, %d, %d]", tId, tgId, tcId )

    key: "sTS_KEY" = None
    key.byTSType = TS_TYPE_QUEST_CS
    key.tID = tId
    key.tgID = tgId
    key.tcID = tcId
    key.taID = NTL_TS_TA_ID_INVALID

    CNtlSLEventGenerator.QuestAcceptReward_Nfy( key, uiQTitle, bOutStateMsg )

def TU_AcceptGiveUp(self, tId, tgId, uiQTitle) -> None:
    OUT_QMSG_2( "[Quest] Trigger -> User : Accept give up nfy message 처리중 [%d, %d]", tId, tgId )

    key: "sTS_KEY" = None
    key.byTSType = TS_TYPE_QUEST_CS
    key.tID = tId
    key.tgID = tgId
    key.tcID = NTL_TS_TC_ID_INVALID
    key.taID = NTL_TS_TA_ID_INVALID

    CNtlSLEventGenerator.QuestAcceptGiveUp_Nfy( key, uiQTitle )

def UT_GiveUpQuest(self, tId) -> None:
    pQCtrl = FindProgressTrigger( tId )
    if 0 == pQCtrl:
        return

    pQCtrl.UT_GiveUpQuest()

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
                UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_COL_REGION, 0, sColRgnData )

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
                UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_COL_REGION, 0, sColRgnData )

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
                UT_EventDoQuest( sQuestInfo, eEVENT_GEN_TYPE_COL_REGION, 0, sColRgnData )

            m_sAvatarCurPos.uiWorldIx = uiWorldIdx
            m_sAvatarCurPos.fPosX = fPosX
            m_sAvatarCurPos.fPosZ = fPosZ

def TU_FinishQuest(self, byTSType, tID) -> None:
    CNtlSLEventGenerator.TSFinished( byTSType, tID )

def UT_EventDoQuest(self, sQuestInfo, eEvtGenType, uiOwnerId, pParameter=None*/, bTransCameraCtrlRight=False*/) -> None:
    OUT_QMSG_3( "[Quest] User -> Trigger : Do quest message 처리중 [%d, %d, %d]", sQuestInfo.sKey.tID, eEvtGenType, uiOwnerId )

    if sQuestInfo.bVisitOP:
        pQCtrl = FindProgressTrigger( sQuestInfo.sKey.tID )

        if pQCtrl:
            match eEvtGenType:
                case eEVENT_GEN_TYPE_CLICK_NPC:
                    # Visit의 경우는 카메라를 반드시 빼줘야 한다
                    pQCtrl.RegNPCCameraStopEvt()
                    pQCtrl.UnregNPCCameraStopEvt()

                    API_GetSLPacketGenerator().SendQuestObjectVisitReq( sQuestInfo.sKey.tID, Logic_GetActiveWorldId(), OBJTYPE_NPC, uiOwnerId )
                return

                case eEVENT_GEN_TYPE_CLICK_OBJECT:
                    # Visit의 경우는 카메라를 반드시 빼줘야 한다
                    pQCtrl.RegNPCCameraStopEvt()
                    pQCtrl.UnregNPCCameraStopEvt()

                    API_GetSLPacketGenerator().SendQuestObjectVisitReq( sQuestInfo.sKey.tID, Logic_GetActiveWorldId(), OBJTYPE_TOBJECT, uiOwnerId )
                return

        CNtlTSLog.Log( "Not execute the visit server event. Info[%d,%d,%d]. [%s]", sQuestInfo.sKey.tID, eEvtGenType, uiOwnerId, TS_CODE_TRACE() )

        return

    if eQUEST_PROGRESS_TYPE_NEW == sQuestInfo.eProgType:
        tID: "NTL_TS_T_ID" = None

        # 일반 퀘스트와 특별한 퀘스트( TMQ, Tutorial... )의 개수를 센다
        nGeneralQuestCnt = 0, nSpecialQuestCnt = 0
        itCurQuest = m_defCurTList.begin()
        while True:  # was: for(; itCurQuest != m_defCurTList.end(); ++itCurQuest)  TODO(snake): figure out what this loop does
            tID = itCurQuest.first

            if eQUEST_ID_RANGE_GENERAL_QUEST_MIN <= tID and tID < eQUEST_ID_RANGE_GENERAL_QUEST_MAX:
                nGeneralQuestCnt += 1
            elif eQUEST_ID_RANGE_SPECIAL_QUEST_MIN <= tID and tID < eQUEST_ID_RANGE_SPECIAL_QUEST_MAX:
                nSpecialQuestCnt += 1
            else:
                CNtlTSLog.Log( "Wrong quest id. Info[%d]. [%s]", tID, TS_CODE_TRACE() )

        tID = sQuestInfo.sKey.tID

        # 받을 수 있는 퀘스트 최대치를 넘은 경우는 공유 받을 수 없다
        if eQUEST_ID_RANGE_GENERAL_QUEST_MIN <= tID and tID < eQUEST_ID_RANGE_GENERAL_QUEST_MAX:
            if nGeneralQuestCnt >= eMAX_CAN_PROGRESS_GENERAL_QUEST_NUM:
                CNtlSLEventGenerator.SysMsg( INVALID_SERIAL_ID, "GAME_TS_WARNING_OVERFLOW_MAX_TS_NUM" )

                # Camera의 제어권이 넘어온 경우만 카메라를 빼준다
                if bTransCameraCtrlRight:
                    Logic_CancelNpcFacing()

                return
        elif eQUEST_ID_RANGE_SPECIAL_QUEST_MIN <= tID and tID < eQUEST_ID_RANGE_SPECIAL_QUEST_MAX:
            if nSpecialQuestCnt >= eMAX_CAN_PROGRESS_SPECIAL_QUEST_NUM:
                CNtlSLEventGenerator.SysMsg( INVALID_SERIAL_ID, "GAME_TS_WARNING_OVERFLOW_MAX_TS_NUM" )

                # Camera의 제어권이 넘어온 경우만 카메라를 빼준다
                if bTransCameraCtrlRight:
                    Logic_CancelNpcFacing()

                return

        # 진행 중에 있는 퀘스트는 새로이 진행할 수 없다
        pProgress = FindProgressTrigger( sQuestInfo.sKey.tID )
        if pProgress:
            # Camera의 제어권이 넘어온 경우만 카메라를 빼준다
            if bTransCameraCtrlRight:
                Logic_CancelNpcFacing()

            return

        pTrig = (m_pParent).FindQuestFromTS( sQuestInfo.sKey.tID )
        if 0 == pTrig:
            # Camera의 제어권이 넘어온 경우만 카메라를 빼준다
            if bTransCameraCtrlRight:
                Logic_CancelNpcFacing()

            return

        pQCtrl = MakeTriggerController( pTrig )

        sRunParam: "sCQRUN_PARAM" = None
        sRunParam.SetControl( pQCtrl )
        sRunParam.SetAgency( self )

        # Main group의 start container(시작 컨테이너)를 만족하면 퀘스트 진행

        pQCtrl.SetEventGenType( eEvtGenType )
        pQCtrl.SetEventGenId( uiOwnerId )
        if eEVENT_GEN_TYPE_SKILL_USE == eEvtGenType:
            pQCtrl.SetEventGenSkillUseInfo( pParameter )
        elif eEVENT_GEN_TYPE_ITEM_USE == eEvtGenType:
            pQCtrl.SetEventGenItemTargetInfo( pParameter )
        elif eEVENT_GEN_TYPE_SCOUT_USE == eEvtGenType:
            pQCtrl.SetEventGenScouterUseTargetInfo( pParameter )
        elif eEVENT_GEN_TYPE_COL_REGION == eEvtGenType:
            pQCtrl.SetEventGenColRgnInfo( pParameter )
        elif eEVENT_GEN_TYPE_RB == eEvtGenType:
            pQCtrl.SetEventGenRBData( pParameter )

        tsResult = pTrig.RunTarget( NTL_TS_MAIN_GROUP_ID, START_CONTAINER_ID, m_pRecv, sRunParam )

        pQCtrl.ClearAllEventGenInfo()

        if NTL_TSRESULT_TYPE_SUCCESS == tsResult:
            m_defCurTList[pTrig.GetID()] = pQCtrl

            pQCtrl.SetTransCameraCtrlRight( bTransCameraCtrlRight )

            if eEVENT_GEN_TYPE_CLICK_NPC == eEvtGenType:
                pQCtrl.UT_ClickNPC( uiOwnerId )
            elif eEVENT_GEN_TYPE_CLICK_OBJECT == eEvtGenType:
                pQCtrl.UT_ClickObject( uiOwnerId )
            elif eEVENT_GEN_TYPE_COL_OBJECT == eEvtGenType:
                pQCtrl.UT_CollisionObject( uiOwnerId )
            elif eEVENT_GEN_TYPE_ITEM_USE == eEvtGenType:
                pQCtrl.UT_ItemUse( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_ITEM_GET == eEvtGenType:
                pQCtrl.UT_ItemGet( uiOwnerId )
            elif eEVENT_GEN_TYPE_ITEM_EQUIP == eEvtGenType:
                pQCtrl.UT_ItemEquip( uiOwnerId )
            elif eEVENT_GEN_TYPE_SCOUT_USE == eEvtGenType:
                pQCtrl.UT_ScoutUse( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_RCV_SVR_EVT == eEvtGenType:
                pQCtrl.UT_RcvSvrEvt( uiOwnerId )
            elif eEVENT_GEN_TYPE_SKILL_USE == eEvtGenType:
                pQCtrl.UT_SkillUse( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_COL_REGION == eEvtGenType:
                pQCtrl.UT_ColRgn( pParameter )
            elif eEVENT_GEN_TYPE_RB == eEvtGenType:
                pQCtrl.UT_RB( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_CLICK_MOB == eEvtGenType:
                pQCtrl.UT_ClickMob( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_BIND_STONE == eEvtGenType:
                pQCtrl.UT_BindStone()
            elif eEVENT_GEN_TYPE_SEARCH_QUEST == eEvtGenType:
                pQCtrl.UT_SearchQuest()
            elif eEVENT_GEN_TYPE_ITEM_UPGRADE == eEvtGenType:
                pQCtrl.UT_ItemUpgrade()
            elif eEVENT_GEN_TYPE_TELEPORT == eEvtGenType:
                pQCtrl.UT_Teleport()
            elif eEVENT_GEN_TYPE_BUDOKAI == eEvtGenType:
                pQCtrl.UT_Budokai()
            elif eEVENT_GEN_TYPE_SLOTMACHINE == eEvtGenType:
                pQCtrl.UT_SlotMachine()
            elif eEVENT_GEN_TYPE_HOIPOIMIX == eEvtGenType:
                pQCtrl.UT_HoipoiMix()
            elif eEVENT_GEN_TYPE_PRIVATESHOP == eEvtGenType:
                pQCtrl.UT_PrivateShop()
            elif eEVENT_GEN_TYPE_FREEBATTLE == eEvtGenType:
                pQCtrl.UT_FreeBattle()
            elif eEVENT_GEN_TYPE_ITEMIDENTITY == eEvtGenType:
                pQCtrl.UT_ItemIdentity()
            elif eEVENT_GEN_TYPE_USEMAIL == eEvtGenType:
                pQCtrl.UT_UseMail()
            elif eEVENT_GEN_TYPE_PARTY == eEvtGenType:
                pQCtrl.UT_Party()

            elif eEVENT_GEN_TYPE_CLICK_SIDEICON == eEvtGenType:
                pQCtrl.UT_ClickSideIcon()
            elif eEVENT_GEN_TYPE_LEVELCHECK == eEvtGenType:
                pQCtrl.UT_LevelCheck()
            elif eEVENT_GEN_TYPE_QUEST == eEvtGenType:
                pQCtrl.UT_Quest()
            elif eEVENT_GEN_TYPE_DIALOGOPEN == eEvtGenType:
                pQCtrl.UT_DialogOpen(uiOwnerId)

            else:
                # Camera의 제어권이 넘어온 경우만 카메라를 빼준다
                if bTransCameraCtrlRight:
                    Logic_CancelNpcFacing()

            pQCtrl = None

        if pQCtrl:
            GetParent().GetControlFactory().DeleteObj( (CNtlTSControlObject*&)pQCtrl )
    else:
        pQCtrl = FindProgressTrigger( sQuestInfo.sKey.tID )

        if pQCtrl.GetCurTSP().GetID() == sQuestInfo.sKey.tcID:
            pQCtrl.SetTransCameraCtrlRight( bTransCameraCtrlRight )

            if eEVENT_GEN_TYPE_CLICK_NPC == eEvtGenType:
                pQCtrl.UT_ClickNPC( uiOwnerId )
            elif eEVENT_GEN_TYPE_CLICK_OBJECT == eEvtGenType:
                pQCtrl.UT_ClickObject( uiOwnerId )
            elif eEVENT_GEN_TYPE_COL_OBJECT == eEvtGenType:
                pQCtrl.UT_CollisionObject( uiOwnerId )
            elif eEVENT_GEN_TYPE_ITEM_USE == eEvtGenType:
                pQCtrl.UT_ItemUse( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_ITEM_GET == eEvtGenType:
                pQCtrl.UT_ItemGet( uiOwnerId )
            elif eEVENT_GEN_TYPE_ITEM_EQUIP == eEvtGenType:
                pQCtrl.UT_ItemEquip( uiOwnerId )
            elif eEVENT_GEN_TYPE_SCOUT_USE == eEvtGenType:
                pQCtrl.UT_ScoutUse( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_RCV_SVR_EVT == eEvtGenType:
                pQCtrl.UT_RcvSvrEvt( uiOwnerId )
            elif eEVENT_GEN_TYPE_SKILL_USE == eEvtGenType:
                pQCtrl.UT_SkillUse( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_COL_REGION == eEvtGenType:
                pQCtrl.UT_ColRgn( pParameter )
            elif eEVENT_GEN_TYPE_RB == eEvtGenType:
                pQCtrl.UT_RB( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_CLICK_MOB == eEvtGenType:
                pQCtrl.UT_ClickMob( uiOwnerId, pParameter )
            elif eEVENT_GEN_TYPE_BIND_STONE == eEvtGenType:
                pQCtrl.UT_BindStone()
            elif eEVENT_GEN_TYPE_SEARCH_QUEST == eEvtGenType:
                pQCtrl.UT_SearchQuest()
            elif eEVENT_GEN_TYPE_ITEM_UPGRADE == eEvtGenType:
                pQCtrl.UT_ItemUpgrade()
            elif eEVENT_GEN_TYPE_TELEPORT == eEvtGenType:
                pQCtrl.UT_Teleport()
            elif eEVENT_GEN_TYPE_BUDOKAI == eEvtGenType:
                pQCtrl.UT_Budokai()
            elif eEVENT_GEN_TYPE_SLOTMACHINE == eEvtGenType:
                pQCtrl.UT_SlotMachine()
            elif eEVENT_GEN_TYPE_HOIPOIMIX == eEvtGenType:
                pQCtrl.UT_HoipoiMix()
            elif eEVENT_GEN_TYPE_PRIVATESHOP == eEvtGenType:
                pQCtrl.UT_PrivateShop()
            elif eEVENT_GEN_TYPE_FREEBATTLE == eEvtGenType:
                pQCtrl.UT_FreeBattle()
            elif eEVENT_GEN_TYPE_ITEMIDENTITY == eEvtGenType:
                pQCtrl.UT_ItemIdentity()
            elif eEVENT_GEN_TYPE_USEMAIL == eEvtGenType:
                pQCtrl.UT_UseMail()
            elif eEVENT_GEN_TYPE_PARTY == eEvtGenType:
                pQCtrl.UT_Party()

            elif eEVENT_GEN_TYPE_CLICK_SIDEICON == eEvtGenType:
                pQCtrl.UT_ClickSideIcon()
            elif eEVENT_GEN_TYPE_LEVELCHECK == eEvtGenType:
                pQCtrl.UT_LevelCheck()
            elif eEVENT_GEN_TYPE_QUEST == eEvtGenType:
                pQCtrl.UT_Quest()
            elif eEVENT_GEN_TYPE_DIALOGOPEN == eEvtGenType:
                pQCtrl.UT_DialogOpen(uiOwnerId)

            else:
                # Camera의 제어권이 넘어온 경우만 카메라를 빼준다
                if bTransCameraCtrlRight:
                    Logic_CancelNpcFacing()

def UT_DoTutorialQuest(self, tId) -> None:
    # Count the number of general quests and special quests (TMQ, Tutorial ...)
    nGeneralQuestCnt = 0, nSpecialQuestCnt = 0
    itCurQuest = m_defCurTList.begin()
    while True:  # was: for(; itCurQuest != m_defCurTList.end(); ++itCurQuest)  TODO(snake): figure out what this loop does
        tProgID = itCurQuest.first

        if eQUEST_ID_RANGE_GENERAL_QUEST_MIN <= tProgID and tProgID < eQUEST_ID_RANGE_GENERAL_QUEST_MAX:
            nGeneralQuestCnt += 1
        elif eQUEST_ID_RANGE_SPECIAL_QUEST_MIN <= tProgID and tProgID < eQUEST_ID_RANGE_SPECIAL_QUEST_MAX:
            nSpecialQuestCnt += 1
        else:
            CNtlTSLog.Log( "Wrong quest id. Info[%d]. [%s]", tProgID, TS_CODE_TRACE() )

    # If you exceed the maximum number of quests you can receive, you can not share
    if eQUEST_ID_RANGE_GENERAL_QUEST_MIN <= tId and tId < eQUEST_ID_RANGE_GENERAL_QUEST_MAX:
        if nGeneralQuestCnt >= eMAX_CAN_PROGRESS_GENERAL_QUEST_NUM:
            CNtlSLEventGenerator.SysMsg( INVALID_SERIAL_ID, "GAME_TS_WARNING_OVERFLOW_MAX_TS_NUM" )

            # Tutorial의 경우는 카메라를 빼준다
            Logic_CancelNpcFacing()

            return
    elif eQUEST_ID_RANGE_SPECIAL_QUEST_MIN <= tId and tId < eQUEST_ID_RANGE_SPECIAL_QUEST_MAX:
        if nSpecialQuestCnt >= eMAX_CAN_PROGRESS_SPECIAL_QUEST_NUM:
            CNtlSLEventGenerator.SysMsg( INVALID_SERIAL_ID, "GAME_TS_WARNING_OVERFLOW_MAX_TS_NUM" )

            # Tutorial의 경우는 카메라를 빼준다
            Logic_CancelNpcFacing()

            return

    # Quests in progress can not be resumed
    pProgress = FindProgressTrigger( tId )
    if pProgress:
        # For the Tutorial, remove the camera
        Logic_CancelNpcFacing()

        return

    pTrig = (m_pParent).FindQuestFromTS( tId )
    if 0 == pTrig:
        # For the Tutorial, remove the camera
        Logic_CancelNpcFacing()

        return

    pQCtrl = MakeTriggerController( pTrig )

    sRunParam: "sCQRUN_PARAM" = None
    sRunParam.SetControl( pQCtrl )
    sRunParam.SetAgency( self )

    # If the main container satisfies the start container, the quest proceeds
    tsResult = pTrig.RunTarget( NTL_TS_MAIN_GROUP_ID, START_CONTAINER_ID, m_pRecv, sRunParam )

    if NTL_TSRESULT_TYPE_SUCCESS == tsResult:
        m_defCurTList[pTrig.GetID()] = pQCtrl

        # In the case of Tutorial, it assumes that camera control is taken and works
        pQCtrl.SetTransCameraCtrlRight( True )

        pQCtrl = None

    if pQCtrl:
        GetParent().GetControlFactory().DeleteObj( (CNtlTSControlObject*&)pQCtrl )

def TU_ShowProposalDialog(self, sKey, pCont, pActRwd) -> None:
    OUT_QMSG_1( "[Quest] Trigger -> User : Show proposal dialog message 처리중 [%d]", sKey.tID )

    if pActRwd:
        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
        NTL_ASSERT(pSobAvatar != None, "Not exist avatar instance")

        byAvatarClass = Logic_GetPlayerClass(pSobAvatar)

        pActRwd.GetContRewardFinal(API_GetTableContainer(), byAvatarClass)

    pDefRwd = pActRwd ? pActRwd.GetDefRewardInfo() : None
    pSelRwd = pActRwd ? pActRwd.GetSelRewardInfo() : None
    uiExp = pActRwd ? pActRwd.GetRewardExp() : 0
    uiZeni = pActRwd ? pActRwd.GetRewardZeny() : 0

    CNtlSLEventGenerator.QuestProposalDialog_Req( sKey, pCont.GetDisplaySummary(), pCont.GetTitle(), pCont.GetGoal(), pCont.GetSort(), pCont.GetGrade(), pCont.GetGradeType(), pCont.GetContents(), pDefRwd, pSelRwd, uiExp, uiZeni)

def UT_ShowProposalDialog(self, sKey, bAccept) -> None:
    OUT_QMSG_2( "[Quest] User -> Trigger : Show proposal dialog message 처리중 [%d, %d]", sKey.tID, bAccept )

    pQCtrl = FindProgressTrigger( sKey.tID )

    if pQCtrl:
        pQCtrl.UT_ShowProposalDialog( sKey, bAccept )

def TU_ShowRewardDialog(self, sKey, pQCtrl, pContRwd) -> None:
    OUT_QMSG_1( "[Quest] Trigger -> User : Show reward dialog message 처리중 [%d]", sKey.tID )

    if pContRwd:
        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
        NTL_ASSERT(pSobAvatar != None, "Not exist avatar instance")

        byAvatarClass = Logic_GetPlayerClass(pSobAvatar)

        pContRwd.GetContRewardFinal(API_GetTableContainer(), byAvatarClass)

    pDefRwd = pContRwd ? pContRwd.GetDefRewardInfo() : None
    pSelRwd = pContRwd ? pContRwd.GetSelRewardInfo() : None
    uiExp = pContRwd ? pContRwd.GetRewardExp() : 0
    uiZeni = pContRwd ? pContRwd.GetRewardZeny() : 0

    CNtlSLEventGenerator.QuestRewardDialog_Req( sKey, pContRwd.GetRewardContType(), pContRwd.GetLimitTime(), pQCtrl.GetTitle(), pQCtrl.GetGoal(), pQCtrl.GetSort(), pQCtrl.GetGrade(), pQCtrl.GetGradeType(), pContRwd.GetDesc(), pDefRwd, pSelRwd, uiExp, uiZeni)

def UT_ShowRewardDialog(self, sKey, nSelIdx, bCancel) -> None:
    OUT_QMSG_3( "[Quest] User -> Trigger : Show reward dialog message 처리중 [%d, %d, %d]", sKey.tID, nSelIdx, bCancel )

    pQCtrl = FindProgressTrigger( sKey.tID )

    if pQCtrl:
        pQCtrl.UT_ShowRewardDialog( sKey, nSelIdx, bCancel )

def TU_ShowUserSelectionDialog(self, sKey, pQCtrl, pCont) -> None:
    OUT_QMSG_1( "[Quest] Trigger -> User : Show user selection dialog message 처리중 [%d]", sKey.tID )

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
            CNtlSLEventGenerator.QuestUserSelectDialog_Req( sKey, pCont.GetTargetType(), pCont.GetTargetTblIdx(), pQCtrl.GetTrigger().GetTitle(), pCont.GetDesc(), nCnt, sBranchInfo )
        break

        case eUSER_SEL_TYPE_NARRATION:
            CNtlSLEventGenerator.QuestNarrationUserSelectDialog_Req( sKey, pCont.GetUserSelProgState(), pCont.GetDesc(), nCnt, sBranchInfo )
        break

        case _:
            CNtlTSLog.Log( "Quest user select window type mismatch. Info[%d,%d]. [%s]", sKey.tID, sKey.tcID, TS_CODE_TRACE() )

            UT_ShowUserSelectionDialog( sKey, NTL_TS_TC_ID_INVALID, True )
        break

def UT_ShowUserSelectionDialog(self, sKey, tcSelId, bCancel) -> None:
    OUT_QMSG_3( "[Quest] User -> Trigger : Show user selection dialog message 처리중 [%d, %d, %d]", sKey.tID, tcSelId, bCancel )

    pQCtrl = FindProgressTrigger( sKey.tID )

    if pQCtrl:
        pQCtrl.UT_ShowUserSelectionDialog( sKey, tcSelId, bCancel )

def TU_ShowNarrationDialog(self, sKey, pCont) -> None:
    OUT_QMSG_1( "[Quest] Trigger -> User : Show narration dialog message 처리중 [%d]", sKey.tID )

    CNtlSLEventGenerator.QuestNarrationDialog_Req( sKey, pCont.GetProgressState(), pCont.GetOwnerType(), pCont.GetOwnerIdx(), pCont.GetOwnerState(), pCont.GetDialogDirType(), pCont.GetDialog(), pCont.GetGUIType(), pCont.GetMaxLifeTime() )

def UT_ShowNarrationDialog(self, sKey, bCancel) -> None:
    OUT_QMSG_2( "[Quest] User -> Trigger : Show narration dialog message 처리중 [%d, %d]", sKey.tID, bCancel )

    pQCtrl = FindProgressTrigger( sKey.tID )

    if pQCtrl:
        pQCtrl.UT_ShowNarrationDialog( sKey, bCancel )

def TU_ShowUnifiedNarrationDialog(self, sKey, pCont) -> None:
    OUT_QMSG_1( "[Quest] Trigger -> User : Show unified narration dialog message 처리중 [%d]", sKey.tID )

    pQuestNarrationTbl = API_GetTableContainer().GetQuestNarrationTable()
    pData = pQuestNarrationTbl.FindData( pCont.GetNarrationTblIdx() )
    if None == pData or pData.bType:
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
    OUT_QMSG_2( "[Quest] User -> Trigger : Show unified narration dialog message 처리중 [%d, %d]", sKey.tID, bCancel )

    if bCancel:
        NTL_DELETE( m_pUnifiedQuestNarration )

        pQCtrl = FindProgressTrigger( sKey.tID )

        if pQCtrl:
            pQCtrl.UT_ShowUnifiedNarrationDialog( sKey, bCancel )
    else:
        if m_pUnifiedQuestNarration and (m_pUnifiedQuestNarration.GetTSKey().tID == sKey.tID) and m_pUnifiedQuestNarration.IsUsing():
            m_pUnifiedQuestNarration.NextState( sKey )
        else:
            NTL_DELETE( m_pUnifiedQuestNarration )

            pQCtrl = FindProgressTrigger( sKey.tID )

            if pQCtrl:
                pQCtrl.UT_ShowUnifiedNarrationDialog( sKey, bCancel )

def TU_ServerEvent(self, sKey, pQCtrl) -> None:
    OUT_QMSG_1( "[Quest] Trigger -> User : Show server event message 처리중 [%d]", sKey.tID )

    UT_ServerEvent( sKey )

def UT_ServerEvent(self, sKey) -> None:
    OUT_QMSG_1( "[Quest] User -> Trigger : Show server event message 처리중 [%d]", sKey.tID )

    pQCtrl = FindProgressTrigger( sKey.tID )

    if pQCtrl:
        pQCtrl.UT_ServerEvent( sKey )

def TU_ShowNPCConv(self, sKey, pAct) -> None:
    OUT_QMSG_1( "[Quest] Trigger -> User : Show npc conversation message 처리중 [%d]", sKey.tID )

    CNtlSLEventGenerator.QuestNPCDialog_Req( sKey, pAct.GetNPCConvType(), pAct.GetNPCIdx(), pAct.GetNPCConv() )

def UT_ShowNPCConv(self, sKey) -> None:
    OUT_QMSG_1( "[Quest] User -> Trigger : Show npc conversation message 처리중 [%d]", sKey.tID )

    pQCtrl = FindProgressTrigger( sKey.tID )

    if pQCtrl:
        pQCtrl.UT_ShowNPCConv( sKey )

def TU_RegisterQuestInfo(self, sKey, pQCtrl) -> None:
    OUT_QMSG_1( "[Quest] Trigger -> User : Register quest info message 처리중 [%d]", sKey.tID )

    UT_RegisterQuestInfo( sKey )

def UT_RegisterQuestInfo(self, sKey) -> None:
    OUT_QMSG_1( "[Quest] User -> Trigger : Register quest info message 처리중 [%d]", sKey.tID )

    pQCtrl = FindProgressTrigger( sKey.tID )

    if pQCtrl:
        pQCtrl.UT_RegisterQuestInfo( sKey )

def TU_CameraDirection(self, sKey, pAct) -> None:
    OUT_QMSG_1( "[Quest] Trigger -> User : Camera message 처리중 [%d]", sKey.tID )

    UT_CameraDirection( sKey )

def UT_CameraDirection(self, sKey) -> None:
    OUT_QMSG_1( "[Quest] User -> Trigger : Camera message 처리중 [%d]", sKey.tID )

    pQCtrl = FindProgressTrigger( sKey.tID )

    if pQCtrl:
        pQCtrl.UT_CameraDirection( sKey )

def TU_ShowObjConv(self, sKey, pAct) -> None:
    OUT_QMSG_1( "[Quest] Trigger -> User : Show object conversation message 처리중 [%d]", sKey.tID )

    CNtlSLEventGenerator.QuestObjDialog_Req( sKey, pAct.GetObjConvType(), pAct.GetWorldTblIdx(), pAct.GetObjIdx(), pAct.GetObjConv() )

def UT_ShowObjConv(self, sKey) -> None:
    OUT_QMSG_1( "[Quest] User -> Trigger : Show object conversation message 처리중 [%d]", sKey.tID )

    pQCtrl = FindProgressTrigger( sKey.tID )

    if pQCtrl:
        pQCtrl.UT_ShowObjConv( sKey )

def TU_Hint(self, sKey, pAct) -> None:
    OUT_QMSG_1( "[Quest] Trigger -> User : Hint message 처리중 [%d]", sKey.tID )

    CNtlSLEventGenerator.RegSideHintIcon( pAct.GetHintType(), pAct.GetTableIndex() )

    UT_Hint( sKey )

def UT_Hint(self, sKey) -> None:
    OUT_QMSG_1( "[Quest] User -> Trigger : Hint message 처리중 [%d]", sKey.tID )

    pQCtrl = FindProgressTrigger( sKey.tID )

    if pQCtrl:
        pQCtrl.UT_Hint( sKey )

def TU_Open_Window(self, sKey, pAct) -> None:
    OUT_QMSG_1( "[Quest] Trigger -> User : Open window message 처리중 [%d]", sKey.tID )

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
    OUT_QMSG_1( "[Quest] User -> Trigger : Open window message 처리중 [%d]", sKey.tID )

    pQCtrl = FindProgressTrigger( sKey.tID )

    if pQCtrl:
        pQCtrl.UT_Open_Window( sKey )

def TU_PC_ConvNfy(self, sKey, pAct) -> None:
    OUT_QMSG_1( "[Quest] User -> Trigger : PC conversation message 처리중 [%d]", sKey.tID )

    CNtlSLEventGenerator.TSPCDialog_Nfy( pAct.GetConvTblIdx() )

def TU_TelMudosa(self, sKey, pAct) -> None:
    OUT_QMSG_1( "[Quest] Trigger -> User : Teleport Mudosa message 처리중 [%d]", sKey.tID )

    CNtlSLEventGenerator.TSMudosaTeleport_Req( sKey )

def UT_TelMudosa(self, sKey, byMudosaIndex, bCancel) -> None:
    OUT_QMSG_1( "[Quest] User -> Trigger : Teleport Mudosa message 처리중 [%d]", sKey.tID )

    pQCtrl = FindProgressTrigger( sKey.tID )

    if pQCtrl:
        pQCtrl.UT_TelMudosa( sKey, byMudosaIndex, bCancel )

def TU_RegCTiming(self, sKey, pAct) -> None:
    OUT_QMSG_1( "[Quest] Trigger -> User : Register client timing message 처리중 [%d]", sKey.tID )

    pQCtrl = FindProgressTrigger( sKey.tID )
    if None == pQCtrl:
        UT_RegCTiming( sKey )
        return

    if pAct.IsRegisteMode():
        uiFlags = pAct.GetFlags()

        if uiFlags & eREG_C_TIMING_MOB_CLICK_FLAG:
            pData = NTL_NEW sREG_C_TIMING_DATA_MOB_CLICK
            memcpy( pData, pAct.GetMobClickData(), len( sREG_C_TIMING_DATA_MOB_CLICK ) )

            pQCtrl.AddClientTimingData( eREG_C_TIMING_MOB_CLICK, pData )
        if uiFlags & eREG_C_TIMING_NPC_CLICK_FLAG:
            pData = NTL_NEW sREG_C_TIMING_DATA_NPC_CLICK
            memcpy( pData, pAct.GetNPCClickData(), len( sREG_C_TIMING_DATA_NPC_CLICK ) )

            pQCtrl.AddClientTimingData( eREG_C_TIMING_NPC_CLICK, pData )
        if uiFlags & eREG_C_TIMING_OBJ_CLICK_FLAG:
            pData = NTL_NEW sREG_C_TIMING_DATA_OBJ_CLICK
            memcpy( pData, pAct.GetObjClickData(), len( sREG_C_TIMING_DATA_OBJ_CLICK ) )

            pQCtrl.AddClientTimingData( eREG_C_TIMING_OBJ_CLICK, pData )
        if uiFlags & eREG_C_TIMING_ENTER_RGN_FLAG:
            pData = NTL_NEW sREG_C_TIMING_DATA_ENTER_RGN
            memcpy( pData, pAct.GetEnterRgnData(), len( sREG_C_TIMING_DATA_ENTER_RGN ) )

            pQCtrl.AddClientTimingData( eREG_C_TIMING_ENTER_RGN, pData )
        if uiFlags & eREG_C_TIMING_GET_QITEM_FLAG:
            pData = NTL_NEW sREG_C_TIMING_DATA_GET_QITEM
            memcpy( pData, pAct.GetGetQItemData(), len( sREG_C_TIMING_DATA_GET_QITEM ) )

            pQCtrl.AddClientTimingData( eREG_C_TIMING_GET_QITEM, pData )
        if uiFlags & eREG_C_TIMING_QLISTWND_QTITLE_CLICK_FLAG:
            pQCtrl.AddClientTimingData( eREG_C_TIMING_QLISTWND_QTITLE_CLICK, None )
        if uiFlags & eREG_C_TIMING_ACCEPT_QUEST_FLAG:
            pQCtrl.AddClientTimingData( eREG_C_TIMING_ACCEPT_QUEST, None )
        if uiFlags & eREG_C_TIMING_SUCCESS_QUEST_FLAG:
            pQCtrl.AddClientTimingData( eREG_C_TIMING_SUCCESS_QUEST, None )
        if uiFlags & eREG_C_TIMING_PRE_REWARD_FLAG:
            pQCtrl.AddClientTimingData( eREG_C_TIMING_PRE_REWARD, None )
        if uiFlags & eREG_C_TIMING_POST_REWARD_FLAG:
            pQCtrl.AddClientTimingData( eREG_C_TIMING_POST_REWARD, None )

        pQCtrl.SetTimingExecutionData( pAct.GetExcuteType(), (uREG_C_TIMING_EXCUTE_DATA&)pAct.GetExcuteData() )
    else:
        pQCtrl.ClearAllClientTimingData()

    UT_RegCTiming( sKey )

def UT_RegCTiming(self, sKey) -> None:
    OUT_QMSG_1( "[Quest] User -> Trigger : Register client timing message 처리중 [%d]", sKey.tID )

    pQCtrl = FindProgressTrigger( sKey.tID )

    if pQCtrl:
        pQCtrl.UT_RegCTiming( sKey )

def TU_ExcCGroup(self, sKey, pAct) -> None:
    OUT_QMSG_1( "[Quest] Trigger -> User : Execute client group message 처리중 [%d]", sKey.tID )

    pQCtrl = FindProgressTrigger( sKey.tID )

    if None == pQCtrl:
        UT_RegCTiming( sKey )
        return

    if pAct.IsRegister():
        tgID = pAct.GetExcuteClientTSGroupID()

        if tgID < NTL_TS_EXCEPT_CLIENT_GROUP_ID_BEGIN or tgID > NTL_TS_EXCEPT_CLIENT_GROUP_ID_END:
            UT_RegCTiming( sKey )
            return

        pQCtrl.SetExcCGroup( tgID )

        pQCtrl.AttachUpdateExceptionGroup( tgID )
    else:
        pQCtrl.SetExcCGroup( NTL_TS_TG_ID_INVALID )

        pQCtrl.ClearAllClientTimingData()

    UT_RegCTiming( sKey )

def UT_ExcCGroup(self, sKey) -> None:
    OUT_QMSG_1( "[Quest] User -> Trigger : Execute client group message 처리중 [%d]", sKey.tID )

    pQCtrl = FindProgressTrigger( sKey.tID )

    if pQCtrl:
        pQCtrl.UT_ExcCGroup( sKey )
