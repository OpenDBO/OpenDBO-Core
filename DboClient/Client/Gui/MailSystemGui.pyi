# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/MailSystemGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/MailSystemGui.h` (488 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSLMailSystem import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)
from SlotGui import *  # noqa: F403 (it is fine)

dMAILSYSTEM_UI_SLOT_LEFT = 16
dMAILSYSTEM_UI_SLOT_TOP = 39
dMAILSYSTEM_UI_SLOT_GAP = 63

dMAILSYSTEM_UI_SLOT_ICON_LEFT = 4
dMAILSYSTEM_UI_SLOT_ICON_TOP = 24

dMAILSYSTEM_UI_CALC_OFFSET = 104

dMAILSYSTEM_REFRESH_TIME = 60.0

CMailSlotGui = object  # forward declaration (python: "what is a forward declaration")
CMailSystemGui = object  # forward declaration (python: "what is a forward declaration")
CMailSystemReadGui = object  # forward declaration (python: "what is a forward declaration")
CMailSystemMsg = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup client
# \brief 메일에서 사용될 Message Box의 타입등을 정의한다.
class CMailSystemMsg:
    # public:  (we are all consenting adults here)
    class eMAILSYSTEM_MSG_BUFFER(IntEnum):
        BUFFER_SAY_SIZE = 1024
        BUFFER_BOX_SIZE = 512

    class eMAILSYSTEM_MSG_SAY_TYPE(IntEnum):
        MAIL_MSG_SAY_SEND_SUCCEED = auto()
        MAIL_MSG_SAY_ATTACH_ZENNY = auto()
        MAIL_MSG_SAY_MAIL_NOT_LOCK = auto()

        MAIL_MSG_SAY_RECEIVE_ITEM = auto()
        MAIL_MSG_SAY_RECEIVE_ZENNY = auto()
        MAIL_MSG_SAY_RECEIVE_ZENNY_REQ = auto()
        MAIL_MSG_SAY_RECEIVE_ACCEPT_MAIL = auto()
        MAIL_MSG_SAY_ITEM_NOT_ATTACH = auto()

    class eMAILSYSTEM_MSG_BOX_TYPE(IntEnum):
        MAIL_MSG_BOX_PLEASE_TARGETNAME = auto()
        MAIL_MSG_BOX_PLEASE_MAILCONTENT = auto()
        MAIL_MSG_BOX_SEND_BASIC = auto()
        MAIL_MSG_BOX_SEND_ITEM = auto()
        MAIL_MSG_BOX_SEND_ZENNY = auto()
        MAIL_MSG_BOX_SEND_ITEM_ZENNY = auto()
        MAIL_MSG_BOX_SEND_ITEM_ZENNY_REQ = auto()
        MAIL_MSG_BOX_SEND_ZENNY_REQ = auto()
        MAIL_MSG_BOX_AWAY_ON = auto()
        MAIL_MSG_BOX_AWAY_OFF = auto()
        MAIL_MSG_BOX_RECEIVE_ITEM = auto()
        MAIL_MSG_BOX_RECEIVE_ZENNY = auto()
        MAIL_MSG_BOX_RECEIVE_ITEM_ZENNY = auto()
        MAIL_MSG_BOX_RECEIVE_ITEM_ZENNY_REQ = auto()
        MAIL_MSG_BOX_RECEIVE_ZENNY_REQ = auto()
        MAIL_MSG_BOX_DELETE = auto()
        MAIL_MSG_BOX_RETURN = auto()
        MAIL_MSG_BOX_SELECT_REQ_OR_SEND = auto()
        MAIL_MSG_BOX_MAILCONTENT_SLANGDER = auto()

    def MsgSay(self, eType, *args) -> None: ...
    def MsgBox(self, eType, *args) -> None: ...
    def ModReturnMsg(self, pwcBuffer, uiSize, pMailProfile) -> None: ...
    def ModReplyMsg(self, pwcBuffer, uiSize, pMailProfile) -> None: ...
    def GetItemName(self, pMailProfile, bItemText) -> "WCHAR": ...
    def GetItemName(self, itemTblidx) -> "WCHAR": ...


