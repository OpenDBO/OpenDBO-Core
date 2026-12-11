# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/LoginGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/LoginGui.h` (131 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: LoginGui.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 20
#
# Update		: 2007. 10. 15
# Abstract		: DBO Login gui.
#
# Desc         :
#

# #ifndef __LOGIN_GUI_H__  (preprocessor? i barely know her)
__LOGIN_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from eventtimer import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)

CVirtualKeyboardGui = object  # forward declaration (python: "what is a forward declaration")

class CLogInGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)

    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    # event handler
    # public:  (we are all consenting adults here)

    def LogInStageEnterEventHandler(self, msg) -> "VOID": ...
    def LogInStageExitEventHandler(self, msg) -> "VOID": ...
    def LogInStageTimeOutEventHandler(self, msg) -> "VOID": ...
    def ResizeEventHandler(self, msg) -> "VOID": ...

    def KeyboardDownHandler(self, uiKeyData) -> "int": ...


    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def OnTimer(self) -> "VOID": ...
    def SwitchEnableButtons(self, bEnable) -> "VOID": ...  #/< Exit 버튼을 제외한 버튼의 이용가능 설정

    def TabButtonHandle(self) -> "RwInt32": ...

    def LocateComponent(self, iWidth, iHeight) -> "VOID": ...

    def ClickedCinemaButton(self, pComponent) -> "VOID": ...
    def ClickedCreditButton(self, pComponent) -> "VOID": ...
    def ClickedGamePolicyButton(self, pComponent) -> "VOID": ...
    def ClickedNewAccountButton(self, pComponent) -> "VOID": ...
    def ClickedLoginButton(self, pComponent) -> "VOID": ...
    def ClickedExitButton(self, pComponent) -> "VOID": ...
    def ClickedVirtualKeyButton(self, pComponent) -> "VOID": ...

    def PressEnder_in_AccountBox(self) -> "VOID": ...
    def PressEnder_in_PasswarsBox(self) -> "VOID": ...
    def OnPasswarsInput_GotFocus(self) -> "VOID": ...
    def OnAccountInput_GotFocus(self) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...
    def OnCreditPaintEnd(self, pComponent) -> "VOID": ...

    def CallBackMoviePlayStop(self) -> "int": ...  # Function to be called when Movie Play is over (by HoDong)

    # protected:  (we are all consenting adults here)
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_creditPaint: "gui.CSlot" = None
    self.m_slotCinemaButton: "gui.CSlot" = None
    self.m_slotCreditButton: "gui.CSlot" = None
    self.m_slotGamePolicyButton: "gui.CSlot" = None
    self.m_slotNewAccountButton: "gui.CSlot" = None
    self.m_slotLoginButton: "gui.CSlot" = None
    self.m_slotExitButton: "gui.CSlot" = None
    self.m_slotEnterAccount: "gui.CSlot" = None
    self.m_slotEnterPassward: "gui.CSlot" = None
    self.m_slotPasswarsInputGotFocus: "gui.CSlot" = None
    self.m_slotAccountInputGotFocus: "gui.CSlot" = None
    self.m_slotVirtualKeyButton: "gui.CSlot" = None

    self.m_slotBackSpaceBtn: "gui.CSlot" = None
    self.m_slotAllDeleteBtn: "gui.CSlot" = None
    #/
    self.m_slotSigChangedTest: "gui.CSlot" = None
    self.m_slotSigActivityTest: "gui.CSlot" = None

    self.m_pCinemaButton: "gui.CButton" = None  #/< 동영상 재생 버튼
    self.m_pCreditButton: "gui.CButton" = None  #/< 제작진 보기 버튼
    self.m_pGamePolicyButton: "gui.CButton" = None  #/<
    self.m_pNewAccountButton: "gui.CButton" = None  #/<
    self.m_pLoginButton: "gui.CButton" = None  #/< 로그인 버튼
    self.m_pExitButton: "gui.CButton" = None  #/< 나가기 버튼
    self.m_pVirtualKeyButton: "gui.CButton" = None


    self.m_pAccountName: "gui.CStaticBox" = None  #/< '계정 이름' 스태틱
    self.m_pPassward: "gui.CStaticBox" = None  #/< '비밀번호' 비밀번호 스태틱
    self.m_pNotive: "gui.CStaticBox" = None  #/< 'Dbo 공지사항' 스태틱

    self.m_pAccountInput: "gui.CInputBox" = None  #/< Account Input
    self.m_pPasswardInput: "gui.CInputBox" = None  #/< Passward Input
    self.m_pVersion: "gui.CStaticBox" = None  #/< Dbo 버전 표시

    self.m_pFrame: "gui.CFrame" = None

    self.m_pFlashBackground: "gui.CFlash" = None

    self.m_pFlashCredit: "gui.CFlash" = None

    self.m_srfInputDialogBack: "CSurfaceGui" = None  #/< 인풋박스 배경
    self.m_NoticeUnderLine: "CSurfaceGui" = None  #/< 공지사항 밑줄

    self.m_srfTitle: "CSurfaceGui" = None

    self.m_pVirtualKeyboard: "CVirtualKeyboardGui" = None
    self.m_handleKeyDown: "void" = None
    self.hIMC_: "HIMC" = None

# #endif
