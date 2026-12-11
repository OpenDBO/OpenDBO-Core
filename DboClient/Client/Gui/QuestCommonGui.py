# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestCommonGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/QuestCommonGui.cpp` (416 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from QuestCommonGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)

# shared
from QuestTextDataTable import *  # noqa: F403 (it is fine)
from ItemTable import *  # noqa: F403 (it is fine)
from QuestItemTable import *  # noqa: F403 (it is fine)
from SkillTable import *  # noqa: F403 (it is fine)
from HTBSetTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# gui
from GuiUtil import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from DboTSCQAgency import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)

# dbo
from DialogManager import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)

# QuestTextTable의 값이 바뀌면 변경해 주어야함 !!!!
QUEST_GRADE_OFFSET_FROM_TABLE = 90

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName )
    m_pstbQuestTitle = None
    m_pstbQuestGrade = None

    m_pstbTitle = None
    m_pbtnClose = None
    m_pstbStandardRewardTitle = None
    m_pstbSelectRewardTitle = None

    memset( m_pstbStackCount, 0, len( gui.CStaticBox* ) * QUEST_MAX_TOTAL_REWARD_SLOT )
    memset( m_sReward, 0, len( sREWARD_INFO ) * QUEST_MAX_TOTAL_REWARD_SLOT )

    m_nMouseOnIdx = -1

    InitQuestData()

    m_pQuestGui = None

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def SetQuestTitle(self, uiTitle, uiSort, eGrade) -> "VOID":
    # peessi : uiSort 퀘스트텍스트에서 지우고, eQuestSortType데이터로 바꾼다.
    pQuestTextTable = API_GetTableContainer().GetQuestTextDataTable()
    pQuestText1 = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( uiTitle ) )
    pQuestText2 = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( uiSort ) )

    m_uiTitleIdx = uiTitle

    wstrText1: "str" = None
    wstrText2: "str" = None
    wstrText3: "str" = None

    if pQuestText1:
        wstrText1 = gui.GetHtmlFromMemoryString( pQuestText1.wstrText.c_str(), pQuestText1.wstrText.size() )

    if pQuestText2:
        wstrText2 = gui.GetHtmlFromMemoryString( pQuestText2.wstrText.c_str(), pQuestText2.wstrText.size() )

    m_pstbQuestTitle.SetText( wstrText1.c_str() )
    if m_pstbQuestTitle.GetFitWidthToString() > m_pstbQuestTitle.GetWidth():
        m_pstbQuestTitle.SetToolTip( wstrText1.c_str() )
    else:
        m_pstbQuestTitle.DeleteToolTip()

    if eGrade == eGRADE_TYPE_INVALID:
        m_pstbQuestGrade.SetText( wstrText2.c_str() )
    else:
        pQuestText3 = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( eGrade + QUEST_GRADE_OFFSET_FROM_TABLE ) )

        if pQuestText3:
            wstrText3 = gui.GetHtmlFromMemoryString( pQuestText3.wstrText.c_str(), pQuestText3.wstrText.size() )

        m_pstbQuestGrade.Format( L"%s / %s", wstrText2.c_str(), wstrText3.c_str() )

    # set min level : TO DO
    #m_pstbQuestLevel->Format(L"%s / %s);