#
# \ingroup client
# \brief MailSystem에서의 Mail Slot등을 정의한다.
class CMailSlotGui(CNtlPLGui):
    class eMAILSYSTEM_SLOT_ICON(IntEnum):
        ICON_MAIL = auto()
        ICON_MAIL_ATTACH = auto()
        ICON_MAIL_READ = auto()
        ICON_MAIL_ATTACH_READ = auto()
        ICON_NUM = auto()

    # protected:  (we are all consenting adults here)
    self.m_pBtnSlot: "gui.CButton" = None
    self.m_pStbName: "gui.CStaticBox" = None
    self.m_pStbContent: "gui.CStaticBox" = None
    self.m_pStbDay: "gui.CStaticBox" = None
    self.m_pBtnLock: "gui.CButton" = None
    self.m_pBtnCheck: "gui.CButton" = None  #/< 체크박스

    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaintBtnSlot: "gui.CSlot" = None
    self.m_slotClickedBtnSlot: "gui.CSlot" = None
    self.m_slotClickedBtnLock: "gui.CSlot" = None
    self.m_slotToggledBtnCheck: "gui.CSlot" = None

    self.m_IconMail = [None] * ICON_NUM  # was CSurfaceGui[ICON_NUM]
    self.m_pIconMail: "CSurfaceGui" = None
    self.m_bLock: "bool" = None
    self.m_bCheck: "bool" = None
    self.m_sMailProfile: "sMAIL_PROFILE" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self, pParent, iX, iY) -> "RwBool": ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def OnMove(self, iOldX, iOldY) -> None: ...
    def OnPaintBtnSlot(self) -> None: ...
    def OnClickedBtnSlot(self, pComponent) -> None: ...
    def OnClickedBtnLock(self, pComponent) -> None: ...
    def OnToggledBtnCheck(self, pComponent, bDown) -> None: ...

    def SetMailSlot(self, uiPos, mailIDReading) -> None: ...
    def ClearMailSlot(self) -> None: ...
    def UpdateMailSlot(self) -> None: ...

    def SetLock(self, bLock) -> None: ...
    def IsLock(self) -> "RwBool": ...
    def IsCheck(self) -> "RwBool": ...
    def CheckClear(self) -> None: ...
    def GetMailID(self) -> "RwUInt32": ...

