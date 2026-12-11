# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DirectionPropRefreeView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/DirectionPropRefreeView.h` (116 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from afxwin import *  # noqa: F403 (it is fine)
from CustomItems import *  # noqa: F403 (it is fine)

_SWorldPickInfo = object  # forward declaration (python: "what is a forward declaration")

CNtlSLCENode = object  # forward declaration (python: "what is a forward declaration")
CNtlSLCENodeReferee = object  # forward declaration (python: "what is a forward declaration")

# CDirectionPropRefreeView 폼 뷰입니다.

class CDirectionPropRefreeView(CResizeFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum7107(IntEnum):
        IDD = IDD_DIRECTION_PROP_REFREE

    class eButtonInputType(IntEnum):
        BUTTON_INPUT_TYPE_NONE = auto()
        BUTTON_INPUT_TYPE_POS = auto()
        BUTTON_INPUT_TYPE_TARGET_POS = auto()

    @dataclass  # was a struct
    class sANIM_DATA:
        self.uiAnimID: "RwUInt32" = None
        self.strAnimName: "CString" = None

    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    self.m_staticRefree: "CStatic" = None

    self.m_PropGrid: "CPropertyGrid" = None
    self.m_pCategoryItem: "CPropertyGridItem" = None

    # Direction type
    self.m_pDirectionTypeItemEnum: "CPropertyGridItemEnum" = None

    self.m_pGridItemAngle: "CPropertyGridItemDouble" = None

    # Move
    self.m_pGridItemMoveType: "CPropertyGridItemEnum" = None
    self.m_pGridItemMoveSpeed: "CPropertyGridItemDouble" = None
    self.m_pGridItemPosButton: "CCustomItemButton" = None
    self.m_pGridItemPosX: "CPropertyGridItemDouble" = None
    self.m_pGridItemPosY: "CPropertyGridItemDouble" = None
    self.m_pGridItemPosZ: "CPropertyGridItemDouble" = None
    self.m_pGridItemTargetButton: "CCustomItemButton" = None
    self.m_pGridItemTargetX: "CPropertyGridItemDouble" = None
    self.m_pGridItemTargetY: "CPropertyGridItemDouble" = None
    self.m_pGridItemTargetZ: "CPropertyGridItemDouble" = None

    self.m_eButtonInputType: "eButtonInputType" = None

    self.m_pCurRefreeData: "CNtlSLCENodeReferee" = None

    self.m_lcAnimationList: "CListBox" = None
    self.m_lcSelectedAnimationList: "CListBox" = None
    self.m_ComboAnimPlayType: "CComboBox" = None

    self.m_ListBoxNarrationList: "CListBox" = None
    self.m_ComboBoxNarrationPlayType: "CComboBox" = None

    self.m_iLastSelectedIndex_in_ListBoxNarrationList: "int" = None

    # public:  (we are all consenting adults here)
    def OnDestroy(self) -> "afx_msg void": ...
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnInitialUpdate(self) -> None: ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnShowWindow(self, bShow, nStatus) -> "afx_msg void": ...
    def OnBnClickedButton_Delete(self) -> "afx_msg void": ...
    def OnBnClickedButton_Up(self) -> "afx_msg void": ...
    def OnBnClickedButton_Down(self) -> "afx_msg void": ...
    def OnLbnDblclkList_AnimList(self) -> "afx_msg void": ...
    def OnCbnSelchangeCombo1(self) -> "afx_msg void": ...

    def OnBnClickedButton_NarrationAdd(self) -> "afx_msg void": ...

    def OnLbnSelchangeList_Narration(self) -> "afx_msg void": ...
    def OnBnClickedButton_NarrationDelete(self) -> "afx_msg void": ...
    def OnBnClickedButton_NarrationUp(self) -> "afx_msg void": ...
    def OnBnClickedButton_NarrationDown(self) -> "afx_msg void": ...
    def OnCbnSelchangeCombo_NarrationPlayType(self) -> "afx_msg void": ...

    def OnGridNotify(self, wParam, lParam) -> "LRESULT": ...

    def SetProperty(self, pNode) -> None: ...
    def SetPickInfo(self, pPickInfo) -> None: ...

    def RefreshNarrationList(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def SetAnimIDEnum(self) -> None: ...
    def DestroyListItem(self) -> None: ...
