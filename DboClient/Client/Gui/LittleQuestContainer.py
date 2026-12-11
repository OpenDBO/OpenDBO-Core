# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/LittleQuestContainer.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/LittleQuestContainer.cpp` (576 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from LittleQuestContainer import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# share
from QuestTextDataTable import *  # noqa: F403 (it is fine)
from MobTable import *  # noqa: F403 (it is fine)
from QuestItemTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

from GuiUtil import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEventfunc import *  # noqa: F403 (it is fine)
from NtlSLTMQ import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from DboTSCQCtrl import *  # noqa: F403 (it is fine)
from DboTSCQAgency import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlWorldconceptTMQ import *  # noqa: F403 (it is fine)

# dbo
from SideDialogManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from QuestListGui import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    QUEST_INDICATOR_COLOR_GRAY = RGB( 168, 168, 168 )
    QUEST_INDICATOR_COLOR_RED = RGB( 255, 100, 100 )
    QUEST_INDICATOR_COLOR_BLUE = RGB( 100, 255, 100 )
    QUEST_INDICATOR_SHADOW_COLOR = RGB( 0, 0, 0 )

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_tID(NTL_TS_T_ID_INVALID)
    ,m_uiQuestType(eQUEST_SORT_TYPE_INVALID)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, uiQuestType, pQuestTitle, pAim_1, pAim_2, pAim_3, pAim_4) -> "RwBool":
    NTL_FUNCTION( "CLittleQuestContainer::Create" )

    m_uiQuestType = uiQuestType

    m_pQuestTitle = pQuestTitle
    m_pQuestAim[0] = pAim_1
    m_pQuestAim[1] = pAim_2
    m_pQuestAim[2] = pAim_3
    m_pQuestAim[3] = pAim_4

    # Set default data
    InitQuestData()

    LinkMsg(g_EventRegQuest_Nfy)
    LinkMsg(g_EventUpdateQuestState_Nfy)
    LinkMsg(g_EventUpdateQuestProgressInfo_Nfy)
    LinkMsg(g_EventGiveUpQuest)
    LinkMsg(g_EventUnregQuest_Nfy)
    LinkMsg(g_EventTSRemovingTMQQuest_Nfy)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    NTL_FUNCTION("CLittleQuestContainer::Destroy")

    it = m_listQuestData.begin()
    while True:  # was: for(; it != m_listQuestData.end() ; ++it)  TODO(snake): figure out what this loop does
        pQuestData = *it
        NTL_DELETE(pQuestData)

    UnLinkMsg(g_EventRegQuest_Nfy)
    UnLinkMsg(g_EventUpdateQuestState_Nfy)
    UnLinkMsg(g_EventUpdateQuestProgressInfo_Nfy)
    UnLinkMsg(g_EventGiveUpQuest)
    UnLinkMsg(g_EventUnregQuest_Nfy)
    UnLinkMsg(g_EventTSRemovingTMQQuest_Nfy)

    NTL_RETURNVOID()

def InitQuestData(self) -> "VOID":
    listQuest: "list" = None
    pQuestListGui = CQuestListGui(GetDialogManager().GetDialog(DIALOG_QUESTLIST))

    pQuestAgency = API_GetQuestAgency()
    if None == pQuestAgency:
        return

    # Cleint 단의 Gui에서 진행중인 퀘스트 리스트를 얻어온다
    pQuestListGui.GetQuestList(listQuest)

    for d in :list<stQUESTLISTDATA>.iterator it = listQuest.begin() ; it != listQuest.end() ; it += 1:
        if (*it).m_uiSortType == m_uiQuestType:
            pQuestCtr = CDboTSCQCtrl(pQuestAgency.FindProgressTrigger( (*it).m_TSKey.tID ))
            if pQuestCtr == None:
                NTL_ASSERT(False, "CLittleQuestContainer::InitQuestData, Not exist ts data of id : " << (*it).m_TSKey.tID)
                continue

            pQuestData = NTL_NEW sQuestData

            pQuestData.sTSKey = (*it).m_TSKey
            pQuestData.uiSortType = (*it).m_uiSortType
            pQuestData.uiQuestTitle = pQuestCtr.GetTitle()
            pQuestData.eEvtInfoType = pQuestCtr.GetServerEvtDataType()
            pQuestData.uEvtInfoData = pQuestCtr.GetServerEvtData()
            pQuestData.uiTimeLimit = pQuestCtr.GetLimitTime()

            m_listQuestData.push_back(pQuestData)

    # 관련 퀘스트가 하나 이상 있을 때 가장 처음 것을 보여준다
    if m_listQuestData.size() > 0:
        it = m_listQuestData.begin()
        SetIndicator(*it)