#
# \ingroup client
# \brief Mail System GUI
class CMailSystemGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class eMAILSYSTEM_TAB(IntEnum):
        TAB_MAILBOX = auto()
        TAB_SENDMAIL = auto()
        TAB_NUM = auto()
    class eMAILSYSTEM_SLOT(IntEnum):
        SLOT_NUM = 6

    class eMAILSYSTEM_ATTACH(IntEnum):
        MAILSYSTEM_ATTACH_SEND = auto()
        MAILSYSTEM_ATTACH_REQ = auto()

    class eMAILSYSTEM_STAMP(IntEnum):
        MAILSYSTEM_STAMP_BASIC = 10
        MAILSYSTEM_STAMP_ATTACH = 20

    class eMAILSYSTEM_EXPIRED_DAY(IntEnum):
        MAILSYSTEM_EXPIRED_DAY_MIN = 1
        MAILSYSTEM_EXPIRED_DAY_MAX = 10

    # protected:  (we are all consenting adults here)
    # MAIN
    self.m_pStbTitle: "gui.CStaticBox" = None
    self.m_pBtnClose: "gui.CButton" = None
    self.m_pTabButton: "gui.CTabButton" = None
    self.m_apDlgTab = [None] * TAB_NUM  # was gui.CDialog[TAB_NUM]

    self.m_slotClickedBtnClose: "gui.CSlot" = None
    self.m_slotChangedTabButton: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    # TAB : MAILBOX
    self.m_pBtnAway: "gui.CButton" = None
    self.m_pStbPage: "gui.CStaticBox" = None
    self.m_pBtnPrevPage: "gui.CButton" = None
    self.m_pBtnNextPage: "gui.CButton" = None
    self.m_pBtnReload: "gui.CButton" = None
    self.m_pBtnDelete: "gui.CButton" = None
    self.m_pPanEmptyMail: "gui.CPanel" = None
    self.m_pStbEmptyMail: "gui.CStaticBox" = None

    self.m_slotClickedBtnPrevPage: "gui.CSlot" = None
    self.m_slotClickedBtnNextPage: "gui.CSlot" = None
    self.m_slotClickedBtnReload: "gui.CSlot" = None
    self.m_slotClickedBtnDelete: "gui.CSlot" = None
    self.m_slotToggledBtnAway: "gui.CSlot" = None

    self.m_fReloadTime: "RwReal" = None

    # TAB : SENDMAIL
    self.m_pStbDay: "gui.CStaticBox" = None
    # gui::CPanel*		m_pPnlIconDay;
    self.m_pStbLeftDay: "gui.CStaticBox" = None
    self.m_pBtnUpDay: "gui.CButton" = None
    self.m_pBtnDownDay: "gui.CButton" = None
    self.m_pStbTargetNameTitle: "gui.CStaticBox" = None
    self.m_pIpbTargetName: "gui.CInputBox" = None

    self.m_pcbbFriendList: "gui.CComboBox" = None
    self.m_slotSelectedFriend: "gui.CSlot" = None

    self.m_pStbMailContentTitle: "gui.CStaticBox" = None
    self.m_pIpbMailContent: "gui.CInputBox" = None
    self.m_pStbAttachTitle: "gui.CStaticBox" = None
    self.m_pBtnAttachReq: "gui.CButton" = None
    self.m_pBtnAttachSend: "gui.CButton" = None
    self.m_pBtnAttachZenny: "gui.CButton" = None
    self.m_pStbAttachZenny: "gui.CStaticBox" = None
    self.m_pStbAttachMessage: "gui.CStaticBox" = None
    # gui::CPanel*		m_pPnlIconZennySend;
    # gui::CPanel*		m_pPnlIconZennyReq;
    self.m_pBtnSend: "gui.CButton" = None
    self.m_pBtnClear: "gui.CButton" = None
    self.m_pDlgAttachItem: "gui.CDialog" = None
    self.m_pDlgAttach: "gui.CDialog" = None
    # gui::CStaticBox*	m_pStbStamp;
    self.m_pStbMaxNumText: "gui.CStaticBox" = None

    # CTexture
    self.m_pMoneyIconTexture: "gui.CTexture" = None

    self.m_slotKeyUpIpbMailContext: "gui.CSlot" = None
    self.m_slotKeyUpIpbTargetName: "gui.CSlot" = None
    self.m_slotCharChangedIpbMailCotent: "gui.CSlot" = None

    self.m_slotGotFocusIpbMailContent: "gui.CSlot" = None
    self.m_slotLostFocusIpbMailContent: "gui.CSlot" = None
    self.m_slotGotFocusIpbTargetName: "gui.CSlot" = None
    self.m_slotLostFocusIpbTargetName: "gui.CSlot" = None
    self.m_slotClickedBtnUpDay: "gui.CSlot" = None
    self.m_slotClickedBtnDownDay: "gui.CSlot" = None
    self.m_slotToggledBtnAttachSend: "gui.CSlot" = None
    self.m_slotToggledBtnAttachReq: "gui.CSlot" = None
    self.m_slotClickedBtnAttachZenny: "gui.CSlot" = None
    self.m_slotMoveDlgAttachItem: "gui.CSlot" = None
    self.m_slotPaintDlgAttachItem: "gui.CSlot" = None
    self.m_slotMouseDownDlgAttachItem: "gui.CSlot" = None
    self.m_slotMouseUpDlgAttachItem: "gui.CSlot" = None
    self.m_slotMouseEnterDlgAttachItem: "gui.CSlot" = None
    self.m_slotMouseLeaveDlgAttachItem: "gui.CSlot" = None
    self.m_slotPaintPostDlgAttach: "gui.CSlot" = None
    self.m_slotMoveDlgAttach: "gui.CSlot" = None


    self.m_slotClickedBtnSend: "gui.CSlot" = None
    self.m_slotClickedBtnClear: "gui.CSlot" = None

    self.m_AttachItemSlot: "CRegularSlotGui" = None
    self.m_EffectFocus: "CSurfaceGui" = None
    self.m_AttachDisable: "CSurfaceGui" = None
    self.m_bMailBoxFocus: "bool" = None

    self.m_EffectZenny: "CSurfaceGui" = None
    self.m_bEffectZenny: "RwBool" = None

    # UI
    self.m_uiIndexTab = [None] * TAB_NUM  # was RwUInt32[TAB_NUM]
    self.m_apMailSlot = [None] * SLOT_NUM  # was CMailSlotGui[SLOT_NUM]
    self.m_uiAbilityType: "RwUInt32" = None
    self.m_mailIDReading: "MAILID" = None

    # MAILBOX
    self.m_uiMailBoxPageCur: "RwUInt32" = None
    self.m_uiMailBoxPageMax: "RwUInt32" = None
    self.m_bMailBoxAway: "bool" = None

    # SENDMAIL
    self.m_eSendMailStamp: "eMAILSYSTEM_STAMP" = None
    self.m_uiSendMailDay: "RwUInt32" = None
    self.m_uiSendMailZenny: "RwUInt32" = None
    self.m_sSendMailAttachItem: "sITEM_POSITION_DATA" = None

    # OHTER
    self.m_awcTargetName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def CreateSendMail(self, pParent) -> "RwBool": ...
    def CreateMailBox(self, pParent) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, msg) -> None: ...

    # MAIN
    def OnClickedBtnClose(self, pComponent) -> None: ...
    def OnChangedTabButton(self, nIndex, nOldIndex) -> None: ...
    def OnCaptureMouseDown(self, key) -> None: ...

    # TAB : MAILBOX
    def OnClickedBtnPrevPage(self, pComponent) -> None: ...
    def OnClickedBtnNextPage(self, pComponent) -> None: ...
    def OnClickedBtnReload(self, pComponent) -> None: ...
    def OnClickedBtnDelete(self, pComponent) -> None: ...
    def OnToggledBtnAway(self, pComponent, bToggled) -> None: ...

    # TAB : SENDMAIL
    def OnGotFocus(self) -> None: ...
    def OnLostFocus(self) -> None: ...

    def OnKeyUp(self, pComponenet, pDevice, key) -> None: ...
    def OnCharChangedIpbMailContent(self, iLength) -> None: ...

    def OnClickedBtnUpDay(self, pComponent) -> None: ...
    def OnClickedBtnDownDay(self, pComponent) -> None: ...
    def OnToggledBtnAttachSend(self, pComponent, bDown) -> None: ...
    def OnToggledBtnAttachReq(self, pComponent, bDown) -> None: ...
    def OnClickedBtnAttachZenny(self, pComponent) -> None: ...
    def OnMoveDlgAttachItem(self, iOldX, iOldY) -> None: ...
    def OnPaintDlgAttachItem(self) -> None: ...
    def OnMoveDlgAttach(self, iOldX, iOldY) -> None: ...
    def OnPaintPostDlgAttach(self) -> None: ...
    def OnMouseDownDlgAttachItem(self, key) -> None: ...
    def OnMouseUpDlgAttachItem(self, key) -> None: ...
    def OnMouseEnterDlgAttachItem(self, pComponent) -> None: ...
    def OnMouseLeaveDlgAttachItem(self, pComponent) -> None: ...

    def OnSelectedFriend(self, nSelectIndex) -> None: ...

    def OnClickedBtnSend(self, pComponent) -> None: ...
    def OnClickedBtnClear(self, pComponent) -> None: ...

    # private:  (we are all consenting adults here)
    # OTHER
    def OpenUserInterface(self, uiAbilityType) -> None: ...
    def ClearUserInterface(self) -> None: ...
    def UpdateUserInterface(self) -> None: ...

    # TAB : MAILBOX
    def SetMailBoxPage(self, uiPage) -> None: ...
    def SetMailBoxAway(self, bAway) -> None: ...

    def OpenMailBox(self) -> None: ...
    def ClearMailBox(self) -> None: ...
    def UpdateMailBox(self) -> None: ...

    # TAB : SENDMAIL
    def SetSendMailDay(self, uiDay) -> None: ...
    def SetSendMailItem(self, hItem, uiPlace=0, uiPos=0, uiStackCount=0) -> None: ...
    def SetSendMailZenny(self, bIsAttachSend, bIsAttachReq, uiZenny=0) -> None: ...
    def SetSendMailStamp(self, eStamp) -> None: ...
    def SetSendMailTargetName(self, pwcTargetName) -> None: ...

    def GetSendMailType(self) -> "RwUInt8": ...
    def CalcSendMailStamp(self) -> None: ...
    def CalcSendMailContentMaxNum(self) -> None: ...

    def SendMail(self) -> None: ...

    def SelectTab(self, uiTabIndex) -> None: ...

    def OpenSendMail(self) -> None: ...
    def ClearSendMail(self) -> None: ...
    def UpdateSendMail(self) -> None: ...

    def ShowInfoWindow(self, bIsShow) -> None: ...

