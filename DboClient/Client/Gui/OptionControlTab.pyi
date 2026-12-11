# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/OptionControlTab.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/OptionControlTab.h` (234 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: OptionControlTab.h
# Author		: Cho Hae sung
# Copyright		: (주)NTL
# Date			: 2007. 10. 15
# Abstract		:
#
# Desc			: Tab of Options

# #ifndef _OPTIONCONTROLTAB_H_  (preprocessor? i barely know her)
_OPTIONCONTROLTAB_H_ = True

# pragma once: Python only imports a module once, so this is now a feature

from GuiLineTree import *  # noqa: F403 (it is fine)

# OptionControlList의 Size
dOPTIONCONTROL_LIST_X = 0
dOPTIONCONTROL_LIST_Y = 0
dOPTIONCONTROL_LIST_WIDTH = 288
dOPTIONCONTROL_LIST_HEIGHT = 240

# OptionControlList ScrollBar의 Size
dOPTIONCONTROL_LIST_SCROLL_WIDTH = 12
dOPTIONCONTROL_LIST_SCROLL_HEIGHT = 19
dOPTIONCONTROL_LIST_SLIDER_WIDTH = 12
dOPTIONCONTROL_LIST_SLIDER_HEIGHT = 39

# OptionControl의 StaticBox(설명 부분)
dOPTIONCONTROL_STATICBOX_X = 0
dOPTIONCONTROL_STATICBOX_Y = 0
dOPTIONCONTROL_STATICBOX_WIDTH = 288
dOPTIONCONTROL_STATICBOX_HEIGHT = 415
dOPTIONCONTROL_STATICBOX_COLOR = RGB(255, 219, 71)
dOPTIONCONTROL_STATICBOX_WARNING_COLOR = RGB(255, 219, 71)
dOPTIONCONTROL_STATICBOX_GUIDE_COLOR = RGB(255, 219, 71)

##define dOPTIONCONTROL_STATICBOX_WARNING_COLOR	RGB(255, 0, 0)
##define dOPTIONCONTROL_STATICBOX_GUIDE_COLOR	RGB(0, 255, 255)

# COptionControlCategoryNode [+] Button의 Size
dOPTIONCONTROL_CATEGORY_BUTTON_X = 0
dOPTIONCONTROL_CATEGORY_BUTTON_Y = 0
dOPTIONCONTROL_CATEGORY_BUTTON_WIDTH = 140
dOPTIONCONTROL_CATEGORY_BUTTON_HEIGHT = 20

# COptionControlCategoryNode Title의 Size
dOPTIONCONTROL_CATEGORY_TITLE_X = 30
dOPTIONCONTROL_CATEGORY_TITLE_Y = 0
dOPTIONCONTROL_CATEGORY_TITLE_WIDTH = 140
dOPTIONCONTROL_CATEGORY_TITLE_HEIGHT = 20
dOPTIONCONTROL_CATEGORY_TITLE_COLOR = RGB(255, 255, 255)
dOPTIONCONTROL_CATEGORY_TITLE_COLOR_DOWN = RGB( 255, 219, 71 )

# COptionControlActionNode StaticBox의 Size
dOPTIONCONTROL_ACTIONNODE_TITLE_X = 0
dOPTIONCONTROL_ACTIONNODE_TITLE_Y = 0
dOPTIONCONTROL_ACTIONNODE_TITLE_WIDTH = 147
dOPTIONCONTROL_ACTIONNODE_TITLE_HEIGHT = 19
dOPTIONCONTROL_ACTIONNODE_TITLE_COLOR = RGB(255, 255, 255)

# Action Node Statib Box Text의 Coordinate
dOPTIONCONTROL_ACTIONNODE_TEXT_COORD_X = 10
dOPTIONCONTROL_ACTIONNODE_TEXT_COORD_Y = 3

# COptionControlActionNode Button의 Size
dOPTIONCONTROL_ACTIONNODE_BUTTON_X = 150
dOPTIONCONTROL_ACTIONNODE_BUTTON_Y = 0
dOPTIONCONTROL_ACTIONNODE_BUTTON_WIDTH = 91
dOPTIONCONTROL_ACTIONNODE_BUTTON_HEIGHT = 19
dOPTIONCONTROL_ACTIONNODE_BUTTON_COLOR = RGB(255, 255, 255)

# CGuiLineTree를 구성하는 Item들의 Size
dOPTIONCONTROL_LINE_HEIGHT = 20
dOPTIONCONTROL_LINE_MARGIN = 4
dOPTIONCONTROL_CHILD_MARGIN_WIDTH = 20

# Action들을 그룹짓는 기준
dOPTIONCONTROL_CATEGORY_AVATAR = -2 // 아바타 관련
dOPTIONCONTROL_CATEGORY_TARGET = -3 // 타겟 행동
dOPTIONCONTROL_CATEGORY_QUICKSLOT = -4 // 퀵슬롯 행동
dOPTIONCONTROL_CATEGORY_WINDOW = -5 // 윈도우 관련 행동
dOPTIONCONTROL_CATEGORY_FIXED = -6 // 고정(단축키 변경 불가능)

#//////////////////////////////////////////////////////////////////////////////////////////////////
# Class : COptionControlCategoryNode, COptionControlActionNode, COptionControlList, COptionControl
# Modified by Kell ( 2007. 10. 01 )
#
# COptionControlList(CGuiLineTree)의 구성
# (RootNode)
#     ├ COptionControlCategoryNode(CGuiLineTreeNode) ( 예: [+] 아바타 행동 관련 )
#     │ ├ COptionControlActionNode(CGuiLineTreeNode)  ( 예:  [아바타 전진]  [ W ] )
#     │ ├ COptionControlActionNode(CGuiLineTreeNode)
#     │ └ ...
#     ├ COptionControlCategoryNode(CGuiLineTreeNode)
#     └ ...
#/////////////////////////////////////////////////////////////////////////////////////////////////

