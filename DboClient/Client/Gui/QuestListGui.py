# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/QuestListGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/QuestListGui.cpp` (909 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from QuestListGui import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlTSCoreDefine import *  # noqa: F403 (it is fine)
from DboTSCoreDefine import *  # noqa: F403 (it is fine)

# shared
from QuestTextDataTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# simulation
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlParty import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

from NtlStorageManager import *  # noqa: F403 (it is fine)
from NtlStorageGroupQuest import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# gui
from GuiUtil import *  # noqa: F403 (it is fine)

# dbo
from DialogManager import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from QuestGui import *  # noqa: F403 (it is fine)
from QuestIndicatorGui import *  # noqa: F403 (it is fine)
from QuestInventoryGui import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)

from GUISoundDefine import *  # noqa: F403 (it is fine)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Size Define
QUESTLIST_X = 13
QUESTLIST_Y = 38
QUESTLIST_WIDTH = 234
QUESTLIST_HEIGHT = 240
QUESTLIST_LINE_HEIGHT = 20
QUESTLIST_LINE_MARGIN = 5
QUESTLIST_CHILD_XMARGIN = 0
QUESTLIST_SCROLLBAR_WIDTH = 12
QUESTLIST_SCROLLBAR_BTN_WIDTH = 12
QUESTLIST_SCROLLBAR_BTN_HEIGHT = 19
QUESTLIST_SCROLLBAR_SLIDER = 39

QUEST_REGIONNODE_BUTTON_X = 1
QUEST_REGIONNODE_BUTTON_Y = 1
QUEST_REGIONNODE_BUTTON_WIDTH = 18
QUEST_REGIONNODE_BUTTON_HEIGHT = 18

QUEST_REGIONNODE_TITLE_X = 23
QUEST_REGIONNODE_TITLE_Y = 1
QUEST_REGIONNODE_TITLE_WIDTH = 196
QUEST_REGIONNODE_TITLE_HEIGHT = 20

QUEST_QUESTNODE_BACK_X = 1
QUEST_QUESTNODE_BACK_Y = 0
QUEST_QUESTNODE_BACK_WIDTH = 203
QUEST_QUESTNODE_BACK_HEIGHT = 20

QUEST_QUESTNODE_SHARE_X = 3
QUEST_QUESTNODE_SHARE_Y = 3
QUEST_QUESTNODE_SHARE_WIDTH = 15
QUEST_QUESTNODE_SHARE_HEIGHT = 15

QUEST_QUESTNODE_STATE_X = 20
QUEST_QUESTNODE_STATE_Y = 3
QUEST_QUESTNODE_STATE_WIDTH = 15
QUEST_QUESTNODE_STATE_HEIGHT = 15

QUEST_QUESTNODE_INDICATOR_X = 204
QUEST_QUESTNODE_INDICATOR_Y = 4
QUEST_QUESTNODE_INDICATOR_WIDTH = 12
QUEST_QUESTNODE_INDICATOR_HEIGHT = 12

QUESTNODE_DOWNCOORD_DIFFX = 0
QUESTNODE_DOWNCOORD_DIFFY = 1
QUESTNODE_TEXT_X = 38

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CQuestListGui

def __init__(self, arg1):
    super().__init__()  # was a C++ initializer list: m_pQuestList( NULL ), m_pbtnClose( NULL ), m_pQuestGui( NULL ), m_pstbTitle( NULL ), m_pstbInventoryTitle( NULL ), m_pQuestInventory( NULL )


def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui( pName ), m_pQuestList( NULL ), m_pbtnClose( NULL ), m_pQuestGui( NULL ), m_pstbTitle( NULL ), m_pstbInventoryTitle( NULL ), m_pQuestInventory( NULL )


