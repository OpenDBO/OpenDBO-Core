# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/HelpWindowGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/HelpWindowGui.cpp` (676 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from CEventHandler import *  # noqa: F403 (it is fine)

# gui
from gui_define import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# framework
from NtlApplication import *  # noqa: F403 (it is fine)

# simulation
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlOtherParam import *  # noqa: F403 (it is fine)

# table
from HelpTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# dbo
from DboGlobal import *  # noqa: F403 (it is fine)
from DboDef import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from HelpWindowGui import *  # noqa: F403 (it is fine)

# etc

# define
dHELPWINDOW_LIST_SCROLL_WIDTH = 12
dHELPWINDOW_LIST_SCROLL_HEIGHT = 19
dHELPWINDOW_LIST_SLIDER_WIDTH = 12
dHELPWINDOW_LIST_SLIDER_HEIGHT = 39

dHELPWINDOW_CATEGORY_TITLE_X = 22
dHELPWINDOW_CATEGORY_TITLE_Y = 3
dHELPWINDOW_CATEGORY_TITLE_WIDTH = 196
dHELPWINDOW_CATEGORY_TITLE_HEGIHT = 20
dHELPWINDOW_CATEGORY_TITLE_COLOR = RGB(255, 210, 0)


dHELPWINDOW_CATEGORY_BUTTON_X = 0
dHELPWINDOW_CATEGORY_BUTTON_Y = 3
dHELPWINDOW_CATEGORY_BUTTON_WIDTH = 196
dHELPWINDOW_CATEGORY_BUTTON_HEIGHT = 20

dHELPWINDOW_CATEGORY_BUTTON_COLOR = RGB(255, 255, 255)
dHELPWINDOW_CATEGORY_BUTTON_COLOR_EX = RGB(255, 219, 71)

dHELPWINDOW_CONTENT_BUTTON_X = 22
dHELPWINDOW_CONTENT_BUTTON_Y = 0
dHELPWINDOW_CONTENT_BUTTON_WIDTH = 244
dHELPWINDOW_CONTENT_BUTTON_HEIGHT = 20

dHELPWINDOW_CONTENT_BUTTON_TEXT_COORD_X = 10
dHELPWINDOW_CONTENT_BUTTON_TEXT_COORD_Y = 3

dHELPWINDOW_LIST_X = 20
dHELPWINDOW_LIST_Y = 122
dHELPWINDOW_LIST_WIDTH = 288
dHELPWINDOW_LIST_HEIGHT = 287

dHELPWINDOW_LIST_LINE_HEIGHT = 20
dHELPWINDOW_LIST_LINE_MARGIN = 4
dHELPWINDOW_LIST_CHILD_MARGIN_WIDTH = 0