#
# \ingroup Client
# 조작키 옵션 윈도우의 Action의 Group을 표시하는 NODE
class COptionControlCategoryNode(CGuiLineTreeNode):
    # public:  (we are all consenting adults here)
    def __init__(self, pMgr, strTitle, nID): ...
    def __del__(self): ...

    def ShowProc(self) -> None: ...  #/< CGuiLineTreeNode에서의 Override
    def HideProc(self) -> None: ...  #/< CGuiLineTreeNode에서의 Override

    def OnClickBtnExpand(self, pComponent) -> None: ...  #/< + 버튼을 클릭할때 실행되는 함수
    def OnClickBtnReduce(self, pComponent) -> None: ...  #/< - 버튼을 클릭할때 실행되는 함수

    # protected:  (we are all consenting adults here)
    self.m_pStbTitle: "gui.CStaticBox" = None  #/< Action Group의 Title

    self.m_pBtnExpand: "gui.CButton" = None  # + Button
    self.m_pBtnReduce: "gui.CButton" = None  # - Button

    self.m_slotClickedBtnExpand: "gui.CSlot" = None  # + Button's signal
    self.m_slotClickedBtnReduce: "gui.CSlot" = None  # - Button's signal

#
# \ingroup Client
# 조작키 옵션 윈도우 Action Group의 Item들을 표시하는 Node
class COptionControlActionNode(CGuiLineTreeNode):
    # public:  (we are all consenting adults here)
    def __init__(self, pMgr, strTitle, nAction, bFixed=False): ...
    def __del__(self): ...

    def ShowProc(self) -> None: ...
    def HideProc(self) -> None: ...

    #/< 키 이름의 버튼
    def OnClickBtnSetKey(self, pComponent) -> None: ...

    #/< 키 버튼의 이름을 지정
    def SetText(self, strTitle) -> None: ...

    def Update(self) -> None: ...

    def RestoreBtnSetKey(self) -> None:
        m_pBtnSetKey.Enable()

    # protected:  (we are all consenting adults here)
    self.m_pStbTitle: "gui.CStaticBox" = None  #/< 액션의 이름

    self.m_pBtnSetKey: "gui.CButton" = None  #/< 키 지정 버튼

    self.m_slotClickedBtnSetKey: "gui.CSlot" = None  #/< 키 지정 버튼의 signal

    self.m_nAction: "RwUInt32" = None  #/< 액션값을 가지고 있는다.
    self.m_bFixed: "RwBool" = None

#
# \ingroup Client
# CGuiLineTreeNode를 상속받는 윈도우 조작키 관련 Node들을 관리하기 위해
# CGuiLineTree를 상속받은 매니저 클래스
class COptionControlList(CGuiLineTree):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, rect, pParent, nLineHeight, nLineMargin, nChildXMargin, nScrollBarWidth, pOptionControl=None) -> "RwBool": ...

    def CreateTree(self) -> None: ...  #/< 트리를 구축한다.

    #/< 트리를 업데이트 한다.
    def UpdateNode(self) -> None: ...

    #/< 스크롤 바를 휠마우스 조작을 하기 위해
    def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> None: ...

    #/< 현재의 COptionControlList가 속해있는 탭을 부른다.
    def GetParentTab(self) -> "COptionControl": ...

    # protected:  (we are all consenting adults here)
    self.m_pOptionControl: "COptionControl" = None

    self.m_slotCaptureWheelMove: "gui.CSlot" = None

#
# \ingroup Client
# COptionBase를 상속받아서 옵션 윈도우의 탭 중에 하나인 조작키 관련 탭을 구성
# CGuiLineTree를 포함하여 조작키 입력 지정을 받을 수 있음
class COptionControl(COptionBase):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pOptionWindow) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Show(self) -> None: ...
    def Hide(self) -> None: ...

    def OnInit(self) -> None: ...
    def OnReset(self) -> None: ...
    def OnOk(self) -> None: ...
    def OnCancel(self) -> None: ...
    def OnHandleEvents(self, pMsg) -> None: ...

    # 출력될 안내 메시지
    # public:  (we are all consenting adults here)

    def SetGuideText(self, uiColor, pString) -> None: ...

    def SetGuideDefault(self) -> None: ...  #/< 기본 안내
    def SetGuideChange(self, nAction) -> None: ...  #/< nAction과 중복됩니다. nAction은 지정안됨으로...
    def SetGuideFixed(self, nAction) -> None: ...  #/< %s 은 변경 불가능 합니다.
    def SetGuideNegativeMode(self) -> None: ...  #/< 현재 모드에서는 변경이 불가능합니다.


    # protected:  (we are all consenting adults here)
    self.m_pOptionControlList: "COptionControlList" = None  #/< 라인트리의 매니저
    self.m_pDlgControlList: "gui.CDialog" = None  #/< 라인트리의 부모가 될 Dialog

    self.m_pStbControlTitle: "gui.CStaticBox" = None  #/< 조작키 변경 창의 제목
    self.m_pStbControlBack: "gui.CStaticBox" = None  #/< 옵션창의 텍스트 출력창 배경
    self.m_pStbControlText: "gui.CStaticBox" = None  #/< 옵션창의 텍스트 출력창

# #endif//OPTIONREFACTOR
