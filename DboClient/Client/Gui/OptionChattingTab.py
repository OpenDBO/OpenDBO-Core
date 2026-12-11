# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/OptionChattingTab.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/OptionChattingTab.cpp` (942 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
# core
from NtlDebug import *  # noqa: F403 (it is fine)
from CEventHandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# framework
from NtlApplication import *  # noqa: F403 (it is fine)

# Simulation
from InputActionMap import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlStorageManager import *  # noqa: F403 (it is fine)
from NtlStorageMTContainer import *  # noqa: F403 (it is fine)

# dbo
from DialogManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)

# Option
from OptionWindowGui import *  # noqa: F403 (it is fine)
from OptionBase import *  # noqa: F403 (it is fine)
from OptionChattingTab import *  # noqa: F403 (it is fine)



#///////////////////////////////////////////////////////////////////////////
# class : COptionChattingCategoryNode

# Option Chatting List 의 카테고리의 +, - 버튼 이즈
dOPTIONCHATTING_CATEGORY_BUTTON_X = 0
dOPTIONCHATTING_CATEGORY_BUTTON_Y = 0
dOPTIONCHATTING_CATEGORY_BUTTON_WIDTH = 140
dOPTIONCHATTING_CATEGORY_BUTTON_HEIGHT = 20

# Option Chatting List 의 카테고리 속성
dOPTIONCHATTING_CATEGORY_TITLE_X = 30
dOPTIONCHATTING_CATEGORY_TITLE_Y = 0
dOPTIONCHATTING_CATEGORY_TITLE_WIDTH = 100
dOPTIONCHATTING_CATEGORY_TITLE_HEIGHT = 20
dOPTIONCHATTING_CATEGORY_TITLE_COLOR = RGB(255, 255, 255)
dOPTIONCHATTING_CATEGORY_TITLE_COLOR_FOCUS = RGB(255, 219, 71)
dOPTIONCHATTING_CATEGORY_TITLE_COLOR_DOWN = RGB(255, 219, 71)

#
# \brief Contruction
# \param pMgr		(CGuiLineTree*) CGuiLineTree의 포인터
# \param strTitle	(std::wstring) 카테고리의 텍스트
# \param nID		(RwInt32) 현재 노드의 ID
def __init__(self, pMgr, strTitle, nID):
    super().__init__()  # was a C++ initializer list: CGuiLineTreeNode( pMgr, nID )
    def m_pBtnExpand(arg0) -> ",":
        def m_pBtnReduce(arg0) -> ",":
            # +버튼
            rect: "CRectangle" = None
            rect.SetRectWH(dOPTIONCHATTING_CATEGORY_BUTTON_X, dOPTIONCHATTING_CATEGORY_BUTTON_Y, dOPTIONCHATTING_CATEGORY_BUTTON_WIDTH, dOPTIONCHATTING_CATEGORY_BUTTON_HEIGHT)
            m_pBtnExpand = NTL_NEW gui.CButton( rect, str(),pMgr.GetParentGui(), GetNtlGuiManager().GetSurfaceManager())
            m_pBtnExpand.AddSurfaceUp(GetNtlGuiManager().GetSurfaceManager().GetSurface("QuestList.srf", "srfExpandBtnUp"))
            m_pBtnExpand.AddSurfaceFocus(GetNtlGuiManager().GetSurfaceManager().GetSurface("QuestList.srf", "srfExpandBtnFoc"))
            m_pBtnExpand.AddSurfaceDown(GetNtlGuiManager().GetSurfaceManager().GetSurface("QuestList.srf", "srfExpandBtnDown"))
            m_pBtnExpand.SetTextStyle( COMP_TEXT_LEFT )
            m_pBtnExpand.SetTextCoord( 25, -2 )
            m_pBtnExpand.SetTextUpColor( dOPTIONCHATTING_CATEGORY_TITLE_COLOR )
            m_pBtnExpand.SetTextFocusColor( dOPTIONCHATTING_CATEGORY_TITLE_COLOR_FOCUS )
            m_pBtnExpand.SetTextDownColor( dOPTIONCHATTING_CATEGORY_TITLE_COLOR_DOWN )
            m_pBtnExpand.SetText( strTitle.c_str() )

            # -버튼
            m_pBtnReduce = NTL_NEW gui.CButton(rect, str(),pMgr.GetParentGui(), GetNtlGuiManager().GetSurfaceManager())
            m_pBtnReduce.AddSurfaceUp(GetNtlGuiManager().GetSurfaceManager().GetSurface("QuestList.srf", "srfReduceBtnUp"))
            m_pBtnReduce.AddSurfaceFocus(GetNtlGuiManager().GetSurfaceManager().GetSurface("QuestList.srf", "srfReduceBtnFoc"))
            m_pBtnReduce.AddSurfaceDown(GetNtlGuiManager().GetSurfaceManager().GetSurface("QuestList.srf", "srfReduceBtnDown"))
            m_pBtnReduce.SetTextStyle( COMP_TEXT_LEFT )
            m_pBtnReduce.SetTextCoord( 25, -2 )
            m_pBtnReduce.SetTextUpColor( dOPTIONCHATTING_CATEGORY_TITLE_COLOR )
            m_pBtnReduce.SetTextFocusColor( dOPTIONCHATTING_CATEGORY_TITLE_COLOR_FOCUS )
            m_pBtnReduce.SetTextDownColor( dOPTIONCHATTING_CATEGORY_TITLE_COLOR_DOWN )
            m_pBtnReduce.SetText( strTitle.c_str() )

            # Button의 Signal 연결
            m_slotClickedBtnExpand = m_pBtnExpand.SigClicked().Connect(self, COptionChattingCategoryNode.OnClickBtnExpand)
            m_slotClickedBtnReduce = m_pBtnReduce.SigClicked().Connect(self, COptionChattingCategoryNode.OnClickBtnReduce)

#
# \brief Destruction
def __del__(self):
    NTL_DELETE( m_pBtnReduce )
    NTL_DELETE( m_pBtnExpand )

