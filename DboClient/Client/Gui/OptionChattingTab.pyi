# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/OptionChattingTab.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/OptionChattingTab.h` (216 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: OptionChattingTab.h
# Author		: Hae sung, Cho
# Copyright		: (주)NTL
# Date			: 2008. 9. 11
# Abstract		:
#
# Desc			: Tab of Chatting

# #ifndef _OPTIONCHATTINGTAB_H_  (preprocessor? i barely know her)
_OPTIONCHATTINGTAB_H_ = True

# pragma once: Python only imports a module once, so this is now a feature

from GuiLineTree import *  # noqa: F403 (it is fine)

# Option Chatting List의 Size
dOPTIONCHATTING_LIST_X = 0
dOPTIONCHATTING_LIST_Y = 0
dOPTIONCHATTING_LIST_WIDTH = 288
dOPTIONCHATTING_LIST_HEIGHT = 304

# OptionChattingList ScrollBar의 Size
dOPTIONCHATTING_LIST_SCROLL_WIDTH = 12
dOPTIONCHATTING_LIST_SCROLL_HEIGHT = 19
dOPTIONCHATTING_LIST_SLIDER_WIDTH = 12
dOPTIONCHATTING_LIST_SLIDER_HEIGHT = 39

# CGuiLineTree를 구성하는 Item들의 Size
dOPTIONCHATTING_LINE_HEIGHT = 20
dOPTIONCHATTING_LINE_MARGIN = 4
dOPTIONCHATTING_CHILD_MARGIN_WIDTH = 20

# 채팅창의 옵션을 그룹짓는 ID
dOPTIONCHATTING_CATEGORY_COMMON = -2
dOPTIONCHATTING_CATEGORY_BASIC = -3
dOPTIONCHATTING_CATEGORY_ADDED = -4
dOPTIONCHATTING_CATEGORY_ADDED2 = -5

class eCHATOPTIONID(IntEnum):
    # Common
    eCHAT_INPUTMODE = 0
    eCHAT_WINDOWLOCK = auto()
    eCHAT_WINDOWMSCROLL = auto()
    eCHAT_ADDEDWINDOW = auto()
    eCHAT_ADDEDWINDOW2 = auto()
    eCHAT_WINDOWOPACITY = auto()

    # Basic
    eCHAT_BASIC_NORMAL = auto()
    eCHAT_BASIC_WISPHER = auto()
    eCHAT_BASIC_PARTY = auto()
    eCHAT_BASIC_FIND_PARTY = auto()
    eCHAT_BASIC_GUILD = auto()
    eCHAT_BASIC_TRADE = auto()
    eCHAT_BASIC_SHOUT = auto()
    eCHAT_BASIC_SYSTEM = auto()

    # Added
    eCHAT_ADDED_NORMAL = auto()
    eCHAT_ADDED_WISPHER = auto()
    eCHAT_ADDED_PARTY = auto()
    eCHAT_ADDED_FIND_PARTY = auto()
    eCHAT_ADDED_GUILD = auto()
    eCHAT_ADDED_TRADE = auto()
    eCHAT_ADDED_SHOUT = auto()
    eCHAT_ADDED_SYSTEM = auto()

    # Added2
    eCHAT_ADDED2_NORMAL = auto()
    eCHAT_ADDED2_WISPHER = auto()
    eCHAT_ADDED2_PARTY = auto()
    eCHAT_ADDED2_FIND_PARTY = auto()
    eCHAT_ADDED2_GUILD = auto()
    eCHAT_ADDED2_TRADE = auto()
    eCHAT_ADDED2_SHOUT = auto()
    eCHAT_ADDED2_SYSTEM = auto()

    eCHATOPTIONID_NUMS = eCHAT_ADDED_SYSTEM
    INVALID_CHATOPTIONID = 0xFF