#////////////////////////////////////////////////////////////////////////
# CHelpWindowList
#////////////////////////////////////////////////////////////////////////
def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, rect, pParent, nLineHeight, nLineMargin, nChildXMargin, nScrollBarWidth) -> "RwBool":
    if not CGuiLineTree.Create(rect, pParent, nLineHeight, nLineMargin, nChildXMargin, nScrollBarWidth):
        DBO_FAIL("Failed to create.")
        return False

    m_pScroll.AddSurfaceLayout( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfScrollLayout" ) )
    m_pScroll.AddSurfaceSlider( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfScrollMedium" ) )
    m_pScroll.GetDecreaseButton().AddSurfaceUp( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfScrollPrevBtnUp" ) )
    m_pScroll.GetDecreaseButton().AddSurfaceDown( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfScrollPrevBtnDown" ) )
    m_pScroll.GetDecreaseButton().AddSurfaceFocus( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfScrollPrevBtnFoc" ) )
    m_pScroll.GetIncreaseButton().AddSurfaceUp( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfScrollNextBtnUp" ) )
    m_pScroll.GetIncreaseButton().AddSurfaceDown( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfScrollNextBtnDown" ) )
    m_pScroll.GetIncreaseButton().AddSurfaceFocus( GetNtlGuiManager().GetSurfaceManager().GetSurface( "GameCommon.srf", "srfScrollNextBtnUp" ) )
    m_pScroll.SetButtonSize(dHELPWINDOW_LIST_SCROLL_WIDTH, dHELPWINDOW_LIST_SCROLL_HEIGHT)
    m_pScroll.SetSliderSize(dHELPWINDOW_LIST_SLIDER_WIDTH, dHELPWINDOW_LIST_SLIDER_HEIGHT)



    return True

def AddNode(self, pHelpTableData, bAddCategory, bAddContent) -> None:
    pParentNode = FindNode(pHelpTableData.byCategory)
    if bAddCategory and pParentNode == None:
        pParentNode = NTL_NEW CHelpWindowCategoryNode(self, pHelpTableData)
        CGuiLineTree.AddNode(pParentNode, GUILINETREE_ROOTNODE_ID)

    if pParentNode:
        pChildNode = pParentNode.FindChildNode(pHelpTableData.tblidx)
        if bAddContent and pChildNode == None:
            pChildNode = NTL_NEW CHelpWindowContentNode(self, pHelpTableData)
            CGuiLineTree.AddNode(pChildNode, pParentNode.GetID())

#////////////////////////////////////////////////////////////////////////
# CHelpWindowCategoryNode
#////////////////////////////////////////////////////////////////////////
def __init__(self, pMgr, pHelpTableData):
    super().__init__()  # was a C++ initializer list: CGuiLineTreeNode(pMgr, pHelpTableData->byCategory)
    ,m_pBtnExpand(None)
,m_pBtnReduce(None)
    rect: "CRectangle" = None

    rect.SetRectWH(dHELPWINDOW_CATEGORY_BUTTON_X, dHELPWINDOW_CATEGORY_BUTTON_Y, dHELPWINDOW_CATEGORY_BUTTON_WIDTH, dHELPWINDOW_CATEGORY_BUTTON_HEIGHT)
    m_pBtnExpand = NTL_NEW gui.CButton( rect, str(),pMgr.GetParentGui(), GetNtlGuiManager().GetSurfaceManager())
    m_pBtnExpand.AddSurfaceUp(GetNtlGuiManager().GetSurfaceManager().GetSurface("QuestList.srf", "srfExpandBtnUp"))
    m_pBtnExpand.AddSurfaceFocus(GetNtlGuiManager().GetSurfaceManager().GetSurface("QuestList.srf", "srfExpandBtnFoc"))
    m_pBtnExpand.AddSurfaceDown(GetNtlGuiManager().GetSurfaceManager().GetSurface("QuestList.srf", "srfExpandBtnDown"))
    m_pBtnExpand.SetTextStyle( COMP_TEXT_LEFT )
    m_pBtnExpand.SetTextCoord( 25, -2 )
    m_pBtnExpand.SetText( API_GetTableContainer().GetTextAllTable().GetHelpTbl().GetText(pHelpTableData.byCategory).c_str())
    m_pBtnExpand.SetTextFocusColor( dHELPWINDOW_CATEGORY_BUTTON_COLOR_EX )
    m_pBtnExpand.SetTextDownColor( dHELPWINDOW_CATEGORY_BUTTON_COLOR )
    m_pBtnExpand.SetTextUpColor( dHELPWINDOW_CATEGORY_BUTTON_COLOR )

    m_pBtnReduce = NTL_NEW gui.CButton(rect, str(),pMgr.GetParentGui(), GetNtlGuiManager().GetSurfaceManager())
    m_pBtnReduce.AddSurfaceUp(GetNtlGuiManager().GetSurfaceManager().GetSurface("QuestList.srf", "srfReduceBtnUp"))
    m_pBtnReduce.AddSurfaceFocus(GetNtlGuiManager().GetSurfaceManager().GetSurface("QuestList.srf", "srfReduceBtnFoc"))
    m_pBtnReduce.AddSurfaceDown(GetNtlGuiManager().GetSurfaceManager().GetSurface("QuestList.srf", "srfReduceBtnDown"))
    m_pBtnReduce.SetText( API_GetTableContainer().GetTextAllTable().GetHelpTbl().GetText(pHelpTableData.byCategory).c_str())
    m_pBtnReduce.SetTextStyle( COMP_TEXT_LEFT )
    m_pBtnReduce.SetTextCoord( 25, -2 )
    m_pBtnReduce.SetTextFocusColor( dHELPWINDOW_CATEGORY_BUTTON_COLOR_EX )
    m_pBtnReduce.SetTextDownColor( dHELPWINDOW_CATEGORY_BUTTON_COLOR )
    m_pBtnReduce.SetTextUpColor( dHELPWINDOW_CATEGORY_BUTTON_COLOR )

    m_slotClickedBtnExpand = m_pBtnExpand.SigClicked().Connect(self, CHelpWindowCategoryNode.OnClickBtnExpand)
    m_slotClickedBtnReduce = m_pBtnReduce.SigClicked().Connect(self, CHelpWindowCategoryNode.OnClickBtnReduce)

def __del__(self):
    NTL_DELETE(m_pBtnReduce)
    NTL_DELETE(m_pBtnExpand)

def ShowProc(self) -> None:
    CGuiLineTreeNode.ShowProc()
    if IsExpand():
        m_pBtnReduce.Show(True)
        m_pBtnExpand.Show(False)
    else:
        m_pBtnExpand.Show(True)
        m_pBtnReduce.Show(False)

    m_pBtnExpand.SetPosition(m_nPosX + dHELPWINDOW_CATEGORY_BUTTON_X, m_nPosY + dHELPWINDOW_CATEGORY_BUTTON_Y)
    m_pBtnReduce.SetPosition(m_nPosX + dHELPWINDOW_CATEGORY_BUTTON_X, m_nPosY + dHELPWINDOW_CATEGORY_BUTTON_Y)

def HideProc(self) -> None:
    CGuiLineTreeNode.HideProc()

    m_pBtnExpand.Show(False)
    m_pBtnReduce.Show(False)


def OnClickBtnExpand(self, pComponent) -> None:
    Expand(True)
    m_pBtnExpand.SetTextUpColor( dHELPWINDOW_CATEGORY_BUTTON_COLOR_EX )
    m_pBtnReduce.SetTextUpColor( dHELPWINDOW_CATEGORY_BUTTON_COLOR_EX )

def OnClickBtnReduce(self, pComponent) -> None:
    Expand(False)
    m_pBtnExpand.SetTextUpColor( dHELPWINDOW_CATEGORY_BUTTON_COLOR )
    m_pBtnReduce.SetTextUpColor( dHELPWINDOW_CATEGORY_BUTTON_COLOR )

#////////////////////////////////////////////////////////////////////////
# CHelpWindowContentNode
#////////////////////////////////////////////////////////////////////////
def __init__(self, pMgr, pHelpTableData):
    super().__init__()  # was a C++ initializer list: CGuiLineTreeNode(pMgr, pHelpTableData->tblidx)
    ,m_pBtnTitle(None)
    rect: "CRectangle" = None

    rect.SetRectWH(dHELPWINDOW_CONTENT_BUTTON_X, dHELPWINDOW_CONTENT_BUTTON_Y, dHELPWINDOW_CONTENT_BUTTON_WIDTH, dHELPWINDOW_CONTENT_BUTTON_HEIGHT)
    m_pBtnTitle = NTL_NEW gui.CButton(rect, str(), pMgr.GetParentGui(), GetNtlGuiManager().GetSurfaceManager())
    m_pBtnTitle.AddSurfaceUp(GetNtlGuiManager().GetSurfaceManager().GetSurface("HelpWindow.srf", "srfBgHelpContentItemUp"))
    m_pBtnTitle.AddSurfaceDown(GetNtlGuiManager().GetSurfaceManager().GetSurface("HelpWindow.srf", "srfBgHelpContentItemDown"))
    m_pBtnTitle.AddSurfaceFocus(GetNtlGuiManager().GetSurfaceManager().GetSurface("HelpWindow.srf", "srfBgHelpContentItemFocus"))
    m_pBtnTitle.SetTextFont( DETAIL_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR )
    m_pBtnTitle.SetTextStyle(COMP_TEXT_LEFT)
    m_pBtnTitle.SetTextCoord(dHELPWINDOW_CONTENT_BUTTON_TEXT_COORD_X, dHELPWINDOW_CONTENT_BUTTON_TEXT_COORD_Y)
    m_pBtnTitle.SetText(API_GetTableContainer().GetTextAllTable().GetHelpTbl().GetText(pHelpTableData.dwHelpTitle).c_str())

    m_slotClickedBtnTitle = m_pBtnTitle.SigClicked().Connect(self, CHelpWindowContentNode.OnClickedBtnTitle)

def __del__(self):
    NTL_DELETE(m_pBtnTitle)

def ShowProc(self) -> None:
    CGuiLineTreeNode.ShowProc()

    m_pBtnTitle.Show(True)

    m_pBtnTitle.SetPosition(m_nPosX + dHELPWINDOW_CONTENT_BUTTON_X, m_nPosY + dHELPWINDOW_CONTENT_BUTTON_Y)

def HideProc(self) -> None:
    CGuiLineTreeNode.HideProc()

    m_pBtnTitle.Show(False)

def OnClickedBtnTitle(self, pComponent) -> None:
    CDboEventGenerator.OpenHelpWindow(GetID())

#////////////////////////////////////////////////////////////////////////
# CHelpWindowGui
#////////////////////////////////////////////////////////////////////////
def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_pHelpWindowList(None)
,m_pDlgList(None)
,m_pDlgContent(None)
,m_pBtnClose(None)
,m_pBtnGoList(None)
,m_pHtmlContent(None)
,m_pStbTitle(None)
,m_pStbListTopTitle(None)
,m_pStbContentTopTitleParent(None)
,m_pStbContentTopTitleChild(None)
,m_pStbHelpContents(None)
,m_pStbGoList(None)
,m_eHelpWindowType(eHELPWINDOW_TYPE_NONE)
,m_tableIndex(INVALID_TBLIDX)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CHelpWindowGui::Create")

    if not CNtlPLGui.Create("", "gui\\HelpWindow.srf", "gui\\HelpWindow.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pDlgList = (gui.CDialog*)GetComponent("dlgList")
    m_pDlgContent = (gui.CDialog*)GetComponent("dlgContent")
    m_pBtnClose = (gui.CButton*)GetComponent("btnClose")
    m_pBtnGoList = (gui.CButton*)GetComponent("btnGoList")
    m_pHtmlContent = (gui.CHtmlBox*)GetComponent("htmlContent")
    m_pStbTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_pStbListTopTitle = (gui.CStaticBox*)GetComponent("stbListTopTitle")
    m_pStbContentTopTitleParent = (gui.CStaticBox*)GetComponent("stbContentTopTitleParent")
    m_pStbContentTopTitleChild = (gui.CStaticBox*)GetComponent("stbContentTopTitleChild")
    m_pStbHelpContents = (gui.CStaticBox*)GetComponent("stbHelpContents")
    m_pStbGoList = (gui.CStaticBox*)GetComponent("stbGoList")
    m_pBtnRequestPetition = (gui.CButton*)GetComponent("btnRequestPetition")

    m_slotClickedBtnClose = m_pBtnClose.SigClicked().Connect(self, CHelpWindowGui.OnClickedBtnClose)
    m_slotRequestPetition = m_pBtnRequestPetition.SigClicked().Connect(self, CHelpWindowGui.OnClickedBtnRequestPetition)
    m_slotClickedBtnGoList = m_pBtnGoList.SigClicked().Connect(self, CHelpWindowGui.OnClickedBtnGoList)
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect(self, CHelpWindowGui.OnCaptureMouseDown)
    m_slotCaptureWheelMove = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect(self, CHelpWindowGui.OnCaptureWheelMove )

    m_pStbTitle.SetText(GetDisplayStringManager().GetString("DST_HELPWND_TITLE"))
    m_pStbTitle.SetPosition(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y)
    m_pStbListTopTitle.SetText(GetDisplayStringManager().GetString("DST_HELPWND_TOP_TITLE"))
    m_pStbHelpContents.SetText(GetDisplayStringManager().GetString("DST_HELPWND_HELPCONTENTS"))
    m_pStbGoList.SetText(GetDisplayStringManager().GetString("DST_HELPWND_GOLIST"))
    m_pBtnRequestPetition.SetText(GetDisplayStringManager().GetString("DST_HELPWND_PETITION_TO_GM"))

    # 클베 버전에서는 진성 시스템을 이용할 수 없도록 막는다
    m_pBtnRequestPetition.Show(False)


    if not CreateHelpWindowList(m_pDlgList):
        NTL_RETURN(False)

    LinkMsg(g_EventOpenHelpWindow, 0)
    LinkMsg(g_EventOpenHelpContent, 0)
    LinkMsg(g_EventHelpHint, 0)
    LinkMsg(g_EventRegSideHintIcon, 0)


    ClearUserInterface()
    Show(False)
    NTL_RETURN(True)

def CreateHelpWindowList(self, pParent) -> "RwBool":
    rect: "CRectangle" = None
    rect.SetRectWH(dHELPWINDOW_LIST_X, dHELPWINDOW_LIST_Y, dHELPWINDOW_LIST_WIDTH, dHELPWINDOW_LIST_HEIGHT)

    m_pHelpWindowList = NTL_NEW CHelpWindowList
    if not m_pHelpWindowList.Create(rect, m_pDlgList, dHELPWINDOW_LIST_LINE_HEIGHT, dHELPWINDOW_LIST_LINE_MARGIN, dHELPWINDOW_LIST_CHILD_MARGIN_WIDTH, dHELPWINDOW_LIST_SCROLL_WIDTH):
        return False

    pHelpTable = API_GetTableContainer().GetHelpTable()
    for e in :TABLEIT it = pHelpTable.Begin(); it != pHelpTable.End(); it += 1:
        pHelpTableData = it.second

        #		if (pHelpTableData->byConditionCheck == INVALID_BYTE)
        #		{
        m_pHelpWindowList.AddNode(pHelpTableData)
        #		}


    return True

def Destroy(self) -> None:
    NTL_FUNCTION("CHelpWindowGui::Destory")

    if m_pHelpWindowList:
        m_pHelpWindowList.Destroy()
        NTL_DELETE(m_pHelpWindowList)

    UnLinkMsg(g_EventOpenHelpWindow)
    UnLinkMsg(g_EventOpenHelpContent)
    UnLinkMsg(g_EventHelpHint)
    UnLinkMsg(g_EventRegSideHintIcon)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)
    if bOpen:
        if m_eHelpWindowType == eHELPWINDOW_TYPE_NONE:
            OpenUserInterface(eHELPWINDOW_TYPE_LIST, INVALID_TBLIDX)
    else:
        ClearUserInterface()
    return True

def HandleEvents(self, msg) -> None:
    NTL_FUNCTION("CHelpWindowGui::HandleEvents")
    if msg.Id == g_EventOpenHelpWindow:
        pEvnet = SDboEventOpenHelpWindow(msg.pData)
        OpenUserInterface(eHELPWINDOW_TYPE_CONTECT, pEvnet.uiTableIndex)
        GetDialogManager().OpenDialog(DIALOG_HELPWND)
    elif msg.Id == g_EventOpenHelpContent:
        if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_HELP_BUTTON_IN_DIALOG ):
            NTL_RETURNVOID()

        pData = SDboEventOpenHelpContent(msg.pData)

        match pData.uiDialogType:
            case DIALOG_STATUS:
                OpenUserInterface(eHELPWINDOW_TYPE_CONTECT, 1001)
            break
            case DIALOG_TARGER_UI:
                OpenUserInterface(eHELPWINDOW_TYPE_CONTECT, 1002)
            break
            case DIALOG_DROPITEM_INFO:
                OpenUserInterface(eHELPWINDOW_TYPE_CONTECT, 2002)
            break
            case DIALOG_COMMUNITY:
                OpenUserInterface(eHELPWINDOW_TYPE_CONTECT, 8002)
            break
            case DIALOG_RBBOARD:
                OpenUserInterface(eHELPWINDOW_TYPE_CONTECT, 9002)
            break
            case DIALOG_DOGI:
                pass  # TODO(snake): port the rest of this

            break
            case DIALOG_DOJO_INFO:
                pass  # TODO(snake): port the rest of this

            break
            case DIALOG_DOJO_UPGRADE:
                pass  # TODO(snake): port the rest of this

            break
            case DIALOG_FRIEND_LIST:
                OpenUserInterface(eHELPWINDOW_TYPE_CONTECT, 8004)
            break
            case DIALOG_BAGSLOT:
                OpenUserInterface(eHELPWINDOW_TYPE_CONTECT, 1003)
            break
            case DIALOG_QUESTLIST:
                OpenUserInterface(eHELPWINDOW_TYPE_CONTECT, 6002)
            break
            case DIALOG_QUESTPROGRESS:
                OpenUserInterface(eHELPWINDOW_TYPE_CONTECT, 6003)
            break
            case DIALOG_QUESTPROPOSAL:
                OpenUserInterface(eHELPWINDOW_TYPE_CONTECT, 6002)
            break
            case DIALOG_SKILL:
                OpenUserInterface(eHELPWINDOW_TYPE_CONTECT, 5000)
            break
            case _:
                OpenUserInterface(eHELPWINDOW_TYPE_CONTECT, 1001)
            break

        GetDialogManager().OpenDialog(DIALOG_HELPWND)
    elif msg.Id == g_EventHelpHint:
        pEvnet = SNtlEventHelpHint(msg.pData)
        uiHelpHint = pEvnet.uiHelpHint
        pHelpTable = API_GetTableContainer().GetHelpTable()

        for e in :TABLEIT it = pHelpTable.Begin(); it != pHelpTable.End(); it += 1:
            pHelpTableData = sHELP_TBLDAT(it.second)

            if pHelpTableData.byConditionCheck != INVALID_BYTE:
                uiCheck = 0x1 << pHelpTableData.byConditionCheck
                if uiHelpHint & uiCheck:
                    m_pHelpWindowList.AddNode(pHelpTableData)
        UnLinkMsg(g_EventHelpHint)
    elif msg.Id == g_EventRegSideHintIcon:
        pEvnet = SNtlEventRegSideHintIcon(msg.pData)

        if pEvnet.uiEventType == HINTICON_HELP:
            pHelpTable = API_GetTableContainer().GetHelpTable()
            pHelpTableData = sHELP_TBLDAT(pHelpTable.FindData(pEvnet.uiTableIndex))

            m_pHelpWindowList.AddNode(pHelpTableData)
    NTL_RETURNVOID()

def OpenUserInterface(self, ehelpWindowType, tableIndex) -> None:
    m_eHelpWindowType = ehelpWindowType
    match m_eHelpWindowType:
        case eHELPWINDOW_TYPE_LIST:
            m_pDlgList.Show(True)
        m_pDlgContent.Show(False)
        OpenHelpList(tableIndex)
        break
        case eHELPWINDOW_TYPE_CONTECT:
            m_pDlgList.Show(False)
        m_pDlgContent.Show(True)
        OpenHelpContent(tableIndex)
        break

#
# \brief 유저 인터페이스를 초기화한다.
# 열려있던 트리 구조 그대로 수정.
def ClearUserInterface(self) -> None:
    m_eHelpWindowType = eHELPWINDOW_TYPE_NONE
    m_tableIndex = INVALID_TBLIDX

def CloseUserInterface(self) -> None:
    GetDialogManager().CloseDialog(DIALOG_HELPWND)

def OpenHelpList(self, tableIndex) -> None:
    # if (tableIndex != INVALID_TBLIDX)
    # {
    # CHelpTable*		pHelpTable		= API_GetTableContainer()->GetHelpTable();
    # sHELP_TBLDAT*	pHelpTableData	= reinterpret_cast<sHELP_TBLDAT*>(pHelpTable->FindData(tableIndex));
    # CGuiLineTreeNode* pParentNode	= m_pHelpWindowList->GetRootNode()->FindChildNode(pHelpTableData->byCategory);
    #
    # if (pParentNode)
    # {
    # m_pHelpWindowList->GetRootNode()->ExpandChild(FALSE);
    # pParentNode->Expand(TRUE);
    # }
    # m_tableIndex = INVALID_TBLIDX;
    # }
    m_pBtnGoList.Enable(False)
def OpenHelpContent(self, tableIndex) -> None:
    pHelpTable = API_GetTableContainer().GetHelpTable()
    pHelpTableData = sHELP_TBLDAT(pHelpTable.FindData(tableIndex))

    m_tableIndex = tableIndex
    if pHelpTableData == None:
        DBO_FAIL("Table is empty.")
        return

    acBuffer = [None] * 1024  # was CHAR[1024]
    acResource = [None] * 1024  # was CHAR[1024]

    .WideCharToMultiByte(GetACP(), 0, pHelpTableData.wszHelpHTMLName, -1, acResource, 1024, None, None)
    sprintf_s(acBuffer, 1024, "%s%s", dHELPWINDOW_HTML_DIRECTORY, acResource)

    m_pBtnGoList.Enable(True)
    m_pHtmlContent.Clear()
    m_pHtmlContent.SetHtmlFromFile(acBuffer)
    m_pStbContentTopTitleParent.SetText(API_GetTableContainer().GetTextAllTable().GetHelpTbl().GetText(pHelpTableData.byCategory).c_str())
    m_pStbContentTopTitleChild.SetText(API_GetTableContainer().GetTextAllTable().GetHelpTbl().GetText(pHelpTableData.dwHelpTitle).c_str())

def OnClickedBtnClose(self, pComponent) -> None:
    if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_HELP_WND_CLOSE_BTN ):
        return

    CloseUserInterface()
def OnClickedBtnRequestPetition(self, pComponent) -> None:
    CDboEventGenerator.PetitionEvent(PETITON_OPEN_DILAOG)

def OnClickedBtnGoList(self, pComponent) -> None:
    OpenUserInterface(eHELPWINDOW_TYPE_LIST, m_tableIndex)

def OnCaptureMouseDown(self, key) -> None:
    CAPTURE_MOUSEDOWN_RAISE(DIALOG_HELPWND, key.m_fX, key.m_fY)

def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> None:
    if not m_pThis.IsVisible():
        return

    if m_pThis.PosInRect( pos.x, pos.y ) != gui.CComponent.INRECT:
        return

    if m_pDlgList.IsVisible():
        nValue = m_pHelpWindowList.GetScrollBar().GetValue()
        nMaxValue = m_pHelpWindowList.GetScrollBar().GetMaxValue()
        nDelta = nValue - sDelta / GUI_MOUSE_WHEEL_DELTA

        if nDelta < 0:
            nDelta = 0
        elif nDelta > nMaxValue:
            nDelta = nMaxValue

        m_pHelpWindowList.GetScrollBar().SetValue( nDelta )
    elif m_pDlgContent.IsVisible():
        nValue = m_pHtmlContent.GetScrollBar().GetValue()
        nMaxValue = m_pHtmlContent.GetScrollBar().GetMaxValue()
        nDelta = nValue - (sDelta*18) / GUI_MOUSE_WHEEL_DELTA

        if nDelta < 0:
            nDelta = 0
        elif nDelta > nMaxValue:
            nDelta = nMaxValue

        m_pHtmlContent.GetScrollBar().SetValue( nDelta )