#
# \brief GuiLineTree의 ShowProc을 오버라이드
def ShowProc(self) -> None:
    CGuiLineTreeNode.ShowProc()

    if IsExpand():
        m_pBtnReduce.Show(True)
        m_pBtnExpand.Show(False)
    else:
        m_pBtnExpand.Show(True)
        m_pBtnReduce.Show(False)

    # 카테고리 노드들의 위치를 재 계산
    m_pBtnExpand.SetPosition(m_nPosX + dOPTIONCHATTING_CATEGORY_BUTTON_X, m_nPosY + dOPTIONCHATTING_CATEGORY_BUTTON_Y)
    m_pBtnReduce.SetPosition(m_nPosX + dOPTIONCHATTING_CATEGORY_BUTTON_X, m_nPosY + dOPTIONCHATTING_CATEGORY_BUTTON_Y)

#
# \brief GuiLineTree의 HideProc을 오버라이드
def HideProc(self) -> None:
    CGuiLineTreeNode.HideProc()

    m_pBtnExpand.Show(False)
    m_pBtnReduce.Show(False)

#
# \brief 확장 버튼을 클릭하였을 때
# \param pComponent (gui::CComponent*) singal을 보낸 Component
def OnClickBtnExpand(self, pComponent) -> None:
    Expand(True)

#
# \brief 감소 버튼을 클릭하였을 때
# \param pComponent (gui::CComponent*) singal을 보낸 Component
def OnClickBtnReduce(self, pComponent) -> None:
    Expand(False)

#///////////////////////////////////////////////////////////////////////////
# class : CCheckBoxNode

# CheckBox의 체크박스 크기
dOPTIONCHATTING_CHECKNODE_CHECKBOX_X = 5
dOPTIONCHATTING_CHECKNODE_CHECKBOX_Y = 5
dOPTIONCHATTING_CHECKNODE_CHECKBOX_WIDTH = 16
dOPTIONCHATTING_CHECKNODE_CHECKBOX_HEIGHT = 16

# CheckBox의 타이틀 크기
dOPTIONCHATTING_CHECKNODE_TITLE_X = 30
dOPTIONCHATTING_CHECKNODE_TITLE_Y = 0
dOPTIONCHATTING_CHECKNODE_TITLE_WIDTH = 200
dOPTIONCHATTING_CHECKNODE_TITLE_HEGIHT = 20
dOPTIONCHATTING_CHECKNODE_TITLE_COLOR = RGB(255, 255, 255)

def __init__(self, pMgr, nID, strTitle, strToolTip):
    super().__init__()  # was a C++ initializer list: CGuiLineTreeNode( pMgr, nID )
    def m_pBtnCheck(arg0) -> ",":
        def m_pStbTitle(arg0) -> ",":
            # Check Box
            rect: "CRectangle" = None
            rect.SetRectWH( dOPTIONCHATTING_CHECKNODE_CHECKBOX_X, dOPTIONCHATTING_CHECKNODE_CHECKBOX_Y, dOPTIONCHATTING_CHECKNODE_CHECKBOX_WIDTH, dOPTIONCHATTING_CHECKNODE_CHECKBOX_HEIGHT )
            m_pBtnCheck = NTL_NEW gui.CButton( rect, str(), pMgr.GetParentGui(), GetNtlGuiManager().GetSurfaceManager() )
            m_pBtnCheck.AddSurfaceUp(GetNtlGuiManager().GetSurfaceManager().GetSurface("OptionWnd.srf", "srfSmallCheckBoxOff"))
            m_pBtnCheck.AddSurfaceFocus(GetNtlGuiManager().GetSurfaceManager().GetSurface("OptionWnd.srf", "srfSmallCheckBoxFocus"))
            m_pBtnCheck.AddSurfaceDown(GetNtlGuiManager().GetSurfaceManager().GetSurface("OptionWnd.srf", "srfSmallCheckBoxOn"))
            m_pBtnCheck.AddSurfaceDisabled(GetNtlGuiManager().GetSurfaceManager().GetSurface("OptionWnd.srF", "srfSmallCheckBoxOn"))
            m_pBtnCheck.SetToggleMode(True)

            # Signals.
            m_slotToggledBtnCheck = m_pBtnCheck.SigToggled().Connect( self, CCheckBoxNode.OnToggledCheckBox )


            # Title
            rect.SetRectWH( dOPTIONCHATTING_CHECKNODE_TITLE_X, dOPTIONCHATTING_CHECKNODE_TITLE_Y, dOPTIONCHATTING_CHECKNODE_TITLE_WIDTH, dOPTIONCHATTING_CHECKNODE_TITLE_HEGIHT )
            m_pStbTitle = NTL_NEW gui.CStaticBox( rect, pMgr.GetParentGui(), GetNtlGuiManager().GetSurfaceManager() )
            m_pStbTitle.CreateFontStd( DETAIL_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR )
            m_pStbTitle.SetTextStyle( COMP_TEXT_LEFT )
            m_pStbTitle.SetText( strTitle.c_str() )
            m_pStbTitle.SetToolTip( strToolTip.c_str() )

def __del__(self):
    NTL_DELETE( m_pStbTitle )
    NTL_DELETE( m_pBtnCheck )

def ShowProc(self) -> None:
    CGuiLineTreeNode.ShowProc()

    m_pBtnCheck.Show(True)
    m_pStbTitle.Show(True)

    m_pBtnCheck.SetPosition( m_nPosX + dOPTIONCHATTING_CHECKNODE_CHECKBOX_X, m_nPosY + dOPTIONCHATTING_CHECKNODE_CHECKBOX_Y )
    m_pStbTitle.SetPosition( m_nPosX + dOPTIONCHATTING_CHECKNODE_TITLE_X, m_nPosY + dOPTIONCHATTING_CHECKNODE_TITLE_Y )

def HideProc(self) -> None:
    CGuiLineTreeNode.HideProc()

    m_pBtnCheck.Show(False)
    m_pStbTitle.Show(False)