def SetRewardRectHardcode(self, arg1) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, QUEST_MAX_REWARD_SLOT):
        m_rtReward[i].left = QUEST_REWARDSLOT_X + QUEST_REWARDSLOT_X_DIFF * i
        m_rtReward[i].top = QUEST_REWARDSLOT_Y2
        m_rtReward[i].right = m_rtReward[i].left + DBOGUI_ICON_SIZE
        m_rtReward[i].bottom = m_rtReward[i].top + DBOGUI_ICON_SIZE

        m_rtReward[i+QUEST_MAX_REWARD_SLOT].left = QUEST_REWARDSLOT_X + QUEST_REWARDSLOT_X_DIFF * i
        m_rtReward[i+QUEST_MAX_REWARD_SLOT].top = QUEST_REWARDSLOT_Y
        m_rtReward[i+QUEST_MAX_REWARD_SLOT].right = m_rtReward[i+QUEST_MAX_REWARD_SLOT].left + DBOGUI_ICON_SIZE
        m_rtReward[i+QUEST_MAX_REWARD_SLOT].bottom = m_rtReward[i+QUEST_MAX_REWARD_SLOT].top + DBOGUI_ICON_SIZE

        m_surReward[i].SetRectWH( rtScreen.left + m_rtReward[i].left, rtScreen.top + m_rtReward[i].top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE )
        m_surReward[i+QUEST_MAX_REWARD_SLOT].SetRectWH( rtScreen.left + m_rtReward[i+QUEST_MAX_REWARD_SLOT].left, rtScreen.top + m_rtReward[i+QUEST_MAX_REWARD_SLOT].top, DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE )

    m_pstbStandardRewardTitle.SetText( GetDisplayStringManager().GetString( "DST_QUESTREWARD_TEXT_BASIC" ) )
    m_pstbSelectRewardTitle.SetText( GetDisplayStringManager().GetString( "DST_QUESTREWARD_TEXT_SELECT" ) )

    m_pstbRewardGetExpText.SetText(GetDisplayStringManager().GetString("DST_QUESTREWARD_TEXT_GET_EXP"))
    m_pstbRewardGetZennyText.SetText(GetDisplayStringManager().GetString("DST_QUESTREWARD_TEXT_GET_ZENNY"))
    m_pstbRewardSelectText.SetText(GetDisplayStringManager().GetString("DST_QUESTREWARD_TEXT_SEL_CNT"))
    m_pstbRewardSelectAmountText.SetText(L"0 / 1")

    m_pstbRewardSelectText.Show(False)
    m_pstbRewardSelectAmountText.Show(False)

def SetRewardSlot(self, nIdx, pRewardInfo) -> "VOID":
    if m_sReward[nIdx].m_eType != eREWARD_TYPE_INVALID:
        DeleteRewardSlot( nIdx )

    if pRewardInfo.m_eType == eREWARD_TYPE_INVALID:
        return

    # Data 복사.
    m_sReward[nIdx] = (*pRewardInfo)

    match pRewardInfo.m_eType:
        case eREWARD_TYPE_NORMAL_ITEM:
            pItemTable = API_GetTableContainer().GetItemTable()
            pTableData = sITEM_TBLDAT( pItemTable.FindData( pRewardInfo.m_uiIdx ) )
            if pTableData:
                m_surReward[nIdx].SetTexture( Logic_CreateTexture( RwChar( pTableData.szIcon_Name ) ) )
                if pTableData.byMax_Stack > 1:
                    CreateStackNumber( nIdx, pRewardInfo.m_nValue )
        break
        case eREWARD_TYPE_QUEST_ITEM:
            pQuestItemTable = API_GetTableContainer().GetQuestItemTable()
            pTableData = sQUESTITEM_TBLDAT( pQuestItemTable.FindData( pRewardInfo.m_uiIdx ) )
            if pTableData:
                m_surReward[nIdx].SetTexture( Logic_CreateTexture( RwChar( pTableData.szIconName ) ) )
                CreateStackNumber( nIdx, pRewardInfo.m_nValue )
        break
        case eREWARD_TYPE_EXP:
            m_surReward[nIdx].SetTexture( Logic_CreateTexture( QUEST_REWARD_ICONNAME_EXP ) )
        break
        case eREWARD_TYPE_SKILL:
            case eREWARD_TYPE_BUFF:
                # peessi : REWARD의 경우, 스킬이 HTB인지 아닌지의 구분이 없이 모두 스킬이므로 예외처리 해주어야 한다.
                pSkillTable = API_GetTableContainer().GetSkillTable()
                pTableData = sSKILL_TBLDAT( pSkillTable.FindData( pRewardInfo.m_uiIdx ) )
                if pTableData:
                    if pTableData.bySkill_Class == NTL_SKILL_CLASS_HTB:
                        pHTBTable = API_GetTableContainer().GetHTBSetTable()
                        pHTBData = sHTB_SET_TBLDAT( pHTBTable.FindData( pRewardInfo.m_uiIdx ) )

                        m_surReward[nIdx].SetTexture( Logic_CreateTexture( RwChar( pHTBData.szIcon_Name ) ) )
                    else:
                        m_surReward[nIdx].SetTexture( Logic_CreateTexture( RwChar( pTableData.szIcon_Name ) ) )
        break
        case eREWARD_TYPE_ZENY:
            m_surReward[nIdx].SetTexture( Logic_CreateTexture( QUEST_REWARD_ICONNAME_ZENY ) )
        break
        case eREWARD_TYPE_CHANGE_CLASS:
            m_surReward[nIdx].SetTexture( Logic_CreateTexture( QUEST_REWARD_ICONNAME_CLASS ) )
        break
        case eREWARD_TYPE_PROBABILITY:
            m_surReward[nIdx].SetTexture( Logic_CreateTexture( QUEST_REWARD_ICONNAME_PROB ) )
        break
        case eREWARD_TYPE_REPUTATION:
            # peessitemp: 현재 더미 텍스쳐.
            m_surReward[nIdx].SetTexture( Logic_CreateTexture( QUEST_REWARD_ICONNAME_REPUTATION ) )
        break
        case eREWARD_TYPE_CHANGE_ADULT:
            m_surReward[nIdx].SetTexture( Logic_CreateTexture( QUEST_REWARD_ICONNAME_CHANGE_ADULT ) )
        break
        case eREWARD_TYPE_GET_CONVERT_CLASS_RIGHT:
            m_surReward[nIdx].SetTexture( Logic_CreateTexture( QUEST_REWARD_ICONNAME_GET_CONVERT_CLASS_RIGHT ) )
        break

        case _:
            DBO_WARNING_MESSAGE("eREWARD_TYPE_USE_SELECT_REWARD_TABLE not set")
            break