def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, pQuestGui) -> "RwBool":
    NTL_FUNCTION( "CQuestListGui::Create" )

    m_questCounter = 0

    if not CNtlPLGui.Create( "", "gui\\QuestList.srf", "gui\\QuestList.frm" ):
        NTL_RETURN( False )

    CNtlPLGui.CreateComponents( GetNtlGuiManager().GetGuiManager() )

    m_pThis = (gui.CDialog*)GetComponent( "dlgMain" )
    m_pbtnClose = (gui.CButton*)GetComponent( "btnExit" )
    m_pstbTitle = (gui.CStaticBox*)GetComponent( "stbTitle" )
    m_pstbNoQuest = (gui.CStaticBox*)GetComponent( "stbNoQuest" )
    m_pstbQuestTotalCount = (gui.CStaticBox*)GetComponent("stbQuestTotalCount")
    m_pstbInventoryTitle = (gui.CStaticBox*)GetComponent( "stbInventoryTitle" )
    m_pBtnHelp = (gui.CButton*)GetComponent("btnHelp")

    m_slotClickedBtnHelp = m_pBtnHelp.SigClicked().Connect( self, CQuestListGui.OnClickedBtnHelp )
    m_slotClickExitButton = m_pbtnClose.SigClicked().Connect( self, CQuestListGui.OnClickExitButton )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect( self, CQuestListGui.OnCaptureMouseDown )
    m_slotCaptureWheelMove = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect( self, CQuestListGui.OnCaptureWheelMove )

    m_pQuestList = NTL_NEW CQuestList( pQuestGui )
    rect: "CRectangle" = None
    rect.SetRectWH( QUESTLIST_X, QUESTLIST_Y, QUESTLIST_WIDTH, QUESTLIST_HEIGHT )
    if not m_pQuestList.Create( rect, m_pThis, QUESTLIST_LINE_HEIGHT, QUESTLIST_LINE_MARGIN, QUESTLIST_CHILD_XMARGIN, QUESTLIST_SCROLLBAR_WIDTH ):
        NTL_RETURN( False )

    # QuestInventory
    m_pQuestInventory = NTL_NEW CQuestInventoryGui
    m_pQuestInventory.Create( self )

    Show( False )

    m_pQuestGui = pQuestGui

    m_pstbTitle.SetText( GetDisplayStringManager().GetString( "DST_QUESTLIST_TITLE" ) )

    m_pstbQuestTotalCount.SetMargin(m_pstbTitle.GetFitWidthToString() * 2, 0)
    #m_pstbQuestTotalCount->SetText("( 0 / 20 )");
    m_pstbQuestTotalCount.Format(L"( %i / %i )", m_questCounter, eMAX_CAN_PROGRESS_QUEST_NUM)

    m_pstbInventoryTitle.SetText( GetDisplayStringManager().GetString( "DST_QUESTLIST_INVENTITLE" ) )
    m_pstbNoQuest.SetText( GetDisplayStringManager().GetString( "DST_QUESTLIST_NOQUEST" ) )
    m_pstbNoQuest.Show( True )

    LinkMsg( g_EventSobInfoUpdate, 0 )
    LinkMsg( g_EventPickedUpHide, 0 )
    LinkMsg( g_EventEnableItemIcon, 0 )
    LinkMsg( g_EventTSRemovingTMQQuest_Nfy, 0 )

    NTL_RETURN( True )

def Destroy(self, arg1) -> "VOID":
    m_pQuestInventory.Destroy()
    NTL_DELETE( m_pQuestInventory )

    m_pQuestList.Destroy()
    NTL_DELETE( m_pQuestList )

    UnLinkMsg( g_EventSobInfoUpdate )
    UnLinkMsg( g_EventPickedUpHide )
    UnLinkMsg( g_EventEnableItemIcon )
    UnLinkMsg( g_EventTSRemovingTMQQuest_Nfy )

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def SwitchDialog(self, bOpen) -> "RwInt32":
    m_pThis.Show( bOpen )

    if not bOpen:
        if GetInfoWndManager().GetRequestGui() == DIALOG_QUESTLIST:
            GetInfoWndManager().ShowInfoWindow( False )

    return 1

def GetQuestList(self, pList) -> "VOID":
    m_listRegion = m_pQuestList.GetRootNode().GetChildNodeAll()
    it: "CGuiLineTreeNode.LIST_LINENODE.iterator" = None

    for it in range(m_listRegion.begin(), m_listRegion.end()):
        m_listQuest = (*it).GetChildNodeAll()
        itq: "CGuiLineTreeNode.LIST_LINENODE.iterator" = None

        for itq in range(m_listQuest.begin(), m_listQuest.end()):
            pQuestNode = CQuestNode( *itq )
            stQuestData: "stQUESTLISTDATA" = None
            stQuestData.m_TSKey = pQuestNode.GetQuestKey()
            stQuestData.m_uiSortType = pQuestNode.GetQuestSortType()

            pList.push_back( stQuestData )