def SetIndicator(self, pQuestData) -> "VOID":
    m_pQuestTitle.Show(False)

    for i in range(0, dMAX_QUEST_AIM):
        m_pQuestAim[i].Show(False)


    if pQuestData == None:
        m_tID = NTL_TS_T_ID_INVALID
        return


    # 현재 보여지고 있는 퀘스트 ID 보관
    m_tID = pQuestData.sTSKey.tID

    uiTextColor = 0
    iProgress = 0

    pQuestTextTable = API_GetTableContainer().GetQuestTextDataTable()
    pQUEST_TEXT_DATA_TBLDAT = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData(pQuestData.uiQuestTitle) )
    if pQUEST_TEXT_DATA_TBLDAT == None:
        NTL_ASSERT(False, "CLittleQuestContainer::SetIndicator, Not exist Quest text data table of index " << pQuestData.uiQuestTitle)
        return

    # 퀘스트 제목
    wTitlestring = gui.GetHtmlFromMemoryString(pQUEST_TEXT_DATA_TBLDAT.wstrText.c_str(), pQUEST_TEXT_DATA_TBLDAT.wstrText.size())
    m_pQuestTitle.Show(True)
    m_pQuestTitle.SetText(wTitlestring.c_str())

    if pQuestData.eEvtInfoType == eSTOC_EVT_DATA_TYPE_MOB_KILL_CNT:
        pMobTable = API_GetTableContainer().GetMobTable()
        pMobText = API_GetTableContainer().GetTextAllTable().GetMobTbl()

        for j in range(0, uSTOC_EVT_DATA.MAX_MOB_KILL):
            nTblIdx = pMobTable.FindTblidxByGroup( pQuestData.uEvtInfoData.sMobKillCnt[j].uiMobIdx )
            pMobData = sMOB_TBLDAT( pMobTable.FindData( nTblIdx ) )
            if not pMobData:
                continue

            if pQuestData.uEvtInfoData.sMobKillCnt[j].nCurMobCnt >= pQuestData.uEvtInfoData.sMobKillCnt[j].nMobCnt:
                uiTextColor = QUEST_INDICATOR_COLOR_GRAY
            else:
                uiTextColor = QUEST_INDICATOR_COLOR_BLUE

            m_pQuestAim[iProgress].Show(True)
            m_pQuestAim[iProgress].SetTextColor(uiTextColor, True)
            m_pQuestAim[iProgress].Format(L"%s : %d/%d", pMobText.GetText( pMobData.Name ).c_str(), pQuestData.uEvtInfoData.sMobKillCnt[j].nCurMobCnt, pQuestData.uEvtInfoData.sMobKillCnt[j].nMobCnt)

            iProgress += 1
    elif pQuestData.eEvtInfoType == eSTOC_EVT_DATA_TYPE_MOB_KILL_ITEM_CNT:
        pItemTable = API_GetTableContainer().GetQuestItemTable()
        pQuestItemText = API_GetTableContainer().GetTextAllTable().GetQuestItemTbl()

        for j in range(0, uSTOC_EVT_DATA.MAX_MOB_KILL_ITEM):
            pItemData = sQUESTITEM_TBLDAT( pItemTable.FindData( pQuestData.uEvtInfoData.sMobKillItemCnt[j].uiMobLIIdx ) )
            if not pItemData:
                continue

            if pQuestData.uEvtInfoData.sMobKillItemCnt[j].nCurMobLICnt >= pQuestData.uEvtInfoData.sMobKillItemCnt[j].nMobLICnt:
                uiTextColor = QUEST_INDICATOR_COLOR_GRAY
            else:
                uiTextColor = QUEST_INDICATOR_COLOR_BLUE

            m_pQuestAim[iProgress].Show(True)
            m_pQuestAim[iProgress].SetTextColor(uiTextColor, True)
            m_pQuestAim[iProgress].Format(L"%s : %d/%d", pQuestItemText.GetText( pItemData.ItemName ).c_str(), pQuestData.uEvtInfoData.sMobKillItemCnt[j].nCurMobLICnt, pQuestData.uEvtInfoData.sMobKillItemCnt[j].nMobLICnt)

            iProgress += 1
    elif pQuestData.eEvtInfoType == eSTOC_EVT_DATA_TYPE_DELIVERY_ITEM:
        pItemTable = API_GetTableContainer().GetQuestItemTable()
        pQuestItemText = API_GetTableContainer().GetTextAllTable().GetQuestItemTbl()

        for j in range(0, uSTOC_EVT_DATA.MAX_DELIVERY_ITEM):
            pItemData = sQUESTITEM_TBLDAT( pItemTable.FindData( pQuestData.uEvtInfoData.sDeliveryItemCnt[j].uiItemIdx ) )

            if not pItemData:
                continue

            if pQuestData.uEvtInfoData.sDeliveryItemCnt[j].nCurItemCnt >= pQuestData.uEvtInfoData.sDeliveryItemCnt[j].nItemCnt:
                uiTextColor = QUEST_INDICATOR_COLOR_GRAY
            else:
                uiTextColor = QUEST_INDICATOR_COLOR_BLUE

            m_pQuestAim[iProgress].Show(True)
            m_pQuestAim[iProgress].SetTextColor(uiTextColor, True)
            m_pQuestAim[iProgress].Format(L"%s : %d/%d", pQuestItemText.GetText( pItemData.ItemName ).c_str(), pQuestData.uEvtInfoData.sDeliveryItemCnt[j].nCurItemCnt, pQuestData.uEvtInfoData.sDeliveryItemCnt[j].nItemCnt)

            iProgress += 1
    elif pQuestData.eEvtInfoType == eSTOC_EVT_DATA_TYPE_OBJECT_ITEM:
        pItemTable = API_GetTableContainer().GetQuestItemTable()
        pQuestItemText = API_GetTableContainer().GetTextAllTable().GetQuestItemTbl()

        for j in range(0, uSTOC_EVT_DATA.MAX_OBJECT_ITEM):
            pItemData = sQUESTITEM_TBLDAT( pItemTable.FindData( pQuestData.uEvtInfoData.sObjectItemCnt[j].uiItemIdx ) )

            if not pItemData:
                continue

            if pQuestData.uEvtInfoData.sObjectItemCnt[j].nCurItemCnt >= pQuestData.uEvtInfoData.sObjectItemCnt[j].nItemCnt:
                uiTextColor = QUEST_INDICATOR_COLOR_GRAY
            else:
                uiTextColor = QUEST_INDICATOR_COLOR_BLUE

            m_pQuestAim[iProgress].Show(True)
            m_pQuestAim[iProgress].SetTextColor(uiTextColor, True)
            m_pQuestAim[iProgress].Format(L"%s : %d/%d", pQuestItemText.GetText( pItemData.ItemName ).c_str(), pQuestData.uEvtInfoData.sObjectItemCnt[j].nCurItemCnt, pQuestData.uEvtInfoData.sObjectItemCnt[j].nItemCnt)

            iProgress += 1
    elif pQuestData.eEvtInfoType == eSTOC_EVT_DATA_TYPE_PUBLIC_MOB_ITEM_CNT:
        pItemTable = API_GetTableContainer().GetQuestItemTable()
        pQuestItemText = API_GetTableContainer().GetTextAllTable().GetQuestItemTbl()

        for j in range(0, uSTOC_EVT_DATA.MAX_PUBLIC_MOB_ITEM):
            pItemData = sQUESTITEM_TBLDAT( pItemTable.FindData( pQuestData.uEvtInfoData.sPublicMobItemCnt[j].uiItemIdx ) )
            #sQUESTITEM_TBLDAT* pRequireItemData = reinterpret_cast<sQUESTITEM_TBLDAT*>( pItemTable->FindData( pQuestData->uEvtInfoData.sPublicMobItemCnt[j].uiRequireItemIdx ) );

            if not pItemData:
                continue

            if pQuestData.uEvtInfoData.sPublicMobItemCnt[j].nCurItemCnt >= pQuestData.uEvtInfoData.sPublicMobItemCnt[j].nItemCnt:
                uiTextColor = QUEST_INDICATOR_COLOR_GRAY
            else:
                uiTextColor = QUEST_INDICATOR_COLOR_BLUE
            #
            # m_pQuestAim[0]->Show(true);
            # m_pQuestAim[0]->SetTextColor(uiTextColor, TRUE);
            # m_pQuestAim[0]->Format(L"%s%s", GetDisplayStringManager()->GetString(DST_TMQ_BALLOON_NEED_ITEM), pQuestItemText->GetText( pRequireItemData->ItemName ).c_str());
            #
            # m_pQuestAim[1]->Show(true);
            # m_pQuestAim[1]->SetTextColor(uiTextColor, TRUE);
            # m_pQuestAim[1]->Format(L"%s%d", GetDisplayStringManager()->GetString(DST_TMQ_INDICATE_DROPRATE), pQuestData->uEvtInfoData.sPublicMobItemCnt[j].fDropRate * 100);
            m_pQuestAim[0].Show(True)
            m_pQuestAim[0].SetTextColor(uiTextColor, True)
            m_pQuestAim[0].Format(L"%s : %d/%d", pQuestItemText.GetText( pItemData.ItemName ).c_str(), pQuestData.uEvtInfoData.sPublicMobItemCnt[j].nCurItemCnt, pQuestData.uEvtInfoData.sPublicMobItemCnt[j].nItemCnt)

            iProgress = 3
    elif pQuestData.eEvtInfoType == eSTOC_EVT_DATA_TYPE_CUSTOM_EVT_CNT:
        for j in range(0, uSTOC_EVT_DATA.MAX_CUSTOM_EVT_CNT):
            pQUEST_TEXT_DATA_TBLDAT = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( pQuestData.uEvtInfoData.sCustomEvtCnt[j].uiQTextTblIdx ) )

            if not pQUEST_TEXT_DATA_TBLDAT:
                continue

            if pQuestData.uEvtInfoData.sMobKillCnt[j].nCurMobCnt >= pQuestData.uEvtInfoData.sMobKillCnt[j].nMobCnt:
                uiTextColor = QUEST_INDICATOR_COLOR_GRAY
            else:
                uiTextColor = QUEST_INDICATOR_COLOR_BLUE


            wstrText = gui.GetHtmlFromMemoryString(pQUEST_TEXT_DATA_TBLDAT.wstrText.c_str(), pQUEST_TEXT_DATA_TBLDAT.wstrText.size())

            m_pQuestAim[iProgress].Show(True)
            m_pQuestAim[iProgress].SetTextColor(uiTextColor, True)
            m_pQuestAim[iProgress].Format(L"%s : %d/%d", wstrText.c_str(), pQuestData.uEvtInfoData.sCustomEvtCnt[j].nCurCnt, pQuestData.uEvtInfoData.sCustomEvtCnt[j].nMaxCnt)

            iProgress += 1
    elif pQuestData.eEvtInfoType == eSTOC_EVT_DATA_TYPE_VISIT:
        #CQuestItemTable* pItemTable = API_GetTableContainer()->GetQuestItemTable();
        #CTextTable* pQuestItemText = API_GetTableContainer()->GetTextAllTable()->GetQuestItemTbl();

        for j in range(0, uSTOC_EVT_DATA.MAX_VISIT_EVT):
            pQuestTextData = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( pQuestData.uEvtInfoData.sVisitEvt[j].uiIndicatorQText ) )

            if not pQuestTextData:
                continue

            if pQuestData.uEvtInfoData.sVisitEvt[j].bCompleted:
                uiTextColor = QUEST_INDICATOR_COLOR_GRAY
            else:
                uiTextColor = QUEST_INDICATOR_COLOR_BLUE

            wstrText = gui.GetHtmlFromMemoryString( pQuestTextData.wstrText.c_str(), pQuestTextData.wstrText.size() )

            m_pQuestAim[iProgress].Show(True)
            m_pQuestAim[iProgress].SetTextColor(uiTextColor, True)
            m_pQuestAim[iProgress].Format(L"%s", wstrText.c_str())

            iProgress += 1

    # 시간.
    if pQuestData.uiTimeLimit != 0xffffffff:
        if iProgress < dMAX_QUEST_AIM:
            uiTime: "RwUInt32" = None
            uiMinute: "RwUInt32" = None
            uiSecond: "RwUInt32" = None

            if pQuestData.uiTimeLimit <= 0:
                uiMinute = 0
                uiSecond = 0
                uiTextColor = QUEST_INDICATOR_COLOR_GRAY
            else:
                uiTime = pQuestData.uiTimeLimit / 1000
                uiMinute = uiTime / 60
                uiSecond = uiTime % 60
                uiTextColor = QUEST_INDICATOR_COLOR_BLUE

            m_pQuestAim[iProgress].Show(True)
            m_pQuestAim[iProgress].SetTextColor(uiTextColor, True)
            m_pQuestAim[iProgress].Format(L"%s%02d:%02d", GetDisplayStringManager().GetString("DST_TMQ_BALLOON_REMAIN_TIME"), uiMinute, uiSecond)
        else:
            NTL_ASSERT(False, "CLittleQuestContainer::SetIndicator, more need staticbox")