def OnToggledCheckBox(self, pComponent, bDown) -> None:
    pass  # TODO(snake): port the rest of this



#///////////////////////////////////////////////////////////////////////////
# class : SliderNode

dOPTIONCHATTING_SLIDERNODE_TITLE_X = 30
dOPTIONCHATTING_SLIDERNODE_TITLE_Y = 0
dOPTIONCHATTING_SLIDERNODE_TITLE_WIDTH = 100
dOPTIONCHATTING_SLIDERNODE_TITLE_HEIGHT = 20
dOPTIONCHATTING_SLIDERNODE_TITLE_COLOR = RGB(255, 255, 255)

dOPTIONCHATTING_SLIDERNODE_SLIDER_MIN = 0
dOPTIONCHATTING_SLIDERNODE_SLIDER_MAX = 100
dOPTIONCHATTING_SLIDERNODE_SLIDER_X = 130
dOPTIONCHATTING_SLIDERNODE_SLIDER_Y = 0
dOPTIONCHATTING_SLIDERNODE_SLIDER_WIDTH = 125
dOPTIONCHATTING_SLIDERNODE_SLIDER_HEIGHT = 20
dOPTIONCHATTING_SLIDERNODE_SLIDER_BUTTON_WIDTH = 12
dOPTIONCHATTING_SLIDERNODE_SLIDER_BUTTON_HEIGHT = 20
dOPTIONCHATTING_SLIDERNODE_SLIDER_SLIDER_WIDTH = 10
dOPTIONCHATTING_SLIDERNODE_SLIDER_SLIDER_HEIGHT = 20

def __init__(self, pMgr, nID, strTitle, strToolTip):
    super().__init__()  # was a C++ initializer list: CGuiLineTreeNode( pMgr, nID )
    def m_pStbTitle(arg0) -> ",":
        def m_pScrSlider(arg0) -> ",":
            # Title
            rect: "CRectangle" = None
            rect.SetRectWH( dOPTIONCHATTING_SLIDERNODE_TITLE_X, dOPTIONCHATTING_SLIDERNODE_TITLE_Y, dOPTIONCHATTING_SLIDERNODE_TITLE_WIDTH, dOPTIONCHATTING_SLIDERNODE_TITLE_HEIGHT )
            m_pStbTitle = NTL_NEW gui.CStaticBox( rect, pMgr.GetParentGui(), GetNtlGuiManager().GetSurfaceManager() )
            m_pStbTitle.CreateFontStd( DETAIL_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR )
            m_pStbTitle.SetTextStyle( COMP_TEXT_LEFT )
            m_pStbTitle.SetTextColor( dOPTIONCHATTING_SLIDERNODE_TITLE_COLOR )
            m_pStbTitle.SetText( strTitle.c_str() )
            m_pStbTitle.SetToolTip( strToolTip.c_str() )

            # Slider
            rect.SetRectWH( dOPTIONCHATTING_SLIDERNODE_SLIDER_X, dOPTIONCHATTING_SLIDERNODE_SLIDER_Y, dOPTIONCHATTING_SLIDERNODE_SLIDER_WIDTH, dOPTIONCHATTING_SLIDERNODE_SLIDER_HEIGHT )
            m_pScrSlider = NTL_NEW gui.CScrollBar( rect, True, pMgr.GetParentGui(), GetNtlGuiManager().GetSurfaceManager() )
            m_pScrSlider.SetRange( dOPTIONCHATTING_SLIDERNODE_SLIDER_MIN, dOPTIONCHATTING_SLIDERNODE_SLIDER_MAX )
            m_pScrSlider.SetValue(0)
            m_pScrSlider.SetVertical( True )
            m_pScrSlider.AddSurfaceLayout( GetNtlGuiManager().GetSurfaceManager().GetSurface( "OptionWnd.srf", "srfOptionScrollHLayout" ) )
            m_pScrSlider.AddSurfaceSlider( GetNtlGuiManager().GetSurfaceManager().GetSurface( "OptionWnd.srf", "srfOptionScrollHSlider" ) )
            m_pScrSlider.GetDecreaseButton().AddSurfaceUp( GetNtlGuiManager().GetSurfaceManager().GetSurface( "OptionWnd.srf", "srfOptionScrollHPrev" ) )
            m_pScrSlider.GetDecreaseButton().AddSurfaceDown( GetNtlGuiManager().GetSurfaceManager().GetSurface( "OptionWnd.srf", "srfOptionScrollHPrev" ) )
            m_pScrSlider.GetDecreaseButton().AddSurfaceFocus( GetNtlGuiManager().GetSurfaceManager().GetSurface( "OptionWnd.srf", "srfOptionScrollHPrev" ) )
            m_pScrSlider.GetDecreaseButton().AddSurfaceDisabled( GetNtlGuiManager().GetSurfaceManager().GetSurface( "OptionWnd.srf", "srfOptionScrollHPrev" ) )
            m_pScrSlider.GetIncreaseButton().AddSurfaceUp( GetNtlGuiManager().GetSurfaceManager().GetSurface( "OptionWnd.srf", "srfOptionScrollHNext" ) )
            m_pScrSlider.GetIncreaseButton().AddSurfaceDown( GetNtlGuiManager().GetSurfaceManager().GetSurface( "OptionWnd.srf", "srfOptionScrollHNext" ) )
            m_pScrSlider.GetIncreaseButton().AddSurfaceFocus( GetNtlGuiManager().GetSurfaceManager().GetSurface( "OptionWnd.srf", "srfOptionScrollHNext" ) )
            m_pScrSlider.GetIncreaseButton().AddSurfaceDisabled( GetNtlGuiManager().GetSurfaceManager().GetSurface( "OptionWnd.srf", "srfOptionScrollHNext" ))
            m_pScrSlider.SetSliderSize( dOPTIONCHATTING_SLIDERNODE_SLIDER_SLIDER_WIDTH, dOPTIONCHATTING_SLIDERNODE_SLIDER_SLIDER_HEIGHT )
            m_pScrSlider.SetButtonSize( dOPTIONCHATTING_SLIDERNODE_SLIDER_BUTTON_WIDTH, dOPTIONCHATTING_SLIDERNODE_SLIDER_BUTTON_HEIGHT )
            m_slotChangedScrSlider = m_pScrSlider.SigSliderMoved().Connect( self, CSliderNode.OnChangeSlider )
            m_slotValueChanged = m_pScrSlider.SigValueChanged().Connect( self, CSliderNode.OnChangeSlider )

