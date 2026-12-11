# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/LinkEffectPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/LinkEffectPane.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
from MTCharacter import *  # noqa: F403 (it is fine)
from MTItem import *  # noqa: F403 (it is fine)
from MTObject import *  # noqa: F403 (it is fine)


# CLinkEffectPane form view

class CLinkEffectPane(CResizeFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # protected constructor used by dynamic creation
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum7606(IntEnum):
        IDD = IDD_LINKEFFECTPANE
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # protected:  (we are all consenting adults here)
    # Item에 설정할 데이터 구조체
    @dataclass  # was a struct
    class SLinkEffectItemData:
        self.pEventLinkEffect: "SEventLinkEffect" = None  #/< Link Effect Proeprty
        self.pEffectInstance: "CNtlInstanceEffect" = None  #/< 생성된 Effect의 포인터

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CLinkEffectPane":
        return m_pInstance

    def SetCharacter(self, pCharacter) -> None: ...  #/< 캐릭터를 설정한다.
    def SetItem(self, pItem) -> None: ...  #/< 아이템을 설정한다
    def SetObject(self, pObject) -> None: ...  #/< Object를 설정한다.
    def AttachEffect(self, pEventLinkEffect) -> "CNtlInstanceEffect": ...  #/< Effect를 Attach 한다.
    def UpdateEffect(self, pEventLinkEffect) -> "RwBool": ...  #/< 이미 생성된 Effect의 정보를 갱신한다.

    # protected:  (we are all consenting adults here)
    def SetEnable(self, bEnable) -> None: ...  #/< Control들의 Enable을 설정한다.
    def InitEffectList(self) -> None: ...  #/< Effect List를 Parser로부터 가져와서 설정한다.
    def AddLinkEffect(self, streffectName) -> "SEventLinkEffect": ...  #/< Link Effect를 추가한다.
    def DeleteEffect(self, pLinkEffectItemData) -> None: ...  #/< Effect를 삭제한다.
    def ClearListItem(self) -> None: ...  #/< 리스트 박스 항목의 ItemData를 제거한다.

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CLinkEffectPane" = None

    # Controls
    self.m_cbEffect: "CComboBox" = None
    self.m_lbEffect: "CListBox" = None

    # Member
    self.m_pCharacter: "CMTCharacter" = None  #/< 현재 Edit 하고 있는 캐릭터 객체
    self.m_pItem: "CMTItem" = None  #/< 현재 Edit 하고 있는 Item 객체
    self.m_pObject: "CMTObject" = None  #/< 현재 Edit 하고 있는 Object 객체
    self.m_pClump: "RpClump" = None  #/< 현재 Edit 하고 있는 객체의 Clump
    self.m_ePrevMode: "EModelToolMode" = None  #/< 이전 모델툴 모드

    # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...
    def OnCbnSelchangeCbEffect(self) -> "afx_msg void": ...
    def OnLbnSelchangeListEffect(self) -> "afx_msg void": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def OnDestroy(self) -> "afx_msg void": ...
