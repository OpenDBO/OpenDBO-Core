# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/PetitionGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/PetitionGui.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: PetitionGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 10. 23
# Abstract		:
#
# Desc			: GM 상담 요청창

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# cleint
from Windowby3 import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)

class CPetitionGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    # avooo's comment : GM 상담 요청창은 게임의 내용이 아니며 이미 다른 다이얼로그가
    #					 꽉 들어찬 상태에서 고정적으로 자리를 정할 수도 없다.
    #					 언제나 유저가 위치를 변경할 수 있도록 한다.
    def SetMovable(self, bMovable) -> None:
        pass

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def EnableControll(self, bEnable) -> "VOID": ...

    def SetTextCategory(self, iSelect=INVALID_INDEX) -> "VOID": ...
    def SetTextCategory2(self, iSelect=INVALID_INDEX) -> "VOID": ...

    def GetCategory1Text(self, iSelect) -> "WCHAR": ...
    def GetCategory2Text(self, iSelect) -> "WCHAR": ...

    def OnClicked_CloseButton(self, pComponent) -> "VOID": ...
    def OnClicked_SendButton(self, pComponent) -> "VOID": ...

    def OnItemSelect(self, nIndex) -> "VOID": ...
    def OnItemSelect2(self, nIndex) -> "VOID": ...

    def OnGotFocus(self) -> "VOID": ...
    def OnLostFocus(self) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotItemSelect: "gui.CSlot" = None
    self.m_slotItemSelect2: "gui.CSlot" = None
    self.m_slotCloseButton: "gui.CSlot" = None
    self.m_slotSendButton: "gui.CSlot" = None
    self.m_slotGotFocus: "gui.CSlot" = None
    self.m_slotLostFocus: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    self.m_pCloseButton: "gui.CButton" = None  #/< 닫기 버튼

    self.m_pCategory: "gui.CComboBox" = None  #/< 대분류 카테고리
    self.m_pCategory2: "gui.CComboBox" = None  #/< 소분류 카테고리

    self.m_pInput: "gui.CInputBox" = None  #/< 진정내용

    self.m_pDialogName: "gui.CStaticBox" = None  #/< 다이얼로그 제목
    self.m_pCategoryStatic: "gui.CStaticBox" = None  #/< 대분류 카테고리
    self.m_pCategoryStatic2: "gui.CStaticBox" = None  #/< 소분류 카테고리
    self.m_pCategoryMessage: "gui.CStaticBox" = None  #/< 대분류 카테고리 선택 메세지
    self.m_pCategoryMessage2: "gui.CStaticBox" = None  #/< 소분류 카테고리 선택 메세지

    self.m_pSendButton: "gui.CButton" = None  #/< 전송버튼

    self.m_BackPanel: "CWindowby3" = None  #/< 배경
    self.m_srfCaregoryBack: "CSurfaceGui" = None  #/< 카테고리 1 배경
    self.m_srfCaregoryBack2: "CSurfaceGui" = None  #/< 카테고리 2 배경