def __del__(self):
    NTL_DELETE( m_pScrSlider )
    NTL_DELETE( m_pStbTitle )

def OnChangeSlider(self, nValue) -> None:
    pass  # TODO(snake): port the rest of this


def ShowProc(self) -> None:
    CGuiLineTreeNode.ShowProc()

    m_pStbTitle.Show(True)
    m_pScrSlider.Show(True)

    m_pStbTitle.SetPosition( m_nPosX + dOPTIONCHATTING_SLIDERNODE_TITLE_X, m_nPosY + dOPTIONCHATTING_SLIDERNODE_TITLE_Y )
    m_pScrSlider.SetPosition( m_nPosX + dOPTIONCHATTING_SLIDERNODE_SLIDER_X, m_nPosY + dOPTIONCHATTING_SLIDERNODE_SLIDER_Y )

def HideProc(self) -> None:
    CGuiLineTreeNode.HideProc()

    m_pStbTitle.Show(False)
    m_pScrSlider.Show(False)

#///////////////////////////////////////////////////////////////////////////
# class : SliderNode

#
# \brief Construction
def __init__(self):
    pass  # TODO(snake): port the rest of this


#
# \brief Destruction
def __del__(self):
    pass  # TODO(snake): port the rest of this


#
# \brief 상속받은 CGuiLineTree의 Create를 호출하고 스크롤 바 세팅, 생성에 필요한 작업들을 한다.
def Create(self, rect, pParent, nLineHeight, nLineMargin, nChildXMargin, nScrollBarWidth, pOptionChatting=None*/) -> "RwBool":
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
    m_pScroll.SetButtonSize(dOPTIONCHATTING_LIST_SCROLL_WIDTH, dOPTIONCHATTING_LIST_SCROLL_HEIGHT)
    m_pScroll.SetSliderSize(dOPTIONCHATTING_LIST_SLIDER_WIDTH, dOPTIONCHATTING_LIST_SLIDER_HEIGHT)

    m_slotCaptureWheelMove = GetNtlGuiManager().GetGuiManager().SigCaptureWheelMove().Connect( self, COptionChattingList.OnCaptureWheelMove )

    m_pOptionChatting = pOptionChatting

    return True