#
# \ingroup client
# \brief MailSystem Read GUI
class CMailSystemReadGui(CNtlPLGui, RWS.CEventHandler):
    # protected:  (we are all consenting adults here)
    self.m_pStbTitle: "gui.CStaticBox" = None
    self.m_pBtnClose: "gui.CButton" = None
    self.m_pTabButton: "gui.CTabButton" = None
    self.m_pStbDay: "gui.CStaticBox" = None
    self.m_pPnlIconDay: "gui.CPanel" = None
    self.m_pStbTargetNameTitle: "gui.CStaticBox" = None
    self.m_pIpbTargetName: "gui.CInputBox" = None
    self.m_pStbMailContentTitle: "gui.CStaticBox" = None
    self.m_pIpbMailContent: "gui.CInputBox" = None
    self.m_pStbAttachTitle: "gui.CStaticBox" = None
    self.m_pStbAttachZenny: "gui.CStaticBox" = None
    self.m_pPnlIconZennySend: "gui.CPanel" = None
    self.m_pPnlIconZennyReq: "gui.CPanel" = None
    self.m_pDlgAttachItem: "gui.CDialog" = None
    self.m_pStbAttachCategory: "gui.CStaticBox" = None
    self.m_pBtnAttachAction: "gui.CButton" = None
    self.m_pStbAttachMessage: "gui.CStaticBox" = None
    self.m_pDlgAttach: "gui.CDialog" = None
    self.m_pBtnReply: "gui.CButton" = None
    self.m_pBtnReturn: "gui.CButton" = None
    self.m_pBtnDelete: "gui.CButton" = None
    self.m_pDlgLock: "gui.CDialog" = None
    self.m_pStbSendDate: "gui.CStaticBox" = None

    self.m_slotClickedBtnClose: "gui.CSlot" = None
    self.m_slotMoveDlgAttachItem: "gui.CSlot" = None
    self.m_slotPaintDlgAttachItem: "gui.CSlot" = None
    self.m_SlotMouseEnterDlgAttachItem: "gui.CSlot" = None
    self.m_SlotMouseLeaveDlgAttachItem: "gui.CSlot" = None
    self.m_slotClickedBtnReply: "gui.CSlot" = None
    self.m_slotClickedBtnReturn: "gui.CSlot" = None
    self.m_slotClickedBtnDelete: "gui.CSlot" = None
    self.m_slotClickedBtnAttachAction: "gui.CSlot" = None
    self.m_slotMoveDlgAttach: "gui.CSlot" = None
    self.m_slotPaintPostDlgAttach: "gui.CSlot" = None
    self.m_slotMoveBtnAttachAction: "gui.CSlot" = None
    self.m_slotPaintBtnAttachAction: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    self.m_feAttachAction: "gui.CFlickerEffect" = None

    self.m_AttachItemSlot: "CRegularSlotGui" = None
    self.m_AttachItemAccept: "CSurfaceGui" = None
    self.m_AttachDisable: "CSurfaceGui" = None
    self.m_sMailProfile: "sMAIL_PROFILE" = None
    self.m_bAttachAccept: "bool" = None
    self.m_mailIDTemp: "MAILID" = None
    self.m_uiAbilityType: "RwUInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, msg) -> None: ...

    def OnClickedBtnClose(self, pComponent) -> None: ...

    def OnMoveDlgAttachItem(self, iOldX, iOldY) -> None: ...
    def OnPaintDlgAttachItem(self) -> None: ...
    def OnMouseEnterDlgAttachItem(self, pComponenet) -> None: ...
    def OnMouseLeaveDlgAttachItem(self, pComponenet) -> None: ...
    def OnMoveDlgAttach(self, iOldX, iOldY) -> None: ...
    def OnPaintPostDlgAttach(self) -> None: ...
    def OnMoveBtnAttachAction(self, iOldX, iOldY) -> None: ...
    def OnPaintBtnAttachAction(self) -> None: ...
    def OnClickedBtnReply(self, pComponent) -> None: ...
    def OnClickedBtnReturn(self, pComponent) -> None: ...
    def OnClickedBtnDelete(self, pComponent) -> None: ...
    def OnClickedBtnAttachAction(self, pComponent) -> None: ...
    def OnCaptureMouseDown(self, key) -> None: ...

    # private:  (we are all consenting adults here)
    def OpenReadMail(self, mailID) -> None: ...
    def ClearReadMail(self) -> None: ...
    def UpdateReadMail(self) -> None: ...

    def SetReadMailLock(self, bIsLock) -> None: ...
    def SetReadMailContent(self, pwcMailContent) -> None: ...

    def DisplayReadMailInit(self) -> None: ...
    def DisplayReadMailBasic(self) -> None: ...
    def DisplayReadMailItem(self) -> None: ...
    def DisplayReadMailZenny(self) -> None: ...
    def DisplayReadMailZennyReq(self) -> None: ...

    def CheckAttachEnable(self) -> None: ...
    def CheckAttachActionEnable(self) -> None: ...
    def CheckReplyEnable(self) -> None: ...
    def CheckReturnEnable(self) -> None: ...
    def CheckDeleteEnable(self) -> None: ...
    def CheckAttachActionEffect(self) -> None: ...

    def RunableAttachActionEffect(self, bRunable) -> None: ...

    def ShowInfoWindow(self, bIsShow) -> None: ...

    #CNtlPLGui
    def Update(self, fElapsed) -> None: ...