def NextQuest(self) -> "VOID":
    pQuestData = NextData(m_tID)

    if pQuestData:
        SetIndicator(pQuestData)

def FindData(self, tID) -> "CLittleQuestContainer.sQuestData":
    it = m_listQuestData.begin()
    while True:  # was: for(; it != m_listQuestData.end() ;++it)  TODO(snake): figure out what this loop does
        if (*it).sTSKey.tID == tID:
            return *it

    return None

def NextData(self, tID_current) -> "CLittleQuestContainer.sQuestData":
    if m_listQuestData.size() <= 1:
        return None

    it = m_listQuestData.begin()
    while True:  # was: for(; it != m_listQuestData.end() ;++it)  TODO(snake): figure out what this loop does
        if (*it).sTSKey.tID == tID_current:
            it_next = it

            it_next += 1

            # 리스트에서 다음 퀘스트가 없으면 가장 처음 데이터를 찾는다
            if it_next == m_listQuestData.end():
                it_next = m_listQuestData.begin()

            # 더 이상 다음 퀘스트가 없다
            if it_next == m_listQuestData.end():
                return None

            # 리스트의 처음에 있는 퀘스트가 입력받은 퀘스트 아이디와 같다
            if (*it_next).sTSKey.tID == tID_current:
                return None

            return *it_next

    return None