def CreateTree(self) -> None:
    OCLGDS = lambda stringid: GetDisplayStringManager().GetString(stringid)

    # 공통 옵션의 카테고리
    pNode = NTL_NEW COptionChattingCategoryNode( self, OCLGDS("DST_OPTION_CHATTING_TITLE_COMMON"), dOPTIONCHATTING_CATEGORY_COMMON )
    CGuiLineTree.AddNode( pNode, GUILINETREE_ROOTNODE_ID )
    pNode.Expand( True )

    # 공통 옵션의 세부 옵션들
    pNode = NTL_NEW CCheckBoxNode( self, eCHAT_INPUTMODE, OCLGDS("DST_OPTION_CHATTING_COMMON_INPUTMODE") , OCLGDS("DST_OPTION_TOOLTIP_CHAT_INPUTMODE"))
    CGuiLineTree.AddNode( pNode, dOPTIONCHATTING_CATEGORY_COMMON )

    pNode = NTL_NEW CCheckBoxNode( self, eCHAT_WINDOWLOCK, OCLGDS("DST_OPTION_CHATTING_COMMON_LOCK") , OCLGDS("DST_OPTION_TOOLTIP_CHAT_MOUSESCROLL" ) )
    CGuiLineTree.AddNode( pNode, dOPTIONCHATTING_CATEGORY_COMMON )

    # pNode = NTL_NEW CCheckBoxNode( this, eCHAT_WINDOWMSCROLL, OCLGDS(DST_OPTION_CHATTING_COMMON_SCROLL)
    # , OCLGDS(DST_OPTION_TOOLTIP_CHAT_MOUSESCROLL));
    # CGuiLineTree::AddNode( pNode, dOPTIONCHATTING_CATEGORY_COMMON );

    pNode = NTL_NEW CCheckBoxNode( self, eCHAT_ADDEDWINDOW, OCLGDS("DST_OPTION_CHATTING_COMMON_ADDEDWINDOW") , OCLGDS("DST_OPTION_TOOLTIP_CHAT_ADDED_WINDOW"))
    CGuiLineTree.AddNode( pNode, dOPTIONCHATTING_CATEGORY_COMMON )

    pNode = NTL_NEW CCheckBoxNode(self, eCHAT_ADDEDWINDOW2, OCLGDS("DST_OPTION_CHATTING_COMMON_ADDEDWINDOW2") , OCLGDS("DST_OPTION_TOOLTIP_CHAT_ADDED2_WINDOW"))
    CGuiLineTree.AddNode(pNode, dOPTIONCHATTING_CATEGORY_COMMON)

    pNode = NTL_NEW CSliderNode( self, eCHAT_WINDOWOPACITY, OCLGDS("DST_OPTION_CHATTING_COMMON_OPACITY") , OCLGDS("DST_OPTION_TOOLTIP_CHAT_WINDOW_OPACITY"))
    CGuiLineTree.AddNode( pNode, dOPTIONCHATTING_CATEGORY_COMMON )

    # Categories of default chat window options
    pNode = NTL_NEW COptionChattingCategoryNode( self, OCLGDS("DST_OPTION_CHATTING_TITLE_BASIC"), dOPTIONCHATTING_CATEGORY_BASIC )
    CGuiLineTree.AddNode( pNode, GUILINETREE_ROOTNODE_ID )
    pNode.Expand( True )

    # 기본 채팅창 옵션의 세부 옵션들
    pNode = NTL_NEW CCheckBoxNode( self, eCHAT_BASIC_NORMAL, OCLGDS("DST_OPTION_CHATTING_BASIC_NORMAL"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_NORMAL"))
    CGuiLineTree.AddNode( pNode, dOPTIONCHATTING_CATEGORY_BASIC )

    pNode = NTL_NEW CCheckBoxNode( self, eCHAT_BASIC_WISPHER, OCLGDS("DST_OPTION_CHATTING_BASIC_WISPHER"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_WHISPER"))
    CGuiLineTree.AddNode( pNode, dOPTIONCHATTING_CATEGORY_BASIC )

    pNode = NTL_NEW CCheckBoxNode( self, eCHAT_BASIC_PARTY, OCLGDS("DST_OPTION_CHATTING_BASIC_PARTY"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_PARTY"))
    CGuiLineTree.AddNode( pNode, dOPTIONCHATTING_CATEGORY_BASIC )

    pNode = NTL_NEW CCheckBoxNode(self, eCHAT_BASIC_FIND_PARTY, OCLGDS("DST_OPTION_CHATTING_BASIC_PARTY_SEARCH"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_PARTY_SEARCH"))
    CGuiLineTree.AddNode(pNode, dOPTIONCHATTING_CATEGORY_BASIC)

    pNode = NTL_NEW CCheckBoxNode( self, eCHAT_BASIC_GUILD, OCLGDS("DST_OPTION_CHATTING_BASIC_GUILD"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_GUILD"))
    CGuiLineTree.AddNode( pNode, dOPTIONCHATTING_CATEGORY_BASIC )

    pNode = NTL_NEW CCheckBoxNode( self, eCHAT_BASIC_TRADE, OCLGDS("DST_OPTION_CHATTING_BASIC_TRADE"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_TRADE"))
    CGuiLineTree.AddNode( pNode, dOPTIONCHATTING_CATEGORY_BASIC )

    pNode = NTL_NEW CCheckBoxNode( self, eCHAT_BASIC_SHOUT, OCLGDS("DST_OPTION_CHATTING_BASIC_SHOUT"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_SHOUT"))
    CGuiLineTree.AddNode( pNode, dOPTIONCHATTING_CATEGORY_BASIC )

    pNode = NTL_NEW CCheckBoxNode( self, eCHAT_BASIC_SYSTEM, OCLGDS("DST_OPTION_CHATTING_BASIC_SYSTEM"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_SYSTEM"))
    CGuiLineTree.AddNode( pNode, dOPTIONCHATTING_CATEGORY_BASIC )

    # Categories of additional chat window options
    pNode = NTL_NEW COptionChattingCategoryNode( self, OCLGDS("DST_OPTION_CHATTING_TITLE_ADDED"), dOPTIONCHATTING_CATEGORY_ADDED )
    CGuiLineTree.AddNode( pNode, GUILINETREE_ROOTNODE_ID )
    pNode.Expand( True )

    # 추가 채팅창 옵션의 세부 옵션들
    pNode = NTL_NEW CCheckBoxNode( self, eCHAT_ADDED_NORMAL, OCLGDS("DST_OPTION_CHATTING_ADDED_NORMAL"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_NORMAL"))
    CGuiLineTree.AddNode( pNode, dOPTIONCHATTING_CATEGORY_ADDED )

    pNode = NTL_NEW CCheckBoxNode( self, eCHAT_ADDED_WISPHER, OCLGDS("DST_OPTION_CHATTING_ADDED_WISPHER"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_WHISPER"))
    CGuiLineTree.AddNode( pNode, dOPTIONCHATTING_CATEGORY_ADDED )

    pNode = NTL_NEW CCheckBoxNode( self, eCHAT_ADDED_PARTY, OCLGDS("DST_OPTION_CHATTING_ADDED_PARTY"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_PARTY"))
    CGuiLineTree.AddNode( pNode, dOPTIONCHATTING_CATEGORY_ADDED )

    pNode = NTL_NEW CCheckBoxNode(self, eCHAT_ADDED_FIND_PARTY, OCLGDS("DST_OPTION_CHATTING_ADDED_PARTY_SEARCH"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_PARTY_SEARCH"))
    CGuiLineTree.AddNode(pNode, dOPTIONCHATTING_CATEGORY_ADDED)

    pNode = NTL_NEW CCheckBoxNode( self, eCHAT_ADDED_GUILD, OCLGDS("DST_OPTION_CHATTING_ADDED_GUILD"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_GUILD"))
    CGuiLineTree.AddNode( pNode, dOPTIONCHATTING_CATEGORY_ADDED )

    pNode = NTL_NEW CCheckBoxNode( self, eCHAT_ADDED_TRADE, OCLGDS("DST_OPTION_CHATTING_ADDED_TRADE"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_TRADE"))
    CGuiLineTree.AddNode( pNode, dOPTIONCHATTING_CATEGORY_ADDED )

    pNode = NTL_NEW CCheckBoxNode( self, eCHAT_ADDED_SHOUT, OCLGDS("DST_OPTION_CHATTING_ADDED_SHOUT"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_SHOUT"))
    CGuiLineTree.AddNode( pNode, dOPTIONCHATTING_CATEGORY_ADDED )

    pNode = NTL_NEW CCheckBoxNode( self, eCHAT_ADDED_SYSTEM, OCLGDS("DST_OPTION_CHATTING_ADDED_SYSTEM"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_SYSTEM"))
    CGuiLineTree.AddNode( pNode, dOPTIONCHATTING_CATEGORY_ADDED )


    # Categories of additional2 chat window options
    pNode = NTL_NEW COptionChattingCategoryNode(self, OCLGDS("DST_OPTION_CHATTING_TITLE_ADDED2"), dOPTIONCHATTING_CATEGORY_ADDED2)
    CGuiLineTree.AddNode(pNode, GUILINETREE_ROOTNODE_ID)
    pNode.Expand(True)

    #
    pNode = NTL_NEW CCheckBoxNode(self, eCHAT_ADDED2_NORMAL, OCLGDS("DST_OPTION_CHATTING_ADDED_NORMAL"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_NORMAL"))
    CGuiLineTree.AddNode(pNode, dOPTIONCHATTING_CATEGORY_ADDED2)

    pNode = NTL_NEW CCheckBoxNode(self, eCHAT_ADDED2_WISPHER, OCLGDS("DST_OPTION_CHATTING_ADDED_WISPHER"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_WHISPER"))
    CGuiLineTree.AddNode(pNode, dOPTIONCHATTING_CATEGORY_ADDED2)

    pNode = NTL_NEW CCheckBoxNode(self, eCHAT_ADDED2_PARTY, OCLGDS("DST_OPTION_CHATTING_ADDED_PARTY"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_PARTY"))
    CGuiLineTree.AddNode(pNode, dOPTIONCHATTING_CATEGORY_ADDED2)

    pNode = NTL_NEW CCheckBoxNode(self, eCHAT_ADDED2_FIND_PARTY, OCLGDS("DST_OPTION_CHATTING_ADDED_PARTY_SEARCH"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_PARTY_SEARCH"))
    CGuiLineTree.AddNode(pNode, dOPTIONCHATTING_CATEGORY_ADDED2)

    pNode = NTL_NEW CCheckBoxNode(self, eCHAT_ADDED2_GUILD, OCLGDS("DST_OPTION_CHATTING_ADDED_GUILD"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_GUILD"))
    CGuiLineTree.AddNode(pNode, dOPTIONCHATTING_CATEGORY_ADDED2)

    pNode = NTL_NEW CCheckBoxNode(self, eCHAT_ADDED2_TRADE, OCLGDS("DST_OPTION_CHATTING_ADDED_TRADE"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_TRADE"))
    CGuiLineTree.AddNode(pNode, dOPTIONCHATTING_CATEGORY_ADDED2)

    pNode = NTL_NEW CCheckBoxNode(self, eCHAT_ADDED2_SHOUT, OCLGDS("DST_OPTION_CHATTING_ADDED_SHOUT"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_SHOUT"))
    CGuiLineTree.AddNode(pNode, dOPTIONCHATTING_CATEGORY_ADDED2)

    pNode = NTL_NEW CCheckBoxNode(self, eCHAT_ADDED2_SYSTEM, OCLGDS("DST_OPTION_CHATTING_ADDED_SYSTEM"), OCLGDS("DST_OPTION_TOOLTIP_CHAT_SYSTEM"))
    CGuiLineTree.AddNode(pNode, dOPTIONCHATTING_CATEGORY_ADDED2)

def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> None:
    if not GetParentGui().IsVisible():
        return

    if GetParentGui().PosInRect( pos.x, pos.y ) != gui.CComponent.INRECT:
        return

    nValue = gui.CScrollBar(CGuiLineTree.GetScrollBar()).GetValue()
    nMaxValue = gui.CScrollBar(CGuiLineTree.GetScrollBar()).GetMaxValue()
    nDelta = nValue - sDelta / GUI_MOUSE_WHEEL_DELTA

    if nDelta < 0:
        nDelta = 0
    elif nDelta > nMaxValue:
        nDelta = nMaxValue

    gui.CScrollBar(CGuiLineTree.GetScrollBar()).SetValue( nDelta )

#//////////////////////////////////////////////////////////////////////////////////////////////////
# class : COptionChatting

def __init__(self):
    m_pOptionChattingList = None
    m_pDlgChattingList = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pOptionWindow) -> "RwBool":
    NTL_FUNCTION("COptionChatting::Create")

    COptionBase.Create(pOptionWindow)

    m_pDlgChattingList = (gui.CDialog*)GetComponent("dlgChattingList")

    rect: "CRectangle" = None
    rect.SetRectWH( dOPTIONCHATTING_LIST_X, dOPTIONCHATTING_LIST_Y, dOPTIONCHATTING_LIST_WIDTH, dOPTIONCHATTING_LIST_HEIGHT )

    m_pOptionChattingList = NTL_NEW COptionChattingList
    if not m_pOptionChattingList.Create( rect, m_pDlgChattingList, dOPTIONCHATTING_LINE_HEIGHT, dOPTIONCHATTING_LINE_MARGIN, dOPTIONCHATTING_CHILD_MARGIN_WIDTH, dOPTIONCHATTING_LIST_SLIDER_WIDTH, self):
        return False

    # 조작키를 지정할 수 있는 아이템들을 생성
    m_pOptionChattingList.CreateTree()

    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("COptionChatting::Destroy")

    if m_pOptionChattingList:
        m_pOptionChattingList.Destroy()
        NTL_DELETE(m_pOptionChattingList)

    NTL_RETURNVOID()

def Show(self) -> None:
    COptionBase.Show()

    m_pScrollBar.Show(False)

    m_pDlgChattingList.Show(True)

def Hide(self) -> None:
    COptionBase.Hide()

    m_pScrollBar.Show(True)

    m_pDlgChattingList.Show(False)

def OnInit(self) -> None:
    LoadSerializer()

def OnReset(self) -> None:
    DefaultOption()

def OnOk(self) -> None:
    SaveSerializer()
    # 적용
    GetNtlStorageManager().ApplyStorageType( eNTL_STORAGE_CHAT, eNTL_STORAGE_APPLY_ALL )

def OnCancel(self) -> None:
    pass  # TODO(snake): port the rest of this


def OnHandleEvents(self, pMsg) -> None:
    pass  # TODO(snake): port the rest of this


def LoadSerializer(self) -> "VOID":
    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_INPUTMODE ))
    pNode.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_CHAT_INPUTMODE ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_WINDOWLOCK ))
    pNode.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_CHAT_WINDOW_LOCK ) )

    # pNode = static_cast<CCheckBoxNode*>(m_pOptionChattingList->FindNode( eCHAT_WINDOWMSCROLL ));
    # pNode->SetDown( GetNtlStorageManager()->GetBoolData( dSTORAGE_CHAT_MOUSE_SCROLL ) );

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDEDWINDOW ))
    pNode.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_CHAT_EXTEND_WINDOW ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDEDWINDOW2))
    pNode.SetDown(GetNtlStorageManager().GetBoolData(dSTORAGE_CHAT_EXTEND2_WINDOW))

    pSliderNode = CSliderNode(m_pOptionChattingList.FindNode( eCHAT_WINDOWOPACITY ))
    pSliderNode.SetValue( GetNtlStorageManager().GetIntData( dSTORAGE_CHAT_WINDOW_OPACITY ) )


    #
    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_NORMAL ))
    pNode.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_CHAT_BASIC_NORMAL ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_WISPHER ))
    pNode.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_CHAT_BASIC_WISPHER ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_PARTY ))
    pNode.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_CHAT_BASIC_PARTY ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_BASIC_FIND_PARTY))
    pNode.SetDown(GetNtlStorageManager().GetBoolData(dSTORAGE_CHAT_BASIC_FIND_PARTY))

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_GUILD ))
    pNode.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_CHAT_BASIC_GUILD ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_TRADE ))
    pNode.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_CHAT_BASIC_TRADE ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_SHOUT ))
    pNode.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_CHAT_BASIC_SHOUT ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_SYSTEM ))
    pNode.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_CHAT_BASIC_SYSTEM ) )


    #
    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_NORMAL ))
    pNode.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_CHAT_EXTEND_NORMAL ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_WISPHER ))
    pNode.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_CHAT_EXTEND_WISPHER ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_PARTY ))
    pNode.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_CHAT_EXTEND_PARTY ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED_FIND_PARTY))
    pNode.SetDown(GetNtlStorageManager().GetBoolData(dSTORAGE_CHAT_EXTEND_FIND_PARTY))

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_GUILD ))
    pNode.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_CHAT_EXTEND_GUILD ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_TRADE ))
    pNode.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_CHAT_EXTEND_TRADE ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_SHOUT ))
    pNode.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_CHAT_EXTEND_SHOUT ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_SYSTEM ))
    pNode.SetDown( GetNtlStorageManager().GetBoolData( dSTORAGE_CHAT_EXTEND_SYSTEM ) )


    #
    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_NORMAL))
    pNode.SetDown(GetNtlStorageManager().GetBoolData(dSTORAGE_CHAT_EXTEND2_NORMAL))

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_WISPHER))
    pNode.SetDown(GetNtlStorageManager().GetBoolData(dSTORAGE_CHAT_EXTEND2_WISPHER))

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_PARTY))
    pNode.SetDown(GetNtlStorageManager().GetBoolData(dSTORAGE_CHAT_EXTEND2_PARTY))

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_FIND_PARTY))
    pNode.SetDown(GetNtlStorageManager().GetBoolData(dSTORAGE_CHAT_EXTEND2_FIND_PARTY))

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_GUILD))
    pNode.SetDown(GetNtlStorageManager().GetBoolData(dSTORAGE_CHAT_EXTEND2_GUILD))

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_TRADE))
    pNode.SetDown(GetNtlStorageManager().GetBoolData(dSTORAGE_CHAT_EXTEND2_TRADE))

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_SHOUT))
    pNode.SetDown(GetNtlStorageManager().GetBoolData(dSTORAGE_CHAT_EXTEND2_SHOUT))

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_SYSTEM))
    pNode.SetDown(GetNtlStorageManager().GetBoolData(dSTORAGE_CHAT_EXTEND2_SYSTEM))