def DeleteRewardSlot(self, nIdx) -> "VOID":
    m_sReward[nIdx].m_eType = eREWARD_TYPE_INVALID
    Logic_DeleteTexture( m_surReward[nIdx].GetTexture() )
    m_surReward[nIdx].UnsetTexture()
    DeleteStackNumber( nIdx )

def DeleteAllRewardSlot(self, arg1) -> "VOID":
    for i in range(0, QUEST_MAX_TOTAL_REWARD_SLOT):
        DeleteRewardSlot( i )

def ShowInfoWnd(self, nIdx) -> "VOID":
    if m_sReward[nIdx].m_eType == eREWARD_TYPE_INVALID:
        return

    rtScreen = m_pThis.GetScreenRect()

    stRewardInfo: "stINFOWND_REWARD" = None
    stRewardInfo.eType = m_sReward[nIdx].m_eType
    stRewardInfo.nValue = m_sReward[nIdx].m_nValue

    eState = CInfoWndManager.INFOWND_REWARD
    pValue = VOID( stRewardInfo )

    match m_sReward[nIdx].m_eType:
        case eREWARD_TYPE_NORMAL_ITEM:
            pItemTable = API_GetTableContainer().GetItemTable()
            pTableData = sITEM_TBLDAT( pItemTable.FindData( m_sReward[nIdx].m_uiIdx ) )

            eState = CInfoWndManager.INFOWND_TABLE_ITEM
            pValue = VOID( pTableData )
        break
        case eREWARD_TYPE_QUEST_ITEM:
            pQuestItemTable = API_GetTableContainer().GetQuestItemTable()
            pTableData = sQUESTITEM_TBLDAT( pQuestItemTable.FindData( m_sReward[nIdx].m_uiIdx ) )

            eState = CInfoWndManager.INFOWND_QUESTITEM
            pValue = VOID( pTableData )
        break
        case eREWARD_TYPE_SKILL:
            # peessi : REWARD의 경우, 스킬이 HTB인지 아닌지의 구분이 없이 모두 스킬이므로 예외처리 해주어야 한다.
            pSkillTable = API_GetTableContainer().GetSkillTable()
            pTableData = sSKILL_TBLDAT( pSkillTable.FindData( m_sReward[nIdx].m_uiIdx ) )

            if pTableData.bySkill_Class == NTL_SKILL_CLASS_HTB:
                pHTBTable = API_GetTableContainer().GetHTBSetTable()
                pHTBData = sHTB_SET_TBLDAT( pHTBTable.FindData( m_sReward[nIdx].m_uiIdx ) )

                eState = CInfoWndManager.INFOWND_NOTLEARN_HTBSKILL
                pValue = VOID( pHTBData )
            else:
                eState = CInfoWndManager.INFOWND_NOTLEARN_SKILL
                pValue = VOID( pTableData )
        break
        case eREWARD_TYPE_CHANGE_CLASS:
            stRewardInfo.nValue = m_sReward[nIdx].m_uiIdx
        break
        case eREWARD_TYPE_BUFF:
            pSkillTable = API_GetTableContainer().GetSkillTable()
            pTableData = sSKILL_TBLDAT( pSkillTable.FindData( m_sReward[nIdx].m_uiIdx ) )

            eState = CInfoWndManager.INFOWND_NOTSOBBUFF
            pValue = VOID( pTableData )
        break

    GetInfoWndManager().ShowInfoWindow( True, (CInfoWndManager.eINFOWNDSTATE)eState, m_rtReward[nIdx].left + rtScreen.left, m_rtReward[nIdx].top + rtScreen.top, pValue, DIALOG_QUESTREWARD )