def CancelIndicator(self, sTSKey, bAuto) -> "VOID":
    m_listRegion = m_pQuestList.GetRootNode().GetChildNodeAll()
    it: "CGuiLineTreeNode.LIST_LINENODE.iterator" = None

    for it in range(m_listRegion.begin(), m_listRegion.end()):
        m_listQuest = (*it).GetChildNodeAll()
        itq: "CGuiLineTreeNode.LIST_LINENODE.iterator" = None

        for itq in range(m_listQuest.begin(), m_listQuest.end()):
            pQuestNode = CQuestNode( *itq )

            if pQuestNode.GetQuestKey().tID == sTSKey.tID:
                pQuestNode.SetDownIndicatorBtn( False )
                CNtlSLEventGenerator.HideIndicator( sTSKey )

                if not GetNtlWorldConcept().IsActivePlayConcept( WORLD_PLAY_TIME_MACHINE ) and not bAuto:
                    GetAlarmManager().AlarmMessage( "DST_QUEST_INDICATOR_CANNOT_ADD_INDICATE_ITEM" )

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventRegQuest_Nfy:
        m_pQuestList.RegistQuest( msg.pData )
        m_pstbQuestTotalCount.Format(L" ( %i / %i )", m_questCounter += 1, eMAX_CAN_PROGRESS_QUEST_NUM)

        if m_pstbNoQuest.IsVisible():
            m_pstbNoQuest.Show( False )
    elif msg.Id == g_EventUnregQuest_Nfy:
        pData = SNtlEventUnregQuest_Nfy( msg.pData )

        m_pQuestList.UnRegistQuest( pData.sTSKey.tID )
        m_pstbQuestTotalCount.Format(L" ( %i / %i )", m_questCounter -= 1, eMAX_CAN_PROGRESS_QUEST_NUM)

        if not m_pQuestList.GetRootNode().IsChildExist() and not m_pstbNoQuest.IsVisible():
            m_pstbNoQuest.Show( True )
    elif msg.Id == g_EventTSRemovingTMQQuest_Nfy:
        pData = SNtlEventTSRemovingTMQQuest_Nfy( msg.pData )

        m_pQuestList.UnRegistQuest( pData.tRmvTSId )
        m_pstbQuestTotalCount.Format(L" ( %i / %i )", m_questCounter -= 1, eMAX_CAN_PROGRESS_QUEST_NUM)

        if not m_pQuestList.GetRootNode().IsChildExist() and not m_pstbNoQuest.IsVisible():
            m_pstbNoQuest.Show( True )
    elif msg.Id == g_EventUpdateQuestState_Nfy:
        m_pQuestList.UpdateState( msg.pData )
    elif msg.Id == g_EventChangeWorldConceptState:
        pData = SNtlEventWorldConceptState( msg.pData )

        if pData.eWorldConcept == WORLD_PLAY_RANK_BATTLE or pData.eWorldConcept == WORLD_PLAY_TIME_MACHINE:
            if pData.uiState == WORLD_STATE_EXIT:
                RestoreIndicator()
    else:
        m_pQuestInventory.HandleEvents( msg )

def ClearIndicator(self, arg1) -> "VOID":
    m_listRegion = m_pQuestList.GetRootNode().GetChildNodeAll()
    it: "CGuiLineTreeNode.LIST_LINENODE.iterator" = None

    for it in range(m_listRegion.begin(), m_listRegion.end()):
        m_listQuest = (*it).GetChildNodeAll()
        itq: "CGuiLineTreeNode.LIST_LINENODE.iterator" = None

        for itq in range(m_listQuest.begin(), m_listQuest.end()):
            pQuestNode = CQuestNode( *itq )

            pQuestNode.SetEnableIndicatorBtn( False )

def RestoreIndicator(self, arg1) -> "VOID":
    m_listRegion = m_pQuestList.GetRootNode().GetChildNodeAll()
    it: "CGuiLineTreeNode.LIST_LINENODE.iterator" = None

    for it in range(m_listRegion.begin(), m_listRegion.end()):
        m_listQuest = (*it).GetChildNodeAll()
        itq: "CGuiLineTreeNode.LIST_LINENODE.iterator" = None

        for itq in range(m_listQuest.begin(), m_listQuest.end()):
            pQuestNode = CQuestNode( *itq )
            pQuestNode.SetEnableIndicatorBtn( True )

            if pQuestNode.IsReservedIndicator():
                pQuestNode.SetDownIndicatorBtn( True )

def OnClickExitButton(self, pComponent) -> "VOID":
    if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_QUEST_WND_CLOSE_BTN ):
        return

    GetDialogManager().CloseDialog( DIALOG_QUESTLIST )

def OnClickedBtnHelp(self, pComponent) -> "VOID":
    CDboEventGenerator.OpenHelpContent( DIALOG_QUESTLIST )

def OnCaptureMouseDown(self, key) -> "VOID":
    CAPTURE_MOUSEDOWN_RAISE( DIALOG_QUESTLIST, key.m_fX, key.m_fY )

def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> "VOID":
    CAPTURE_MOUSEWHEELMOVE_SCROLLBAR( IsShow(), m_pQuestList.GetParentGui(), m_pQuestList.GetParentGui(), m_pQuestList.GetScrollBar(), sDelta, pos )


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CQuestList

def __init__(self, pQuestGui):
    m_pQuestGui = pQuestGui

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this