def SaveSerializer(self) -> "VOID":
    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_INPUTMODE ))
    GetNtlStorageManager().SetData( dSTORAGE_CHAT_INPUTMODE, pNode.GetDown() )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_WINDOWLOCK ))
    GetNtlStorageManager().SetData( dSTORAGE_CHAT_WINDOW_LOCK, pNode.GetDown() )

    #pNode = static_cast<CCheckBoxNode*>(m_pOptionChattingList->FindNode( eCHAT_WINDOWMSCROLL ));
    #GetNtlStorageManager()->SetData( dSTORAGE_CHAT_MOUSE_SCROLL, pNode->GetDown() );

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDEDWINDOW ))
    GetNtlStorageManager().SetData( dSTORAGE_CHAT_EXTEND_WINDOW, pNode.GetDown() )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDEDWINDOW2))
    GetNtlStorageManager().SetData(dSTORAGE_CHAT_EXTEND2_WINDOW, pNode.GetDown())

    pSliderNode = CSliderNode(m_pOptionChattingList.FindNode( eCHAT_WINDOWOPACITY ))
    GetNtlStorageManager().SetData( dSTORAGE_CHAT_WINDOW_OPACITY, pSliderNode.GetValue() )

    #
    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_NORMAL ))
    GetNtlStorageManager().SetData( dSTORAGE_CHAT_BASIC_NORMAL, pNode.GetDown() )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_WISPHER ))
    GetNtlStorageManager().SetData( dSTORAGE_CHAT_BASIC_WISPHER, pNode.GetDown() )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_PARTY ))
    GetNtlStorageManager().SetData( dSTORAGE_CHAT_BASIC_PARTY, pNode.GetDown() )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_BASIC_FIND_PARTY))
    GetNtlStorageManager().SetData(dSTORAGE_CHAT_BASIC_FIND_PARTY, pNode.GetDown())

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_GUILD ))
    GetNtlStorageManager().SetData( dSTORAGE_CHAT_BASIC_GUILD, pNode.GetDown() )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_TRADE ))
    GetNtlStorageManager().SetData( dSTORAGE_CHAT_BASIC_TRADE, pNode.GetDown() )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_SHOUT ))
    GetNtlStorageManager().SetData( dSTORAGE_CHAT_BASIC_SHOUT, pNode.GetDown() )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_SYSTEM ))
    GetNtlStorageManager().SetData( dSTORAGE_CHAT_BASIC_SYSTEM, pNode.GetDown() )

    #
    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_NORMAL ))
    GetNtlStorageManager().SetData( dSTORAGE_CHAT_EXTEND_NORMAL, pNode.GetDown() )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_WISPHER ))
    GetNtlStorageManager().SetData( dSTORAGE_CHAT_EXTEND_WISPHER, pNode.GetDown() )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_PARTY ))
    GetNtlStorageManager().SetData( dSTORAGE_CHAT_EXTEND_PARTY, pNode.GetDown() )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED_FIND_PARTY))
    GetNtlStorageManager().SetData(dSTORAGE_CHAT_EXTEND_FIND_PARTY, pNode.GetDown())

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_GUILD ))
    GetNtlStorageManager().SetData( dSTORAGE_CHAT_EXTEND_GUILD, pNode.GetDown() )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_TRADE ))
    GetNtlStorageManager().SetData( dSTORAGE_CHAT_EXTEND_TRADE, pNode.GetDown() )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_SHOUT ))
    GetNtlStorageManager().SetData( dSTORAGE_CHAT_EXTEND_SHOUT, pNode.GetDown() )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_SYSTEM ))
    GetNtlStorageManager().SetData( dSTORAGE_CHAT_EXTEND_SYSTEM, pNode.GetDown() )

    #
    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_NORMAL))
    GetNtlStorageManager().SetData(dSTORAGE_CHAT_EXTEND2_NORMAL, pNode.GetDown())

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_WISPHER))
    GetNtlStorageManager().SetData(dSTORAGE_CHAT_EXTEND2_WISPHER, pNode.GetDown())

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_PARTY))
    GetNtlStorageManager().SetData(dSTORAGE_CHAT_EXTEND2_PARTY, pNode.GetDown())

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_FIND_PARTY))
    GetNtlStorageManager().SetData(dSTORAGE_CHAT_EXTEND2_FIND_PARTY, pNode.GetDown())

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_GUILD))
    GetNtlStorageManager().SetData(dSTORAGE_CHAT_EXTEND2_GUILD, pNode.GetDown())

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_TRADE))
    GetNtlStorageManager().SetData(dSTORAGE_CHAT_EXTEND2_TRADE, pNode.GetDown())

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_SHOUT))
    GetNtlStorageManager().SetData(dSTORAGE_CHAT_EXTEND2_SHOUT, pNode.GetDown())

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_SYSTEM))
    GetNtlStorageManager().SetData(dSTORAGE_CHAT_EXTEND2_SYSTEM, pNode.GetDown())