def DelData(self, tID) -> "VOID":
    it = m_listQuestData.begin()
    while True:  # was: for(; it != m_listQuestData.end() ; ++it)  TODO(snake): figure out what this loop does
        pQuestData = *it
        if pQuestData.sTSKey.tID == tID:
            # 다음에 표시될 퀘스트 데이터를 찾는다
            pNextQuestData = NextData(m_tID)

            # 현재 보여지고 있는 퀘스트 정보의 다음 정보가 지워질 정보인지 검사
            if pNextQuestData:
                if pNextQuestData.sTSKey.tID == tID:
                    pNextQuestData = NextData(tID)

            # avooo's comment : pNextQuestData가 NULL 포인터라도 SetIndicator()를
            #					 한 번 호출하여 GUI를 초기화하자
            SetIndicator(pNextQuestData)

            NTL_DELETE(pQuestData)
            m_listQuestData.erase(it)
            break

def HandleEvents(self, msg) -> "VOID":
    NTL_FUNCTION("CLittleQuestContainer::HandleEvents")

    if msg.Id == g_EventRegQuest_Nfy:
        pEvent = SNtlEventRegQuest_Nfy(msg.pData)

        pQuestAgency = API_GetQuestAgency()
        if None == pQuestAgency:
            NTL_RETURNVOID()

        if pEvent.eQuestSortType == m_uiQuestType:
            pQuestData = NTL_NEW sQuestData
            pQuestCtr = CDboTSCQCtrl(pQuestAgency.FindProgressTrigger( pEvent.sTSKey.tID ))
            if pQuestCtr:
                pQuestData.sTSKey = pEvent.sTSKey
                pQuestData.uiSortType = m_uiQuestType
                pQuestData.uiQuestTitle = pEvent.uiQuestTitle
                pQuestData.eEvtInfoType = pQuestCtr.GetServerEvtDataType()
                pQuestData.uEvtInfoData = pQuestCtr.GetServerEvtData()
                pQuestData.uiTimeLimit = pQuestCtr.GetLimitTime()

                m_listQuestData.push_back(pQuestData)

                # 업데이트 된 퀘스트 정보를 보여준다
                SetIndicator(pQuestData)
            else:
                NTL_ASSERT(pQuestCtr, "CLittleQuestContainer::HandleEvents, Not exist ts data of id : " << pEvent.sTSKey.tID)
    elif msg.Id == g_EventUpdateQuestState_Nfy:
        pEvent = SNtlEventUpdateQuestState_Nfy( msg.pData )
        pQuestData = FindData(pEvent.sTSKey.tID)

        if pQuestData:
            pQuestData.sTSKey = pEvent.sTSKey

            if m_tID == pQuestData.sTSKey.tID:
                SetIndicator(pQuestData)
    elif msg.Id == g_EventUpdateQuestProgressInfo_Nfy:
        pEvent = SNtlEventUpdateQuestProgressInfo_Nfy(msg.pData)
        pQuestData = FindData(pEvent.sTSKey.tID)

        if pQuestData:
            pQuestData.sTSKey = pEvent.sTSKey
            pQuestData.eEvtInfoType = pEvent.eEvtInfoType
            pQuestData.uEvtInfoData = pEvent.uEvtInfoData
            pQuestData.uiTimeLimit = pEvent.uiTimeLimit

            if m_tID == pQuestData.sTSKey.tID:
                SetIndicator(pQuestData)
    elif msg.Id == g_EventGiveUpQuest:
        pEvent = SNtlEventGiveUpQuest(msg.pData)
        DelData(pEvent.sTSKey.tID)
    elif msg.Id == g_EventUnregQuest_Nfy:
        pEvent = SNtlEventUnregQuest_Nfy(msg.pData)
        DelData(pEvent.sTSKey.tID)
    elif msg.Id == g_EventTSRemovingTMQQuest_Nfy:
        pEvent = SNtlEventTSRemovingTMQQuest_Nfy( msg.pData )
        DelData(pEvent.tRmvTSId)

    NTL_RETURNVOID()