def Create(self, rect, pParent, nLineHeight, nLineMargin, nChildXMargin, nScrollBarWidth) -> "RwBool":
    if not CGuiLineTree.Create( rect, pParent, nLineHeight, nLineMargin, nChildXMargin, nScrollBarWidth ):
        return False

    m_pScroll.AddSurfaceLayout( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfScrollLayout" ) )
    m_pScroll.AddSurfaceSlider( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfScrollMedium" ) )
    m_pScroll.GetDecreaseButton().AddSurfaceUp( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfScrollPrevBtnUp" ) )
    m_pScroll.GetDecreaseButton().AddSurfaceDown( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfScrollPrevBtnDown" ) )
    m_pScroll.GetDecreaseButton().AddSurfaceFocus( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfScrollPrevBtnFoc" ) )
    m_pScroll.GetIncreaseButton().AddSurfaceUp( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfScrollNextBtnUp" ) )
    m_pScroll.GetIncreaseButton().AddSurfaceDown( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfScrollNextBtnDown" ) )
    m_pScroll.GetIncreaseButton().AddSurfaceFocus( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfScrollNextBtnUp" ) )
    m_pScroll.SetButtonSize( QUESTLIST_SCROLLBAR_BTN_WIDTH, QUESTLIST_SCROLLBAR_BTN_HEIGHT )
    m_pScroll.SetSliderSize( QUESTLIST_SCROLLBAR_WIDTH, QUESTLIST_SCROLLBAR_SLIDER )

    return True

def RegistQuest(self, pData) -> "VOID":
    pAddData = SNtlEventRegQuest_Nfy( pData )

    # 같은 아이디가 있다면 먼저 지운다.///////////////////
    UnRegistQuest( pAddData.sTSKey.tID )
    #/////////////////////////////////////////////////////

    pQuestTextTable = API_GetTableContainer().GetQuestTextDataTable()
    pQuestNodeText = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( pAddData.uiQuestTitle ) )

    wstr1: "str" = None

    match pAddData.eQuestSortType:
        case eQUEST_SORT_TYPE_TASK:
            pRegionNodeText = sQUEST_TEXT_DATA_TBLDAT( pQuestTextTable.FindData( pAddData.uiQuestAreaName ) )

            if pRegionNodeText:
                wstr1 = pRegionNodeText.wstrText
            else:
                if pAddData.uiQuestAreaName != INVALID_TBLIDX:
                    wBuf = [None] * 256  # was WCHAR[256]
                    swprintf_s( wBuf, 256, L"%u QuestTextData is Missing", pAddData.uiQuestAreaName )
                    wstr1 = wBuf
        break
        case eQUEST_SORT_TYPE_SCENARIO:
            wstr1 = GetDisplayStringManager().GetString( "DST_QUEST_CAT_SCENARIO" )
        break
        case eQUEST_SORT_TYPE_TIMEMACHINE:
            wstr1 = GetDisplayStringManager().GetString( "DST_QUEST_CAT_TIMEMACHINE" )
        break
        case eQUEST_SORT_TYPE_CHANGEJOB:
            wstr1 = GetDisplayStringManager().GetString( "DST_QUEST_CAT_JOBCHANGE" )
        break
        case eQUEST_SORT_TYPE_DRAGONBALL:
            wstr1 = GetDisplayStringManager().GetString( "DST_QUEST_CAT_DRAGONBALL" )
        break
        case eQUEST_SORT_TYPE_TIMELEAPQUEST:
            wstr1 = GetDisplayStringManager().GetString( "DST_QUEST_CAT_TLQ" )
        break
        case eQUEST_SORT_TYPE_SYSTEM:
            wstr1 = GetDisplayStringManager().GetString("DST_QUEST_CAT_SYSTEM")
        break
        case eQUEST_SORT_TYPE_EVENT:
            wstr1 = GetDisplayStringManager().GetString("DST_QUEST_CAT_EVENT")
        break
        case eQUEST_SORT_TYPE_ELITE:
            wstr1 = GetDisplayStringManager().GetString("DST_QUEST_CAT_ELITE")
        break
        case _:
            wstr1 = L"QuestSortTypeError"
        break

    nID = RegionNameToID( wstr1 )
    pRegionNode = CRegionNode( FindNode( nID ) )

    wstr2: "str" = None
    if pQuestNodeText:
        wstr2 = pQuestNodeText.wstrText
    else:
        if pAddData.uiQuestTitle != INVALID_TBLIDX:
            wBuf = [None] * 256  # was WCHAR[256]
            swprintf_s( wBuf, 256, L"%u QuestTextData is Missing", pAddData.uiQuestTitle )
            wstr2 = wBuf

    pQuestNode = NTL_NEW CQuestNode( self, pAddData.sTSKey, wstr2, pAddData.eQuestSortType, pAddData.uiQuestState, pAddData.bQuestShare, pAddData.bNewRegister )

    if pRegionNode:
        pRegionNode.AddChildNode( pQuestNode )
    else:
        pRegionNode = NTL_NEW CRegionNode( self, nID, wstr1 )  # strText1 <- pRegionNodeText->wstrText
        pRegionNode.AddChildNode( pQuestNode )
        AddNode( pRegionNode )

    pRegionNode.Expand( True )

    # If it is new or registered in the last game, it is automatically registered.

    pGroupQuest = GetNtlStorageManager().GetStorageGroup( eNTL_STORAGE_GROUP_QUEST )
    pMemoryData = pGroupQuest.GetQuestData( pAddData.sTSKey.tID )

    if pAddData.bNewRegister or ( pMemoryData and pMemoryData.bIsIndicated ):
        pQuestNode.SetDownIndicatorBtn( True )
        ToggleIndicator( pAddData.sTSKey, True, True )

def UnRegistQuest(self, tID) -> "VOID":
    pQuestNode = CQuestNode( FindNode( tID ) )

    if not pQuestNode:
        return

    pRegionNode = CRegionNode( pQuestNode.GetParentNode() )

    pRegionNode.DeleteChildNode( tID )

    if not pRegionNode.IsChildExist():
        m_pRootNode.DeleteChildNode( pRegionNode.GetID() )

def UpdateState(self, pData) -> "VOID":
    pUpdateData = SNtlEventUpdateQuestState_Nfy( pData )

    pNode = CQuestNode( FindNode( pUpdateData.sTSKey.tID ) )
    if pNode:
        pNode.SetState( pUpdateData.uiQuestState )

def ToggleIndicator(self, stTSKey, bToggle, bAuto=True */) -> "VOID":
    if bToggle:
        CNtlSLEventGenerator.ShowIndicator( stTSKey, bAuto )
    else:
        CNtlSLEventGenerator.HideIndicator( stTSKey )

def RegionNameToID(self, wstrRegion) -> "RwInt32":
    sRegionID = 0x00010000  # QuestID는 Short;

    it: "MAP_REGIONID.iterator" = None

    it = m_mapRegionID.find( wstrRegion )

    if it != m_mapRegionID.end():
        return (*it).second
    else:
        m_mapRegionID[wstrRegion] = sRegionID
        return sRegionID += 1

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CRegionNode

def __init__(self, pTree, nRegionID, wstrRegionName):
    super().__init__()  # was a C++ initializer list: CGuiLineTreeNode( pTree, nRegionID ), m_pbtnExpand( NULL ), m_pbtnReduce( NULL )
    rect: "CRectangle" = None

    rect.SetRectWH( QUEST_REGIONNODE_TITLE_X, QUEST_REGIONNODE_TITLE_Y, QUEST_REGIONNODE_TITLE_WIDTH, QUEST_REGIONNODE_TITLE_HEIGHT )
    m_pstbTitle = NTL_NEW gui.CStaticBox( rect, pTree.GetParentGui(), GetNtlGuiManager().GetSurfaceManager() )
    m_pstbTitle.SetTextColor( QUEST_TITLE_COLOR )
    m_pstbTitle.SetText( gui.GetHtmlFromMemoryString( wstrRegionName.c_str(), wstrRegionName.size() ).c_str() )
    if m_pstbTitle.GetFitWidthToString() > m_pstbTitle.GetWidth():
        m_pstbTitle.SetToolTip( m_pstbTitle.GetText() )
    else:
        m_pstbTitle.DeleteToolTip()

    rect.SetRectWH( QUEST_REGIONNODE_BUTTON_X, QUEST_REGIONNODE_BUTTON_Y, QUEST_REGIONNODE_BUTTON_WIDTH, QUEST_REGIONNODE_BUTTON_HEIGHT )
    m_pbtnExpand = NTL_NEW gui.CButton( rect, str(),pTree.GetParentGui(), GetNtlGuiManager().GetSurfaceManager() )
    m_pbtnExpand.AddSurfaceUp( GetNtlGuiManager().GetSurfaceManager().GetSurface( "QuestList.srf", "srfExpandBtnUp" ) )
    m_pbtnExpand.AddSurfaceFocus( GetNtlGuiManager().GetSurfaceManager().GetSurface( "QuestList.srf", "srfExpandBtnFoc" ) )
    m_pbtnExpand.AddSurfaceDown( GetNtlGuiManager().GetSurfaceManager().GetSurface( "QuestList.srf", "srfExpandBtnDown" ) )

    m_pbtnReduce = NTL_NEW gui.CButton( rect, str(),pTree.GetParentGui(), GetNtlGuiManager().GetSurfaceManager() )
    m_pbtnReduce.AddSurfaceUp( GetNtlGuiManager().GetSurfaceManager().GetSurface( "QuestList.srf", "srfReduceBtnUp" ) )
    m_pbtnReduce.AddSurfaceFocus( GetNtlGuiManager().GetSurfaceManager().GetSurface( "QuestList.srf", "srfReduceBtnFoc" ) )
    m_pbtnReduce.AddSurfaceDown( GetNtlGuiManager().GetSurfaceManager().GetSurface( "QuestList.srf", "srfReduceBtnDown" ) )

    m_pbtnExpand.SetToolTip( str( GetDisplayStringManager().GetString( "DST_QUEST_SHOW_QUEST_CATALOG" ) ) )
    m_pbtnReduce.SetToolTip( str( GetDisplayStringManager().GetString( "DST_QUEST_HIDE_QUEST_CATALOG" ) ) )

    m_slotClickExpand = m_pbtnExpand.SigClicked().Connect( self, CRegionNode.OnClickExpand )
    m_slotClickReduce = m_pbtnReduce.SigClicked().Connect( self, CRegionNode.OnClickReduce )

def __del__(self, arg1):
    NTL_DELETE( m_pbtnExpand )
    NTL_DELETE( m_pbtnReduce )
    NTL_DELETE( m_pstbTitle )

def ShowProc(self, arg1) -> "VOID":
    CGuiLineTreeNode.ShowProc()

    m_pstbTitle.Show( True )
    if IsExpand():
        m_pbtnReduce.Show( True )
        m_pbtnExpand.Show( False )
    else:
        m_pbtnExpand.Show( True )
        m_pbtnReduce.Show( False )

    m_pbtnExpand.SetPosition( m_nPosX + QUEST_REGIONNODE_BUTTON_X, m_nPosY + QUEST_REGIONNODE_TITLE_Y )
    m_pbtnReduce.SetPosition( m_nPosX + QUEST_REGIONNODE_BUTTON_X, m_nPosY + QUEST_REGIONNODE_TITLE_Y )
    m_pstbTitle.SetPosition( m_nPosX + QUEST_REGIONNODE_TITLE_X, m_nPosY + QUEST_REGIONNODE_TITLE_Y )

def HideProc(self, arg1) -> "VOID":
    CGuiLineTreeNode.HideProc()

    m_pstbTitle.Show( False )
    m_pbtnExpand.Show( False )
    m_pbtnReduce.Show( False )

def Expand(self, bExpand) -> "VOID":
    if bExpand:
        CGuiLineTreeNode.Expand( True )
    else:
        CGuiLineTreeNode.Expand( False )

def OnClickExpand(self, pComponent) -> "VOID":
    CGuiLineTreeNode.Expand( True )
    m_pbtnReduce.ShowToolTip( True )

def OnClickReduce(self, pComponent) -> "VOID":
    CGuiLineTreeNode.Expand( False )
    m_pbtnExpand.ShowToolTip( True )

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# CQuestNode

def __init__(self, pTree, stTSKey, wstrTitle, uiType, uiState, bShare, bIsNew):
    super().__init__()  # was a C++ initializer list: CGuiLineTreeNode( pTree, (RwInt32)stTSKey.tID ), m_pbtnIndicator( NULL ), m_pbtnTitle( NULL ), m_bShare( bShare ),
    m_dwClickTime( 0 ), m_ppnlState( None ), m_uiState( 0xffffffff ), m_bReserveIndicator( False )
    rect: "CRectangle" = None
    rect.SetRectWH( QUEST_QUESTNODE_BACK_X, QUEST_QUESTNODE_BACK_Y, QUEST_QUESTNODE_BACK_WIDTH, QUEST_QUESTNODE_BACK_HEIGHT )
    m_pbtnTitle = NTL_NEW gui.CButton( rect, str(), pTree.GetParentGui(), GetNtlGuiManager().GetSurfaceManager() )
    m_pbtnTitle.AddSurfaceUp( GetNtlGuiManager().GetSurfaceManager().GetSurface( "QuestList.srf", "srfQuestItemBack" ) )
    m_pbtnTitle.AddSurfaceDown( GetNtlGuiManager().GetSurfaceManager().GetSurface( "QuestList.srf", "srfQuestItemBack" ) )
    m_pbtnTitle.AddSurfaceFocus( GetNtlGuiManager().GetSurfaceManager().GetSurface( "QuestList.srf", "srfQuestItemBackFoc" ) )
    m_pbtnTitle.SetTextDownCoordDiff( QUESTNODE_DOWNCOORD_DIFFX, QUESTNODE_DOWNCOORD_DIFFY )
    m_pbtnTitle.SetTextCoord( QUESTNODE_TEXT_X, 0 )
    m_pbtnTitle.SetTextStyle( COMP_TEXT_LEFT )

    # 새로 생긴 녀석이거나, 이전 게임에서 새로 생긴 후 한번도 안내를 보지 않았으면 새퀘스트 처리
    pGroupQuest = GetNtlStorageManager().GetStorageGroup( eNTL_STORAGE_GROUP_QUEST )
    pMemoryData = pGroupQuest.GetQuestData( stTSKey.tID )
    m_wstrTitle = gui.GetHtmlFromMemoryString( wstrTitle.c_str(), wstrTitle.size() )
    if bIsNew or ( pMemoryData and pMemoryData.bIsNew ):
        m_pbtnTitle.SetTextUpColor( INFOCOLOR_7 )
        m_pbtnTitle.SetText( m_wstrTitle.c_str() )
        m_bIsNew = True

        if bIsNew:
            pGroupQuest.NewQuest( stTSKey.tID, True )
    else:
        m_pbtnTitle.SetTextUpColor( INFOCOLOR_0 )
        m_pbtnTitle.SetText( m_wstrTitle.c_str() )
        m_bIsNew = False
    m_pbtnTitle.ApplyText()

    if m_pbtnTitle.GetTextComponent().GetFitWidthToString() > m_pbtnTitle.GetTextComponent().GetWidth():
        m_pbtnTitle.SetToolTip( m_wstrTitle.c_str() )
    else:
        m_pbtnTitle.DeleteToolTip()

    rect.SetRectWH( QUEST_QUESTNODE_INDICATOR_X, QUEST_QUESTNODE_INDICATOR_Y, QUEST_QUESTNODE_INDICATOR_WIDTH, QUEST_QUESTNODE_INDICATOR_HEIGHT )
    m_pbtnIndicator = NTL_NEW gui.CButton( rect, str(), pTree.GetParentGui(), GetNtlGuiManager().GetSurfaceManager(), True )
    m_pbtnIndicator.AddSurfaceUp( GetNtlGuiManager().GetSurfaceManager().GetSurface( "QuestList.srf", "srfQuestIndicatorUp" ) )
    m_pbtnIndicator.AddSurfaceDown( GetNtlGuiManager().GetSurfaceManager().GetSurface( "QuestList.srf", "srfQuestIndicatorDown" ) )
    m_pbtnIndicator.AddSurfaceFocus( GetNtlGuiManager().GetSurfaceManager().GetSurface( "QuestList.srf", "srfQuestIndicatorFoc" ) )
    m_pbtnIndicator.SetToolTip( str( GetDisplayStringManager().GetString( "DST_QUEST_INDICATOR" ) ) )

    pWorldConcept = GetNtlWorldConcept()
    if pWorldConcept.IsActivePlayConcept( WORLD_PLAY_TIME_MACHINE ):
        m_pbtnIndicator.Enable( False )

    rect.SetRectWH( QUEST_QUESTNODE_SHARE_X, QUEST_QUESTNODE_SHARE_Y, QUEST_QUESTNODE_SHARE_WIDTH, QUEST_QUESTNODE_SHARE_HEIGHT )
    m_pbtnShare = NTL_NEW gui.CButton( rect, str(), pTree.GetParentGui(), GetNtlGuiManager().GetSurfaceManager() )
    m_pbtnShare.AddSurfaceUp( GetNtlGuiManager().GetSurfaceManager().GetSurface( "QuestList.srf", "srfQuestShareBtnUp" ) )
    m_pbtnShare.AddSurfaceDown( GetNtlGuiManager().GetSurfaceManager().GetSurface( "QuestList.srf", "srfQuestShareBtnDown" ) )
    m_pbtnShare.AddSurfaceFocus( GetNtlGuiManager().GetSurfaceManager().GetSurface( "QuestList.srf", "srfQuestShareBtnFoc" ) )
    m_pbtnShare.SetToolTip( str( GetDisplayStringManager().GetString( "DST_QUEST_SHARE" ) ) )

    rect.SetRectWH( QUEST_QUESTNODE_STATE_X, QUEST_QUESTNODE_STATE_Y, QUEST_QUESTNODE_STATE_WIDTH, QUEST_QUESTNODE_STATE_HEIGHT )
    m_ppnlState = NTL_NEW gui.CPanel( rect, pTree.GetParentGui(), GetNtlGuiManager().GetSurfaceManager() )

    m_slotTitleClick = m_pbtnTitle.SigClicked().Connect( self, CQuestNode.OnTitleClick )
    m_slotShareClick = m_pbtnShare.SigClicked().Connect( self, CQuestNode.OnClickShare )
    m_slotToggleIndicator = m_pbtnIndicator.SigToggled().Connect( self, CQuestNode.OnToggleIndicator )
    m_slotTitlePressed = m_pbtnTitle.SigPressed().Connect( self, CQuestNode.OnPressedCommand )
    m_slotTitleReleased = m_pbtnTitle.SigReleased().Connect( self, CQuestNode.OnReleasedCommand )

    # Key Data 입력.
    m_TSKey = stTSKey
    m_uiSortType = uiType
    SetState( uiState )

    LinkMsg( g_EventPartyUpdateValue, 0 )
    LinkMsg( g_EventShowQuestWindow_Nfy )

def __del__(self, arg1):
    UnLinkMsg( g_EventPartyUpdateValue )
    UnLinkMsg( g_EventShowQuestWindow_Nfy )

    NTL_DELETE( m_pbtnShare )
    NTL_DELETE( m_pbtnIndicator )
    NTL_DELETE( m_pbtnTitle )
    NTL_DELETE( m_ppnlState )

def SetState(self, uiState) -> "VOID":
    if uiState == m_uiState:
        return

    m_uiState = uiState

    m_ppnlState.GetSurface().clear()

    if uiState & eTS_PROG_STATE_PROGRESS_FAILED:
        m_ppnlState.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "QuestList.srf", "srfQuestStateFail" ) )
        m_ppnlState.SetToolTip( GetDisplayStringManager().GetString( "DST_QUESTLIST_TIP_FAILD_QUEST" ) )
    elif uiState & eTS_PROG_STATE_ERROR_BLOCK:
        m_ppnlState.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "QuestList.srf", "srfQuestStateFail" ) )
        m_ppnlState.SetToolTip( GetDisplayStringManager().GetString( "DST_QUESTLIST_TIP_ERROR_BLOCK" ) )
    elif uiState & eTS_PROG_STATE_CLEARED:
        m_ppnlState.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "QuestList.srf", "srfQuestStateReward" ) )
        m_ppnlState.SetToolTip( GetDisplayStringManager().GetString( "DST_QUESTLIST_TIP_CLEARD_QUEST" ) )
    else:
        m_ppnlState.AddSurface( GetNtlGuiManager().GetSurfaceManager().GetSurface( "QuestList.srf", "srfQuestStateProgress" ) )
        m_ppnlState.SetToolTip( GetDisplayStringManager().GetString( "DST_QUESTLIST_TIP_PROGRESS_QUEST" ) )

def HandleEvents(self, msg) -> "VOID":
    if msg.Id == g_EventPartyUpdateValue:
        pData = SNtlEventPartyUpdateValue( msg.pData )

        if pData.iValueType == PMT_PARTY_MEMBER_ADD or pData.iValueType == PMT_PARTY_MEMBER_DEL or pData.iValueType == PMT_PARTY_LEAVE:
            if m_bShow:
                if CanShowShareButton():
                    m_pbtnShare.Show( True )
                else:
                    m_pbtnShare.Show( False )
    elif msg.Id == g_EventShowQuestWindow_Nfy:
        pData = SNtlEventShowQuestWindow_Nfy( msg.pData )

        if pData.sTSKey.tID == m_TSKey.tID and m_bIsNew:
            m_pbtnTitle.SetTextUpColor( INFOCOLOR_0 )
            m_pbtnTitle.SetText( m_wstrTitle.c_str() )
            m_pbtnTitle.ApplyText()

            pGroupQuest = GetNtlStorageManager().GetStorageGroup( eNTL_STORAGE_GROUP_QUEST )
            pGroupQuest.NewQuest( m_TSKey.tID, False )
            m_bIsNew = False

def SetDownIndicatorBtn(self, bDown) -> "VOID":
    m_pbtnIndicator.SetDown( bDown )

def SetEnableIndicatorBtn(self, bEnable) -> "VOID":
    m_pbtnIndicator.Enable( bEnable )

def IsIndicatorBtnDown(self, arg1) -> "RwBool":
    return m_pbtnIndicator.IsDown()

def CanShowShareButton(self, arg1) -> "RwBool":
    if not m_bShare:
        return False

    if GetNtlSLGlobal().GetSobAvatar().GetParty().GetMemberCount() <= 1:
        return False

    return True

def ShowProc(self, arg1) -> "VOID":
    CGuiLineTreeNode.ShowProc()  # m_nPosY 계산

    if CanShowShareButton():
        m_pbtnShare.Show( True )
    else:
        m_pbtnShare.Show( False )

    m_pbtnIndicator.Show( True )
    m_pbtnTitle.Show( True )
    m_ppnlState.Show( True )

    m_pbtnIndicator.SetPosition( m_nPosX + QUEST_QUESTNODE_INDICATOR_X, m_nPosY + QUEST_QUESTNODE_INDICATOR_Y )
    m_pbtnTitle.SetPosition( m_nPosX + QUEST_QUESTNODE_BACK_X, m_nPosY + QUEST_QUESTNODE_BACK_Y )
    m_pbtnShare.SetPosition( m_nPosX + QUEST_QUESTNODE_SHARE_X, m_nPosY + QUEST_QUESTNODE_SHARE_Y )
    m_ppnlState.SetPosition( m_nPosX + QUEST_QUESTNODE_STATE_X, m_nPosY + QUEST_QUESTNODE_STATE_Y )

def HideProc(self, arg1) -> "VOID":
    CGuiLineTreeNode.HideProc()

    m_pbtnShare.Show( False )
    m_pbtnIndicator.Show( False )
    m_pbtnTitle.Show( False )
    m_ppnlState.Show( False )

def OnToggleIndicator(self, pComponent, bToggle) -> "VOID":
    CQuestList( m_pMgr ).ToggleIndicator( m_TSKey, bToggle, False )

def OnTitleClick(self, pComponent) -> "VOID":
    CNtlSLEventGenerator.ShowQuestWindow( m_TSKey )

def OnClickShare(self, pComponent) -> "VOID":
    dwTime = GetTickCount()

    if dwTime - m_dwClickTime <= 5000:
        return

    m_dwClickTime = dwTime

    CNtlSLEventGenerator.QuestShare_Nfy( m_TSKey )

def OnPressedCommand(self, pComponent) -> "VOID":
    rect = m_pbtnIndicator.GetPosition()
    m_pbtnIndicator.SetPosition( rect.left + QUESTNODE_DOWNCOORD_DIFFX, rect.top + QUESTNODE_DOWNCOORD_DIFFY )

def OnReleasedCommand(self, pComponent) -> "VOID":
    rect = m_pbtnIndicator.GetPosition()
    m_pbtnIndicator.SetPosition( rect.left - QUESTNODE_DOWNCOORD_DIFFX, rect.top - QUESTNODE_DOWNCOORD_DIFFY )

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