def DefaultOption(self) -> "VOID":
    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_INPUTMODE ))
    pNode.SetDown( GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_CHAT_INPUTMODE ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_WINDOWLOCK ))
    pNode.SetDown( GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_CHAT_WINDOW_LOCK ) )

    # pNode = static_cast<CCheckBoxNode*>(m_pOptionChattingList->FindNode( eCHAT_WINDOWMSCROLL ));
    # pNode->SetDown( TRUE );

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDEDWINDOW ))
    pNode.SetDown( GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_CHAT_EXTEND_WINDOW ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDEDWINDOW2))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_CHAT_EXTEND2_WINDOW))

    pSliderNode = CSliderNode(m_pOptionChattingList.FindNode( eCHAT_WINDOWOPACITY ))
    pSliderNode.SetValue( GetNtlStorageMTContainer().GetDefaultInt( dSTORAGE_CHAT_WINDOW_OPACITY ) )

    #
    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_NORMAL ))
    pNode.SetDown( GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_CHAT_BASIC_NORMAL ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_WISPHER ))
    pNode.SetDown( GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_CHAT_BASIC_WISPHER ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_PARTY ))
    pNode.SetDown( GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_CHAT_BASIC_PARTY ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_BASIC_FIND_PARTY))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_CHAT_BASIC_FIND_PARTY))

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_GUILD ))
    pNode.SetDown( GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_CHAT_BASIC_GUILD ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_TRADE ))
    pNode.SetDown( GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_CHAT_BASIC_TRADE ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_SHOUT ))
    pNode.SetDown( GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_CHAT_BASIC_SHOUT ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_BASIC_SYSTEM ))
    pNode.SetDown( GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_CHAT_BASIC_SYSTEM ) )

    #
    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_NORMAL ))
    pNode.SetDown( GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_CHAT_EXTEND_NORMAL ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_WISPHER ))
    pNode.SetDown( GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_CHAT_EXTEND_WISPHER ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_PARTY ))
    pNode.SetDown( GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_CHAT_EXTEND_PARTY ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED_FIND_PARTY))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_CHAT_EXTEND_FIND_PARTY))

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_GUILD ))
    pNode.SetDown( GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_CHAT_EXTEND_GUILD ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_TRADE ))
    pNode.SetDown( GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_CHAT_EXTEND_TRADE ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_SHOUT ))
    pNode.SetDown( GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_CHAT_EXTEND_SHOUT ) )

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode( eCHAT_ADDED_SYSTEM ))
    pNode.SetDown( GetNtlStorageMTContainer().GetDefaultBool( dSTORAGE_CHAT_EXTEND_SYSTEM ) )

    #
    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_NORMAL))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_CHAT_EXTEND2_NORMAL))

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_WISPHER))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_CHAT_EXTEND2_WISPHER))

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_PARTY))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_CHAT_EXTEND2_PARTY))

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_FIND_PARTY))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_CHAT_EXTEND2_FIND_PARTY))

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_GUILD))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_CHAT_EXTEND2_GUILD))

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_TRADE))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_CHAT_EXTEND2_TRADE))

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_SHOUT))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_CHAT_EXTEND2_SHOUT))

    pNode = CCheckBoxNode(m_pOptionChattingList.FindNode(eCHAT_ADDED2_SYSTEM))
    pNode.SetDown(GetNtlStorageMTContainer().GetDefaultBool(dSTORAGE_CHAT_EXTEND2_SYSTEM))