def GetRewardSlotIdx(self, nX, nY) -> "RwInt32":
    for i in range(0, QUEST_MAX_TOTAL_REWARD_SLOT):
        if m_rtReward[i].PtInRect( nX, nY ):
            return i

    return -1

def IsAvailableSelect(self, nIdx) -> "RwBool":
    if nIdx < 0 or nIdx > QUEST_MAX_REWARD_SLOT - 1:
        return False

    if m_sReward[nIdx].m_eType != eREWARD_TYPE_INVALID:
        return True

    return False

def CreateStackNumber(self, nSlotIdx, nValue) -> "RwBool":
    NTL_FUNCTION( "CQuestInventoryGui::CreateStackNubmer" )

    rect: "CRectangle" = None
    rect.SetRect( m_rtReward[nSlotIdx].left, m_rtReward[nSlotIdx].bottom - DBOGUI_STACKNUM_HEIGHT, m_rtReward[nSlotIdx].left + DBOGUI_STACKNUM_WIDTH, m_rtReward[nSlotIdx].bottom )
    m_pstbStackCount[nSlotIdx] = NTL_NEW gui.CStaticBox( rect, m_pThis, GetNtlGuiManager().GetSurfaceManager(), DBOGUI_STACKNUM_ALIGN )
    if not m_pstbStackCount[nSlotIdx]:
        NTL_RETURN( False )

    m_pstbStackCount[nSlotIdx].CreateFontStd( DBOGUI_STACKNUM_FONT, DBOGUI_STACKNUM_FONTHEIGHT, DBOGUI_STACKNUM_FONTATTR )
    m_pstbStackCount[nSlotIdx].SetEffectMode( DBOGUI_STACKNUM_FONTEFFECTMODE )
    m_pstbStackCount[nSlotIdx].SetText( nValue )
    m_pstbStackCount[nSlotIdx].Enable( False )

    NTL_RETURN( True )

def DeleteStackNumber(self, nSlotIdx) -> "VOID":
    if m_pstbStackCount[nSlotIdx]:
        NTL_DELETE( m_pstbStackCount[nSlotIdx] )

def InitQuestData(self, arg1) -> "VOID":
    m_pTCUnit = None
    m_TSKey.Init()
    m_uiTitleIdx = INVALID_TBLIDX

def OnMouseMove(self, nKey, nXPos, nYPos) -> "VOID":
    nMouseOnIdx = GetRewardSlotIdx( nXPos, nYPos )

    if nMouseOnIdx >= 0:
        if m_nMouseOnIdx != nMouseOnIdx:
            ShowInfoWnd( nMouseOnIdx )
            m_nMouseOnIdx = nMouseOnIdx
    else:
        if m_nMouseOnIdx >= 0:
            GetInfoWndManager().ShowInfoWindow( False )
            m_nMouseOnIdx = -1

def OnMouseOut(self, pComponent) -> "VOID":
    if m_nMouseOnIdx >= 0:
        GetInfoWndManager().ShowInfoWindow( False )
        m_nMouseOnIdx = -1

def OnPaint(self, arg1) -> "VOID":
    for i in range(0, QUEST_MAX_TOTAL_REWARD_SLOT):
        if m_surReward[i].GetTexture():
            m_surReward[i].Render()

def OnMove(self, nX, nY) -> "VOID":
    rtScreen = m_pThis.GetScreenRect()

    for i in range(0, QUEST_MAX_TOTAL_REWARD_SLOT):
        m_surReward[i].SetPosition( m_rtReward[i].left + rtScreen.left, m_rtReward[i].top + rtScreen.top )