#
# \ingroup client
class COptionChattingCategoryNode(CGuiLineTreeNode):
    # public:  (we are all consenting adults here)
    def __init__(self, pMgr, strTitle, nID): ...
    def __del__(self): ...

    def ShowProc(self) -> None: ...  #/< CGuiLineTreeNode에서의 Override
    def HideProc(self) -> None: ...  #/< CGuiLineTreeNode에서의 Override

    def OnClickBtnExpand(self, pComponent) -> None: ...  #/< + 버튼을 클릭할때 실행되는 함수
    def OnClickBtnReduce(self, pComponent) -> None: ...  #/< - 버튼을 클릭할때 실행되는 함수

    # protected:  (we are all consenting adults here)
    self.m_pBtnExpand: "gui.CButton" = None  # + Button
    self.m_pBtnReduce: "gui.CButton" = None  # - Button

    self.m_slotClickedBtnExpand: "gui.CSlot" = None  # + Button's signal
    self.m_slotClickedBtnReduce: "gui.CSlot" = None  # - Button's signal

#
# \ingroup client
# 체크박스를 사용하는 옵션
class CCheckBoxNode(CGuiLineTreeNode):
    # public:  (we are all consenting adults here)
    def __init__(self, pMgr, nID, strTitle, strToolTip): ...
    def __del__(self): ...

    def ShowProc(self) -> None: ...
    def HideProc(self) -> None: ...

    def SetDown(self, bDown) -> None:
        m_pBtnCheck.SetDown( B2b(bDown) )
    def SetDown(self, bDown) -> None:
        m_pBtnCheck.SetDown( bDown )
    def GetDown(self) -> "bool":
        return m_pBtnCheck.IsDown()

    def OnToggledCheckBox(self, pComponent, bDown) -> None: ...
    # protected:  (we are all consenting adults here)
    self.m_pBtnCheck: "gui.CButton" = None
    self.m_pStbTitle: "gui.CStaticBox" = None

    self.m_slotToggledBtnCheck: "gui.CSlot" = None

#
# \ingroup client
# 슬라이더를 사용하는 옵션
class CSliderNode(CGuiLineTreeNode):
    # public:  (we are all consenting adults here)
    def __init__(self, pMgr, nID, strTitle, strToolTip): ...
    def __del__(self): ...

    def OnChangeSlider(self, nValue) -> None: ...

    def GetValue(self) -> "RwInt32":
        return m_pScrSlider.GetValue()
    def SetValue(self, nValue) -> None:
        m_pScrSlider.SetValue( nValue )

    def ShowProc(self) -> None: ...
    def HideProc(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pStbTitle: "gui.CStaticBox" = None
    self.m_pScrSlider: "gui.CScrollBar" = None

    self.m_slotChangedScrSlider: "gui.CSlot" = None
    self.m_slotValueChanged: "gui.CSlot" = None

#
# \ingroup client
class COptionChattingList(CGuiLineTree):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, rect, pParent, nLineHeight, nLineMargin, nChildXMargin, nScrollBarWidth, pOptionChatting=None) -> "RwBool": ...

    def CreateTree(self) -> None: ...  #/< 트리를 구축한다.

    #/< 스크롤 바를 휠마우스 조작을 하기 위해
    def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> None: ...


    # protected:  (we are all consenting adults here)
    self.m_pOptionChatting: "COptionChatting" = None

    self.m_slotCaptureWheelMove: "gui.CSlot" = None

#
# \ingroup client
# COptionBase 를 상속 받아서 옵션 윈도우의 탭 중의 하나인 채팅창 관련 탭을 궛ㅇ
# CGuiLineTree를 사용하여 채팅창과 관련된 각종 옵션을 설정할 수 있게 하는 클래스
class COptionChatting(COptionBase):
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

    # 구현
    def LoadSerializer(self) -> "VOID": ...
    def SaveSerializer(self) -> "VOID": ...
    def DefaultOption(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pOptionChattingList: "COptionChattingList" = None  #/< 라인트리의 매니저
    self.m_pDlgChattingList: "gui.CDialog" = None  #/< 라인트리의 부모가 될 Dialog

# #endif
