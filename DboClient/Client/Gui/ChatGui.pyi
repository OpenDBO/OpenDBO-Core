# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ChatGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/ChatGui.h` (162 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: ChatGui.h
# Author		: Peessi
# Copyright	: (占쏙옙)NTL
# Date			: 2007. 5. 10
# Abstract		: DBO chatting gui.
#
# Desc         :
#

# #ifndef __CHAT_GUI_H__  (preprocessor? i barely know her)
__CHAT_GUI_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)
from ChatDefine import *  # noqa: F403 (it is fine)


CChatOptionGui = object  # forward declaration (python: "what is a forward declaration")
CChatDisplayGui = object  # forward declaration (python: "what is a forward declaration")
CChatReceiver = object  # forward declaration (python: "what is a forward declaration")
CChatSender = object  # forward declaration (python: "what is a forward declaration")

#

class CChatGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    LIST_DISPLAY_GUI = list

    @dataclass  # was a struct
    class sChatOption:
        self.bAlwaysInput: "RwBool" = None  #/< ä���Է��� �Է¸�尡 �����Ǵ��� ����
        self.bLockChatDisplay: "bool" = None
        self.bShowChatScroll: "bool" = None
        self.byAlpha: "RwUInt8" = None

    @dataclass  # was a struct
    class sPositionInfo:
        self.iOldScreenHeight: "RwInt32" = None  #/< 클占쏙옙占싱억옙트 Resize占쏙옙 占싹단울옙占쏙옙 占쏙옙占쏙옙占쏙옙 占신몌옙 占쏙옙占쏙옙 占쏙옙占쏙옙


    #! Constructor & Destructor
    def __init__(self, pName): ...
    def __del__(self, arg1): ...

    #! Operation
    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def ActionMapTabKey(self, arg1) -> "RwInt32": ...
    def ActionMapChangeTab(self, uiOption) -> "RwInt32": ...

    def IsFocused(self, arg1) -> "RwBool": ...

    def FocusToInput(self, arg1) -> "VOID": ...

    def ShowChatButton(self, eType, bShow) -> "VOID": ...

    def SetChatType(self, eType, wchReceiverName=None) -> "VOID": ...
    def GetChatType(self) -> "eChatType": ...

    def SetLastRecieveWhisperName(self, pwcName) -> "VOID": ...
    def GetLastRecieveWhisperName(self, arg1) -> "str":
        return m_wstrLastRecieveWhisterName

    def SetLastSentWhisperName(self, pwcName) -> "VOID": ...
    def GetLastSentWhisperName(self) -> "str":
        return m_wstrLastSentWhisperName

    def GetReceiver(self) -> "CChatReceiver":
        return m_pChatReceiver

    def SetDismovableDisplayPositioin(self, bForce=False) -> "VOID": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def __init__(self, arg1):
        pass

    def AddDisplayGui(self, byIndex) -> "RwBool": ...
    def RemoveDisplayGui(self, byDisplayIndex) -> "VOID": ...
    def ShowChatGui(self, bShow) -> "VOID": ...
    def SetComponentPosition(self) -> "VOID": ...

    # Chat option
    def Option_AlwaysInput(self, bEnable) -> "VOID": ...
    def Option_LockChatDisplay(self, bEnable) -> "VOID": ...
    def Option_MoreDisplayGui(self, byIndex) -> "VOID": ...
    def Option_LessDisplayGui(self, byIndex) -> "VOID": ...
    def Option_Alpha(self, byAlpha) -> "VOID": ...
    def Option_DisplayChatLogType(self, byDisplayIndex, eType, bEnable) -> "VOID": ...

    # Option_DisplayChatLogType 함수를 모두 호출한 뒤에 그 결과를 적용하기 위한 함수
    def Option_RefreshDisplayChatLog(self, byDisplayIndex) -> "VOID": ...

    #! Callbacks
    def OnGotFocus(self, arg1) -> "VOID": ...
    def OnLostFocus(self, arg1) -> "VOID": ...
    def OnInputReturn(self, arg1) -> "VOID": ...
    def OnInputSpaceUp(self) -> None: ...
    def OnOptionButton(self, pComponent) -> "VOID": ...
    def OnChatTypeButton(self, pComponent) -> "VOID": ...
    def OnModeSelBtnClick(self, pComponent) -> "VOID": ...
    def OnMove(self, nOldX, nOldY) -> "VOID": ...
    def OnResize(self, iOldW, iOldH) -> "VOID": ...
    def OnESCKeyUp(self, arg1) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...

    def HideInput(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_slotGotFocus: "gui.CSlot" = None
    self.m_slotLostFocus: "gui.CSlot" = None
    self.m_slotReturn: "gui.CSlot" = None
    self.m_slotSpaceUp: "gui.CSlot" = None
    self.m_slotOption: "gui.CSlot" = None
    self.m_slotChatButton = [None] * NUM_NET_CHAT_TYPE  # was gui.CSlot[NUM_NET_CHAT_TYPE]
    self.m_slotModeSelBtnClick: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None
    self.m_slotResize: "gui.CSlot" = None
    self.m_slotIMEChange: "gui.CSlot" = None
    self.m_slotESCKeyUp: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

    self.m_pManagerDialog: "gui.CDialog" = None
    self.m_pSelBtn: "gui.CButton" = None
    self.m_pOptionBtn: "gui.CButton" = None
    self.m_pChatTypeButton = [None] * NUM_NET_CHAT_TYPE  # was gui.CButton[NUM_NET_CHAT_TYPE]
    self.m_pChatTypePanel = [None] * NUM_NET_CHAT_TYPE  # was gui.CPanel[NUM_NET_CHAT_TYPE]
    self.m_pIME: "gui.CStaticBox" = None
    self.m_pInput: "gui.CInputBox" = None

    self.m_pstbTextType: "gui.CStaticBox" = None
    self.m_pstbTextTypeSmall: "gui.CStaticBox" = None

    self.m_InputBackground: "CWindowby3" = None

    #! Variables
    self.m_listDisplayGui: "LIST_DISPLAY_GUI" = None
    self.m_pChatOptionGui: "CChatOptionGui" = None
    self.m_pChatReceiver: "CChatReceiver" = None
    self.m_pSender: "CChatSender" = None

    self.m_wstrLastSentWhisperName: "str" = None  # Character name we last sent a whisper to.
    self.m_wstrLastRecieveWhisterName: "str" = None  # Character name we last received a whisper from.

    self.m_bChatModeEndReturn: "RwBool" = None
    self.m_bRenderBackground: "RwBool" = None
    self.m_bInitializedOption: "RwBool" = None  #/ 占심션울옙 占쏙옙占쏙옙 占십깍옙화占쏙옙 占쌩댐옙
    self.m_eChatType: "eChatType" = None
    self.m_ChatOption: "sChatOption" = None
    self.m_tPositionInfo: "sPositionInfo" = None

# #endif
