# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/MailSystemGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/MailSystemGui.cpp` (2942 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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
from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)

# framework
from NtlApplication import *  # noqa: F403 (it is fine)

# simulation
from InputActionMap import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from NtlSLGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSobItem import *  # noqa: F403 (it is fine)
from NtlSobItemAttr import *  # noqa: F403 (it is fine)

# table
from ItemTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# dbo
from ChatGui import *  # noqa: F403 (it is fine)
from DboGlobal import *  # noqa: F403 (it is fine)
from DboDef import *  # noqa: F403 (it is fine)
from DboEvent import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from DboPacketGenerator import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from IconMoveManager import *  # noqa: F403 (it is fine)
from MsgBoxManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from MailSystemGui import *  # noqa: F403 (it is fine)

# etc

#
# \brief eTYPE에 맞춰서 가변인자를 매개변수로 받아서 채팅창에 출력한다.
# 가변인자를 받아서 vswprintf_s() 함수를 사용하여 문자열을 만든 후 그 문자열을
# 채팅창에 출력하는 Event를 보낸다.
# \param eType	eMAILSYSTEM_MSG_SAY_TYPE
# \param ...	가변인자
def MsgSay(self, eType, *args) -> None:
    awcMessageBuffer = [None] * BUFFER_SAY_SIZE  # was WCHAR[BUFFER_SAY_SIZE]
    memset(awcMessageBuffer, 0, len(WCHAR) * (BUFFER_SAY_SIZE))

    argList: "va_list" = None
    va_start(argList, eType)
    match eType:
        case MAIL_MSG_SAY_SEND_SUCCEED:
            vswprintf_s(awcMessageBuffer, BUFFER_SAY_SIZE, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MSG_SEND_SUCCEED"), argList)
        break
        case MAIL_MSG_SAY_ATTACH_ZENNY:
            vswprintf_s(awcMessageBuffer, BUFFER_SAY_SIZE, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MSG_ATTACH_ZENNY"), argList)
        break
        case MAIL_MSG_SAY_MAIL_NOT_LOCK:
            vswprintf_s(awcMessageBuffer, BUFFER_SAY_SIZE, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MSG_MAIL_NOT_LOCK"), argList)
        break
        case MAIL_MSG_SAY_RECEIVE_ITEM:
            vswprintf_s(awcMessageBuffer, BUFFER_SAY_SIZE, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MSG_RECEIVE_ITEM"), argList)
        break
        case MAIL_MSG_SAY_RECEIVE_ZENNY:
            vswprintf_s(awcMessageBuffer, BUFFER_SAY_SIZE, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MSG_RECEIVE_ZENNY"), argList)
        break
        case MAIL_MSG_SAY_RECEIVE_ZENNY_REQ:
            vswprintf_s(awcMessageBuffer, BUFFER_SAY_SIZE, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MSG_RECEIVE_ZENNY_REQ"), argList)
        break
        case MAIL_MSG_SAY_RECEIVE_ACCEPT_MAIL:
            vswprintf_s(awcMessageBuffer, BUFFER_SAY_SIZE, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MSG_RECEIVE_ACCEPT_MAIL"), argList)
        break
        case MAIL_MSG_SAY_ITEM_NOT_ATTACH:
            vswprintf_s(awcMessageBuffer, BUFFER_SAY_SIZE, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MSG_ATTACH_ITEM_NOT"), argList)
        break
    va_end(argList)
    CDboEventGenerator.SayMessage(CHAT_TYPE_SYSTEM, L"", wcslen(awcMessageBuffer), awcMessageBuffer)

#
# \breif TYPE과 가변인자를 받아서 타입에 알맞은 MessageBox를 띄운다.
# \param eType	eMAILSYSTEM_MSG_BOX_TYPE
# \param ...	가변 인자
def MsgBox(self, eType, *args) -> None:
    argList: "va_list" = None
    va_start(argList, eType)
    match eType:
        case MAIL_MSG_BOX_PLEASE_TARGETNAME:
            #eMsgBoxWork	= MBW_NONE;
            #eMsgBoxTypeFlag	= MBTF_OK;
            #bPopup		= FALSE;
            #vswprintf_s(awcMessageBuffer, BUFFER_BOX_SIZE, GetDisplayStringManager()->GetString(DST_MAILSYSTEM_MSG_PLEASE_TARGETNAME), argList);
            GetAlarmManager().vFormattedAlarmMessage( "DST_MAILSYSTEM_MSG_PLEASE_TARGETNAME", False, None, argList )
        break
        case MAIL_MSG_BOX_PLEASE_MAILCONTENT:
            #eMsgBoxWork	= MBW_NONE;
            #eMsgBoxTypeFlag	= MBTF_OK;
            #bPopup		= FALSE;
            #vswprintf_s(awcMessageBuffer, BUFFER_BOX_SIZE, GetDisplayStringManager()->GetString(DST_MAILSYSTEM_MSG_PLEASE_MAILCONTENT), argList);
            GetAlarmManager().vFormattedAlarmMessage( "DST_MAILSYSTEM_MSG_PLEASE_MAILCONTENT", False, None, argList )
        break
        case MAIL_MSG_BOX_SEND_BASIC:
            #eMsgBoxWork	= MBW_MAILSYSTEM_SEND_ASK;
            #eMsgBoxTypeFlag	= MBTF_OK | MBTF_CANCEL;
            #bPopup		= TRUE;
            #vswprintf_s(awcMessageBuffer, BUFFER_BOX_SIZE, GetDisplayStringManager()->GetString(DST_MAILSYSTEM_MSG_SEND_BASIC), argList);
            GetAlarmManager().vFormattedAlarmMessage( "DST_MAILSYSTEM_MSG_SEND_BASIC", False, None, argList )
        break
        case MAIL_MSG_BOX_SEND_ITEM:
            #eMsgBoxWork	= MBW_MAILSYSTEM_SEND_ASK;
            #eMsgBoxTypeFlag	= MBTF_OK | MBTF_CANCEL;
            #bPopup		= TRUE;
            #vswprintf_s(awcMessageBuffer, BUFFER_BOX_SIZE, GetDisplayStringManager()->GetString(DST_MAILSYSTEM_MSG_SEND_ITEM), argList);
            GetAlarmManager().vFormattedAlarmMessage( "DST_MAILSYSTEM_MSG_SEND_ITEM", False, None, argList )
        break
        case MAIL_MSG_BOX_SEND_ZENNY:
            #eMsgBoxWork	= MBW_MAILSYSTEM_SEND_ASK;
            #eMsgBoxTypeFlag	= MBTF_OK | MBTF_CANCEL;
            #bPopup		= TRUE;
            #vswprintf_s(awcMessageBuffer, BUFFER_BOX_SIZE, GetDisplayStringManager()->GetString(DST_MAILSYSTEM_MSG_SEND_ZENNY), argList);
            GetAlarmManager().vFormattedAlarmMessage( "DST_MAILSYSTEM_MSG_SEND_ZENNY", False, None, argList )
        break
        case MAIL_MSG_BOX_SEND_ITEM_ZENNY:
            #eMsgBoxWork	= MBW_MAILSYSTEM_SEND_ASK;
            #eMsgBoxTypeFlag	= MBTF_OK | MBTF_CANCEL;
            #bPopup		= TRUE;
            #vswprintf_s(awcMessageBuffer, BUFFER_BOX_SIZE, GetDisplayStringManager()->GetString(DST_MAILSYSTEM_MSG_SEND_ITEM_ZENNY), argList);
            GetAlarmManager().vFormattedAlarmMessage( "DST_MAILSYSTEM_MSG_SEND_ITEM_ZENNY", False, None, argList )
        break
        case MAIL_MSG_BOX_SEND_ITEM_ZENNY_REQ:
            #eMsgBoxWork	= MBW_MAILSYSTEM_SEND_ASK;
            #eMsgBoxTypeFlag	= MBTF_OK | MBTF_CANCEL;
            #bPopup		= TRUE;
            #vswprintf_s(awcMessageBuffer, BUFFER_BOX_SIZE, GetDisplayStringManager()->GetString(DST_MAILSYSTEM_MSG_SEND_ITEM_ZENNY_REQ), argList);
            GetAlarmManager().vFormattedAlarmMessage( "DST_MAILSYSTEM_MSG_SEND_ITEM_ZENNY_REQ", False, None, argList )
        break
        case MAIL_MSG_BOX_SEND_ZENNY_REQ:
            #eMsgBoxWork	= MBW_MAILSYSTEM_SEND_ASK;
            #eMsgBoxTypeFlag	= MBTF_OK | MBTF_CANCEL;
            #bPopup		= TRUE;
            #vswprintf_s(awcMessageBuffer, BUFFER_BOX_SIZE, GetDisplayStringManager()->GetString(DST_MAILSYSTEM_MSG_SEND_ZENNY_REQ), argList);
            GetAlarmManager().vFormattedAlarmMessage( "DST_MAILSYSTEM_MSG_SEND_ZENNY_REQ", False, None, argList )
        break
        case MAIL_MSG_BOX_AWAY_ON:
            #eMsgBoxWork	= MBW_MAILSYSTEM_AWAY_ON;
            #eMsgBoxTypeFlag	= MBTF_OK | MBTF_CANCEL;
            #bPopup		= TRUE;
            #vswprintf_s(awcMessageBuffer, BUFFER_BOX_SIZE, GetDisplayStringManager()->GetString(DST_MAILSYSTEM_MSG_AWAY_ON), argList);
            GetAlarmManager().vFormattedAlarmMessage( "DST_MAILSYSTEM_MSG_AWAY_ON", False, None, argList )
        break
        case MAIL_MSG_BOX_AWAY_OFF:
            #eMsgBoxWork	= MBW_MAILSYSTEM_AWAY_OFF;
            #eMsgBoxTypeFlag	= MBTF_OK | MBTF_CANCEL;
            #bPopup		= TRUE;
            #vswprintf_s(awcMessageBuffer, BUFFER_BOX_SIZE, GetDisplayStringManager()->GetString(DST_MAILSYSTEM_MSG_AWAY_OFF), argList);
            GetAlarmManager().vFormattedAlarmMessage( "DST_MAILSYSTEM_MSG_AWAY_OFF", False, None, argList )
        break
        case MAIL_MSG_BOX_RECEIVE_ITEM:
            #eMsgBoxWork	= MBW_MAILSYSTEM_RECEIVE_ASK;
            #eMsgBoxTypeFlag	= MBTF_OK | MBTF_CANCEL;
            #bPopup		= TRUE;
            #vswprintf_s(awcMessageBuffer, BUFFER_BOX_SIZE, GetDisplayStringManager()->GetString(DST_MAILSYSTEM_MSG_RECEIVE_ITEM_ACCEPT), argList);
            GetAlarmManager().vFormattedAlarmMessage( "DST_MAILSYSTEM_MSG_RECEIVE_ITEM_ACCEPT", False, None, argList )
        break
        case MAIL_MSG_BOX_RECEIVE_ZENNY:
            #eMsgBoxWork	= MBW_MAILSYSTEM_RECEIVE_ASK;
            #eMsgBoxTypeFlag	= MBTF_OK | MBTF_CANCEL;
            #bPopup		= TRUE;
            #vswprintf_s(awcMessageBuffer, BUFFER_BOX_SIZE, GetDisplayStringManager()->GetString(DST_MAILSYSTEM_MSG_RECEIVE_ZENNY_ACCEPT), argList);
            GetAlarmManager().vFormattedAlarmMessage( "DST_MAILSYSTEM_MSG_RECEIVE_ZENNY_ACCEPT", False, None, argList )
        break
        case MAIL_MSG_BOX_RECEIVE_ITEM_ZENNY:
            #eMsgBoxWork	= MBW_MAILSYSTEM_RECEIVE_ASK;
            #eMsgBoxTypeFlag	= MBTF_OK | MBTF_CANCEL;
            #bPopup		= TRUE;
            #vswprintf_s(awcMessageBuffer, BUFFER_BOX_SIZE, GetDisplayStringManager()->GetString(DST_MAILSYSTEM_MSG_RECEIVE_ITEM_ZENNY_ACCEPT), argList);
            GetAlarmManager().vFormattedAlarmMessage( "DST_MAILSYSTEM_MSG_RECEIVE_ITEM_ZENNY_ACCEPT", False, None, argList )
        break
        case MAIL_MSG_BOX_RECEIVE_ITEM_ZENNY_REQ:
            #eMsgBoxWork	= MBW_MAILSYSTEM_RECEIVE_ASK;
            #eMsgBoxTypeFlag	= MBTF_OK | MBTF_CANCEL;
            #bPopup		= TRUE;
            #vswprintf_s(awcMessageBuffer, BUFFER_BOX_SIZE, GetDisplayStringManager()->GetString(DST_MAILSYSTEM_MSG_RECEIVE_ITEM_ZENNY_REQ_ACCEPT), argList);
            GetAlarmManager().vFormattedAlarmMessage( "DST_MAILSYSTEM_MSG_RECEIVE_ITEM_ZENNY_REQ_ACCEPT", False, None, argList )
        break
        case MAIL_MSG_BOX_RECEIVE_ZENNY_REQ:
            #eMsgBoxWork	= MBW_MAILSYSTEM_RECEIVE_ASK;
            #eMsgBoxTypeFlag	= MBTF_OK | MBTF_CANCEL;
            #bPopup		= TRUE;
            #vswprintf_s(awcMessageBuffer, BUFFER_BOX_SIZE, GetDisplayStringManager()->GetString(DST_MAILSYSTEM_MSG_RECEIVE_ZENNY_REQ_ACCEPT), argList);
            GetAlarmManager().vFormattedAlarmMessage( "DST_MAILSYSTEM_MSG_RECEIVE_ZENNY_REQ_ACCEPT", False, None, argList )
        break
        case MAIL_MSG_BOX_DELETE:
            #eMsgBoxWork	= MBW_MAILSYSTEM_DELETE_ASK;
            #eMsgBoxTypeFlag	= MBTF_OK | MBTF_CANCEL;
            #bPopup		= TRUE;
            #vswprintf_s(awcMessageBuffer, BUFFER_BOX_SIZE, GetDisplayStringManager()->GetString(DST_MAILSYSTEM_MSG_DELETE), argList);
            GetAlarmManager().vFormattedAlarmMessage( "DST_MAILSYSTEM_MSG_DELETE", False, None, argList )
        break
        case MAIL_MSG_BOX_RETURN:
            #eMsgBoxWork	= MBW_MAILSYSTEM_RETURN_ASK;
            #eMsgBoxTypeFlag	= MBTF_OK | MBTF_CANCEL;
            #bPopup		= TRUE;
            #vswprintf_s(awcMessageBuffer, BUFFER_BOX_SIZE, GetDisplayStringManager()->GetString(DST_MAILSYSTEM_MSG_RETURN), argList);
            GetAlarmManager().vFormattedAlarmMessage( "DST_MAILSYSTEM_MSG_RETURN", False, None, argList )
        break
        case MAIL_MSG_BOX_SELECT_REQ_OR_SEND:
            #eMsgBoxWork	= MBW_NONE;
            #eMsgBoxTypeFlag	= MBTF_OK;
            #bPopup		= FALSE;
            #vswprintf_s(awcMessageBuffer, BUFFER_BOX_SIZE, GetDisplayStringManager()->GetString(DST_MAILSYSTEM_MSG_SELECT_REQ_OR_SEND), argList);
            GetAlarmManager().vFormattedAlarmMessage( "DST_MAILSYSTEM_MSG_SELECT_REQ_OR_SEND", False, None, argList )
        break
        case MAIL_MSG_BOX_MAILCONTENT_SLANGDER:
            #eMsgBoxWork	= MBW_NONE;
            #eMsgBoxTypeFlag	= MBTF_OK;
            #bPopup		= FALSE;
            #vswprintf_s(awcMessageBuffer, BUFFER_BOX_SIZE, GetDisplayStringManager()->GetString(DST_MAILSYSTEM_MSG_MAIL_CONTENT_SLANGDER), argList);
            GetAlarmManager().vFormattedAlarmMessage( "DST_MAILSYSTEM_MSG_MAIL_CONTENT_SLANGDER", False, None, argList )
        break
    va_end(argList)

    #CDboEventGenerator::MsgBoxShow(awcMessageBuffer, eMsgBoxWork, eMsgBoxTypeFlag, bPopup);

def ModReturnMsg(self, pwcBuffer, uiSize, pMailProfile) -> None:
    swprintf_s(pwcBuffer, uiSize, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MSG_RETRUN_MAIL"), pMailProfile.wszFromName)

def ModReplyMsg(self, pwcBuffer, uiSize, pMailProfile) -> None:
    uiMailType = 0
    uiZenny = 0
    uiItem = INVALID_TBLIDX

    swscanf_s(pMailProfile.wszText, L"T:%uI:%uZ:%u", uiMailType, uiItem, uiZenny)

    match uiMailType:
        case eMAIL_TYPE_BASIC:
            break
        case eMAIL_TYPE_ITEM:
            if uiItem == INVALID_TBLIDX:
                swprintf_s(pwcBuffer, uiSize, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MSG_REPLY_MAIL_ITEM"), pMailProfile.wszFromName, GetDisplayStringManager().GetString("DST_MAILSYSTEM_NOT_IDENTIFICATION"))
        else:
            swprintf_s(pwcBuffer, uiSize, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MSG_REPLY_MAIL_ITEM"), pMailProfile.wszFromName, CMailSystemMsg.GetItemName(uiItem))
        break
        case eMAIL_TYPE_ZENNY:
            swprintf_s(pwcBuffer, uiSize, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MSG_REPLY_MAIL_ZENNY"), pMailProfile.wszFromName, Logic_FormatZeni(uiZenny))
        break
        case eMAIL_TYPE_ITEM_ZENNY:
            if uiItem == INVALID_TBLIDX:
                swprintf_s(pwcBuffer, uiSize, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MSG_REPLY_MAIL_ITEM_ZENNY"), pMailProfile.wszFromName, GetDisplayStringManager().GetString("DST_MAILSYSTEM_NOT_IDENTIFICATION"), Logic_FormatZeni(uiZenny))
        else:
            swprintf_s(pwcBuffer, uiSize, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MSG_REPLY_MAIL_ITEM_ZENNY"), pMailProfile.wszFromName, CMailSystemMsg.GetItemName(uiItem), Logic_FormatZeni(uiZenny))
        break
        case eMAIL_TYPE_ITEM_ZENNY_REQ:
            if uiItem == INVALID_TBLIDX:
                swprintf_s(pwcBuffer, uiSize, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MSG_REPLY_MAIL_ITEM_ZENNY_REQ"), pMailProfile.wszFromName, GetDisplayStringManager().GetString("DST_MAILSYSTEM_NOT_IDENTIFICATION"), Logic_FormatZeni(uiZenny))
        else:
            swprintf_s(pwcBuffer, uiSize, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MSG_REPLY_MAIL_ITEM_ZENNY_REQ"), pMailProfile.wszFromName, CMailSystemMsg.GetItemName(uiItem), Logic_FormatZeni(uiZenny))
        break
        case eMAIL_TYPE_ZENNY_REQ:
            swprintf_s(pwcBuffer, uiSize, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MSG_REPLY_MAIL_ZENNY_REQ"), pMailProfile.wszFromName, Logic_FormatZeni(uiZenny))
        break

def GetItemName(self, pMailProfile, bItemText) -> "WCHAR":
    if pMailProfile.sItemProfile.bNeedToIdentify:
        if bItemText:
            return GetDisplayStringManager().GetString("DST_MAILSYSTEM_NOT_IDENTIFICATION_ITEM")
        else:
            return GetDisplayStringManager().GetString("DST_MAILSYSTEM_NOT_IDENTIFICATION")
    else:
        pItemTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()

        pItemTbldat = API_GetTableContainer().GetItemTable().FindData(pMailProfile.sItemProfile.tblidx)

        return pItemTextTable.GetText(pItemTbldat.Name).c_str()

def GetItemName(self, itemTblidx) -> "WCHAR":
    pItemTextTable = API_GetTableContainer().GetTextAllTable().GetItemTbl()

    pItemTbldat = API_GetTableContainer().GetItemTable().FindData(itemTblidx)

    return pItemTextTable.GetText(pItemTbldat.Name).c_str()

#////////////////////////////////////////////////////////////////////////
# CMailSlotGui
#////////////////////////////////////////////////////////////////////////
def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_pBtnSlot(None)
,m_pStbName(None)
,m_pStbContent(None)
,m_pStbDay(None)
,m_pIconMail(None)
,m_pBtnLock(None)
,m_bCheck(False)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pParent, iX, iY) -> "RwBool":
    if not Create():
        return False

    m_pThis.SetPosition(iX, iY)
    m_pThis.SetParent(pParent, True)

    return True

def Create(self) -> "RwBool":
    NTL_FUNCTION("CMailSlotGui::Create")

    if not CNtlPLGui.Create("", "gui\\MailSystemSlot.srf", "gui\\MailSystemSlot.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pBtnSlot = (gui.CButton*)GetComponent("btnSlot")
    m_pStbName = (gui.CStaticBox*)GetComponent("stbName")
    m_pStbContent = (gui.CStaticBox*)GetComponent("stbContent")
    m_pStbDay = (gui.CStaticBox*)GetComponent("stbDay")
    m_pBtnLock = (gui.CButton*)GetComponent("btnLock")
    m_pBtnCheck = (gui.CButton*)GetComponent("btnCheckBox")

    m_slotMove = m_pThis.SigMove().Connect(self, CMailSlotGui.OnMove)
    m_slotPaintBtnSlot = m_pBtnSlot.SigPaint().Connect(self, CMailSlotGui.OnPaintBtnSlot)
    m_slotClickedBtnSlot = m_pBtnSlot.SigClicked().Connect(self, CMailSlotGui.OnClickedBtnSlot)
    m_slotClickedBtnLock = m_pBtnLock.SigClicked().Connect(self, CMailSlotGui.OnClickedBtnLock)
    m_slotToggledBtnCheck = m_pBtnCheck.SigToggled().Connect(self, CMailSlotGui.OnToggledBtnCheck)

    m_IconMail[ICON_MAIL].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("MailSystemSlot.srf", "srfIconMail"))
    m_IconMail[ICON_MAIL_ATTACH].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("MailSystemSlot.srf", "srfIconMailAttach"))
    m_IconMail[ICON_MAIL_READ].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("MailSystemSlot.srf", "srfIconMailRead"))
    m_IconMail[ICON_MAIL_ATTACH_READ].SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("MailSystemSlot.srf", "srfIconMailAttachRead"))

    for i in range(0, ICON_NUM):
        m_IconMail[i].SetPositionfromParent(dMAILSYSTEM_UI_SLOT_ICON_LEFT, dMAILSYSTEM_UI_SLOT_ICON_TOP)

    m_pThis.SetPriority(dDIALOGPRIORITY_DEFAULT)

    ClearMailSlot()
    Show(False)
    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CMailSlotGui::Destroy")

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def OnMove(self, iOldX, iOldY) -> None:
    rect = m_pThis.GetScreenRect()
    for i in range(0, ICON_NUM):
        m_IconMail[i].SetPositionbyParent(rect.left, rect.top)

def OnPaintBtnSlot(self) -> None:
    if m_pIconMail:
        m_pIconMail.Render()

def OnClickedBtnSlot(self, pComponent) -> None:
    pMailSystem = GetNtlSLGlobal().GetSobAvatar().GetMailSystem()
    if not pMailSystem:
        return

    if m_sMailProfile.bIsRead:
        CNtlSLEventGenerator.MailRead(pMailSystem.GetUseObjectSerial(), m_sMailProfile.mailID, m_sMailProfile.endTime)
    else:
        GetDboGlobal().GetGamePacketGenerator().SendMailReadReq(pMailSystem.GetUseObjectSerial(), m_sMailProfile.mailID)

def OnClickedBtnLock(self, pComponent) -> None:
    if (m_sMailProfile.byMailType == eMAIL_TYPE_ITEM_ZENNY_REQ or m_sMailProfile.byMailType == eMAIL_TYPE_ZENNY_REQ) and not m_sMailProfile.bIsAccept:
        CMailSystemMsg.MsgSay(CMailSystemMsg.MAIL_MSG_SAY_MAIL_NOT_LOCK)
    else:
        # Packet Send Lock bToggled
        pMailSystem = GetNtlSLGlobal().GetSobAvatar().GetMailSystem()
        GetDboGlobal().GetGamePacketGenerator().SendMailLockReq(pMailSystem.GetUseObjectSerial(), m_sMailProfile.mailID, not m_bLock)

def OnToggledBtnCheck(self, pComponent, bDown) -> None:
    if bDown:
        if m_sMailProfile.byMailType == eMAIL_TYPE_BASIC:
            if m_bLock:
                GetAlarmManager().AlarmMessage( "DST_MAILSYSTEM_NEGATIVE_CHECK_LOCK" )
                m_bCheck = False
                CDboEventGenerator.MailSlotUpdate( eMAILSLOT_UPDATE_LOCK, 0, 0 )
                m_pBtnCheck.SetDown( False )
                return
        else:
            if not m_sMailProfile.bIsAccept:
                GetAlarmManager().AlarmMessage( "DST_MAILSYSTEM_NEGATIVE_CHECK_ATTACH" )
                m_bCheck = False
                CDboEventGenerator.MailSlotUpdate( eMAILSLOT_UPDATE_LOCK, 0, 0 )
                m_pBtnCheck.SetDown( False )
                return

            if m_bLock:
                GetAlarmManager().AlarmMessage( "DST_MAILSYSTEM_NEGATIVE_CHECK_LOCK" )
                m_bCheck = False
                CDboEventGenerator.MailSlotUpdate( eMAILSLOT_UPDATE_LOCK, 0, 0 )
                m_pBtnCheck.SetDown( False )
                return

    m_bCheck = bDown
    CDboEventGenerator.MailSlotUpdate( eMAILSLOT_UPDATE_LOCK, 0, 0 )

def SetMailSlot(self, uiPos, mailIDReading) -> None:
    pMailSystem = GetNtlSLGlobal().GetSobAvatar().GetMailSystem()
    if not pMailSystem:
        return

    if pMailSystem.GetMail(m_sMailProfile, uiPos, True):
        UpdateMailSlot()
    else:
        ClearMailSlot()

    # m_pBtnSlot->ClickEnable(mailIDReading != m_sMailProfile.mailID);

def ClearMailSlot(self) -> None:
    m_sMailProfile = sMAIL_PROFILE()
    m_pIconMail = None

    m_pBtnSlot.ClickEnable(True)

    SetLock(False)
    Show(False)

def UpdateMailSlot(self) -> None:
    pIconReadNot = None
    pIconRead = None
    if m_sMailProfile.byMailType == eMAIL_TYPE_NONE:
        Show(False)
        return
    elif m_sMailProfile.byMailType != eMAIL_TYPE_BASIC and not m_sMailProfile.bIsAccept:
        pIconReadNot = m_IconMail[ICON_MAIL_ATTACH]
        pIconRead = m_IconMail[ICON_MAIL_ATTACH_READ]
    else:
        pIconReadNot = m_IconMail[ICON_MAIL]
        pIconRead = m_IconMail[ICON_MAIL_READ]

    m_pStbName.SetText(m_sMailProfile.wszFromName)
    if m_sMailProfile.bIsRead:
        m_pIconMail = pIconRead
        m_pStbName.CreateFontStd( DETAIL_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR )
        m_pStbContent.CreateFontStd( DETAIL_FONT, DEFAULT_FONT_SIZE, DEFAULT_FONT_ATTR )
    else:
        m_pIconMail = pIconReadNot
        m_pStbName.CreateFontStd( DETAIL_FONT, DEFAULT_FONT_SIZE, EZ_ATTR_BOLD )
        m_pStbContent.CreateFontStd( DETAIL_FONT, DEFAULT_FONT_SIZE, EZ_ATTR_BOLD )


    match m_sMailProfile.bySenderType:
        case eMAIL_SENDER_TYPE_BASIC:
            m_pStbName.SetTextColor(INFOCOLOR_7)
        break
        case eMAIL_SENDER_TYPE_REPLY:
            case eMAIL_SENDER_TYPE_RETURN:
                case eMAIL_SENDER_TYPE_SYSTEM:
                    m_pStbName.SetTextColor(INFOCOLOR_8)
        break
        case eMAIL_SENDER_TYPE_GM:
            m_pStbName.SetTextColor(INFOCOLOR_9)
        break
        case _:
            DBO_ASSERT( False, "CMailSlotGui::UpdateMailSlot - Invalid mail sender type" )

    m_pStbName.Redraw()
    m_pStbContent.Redraw()

    if m_sMailProfile.bIsLock:
        m_pStbDay.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_EXPIRED_DAY_LOCK"))
    else:
        if Logic_IsMailRemainTimeOverDay( m_sMailProfile.endTime ):
            m_pStbDay.SetTextColor(RGB(255, 255, 255))

        else:
            m_pStbDay.SetTextColor(RGB(237, 19, 45))

        m_pStbDay.SetText( Logic_GetMailRemainTimeString( m_sMailProfile.endTime ) )

    SetLock(m_sMailProfile.bIsLock)

    pMailContent = m_sMailProfile.wszText
    aMailContent = [None] * NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1]
    match m_sMailProfile.bySenderType:
        case eMAIL_SENDER_TYPE_REPLY:
            CMailSystemMsg.ModReplyMsg(aMailContent, NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1, m_sMailProfile)
        pMailContent = aMailContent
        break
        case eMAIL_SENDER_TYPE_RETURN:
            CMailSystemMsg.ModReturnMsg(aMailContent, NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1, m_sMailProfile)
        pMailContent = aMailContent
        break
    m_pStbContent.SetText(pMailContent)

    Show(True)

def SetLock(self, bLock) -> None:
    m_bLock = bLock

    m_pBtnLock.GetSurfaceUp().clear()
    m_pBtnLock.GetSurfaceDown().clear()
    m_pBtnLock.GetSurfaceFocus().clear()
    m_pBtnLock.GetSurfaceDisable().clear()

    if bLock:
        m_pBtnLock.AddSurfaceUp(GetNtlGuiManager().GetSurfaceManager().GetSurface("MailSystemSlot.srf", "srfLockBtnUp"))
        m_pBtnLock.AddSurfaceDown(GetNtlGuiManager().GetSurfaceManager().GetSurface("MailSystemSlot.srf", "srfLockBtnDown"))
        m_pBtnLock.AddSurfaceFocus(GetNtlGuiManager().GetSurfaceManager().GetSurface("MailSystemSlot.srf", "srfLockBtnFocus"))
        m_pBtnLock.AddSurfaceDisabled(GetNtlGuiManager().GetSurfaceManager().GetSurface("MailSystemSlot.srf", "srfLockBtnDown"))
    else:
        m_pBtnLock.AddSurfaceUp(GetNtlGuiManager().GetSurfaceManager().GetSurface("MailSystemSlot.srf", "srfUnLockBtnUp"))
        m_pBtnLock.AddSurfaceDown(GetNtlGuiManager().GetSurfaceManager().GetSurface("MailSystemSlot.srf", "srfUnLockBtnDown"))
        m_pBtnLock.AddSurfaceFocus(GetNtlGuiManager().GetSurfaceManager().GetSurface("MailSystemSlot.srf", "srfUnLockBtnFocus"))
        m_pBtnLock.AddSurfaceDisabled(GetNtlGuiManager().GetSurfaceManager().GetSurface("MailSystemSlot.srf", "srfUnLockBtnDown"))

def IsLock(self) -> "RwBool":
    return m_bLock

def IsCheck(self) -> "RwBool":
    return m_bCheck

def CheckClear(self) -> None:
    m_pBtnCheck.SetDown( False )
    m_bCheck = False

def GetMailID(self) -> "RwUInt32":
    return m_sMailProfile.mailID



#////////////////////////////////////////////////////////////////////////
# CMailSystemGui
#////////////////////////////////////////////////////////////////////////
def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_pStbTitle(None)
,m_pBtnClose(None)
,m_pBtnAway(None)
,m_pStbPage(None)
,m_pBtnPrevPage(None)
,m_pBtnNextPage(None)
,m_pStbDay(None)
,m_pBtnUpDay(None)
,m_pBtnDownDay(None)
,m_pStbTargetNameTitle(None)
,m_pIpbTargetName(None)
,m_pStbMailContentTitle(None)
,m_pIpbMailContent(None)
,m_pStbAttachTitle(None)
,m_pBtnAttachReq(None)
,m_pBtnAttachSend(None)
,m_pStbAttachZenny(None)
,m_pBtnSend(None)
,m_pBtnClear(None)
,m_pDlgAttachItem(None)
,m_pDlgAttach(None)
,m_uiMailBoxPageCur(0)
,m_uiMailBoxPageMax(0)
,m_uiSendMailDay(MAILSYSTEM_EXPIRED_DAY_MAX)
,m_uiSendMailZenny(0)
,m_bMailBoxAway(False)
,m_bMailBoxFocus(False)
,m_fReloadTime(0.0)
,m_pBtnReload(None)
,m_pBtnDelete(None)
,m_eSendMailStamp(MAILSYSTEM_STAMP_BASIC)
,m_pStbMaxNumText(None)
,m_uiAbilityType(CNtlMailSystem.MAILSYSTEM_ABILITY_NONE)
,m_mailIDReading(INVALID_MAILID)
,m_pBtnAttachZenny(None)
,m_pStbAttachMessage(None)
,m_pMoneyIconTexture(None)
,m_pStbLeftDay(None)
,m_bEffectZenny(False)
    for i in range(0, TAB_NUM):
        m_apDlgTab[i] = None
        m_uiIndexTab[i] = TAB_NUM
    for i in range(0, SLOT_NUM):
        m_apMailSlot[i] = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CMailSystemGui::Create")

    if not CNtlPLGui.Create("", "gui\\MailSystem.srf", "gui\\MailSystem.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pStbTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_pBtnClose = (gui.CButton*)GetComponent("btnClose")
    m_pTabButton = (gui.CTabButton*)GetComponent("tabButton")
    m_apDlgTab[TAB_SENDMAIL] = (gui.CDialog*)GetComponent("dlgSendMail")
    m_apDlgTab[TAB_MAILBOX] = (gui.CDialog*)GetComponent("dlgMailBox")

    # Dialog Priority
    m_pThis.SetPriority(dDIALOGPRIORITY_DEFAULT)

    m_slotClickedBtnClose = m_pBtnClose.SigClicked().Connect(self, CMailSystemGui.OnClickedBtnClose)
    m_slotChangedTabButton = m_pTabButton.SigSelectChanged().Connect(self, CMailSystemGui.OnChangedTabButton)
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect(self, CMailSystemGui.OnCaptureMouseDown)

    m_pStbTitle.SetPosition(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y)
    m_pStbTitle.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAILBOX"))

    m_pMoneyIconTexture = Logic_CreateTexture( MONEYICON_NAME )

    if not CreateSendMail(m_apDlgTab[TAB_SENDMAIL]):
        NTL_RETURN(False)
    if not CreateMailBox(m_apDlgTab[TAB_MAILBOX]):
        NTL_RETURN(False)

    # Dialog Moved Mode를 대비하여 OnMove 호출
    rtDlgAttach = m_pDlgAttach.GetScreenRect()
    OnMoveDlgAttach( rtDlgAttach.left, rtDlgAttach.top )

    rtDlgAttachItem = m_pDlgAttachItem.GetScreenRect()
    OnMoveDlgAttachItem( rtDlgAttach.left, rtDlgAttach.top )

    LinkMsg(g_EventSobInfoUpdate, 0)
    LinkMsg(g_EventNPCDialogOpen, 0)
    LinkMsg(g_EventCalcPopupResult, 0)
    LinkMsg(g_EventMsgBoxResult, 0)
    LinkMsg(g_EventOpenSendMail, 0)
    LinkMsg(g_EventMailStart, 0)
    LinkMsg(g_EventMailSend, 0)
    LinkMsg(g_EventMailRead, 0)
    LinkMsg(g_EventMailDel, 0)
    LinkMsg(g_EventMailMultiDelRes, 0)
    LinkMsg(g_EventMailReturn, 0)
    LinkMsg(g_EventMailItemReceive, 0)
    LinkMsg(g_EventMailLoad, 0)
    LinkMsg(g_EventMailLock, 0)
    LinkMsg(g_EventMailCloseNfy, 0)
    LinkMsg(g_EventCharAway, 0)
    LinkMsg(g_EventMailSlotUpdate, 0 )

    LinkMsg(g_EventReadingMail, 0)
    LinkMsg(g_EventRegMailAttachItem, 0 )
    LinkMsg(g_EventIconMoveClick, 0)

    LinkMsg(g_EventFriendList_Info)
    LinkMsg(g_EventFriendAdd_Res)
    LinkMsg(g_EventFriendDel_Res)
    LinkMsg(g_EventFriendMove_Res)


    GetNtlGuiManager().AddUpdateFunc(self)

    ClearUserInterface()
    Show(False)
    NTL_RETURN(True)

def CreateSendMail(self, pParent) -> "RwBool":
    m_pStbDay = (gui.CStaticBox*)GetComponent("stbDay")
    # m_pPnlIconDay			= (gui::CPanel*)GetComponent("pnlIconDay");
    m_pStbLeftDay = (gui.CStaticBox*)GetComponent("stbLeftDay")
    m_pBtnUpDay = (gui.CButton*)GetComponent("btnUpDay")
    m_pBtnDownDay = (gui.CButton*)GetComponent("btnDownDay")
    m_pStbTargetNameTitle = (gui.CStaticBox*)GetComponent("stbTargetNameTitle")
    m_pIpbTargetName = (gui.CInputBox*)GetComponent("ipbTargetName")
    m_pStbMailContentTitle = (gui.CStaticBox*)GetComponent("stbMailContentTitle")
    m_pIpbMailContent = (gui.CInputBox*)GetComponent("ipbMailContent")

    m_pcbbFriendList = (gui.CComboBox*)GetComponent("cbbFriendList")

    m_pStbAttachTitle = (gui.CStaticBox*)GetComponent("stbAttachTitle")
    m_pBtnAttachReq = (gui.CButton*)GetComponent("btnAttachReq")
    m_pBtnAttachSend = (gui.CButton*)GetComponent("btnAttachSend")
    m_pStbAttachZenny = (gui.CStaticBox*)GetComponent("stbAttachZenny")
    m_pBtnSend = (gui.CButton*)GetComponent("btnSend")
    m_pBtnClear = (gui.CButton*)GetComponent("btnClear")
    m_pDlgAttachItem = (gui.CDialog*)GetComponent("dlgAttachItem")
    m_pDlgAttach = (gui.CDialog*)GetComponent("dlgAttach")
    # m_pStbStamp				= (gui::CStaticBox*)GetComponent("stbStamp");
    m_pStbMaxNumText = (gui.CStaticBox*)GetComponent("stbMaxNumText")
    m_pBtnAttachZenny = (gui.CButton*)GetComponent("btnAttachZenny")
    m_pStbAttachMessage = (gui.CStaticBox*)GetComponent("stbAttachMessage")

    m_AttachItemSlot.Create(m_pDlgAttachItem, DIALOG_MAILSYSTEM, REGULAR_SLOT_ITEM_SOB, SDS_COUNT)
    m_AttachItemSlot.SetPosition_fromParent(0, 0)
    m_AttachItemSlot.SetParentPosition(m_pDlgAttachItem.GetScreenRect().left, m_pDlgAttachItem.GetScreenRect().top)

    m_EffectFocus.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotFocusEffect"))
    m_EffectFocus.SetPositionfromParent(0, 0)
    m_EffectFocus.SetSize(DBOGUI_ICON_SIZE, DBOGUI_ICON_SIZE)

    m_AttachDisable.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("MailSystem.srf", "srfAttachDisable"))
    m_AttachDisable.SetPositionfromParent(6, -1)

    m_EffectZenny.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("MailSystem.srf", "srfBgAttachZennyEffect"))
    m_EffectZenny.SetPositionfromParent(0, 0)
    m_EffectZenny.SetSize(129, 20)

    m_slotKeyUpIpbMailContext = m_pIpbMailContent.SigKeyUp().Connect(self, CMailSystemGui.OnKeyUp)
    m_slotKeyUpIpbTargetName = m_pIpbTargetName.SigKeyUp().Connect(self, CMailSystemGui.OnKeyUp)
    m_slotCharChangedIpbMailCotent = m_pIpbMailContent.SigCharChanged().Connect(self, CMailSystemGui.OnCharChangedIpbMailContent)

    m_slotGotFocusIpbMailContent = m_pIpbMailContent.SigGotFocus().Connect(self, CMailSystemGui.OnGotFocus)
    m_slotLostFocusIpbMailContent = m_pIpbMailContent.SigLostFocus().Connect(self, CMailSystemGui.OnLostFocus)
    m_slotGotFocusIpbTargetName = m_pIpbTargetName.SigGotFocus().Connect(self, CMailSystemGui.OnGotFocus)
    m_slotLostFocusIpbTargetName = m_pIpbTargetName.SigLostFocus().Connect(self, CMailSystemGui.OnLostFocus)
    m_slotClickedBtnUpDay = m_pBtnUpDay.SigClicked().Connect(self, CMailSystemGui.OnClickedBtnUpDay)
    m_slotClickedBtnDownDay = m_pBtnDownDay.SigClicked().Connect(self, CMailSystemGui.OnClickedBtnDownDay)
    m_slotToggledBtnAttachSend = m_pBtnAttachSend.SigToggled().Connect(self, CMailSystemGui.OnToggledBtnAttachSend)
    m_slotToggledBtnAttachReq = m_pBtnAttachReq.SigToggled().Connect(self, CMailSystemGui.OnToggledBtnAttachReq)
    m_slotClickedBtnAttachZenny = m_pBtnAttachZenny.SigClicked().Connect(self, CMailSystemGui.OnClickedBtnAttachZenny)
    m_slotMoveDlgAttachItem = m_pDlgAttachItem.SigMove().Connect(self, CMailSystemGui.OnMoveDlgAttachItem)
    m_slotPaintDlgAttachItem = m_pDlgAttachItem.SigPaint().Connect(self, CMailSystemGui.OnPaintDlgAttachItem)

    m_slotMouseDownDlgAttachItem = m_pDlgAttachItem.SigMouseDown().Connect(self, CMailSystemGui.OnMouseDownDlgAttachItem)
    m_slotMouseUpDlgAttachItem = m_pDlgAttachItem.SigMouseUp().Connect(self, CMailSystemGui.OnMouseUpDlgAttachItem)
    m_slotMouseEnterDlgAttachItem = m_pDlgAttachItem.SigMouseEnter().Connect(self, CMailSystemGui.OnMouseEnterDlgAttachItem)
    m_slotMouseLeaveDlgAttachItem = m_pDlgAttachItem.SigMouseLeave().Connect(self, CMailSystemGui.OnMouseLeaveDlgAttachItem)

    m_slotClickedBtnSend = m_pBtnSend.SigClicked().Connect(self, CMailSystemGui.OnClickedBtnSend)
    m_slotClickedBtnClear = m_pBtnClear.SigClicked().Connect(self, CMailSystemGui.OnClickedBtnClear)

    m_slotMoveDlgAttach = m_pDlgAttach.SigMove().Connect(self, CMailSystemGui.OnMoveDlgAttach)
    m_slotPaintPostDlgAttach = m_pDlgAttachItem.SigPaint().Connect(self, CMailSystemGui.OnPaintPostDlgAttach)

    m_pIpbTargetName.SetMaxLength(NTL_MAX_SIZE_CHAR_NAME)
    m_pIpbTargetName.SetCaretSize(2, 13)
    m_pIpbMailContent.SetMultilineMode(True)
    m_pIpbMailContent.SetMaxLength(NTL_MAX_LENGTH_OF_MAIL_MESSAGE)

    m_pStbTargetNameTitle.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_TO"))
    m_pStbLeftDay.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_EXPIRED_DAY_TITLE"))
    m_pStbMailContentTitle.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_CONTENT"))
    m_pStbAttachTitle.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_ATTACH"))
    m_pBtnAttachReq.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_ATTACH_REQ"))
    m_pBtnAttachSend.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_ATTACH_SEND"))
    m_pBtnSend.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_SEND"))
    m_pBtnClear.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_RESET"))
    m_pStbAttachMessage.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_ATTACH_DISABLED_MSG"))

    m_pcbbFriendList.GetButton().SetToolTip(GetDisplayStringManager().GetString("DST_MAILSYSTEM_TOOLTIP_FRIEND_LIST"))
    m_slotSelectedFriend = m_pcbbFriendList.SigSelected().Connect(self, CMailSystemGui.OnSelectedFriend)

    #char acBuffer[1024];
    #::WideCharToMultiByte(GetACP(), 0, GetDisplayStringManager()->GetString(DST_MAILSYSTEM_TOOLTIP_EXPIREDDAY), -1, acBuffer, 256, NULL, NULL);
    #m_pPnlIconDay->SetToolTip(acBuffer);

    return True

def CreateMailBox(self, pParent) -> "RwBool":
    m_pBtnAway = (gui.CButton*)GetComponent("btnAway")
    m_pBtnPrevPage = (gui.CButton*)GetComponent("btnPrevPage")
    m_pBtnNextPage = (gui.CButton*)GetComponent("btnNextPage")
    m_pStbPage = (gui.CStaticBox*)GetComponent("stbPage")
    m_pBtnReload = (gui.CButton*)GetComponent("btnReload")
    m_pBtnDelete = (gui.CButton*)GetComponent("btnDelete")
    m_pBtnDelete.SetToolTip( GetDisplayStringManager().GetString( "DST_MAILSYSTEM_TOOLTIP_DELETE_BUTTON" ) )
    m_pPanEmptyMail = (gui.CPanel*)GetComponent("panEmptyMail")
    m_pStbEmptyMail = (gui.CStaticBox*)GetComponent("stbEmptyMail")

    m_pStbEmptyMail.SetText( GetDisplayStringManager().GetString( "DST_MAILSYSTEM_MAIL_EMPTYMAIL" ) )

    m_slotClickedBtnPrevPage = m_pBtnPrevPage.SigClicked().Connect(self, CMailSystemGui.OnClickedBtnPrevPage)
    m_slotClickedBtnNextPage = m_pBtnNextPage.SigClicked().Connect(self, CMailSystemGui.OnClickedBtnNextPage)
    m_slotClickedBtnReload = m_pBtnReload.SigClicked().Connect(self, CMailSystemGui.OnClickedBtnReload)
    m_slotClickedBtnDelete = m_pBtnDelete.SigClicked().Connect(self, CMailSystemGui.OnClickedBtnDelete)
    m_slotToggledBtnAway = m_pBtnAway.SigToggled().Connect(self, CMailSystemGui.OnToggledBtnAway)

    iX = dMAILSYSTEM_UI_SLOT_LEFT
    iY = dMAILSYSTEM_UI_SLOT_TOP
    while True:  # was: for(int i = 0; i < SLOT_NUM; ++i, iY += dMAILSYSTEM_UI_SLOT_GAP)  TODO(snake): figure out what this loop does
        buf = [None] * 256  # was char[256]
        sprintf_s(buf, 256, "MailSlotGui_%d", i)
        m_apMailSlot[i] = NTL_NEW CMailSlotGui(buf)
        if not m_apMailSlot[i].Create(pParent, iX, iY):
            m_apMailSlot[i].Destroy()
            NTL_DELETE(m_apMailSlot[i])
            return False
        CNtlPLGuiManager.GetInstance().AddGui(m_apMailSlot[i])

    m_pBtnAway.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_AWAY"))

    acBuffer = [None] * 1024  # was char[1024]
    .WideCharToMultiByte(GetACP(), 0, GetDisplayStringManager().GetString("DST_MAILSYSTEM_TOOLTIP_RELOAD"), -1, acBuffer, 256, None, None)
    m_pBtnReload.SetToolTip(acBuffer)

    return True

def Destroy(self) -> None:
    NTL_FUNCTION("CMailSystemGui::Destroy")

    GetNtlGuiManager().RemoveUpdateFunc(self)

    # 돈 아이콘
    Logic_DeleteTexture( m_pMoneyIconTexture )
    m_pMoneyIconTexture = None

    for i in range(0, SLOT_NUM):
        if m_apMailSlot[i]:
            CNtlPLGuiManager.GetInstance().RemoveGui(m_apMailSlot[i])
            m_apMailSlot[i].Destroy()
            NTL_DELETE(m_apMailSlot[i])

    m_AttachItemSlot.Destroy()

    UnLinkMsg(g_EventIconMoveClick)
    UnLinkMsg(g_EventSobInfoUpdate)
    UnLinkMsg(g_EventNPCDialogOpen)
    UnLinkMsg(g_EventCalcPopupResult)
    UnLinkMsg(g_EventMsgBoxResult)
    UnLinkMsg(g_EventOpenSendMail)
    UnLinkMsg(g_EventMailStart)
    UnLinkMsg(g_EventMailSend)
    UnLinkMsg(g_EventMailRead)
    UnLinkMsg(g_EventMailDel)
    UnLinkMsg(g_EventMailMultiDelRes)
    UnLinkMsg(g_EventMailReturn)
    UnLinkMsg(g_EventMailItemReceive)
    UnLinkMsg(g_EventMailLoad)
    UnLinkMsg(g_EventMailLock)
    UnLinkMsg(g_EventMailCloseNfy)
    UnLinkMsg(g_EventCharAway)
    UnLinkMsg(g_EventMailSlotUpdate)

    UnLinkMsg(g_EventReadingMail)

    UnLinkMsg(g_EventRegMailAttachItem )

    UnLinkMsg(g_EventHLShopEventGift)
    UnLinkMsg(g_EventFriendList_Info)
    UnLinkMsg(g_EventFriendAdd_Res)
    UnLinkMsg(g_EventFriendDel_Res)
    UnLinkMsg(g_EventFriendMove_Res)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def Update(self, fElapsed) -> None:
    if m_pBtnReload.IsClickEnable():
        return

    m_fReloadTime += fElapsed
    if m_fReloadTime > dMAILSYSTEM_REFRESH_TIME:
        m_pBtnReload.ClickEnable(True)
        m_fReloadTime = 0

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)
    if bOpen:
        pass  # TODO(snake): port the rest of this
    else:
        ClearUserInterface()
    return True

def HandleEvents(self, msg) -> None:
    NTL_FUNCTION("CMailSystemGui::HandleEvents")

    if msg.Id == g_EventSobInfoUpdate:
        pEvent = SNtlEventSobInfoUpdate(msg.pData)

        if GetDialogManager().IsOpenDialog( DIALOG_MAILSYSTEM ):
            if Logic_IsUpdateType( EVENT_AIUT_ITEM, msg.pData ):
                if pEvent.hSerialId == GetNtlSLGlobal().GetSobAvatar().GetSerialID():
                    if m_uiAbilityType != GetNtlSLGlobal().GetSobAvatar().GetMailSystem().GetAbility():
                        GetDialogManager().CloseDialog(DIALOG_MAILSYSTEM)
    elif msg.Id == g_EventNPCDialogOpen:
        pEvent = SDboNpcDialogOpen(msg.pData)

        if pEvent.eDialog == DIALOG_MAILSYSTEM:
            GetDboGlobal().GetGamePacketGenerator().SendMailStartReq(pEvent.hSerialId)
    # 계산기로 입력한 값이 나왔을 경우
    elif msg.Id == g_EventCalcPopupResult:
        pEvent = SDboEventCalcPopupResult(msg.pData)

        if pEvent.nSrcPlace == PLACE_SUB_MAILSYSTEM_ZENNY:
            match pEvent.uiSerial:
                case MAILSYSTEM_ATTACH_SEND:
                    SetSendMailZenny(True, False, pEvent.uiValue)
                break
                case MAILSYSTEM_ATTACH_REQ:
                    SetSendMailZenny(False, True, pEvent.uiValue)
                break
    elif msg.Id == g_EventMsgBoxResult:
        pEvent = SDboEventMsgBoxResult(msg.pData)

        if pEvent.eResult == MBR_OK:
            if pEvent.strID == "DST_MAILSYSTEM_MSG_SEND_BASIC" or pEvent.strID == "DST_MAILSYSTEM_MSG_SEND_ITEM" or pEvent.strID == "DST_MAILSYSTEM_MSG_SEND_ZENNY" or pEvent.strID == "DST_MAILSYSTEM_MSG_SEND_ITEM_ZENNY" or pEvent.strID == "DST_MAILSYSTEM_MSG_SEND_ITEM_ZENNY_REQ" or pEvent.strID == "DST_MAILSYSTEM_MSG_SEND_ZENNY_REQ":
                SendMail()
            elif pEvent.strID == "DST_MAILSYSTEM_MSG_AWAY_ON":
                GetDboGlobal().GetGamePacketGenerator().SendCharAwayReq(True)
            elif pEvent.strID == "DST_MAILSYSTEM_MSG_AWAY_OFF":
                GetDboGlobal().GetGamePacketGenerator().SendCharAwayReq(False)
    elif msg.Id == g_EventOpenSendMail:
        pEvent = SDboEventOpenSendMail(msg.pData)

        SetSendMailTargetName(pEvent.awcTargetName)
        if GetDialogManager().IsOpenDialog(DIALOG_MAILSYSTEM):
            if lstrlenW(m_awcTargetName) > 0:
                if m_pTabButton.GetButtonCount() > m_uiIndexTab[TAB_SENDMAIL]:
                    m_pIpbTargetName.SetText(m_awcTargetName)
                    OpenSendMail()
        else:
            GetDboGlobal().GetGamePacketGenerator().SendMailStartReq(INVALID_SERIAL_ID)

    elif msg.Id == g_EventMailStart:
        pEvent = SNtlEventMailStart(msg.pData)

        if pEvent.bSucceeded and GetNtlSLGlobal().GetSobAvatar().GetMailSystem().GetAbility() != CNtlMailSystem.MAILSYSTEM_ABILITY_NONE:
            if GetDialogManager().IsOpenDialog(DIALOG_MAILSYSTEM):
                ClearUserInterface()

            OpenUserInterface(GetNtlSLGlobal().GetSobAvatar().GetMailSystem().GetAbility())
            if lstrlenW(m_awcTargetName) > 0:
                if m_pTabButton.GetButtonCount() > m_uiIndexTab[TAB_SENDMAIL]:
                    m_pIpbTargetName.SetText(m_awcTargetName)
                    OpenSendMail()
            UpdateUserInterface()
            GetDialogManager().OpenDialog(DIALOG_MAILSYSTEM)

            # quests ask to open the mailbox
            CNtlSLEventGenerator.TSDialogOpen(TS_DIALOG_OPEN_TYPE_MAILBOX)
        else:
            if GetDialogManager().IsOpenDialog(DIALOG_MAILSYSTEM):
                GetDialogManager().CloseDialog(DIALOG_MAILSYSTEM)
            else:
                SetSendMailTargetName(None)
    elif msg.Id == g_EventMailSend:
        pEvent = SNtlEventMailSend(msg.pData)

        OpenMailBox()
        ClearSendMail()

        CMailSystemMsg.MsgSay(CMailSystemMsg.MAIL_MSG_SAY_SEND_SUCCEED, pEvent.pwcTargetName)
    elif msg.Id == g_EventMailRead or msg.Id == g_EventMailDel or msg.Id == g_EventMailMultiDelRes or msg.Id == g_EventMailReturn or msg.Id == g_EventMailLoad:
        UpdateUserInterface()

        nDelIdx = 0
        for i in range(0, SLOT_NUM):
            if m_apMailSlot[i].IsCheck():
                nDelIdx += 1

        if nDelIdx <= 0:
            m_pBtnDelete.ClickEnable( False )
        else:
            m_pBtnDelete.ClickEnable( True )
    elif msg.Id == g_EventMailLock:
        pData = SNtlEventMailLock(msg.pData)

        for i in range(0, SLOT_NUM):
            if pData.mailID == m_apMailSlot[i].GetMailID():
                m_apMailSlot[i].SetMailSlot( (m_uiMailBoxPageCur*SLOT_NUM) + i, pData.mailID )
                return
    elif msg.Id == g_EventCharAway:
        pEvent = SNtlEventCharAway(msg.pData)
        SetMailBoxAway(B2b(pEvent.bIsAway))
    elif msg.Id == g_EventReadingMail:
        pEvent = SDboEventReadingMail(msg.pData)
        if pEvent.bReading:
            m_mailIDReading = pEvent.uiMailID
        else:
            m_mailIDReading = INVALID_MAILID
        # UpdateUserInterface();
    elif msg.Id == g_EventMailCloseNfy:
        GetDialogManager().CloseDialog(DIALOG_MAILSYSTEM)
    # Test
    elif msg.Id == g_EventRegMailAttachItem:
        pData = SDboEventRegMailAttachItem( msg.pData )

        if m_pTabButton.GetSelectedButtonIndex() != m_uiIndexTab[TAB_SENDMAIL]:
            NTL_RETURNVOID()

        if m_AttachItemSlot.GetSerial() == INVALID_SERIAL_ID:
            if not m_pDlgAttach.IsEnabled():
                NTL_RETURNVOID()

            pSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject( pData.hHandle ))
            if not pSobItem:
                NTL_RETURNVOID()

            pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())
            if not pSobItemAttr:
                NTL_RETURNVOID()

            # 탭 전환
            SelectTab( TAB_SENDMAIL )
            SetSendMailItem( pData.hHandle, Logic_WhichBagHasItem( pData.hHandle ), pData.uiPos, pSobItemAttr.GetStackNum() )
    elif msg.Id == g_EventMailSlotUpdate:
        pData = SDboEventMailSlotUpdate( msg.pData )

        # Mail slot Lock Update 일 경우
        if pData.byType == eMAILSLOT_UPDATE_LOCK:
            nDelIdx = 0
            for i in range(0, SLOT_NUM):
                if m_apMailSlot[i].IsCheck():
                    nDelIdx += 1

            if nDelIdx <= 0:
                m_pBtnDelete.ClickEnable( False )
            else:
                m_pBtnDelete.ClickEnable( True )
    elif msg.Id == g_EventIconMoveClick:
        bPickUp = msg.pData

        if bPickUp:
            if m_pBtnAttachSend.IsDown():
                if GetIconMoveManager().GetSrcPlace() == PLACE_SUB_BAG_ZENNY:
                    m_bEffectZenny = True
        else:
            m_bEffectZenny = False
    elif msg.Id == g_EventFriendList_Info:
        pData = SNtlEventFriendListInfo(msg.pData)

        for i in range(0, pData.byCount):
            if not pData.asInfo[i].bIsBlack:
                m_pcbbFriendList.AddItem(pData.asInfo[i].wchName, pData.asInfo[i].charID)
    elif msg.Id == g_EventFriendAdd_Res:
        pData = SNtlEventFriendAddRes(msg.pData)

        m_pcbbFriendList.AddItem(pData.wchName, pData.uiTargetID)
    elif msg.Id == g_EventFriendDel_Res:
        pData = SNtlEventFriendDelRes(msg.pData)

        nCount = m_pcbbFriendList.GetListBox().GetItemCount()
        for i in range(0, nCount):
            if m_pcbbFriendList.GetItemData(i) == pData.uiTargetID:
                m_pcbbFriendList.RemoveItem(i)
                break
    elif msg.Id == g_EventFriendMove_Res:
        pData = SNtlEventFriendMoveRes(msg.pData)

        nCount = m_pcbbFriendList.GetListBox().GetItemCount()
        for i in range(0, nCount):
            if m_pcbbFriendList.GetItemData(i) == pData.uiTargetID:
                m_pcbbFriendList.RemoveItem(i)
                break

    NTL_RETURNVOID()

def SetSendMailTargetName(self, pwcTargetName) -> None:
    if pwcTargetName:
        wcscpy_s(m_awcTargetName, NTL_MAX_SIZE_CHAR_NAME + 1, pwcTargetName)
    else:
        memset(m_awcTargetName, None, (NTL_MAX_SIZE_CHAR_NAME + 1) * len(WCHAR))


def OnClickedBtnClose(self, pComponent) -> None:
    GetDialogManager().CloseDialog(DIALOG_MAILSYSTEM)

def OnClickedBtnPrevPage(self, pComponent) -> None:
    if m_uiMailBoxPageCur > 0:
        SetMailBoxPage(m_uiMailBoxPageCur - 1)

def OnClickedBtnNextPage(self, pComponent) -> None:
    if m_uiMailBoxPageCur < m_uiMailBoxPageMax:
        SetMailBoxPage(m_uiMailBoxPageCur + 1)

def OnClickedBtnReload(self, pComponent) -> None:
    m_pBtnReload.ClickEnable(False)
    pMailSystem = GetNtlSLGlobal().GetSobAvatar().GetMailSystem()
    GetDboGlobal().GetGamePacketGenerator().SendMailReloadReq(pMailSystem.GetUseObjectSerial())

def OnClickedBtnDelete(self, pComponent) -> None:
    aMultiDel = [ INVALID_MAILID, ]
    nDelIdx = 0
    for i in range(0, SLOT_NUM):
        if m_apMailSlot[i].IsCheck():
            aMultiDel[nDelIdx] = m_apMailSlot[i].GetMailID()
            nDelIdx += 1

    if nDelIdx <= 0:
        #CNtlSLEventGenerator::SysMsg( GetDisplayStringManager()->GetString( DST_MAILSYSTEM_MSG_NOTFIND_SELECTED_MAIL), SNtlEventSysStringMsg::ACTION_NOTIFY | SNtlEventSysStringMsg::TYPE_CHAT_NOTICE );
        GetAlarmManager().AlarmMessage( "DST_MAILSYSTEM_MSG_NOTFIND_SELECTED_MAIL" )
        return

    pMailSystem = GetNtlSLGlobal().GetSobAvatar().GetMailSystem()
    GetDboGlobal().GetGamePacketGenerator().SendMailMultiDelReq(pMailSystem.GetUseObjectSerial(), nDelIdx, aMultiDel)

def OnToggledBtnAway(self, pComponent, bToggled) -> None:
    if m_bMailBoxAway:
        CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_AWAY_OFF)
    else:
        CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_AWAY_ON)

def OnChangedTabButton(self, nIndex, nOldIndex) -> None:
    if nIndex == m_uiIndexTab[TAB_SENDMAIL]:
        OpenSendMail()
    elif nIndex == m_uiIndexTab[TAB_MAILBOX]:
        OpenMailBox()
    UpdateUserInterface()

def OnCaptureMouseDown(self, key) -> None:
    CAPTURE_MOUSEDOWN_RAISE(DIALOG_MAILSYSTEM, key.m_fX, key.m_fY)

def OnKeyUp(self, pComponenet, pDevice, key) -> None:
    if key.m_dwVKey == VK_TAB:
        if pComponenet == m_pIpbTargetName:
            if m_pIpbMailContent:
                m_pIpbMailContent.SetFocus()
        elif pComponenet == m_pIpbMailContent:
            if m_pIpbTargetName:
                m_pIpbTargetName.SetFocus()

def OnCharChangedIpbMailContent(self, iLength) -> None:
    # 메일 콘텐츠 하단에 현재 글자수와 최대 글자수를 출력해주고 입력시 현재글자수가
    # 최대글자수를 넘었다면 더이상 입력이 안되게 한다.
    CalcSendMailContentMaxNum()
    if iLength >= m_pIpbMailContent.GetMaxLength():
        GetAlarmManager().AlarmMessage( "DST_MAILSYSTEM_MSG_MAIL_CONTENT_BUFFEROVER" )

def OnClickedBtnUpDay(self, pComponent) -> None:
    if m_uiSendMailDay < MAILSYSTEM_EXPIRED_DAY_MAX:
        SetSendMailDay(m_uiSendMailDay + 1)

def OnClickedBtnDownDay(self, pComponent) -> None:
    if m_uiSendMailDay > MAILSYSTEM_EXPIRED_DAY_MIN:
        SetSendMailDay(m_uiSendMailDay - 1)

def OnToggledBtnAttachSend(self, pComponent, bDown) -> None:
    SetSendMailZenny(bDown, False)
    GetNtlSLGlobal().GetAdjustZennyInfo().SetAdjustZenny( SAdjustZennyInfo.MAIL_BOX, 0 )

def OnToggledBtnAttachReq(self, pComponent, bDown) -> None:
    SetSendMailZenny(False, bDown)
    GetNtlSLGlobal().GetAdjustZennyInfo().SetAdjustZenny( SAdjustZennyInfo.MAIL_BOX, 0 )

#
# \brief Mail 쓰기에서 제니 버튼을 클릭하였을 때
def OnClickedBtnAttachZenny(self, pComponent) -> None:
    uiSerial: "RwUInt32" = None

    # 청구하기
    if m_pBtnAttachReq.IsDown():
        uiSerial = MAILSYSTEM_ATTACH_REQ

        rect = pComponent.GetScreenRect()
        CMailSystemMsg.MsgSay(CMailSystemMsg.MAIL_MSG_SAY_ATTACH_ZENNY, Logic_FormatZeni(NTL_MAX_MAIL_SEND_ZENNY_AMOUNTS))
        CDboEventGenerator.CalcPopupShow(True, uiSerial, PLACE_SUB_MAILSYSTEM_ZENNY, rect.left - dMAILSYSTEM_UI_CALC_OFFSET, rect.top, NTL_MAX_MAIL_SEND_ZENNY_AMOUNTS)

    # 송금하기
    elif m_pBtnAttachSend.IsDown():
        uiSerial = MAILSYSTEM_ATTACH_SEND

        # Icon에 무엇인가 들고 있다면 PutDown 처리
        if GetIconMoveManager().IsActive():
            GetIconMoveManager().IconMovePutDown( PLACE_SUB_MAILSYSTEM_ZENNY, INVALID_SERIAL_ID, INVALID_DWORD )
        else:
            rect = pComponent.GetScreenRect()
            CMailSystemMsg.MsgSay(CMailSystemMsg.MAIL_MSG_SAY_ATTACH_ZENNY, Logic_FormatZeni(NTL_MAX_MAIL_SEND_ZENNY_AMOUNTS))
            CDboEventGenerator.CalcPopupShow(True, uiSerial, PLACE_SUB_MAILSYSTEM_ZENNY, rect.left - dMAILSYSTEM_UI_CALC_OFFSET, rect.top, NTL_MAX_MAIL_SEND_ZENNY_AMOUNTS)
    else:
        # 청구하기 또는 송금하기를 선택하지 않았을 경우 선택해달라는 메시지를 출력
        CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_SELECT_REQ_OR_SEND)

def OnMoveDlgAttachItem(self, iOldX, iOldY) -> None:
    rect = m_pDlgAttachItem.GetScreenRect()
    m_AttachItemSlot.SetParentPosition(rect.left, rect.top)
    m_EffectFocus.SetPositionbyParent(rect.left, rect.top)

def OnPaintDlgAttachItem(self) -> None:
    m_AttachItemSlot.Paint()
    if m_bMailBoxFocus:
        m_EffectFocus.Render()

def OnMoveDlgAttach(self, iOldX, iOldY) -> None:
    rect = m_pDlgAttach.GetScreenRect()
    m_AttachDisable.SetPositionbyParent(rect.left, rect.top)

    rectZenny = m_pBtnAttachZenny.GetScreenRect()
    m_EffectZenny.SetPositionbyParent(rectZenny.left, rectZenny.top)

def OnPaintPostDlgAttach(self) -> None:
    if not m_pDlgAttach.IsEnabled():
        m_AttachDisable.Render()

    if m_bEffectZenny:
        m_EffectZenny.Render()

def OnMouseEnterDlgAttachItem(self, pComponent) -> None:
    m_bMailBoxFocus = True
    ShowInfoWindow(True)

def OnMouseLeaveDlgAttachItem(self, pComponent) -> None:
    m_bMailBoxFocus = False
    ShowInfoWindow(False)

def OnSelectedFriend(self, nSelectIndex) -> None:
    m_pIpbTargetName.SetText(m_pcbbFriendList.GetSelectedItemText().c_str())

def OnClickedBtnSend(self, pComponent) -> None:
    if m_uiSendMailZenny <= 0:
        SetSendMailZenny(False, False)
        GetNtlSLGlobal().GetAdjustZennyInfo().SetAdjustZenny( SAdjustZennyInfo.MAIL_BOX, 0 )

    if m_pIpbTargetName.GetLength() <= 0:
        CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_PLEASE_TARGETNAME)
        return
    elif m_pIpbMailContent.GetLength() <= 0:
        CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_PLEASE_MAILCONTENT)
        return
    elif GetChattingFilter().IsSlang(m_pIpbMailContent.GetText()):
        CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_MAILCONTENT_SLANGDER)
        return

    match GetSendMailType():
        case eMAIL_TYPE_BASIC:
            CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_SEND_BASIC, Logic_FormatZeni(m_eSendMailStamp))
        break
        case eMAIL_TYPE_ITEM:
            if m_AttachItemSlot.GetSerialType() == REGULAR_SLOT_ITEM_SOB:
                CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_SEND_ITEM, Logic_FormatZeni(m_eSendMailStamp), CMailSystemMsg.GetItemName(m_AttachItemSlot.GetItemTable().tblidx))
        else:
            CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_SEND_ITEM, Logic_FormatZeni(m_eSendMailStamp), GetDisplayStringManager().GetString("DST_MAILSYSTEM_NOT_IDENTIFICATION_ITEM"))
        break
        case eMAIL_TYPE_ZENNY:
            CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_SEND_ZENNY, Logic_FormatZeni(m_eSendMailStamp), Logic_FormatZeni(m_uiSendMailZenny))
        break
        case eMAIL_TYPE_ITEM_ZENNY:
            if m_AttachItemSlot.GetSerialType() == REGULAR_SLOT_ITEM_SOB:
                CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_SEND_ITEM_ZENNY, Logic_FormatZeni(m_eSendMailStamp), CMailSystemMsg.GetItemName(m_AttachItemSlot.GetItemTable().tblidx), Logic_FormatZeni(m_uiSendMailZenny))
        else:
            CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_SEND_ITEM_ZENNY, Logic_FormatZeni(m_eSendMailStamp), GetDisplayStringManager().GetString("DST_MAILSYSTEM_NOT_IDENTIFICATION_ITEM"), Logic_FormatZeni(m_uiSendMailZenny))
        break
        case eMAIL_TYPE_ITEM_ZENNY_REQ:
            if m_AttachItemSlot.GetSerialType() == REGULAR_SLOT_ITEM_SOB:
                CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_SEND_ITEM_ZENNY_REQ, Logic_FormatZeni(m_eSendMailStamp), CMailSystemMsg.GetItemName(m_AttachItemSlot.GetItemTable().tblidx), Logic_FormatZeni(m_uiSendMailZenny))
        else:
            CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_SEND_ITEM_ZENNY_REQ, Logic_FormatZeni(m_eSendMailStamp), GetDisplayStringManager().GetString("DST_MAILSYSTEM_NOT_IDENTIFICATION_ITEM"), Logic_FormatZeni(m_uiSendMailZenny))
        break
        case eMAIL_TYPE_ZENNY_REQ:
            CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_SEND_ZENNY_REQ, Logic_FormatZeni(m_eSendMailStamp), Logic_FormatZeni(m_uiSendMailZenny))
        break

def SendMail(self) -> None:
    pMailSystem = GetNtlSLGlobal().GetSobAvatar().GetMailSystem()
    GetDboGlobal().GetGamePacketGenerator().SendMailSendReq(pMailSystem.GetUseObjectSerial(), m_pIpbTargetName.GetText(), m_pIpbMailContent.GetText(), GetSendMailType(), m_sSendMailAttachItem, m_uiSendMailZenny, m_uiSendMailDay)

def CalcSendMailStamp(self) -> None:
    bAttachSend = m_pBtnAttachSend.IsDown()
    bAttachReq = m_pBtnAttachReq.IsDown()
    bAttachItem = (m_sSendMailAttachItem.hItem != INVALID_SERIAL_ID)
    bAttachZenny = (m_uiSendMailZenny > 0)

    if bAttachItem or ((bAttachSend or bAttachReq) and bAttachZenny):
        SetSendMailStamp(MAILSYSTEM_STAMP_ATTACH)
    else:
        SetSendMailStamp(MAILSYSTEM_STAMP_BASIC)

def CalcSendMailContentMaxNum(self) -> None:
    m_pStbMaxNumText.Format("(%u/%u)", m_pIpbMailContent.GetLength(),m_pIpbMailContent.GetMaxLength())

def SetSendMailStamp(self, eStamp) -> None:
    m_eSendMailStamp = eStamp
    #m_pStbStamp->SetText((int)eStamp);

def GetSendMailType(self) -> "RwUInt8":
    uiMailType = eMAIL_TYPE_BASIC
    bAttachSend = m_pBtnAttachSend.IsDown()
    bAttachReq = m_pBtnAttachReq.IsDown()
    bAttachItem = (m_sSendMailAttachItem.hItem != INVALID_SERIAL_ID)
    bAttachZenny = (m_uiSendMailZenny > 0)

    if bAttachZenny:
        DBO_ASSERT(bAttachSend != bAttachReq, "SEND or REQ : SELECT FAILED")

    if bAttachItem and bAttachZenny:
        if bAttachSend:
            uiMailType = eMAIL_TYPE_ITEM_ZENNY
        elif bAttachReq:
            uiMailType = eMAIL_TYPE_ITEM_ZENNY_REQ
    elif bAttachZenny:
        if bAttachSend:
            uiMailType = eMAIL_TYPE_ZENNY
        elif bAttachReq:
            uiMailType = eMAIL_TYPE_ZENNY_REQ
    elif bAttachItem:
        uiMailType = eMAIL_TYPE_ITEM

    return uiMailType

def OnClickedBtnClear(self, pComponent) -> None:
    ClearSendMail()

def OnMouseDownDlgAttachItem(self, key) -> None:
    if not GetIconMoveManager().IsActive():
        return

    m_pDlgAttachItem.CaptureMouse()

def OnMouseUpDlgAttachItem(self, key) -> None:
    m_pDlgAttachItem.ReleaseMouse()
    if not m_AttachItemSlot.PtInRect(key.m_fX, key.m_fX):
        return

    match key.m_nID:
        case UD_LEFT_BUTTON:
            if not GetIconMoveManager().IsActive() and GetIconMoveManager().GetSrcPlace() == PLACE_BAG:
                return

            # 가방이 아니면 Attach 되지 않도록 수정한다.
            if GetIconMoveManager().IsActive() and GetIconMoveManager().GetSrcPlace() != PLACE_BAG:
                return

            if m_AttachItemSlot.GetSerial() == INVALID_SERIAL_ID and GetIconMoveManager().GetSrcSerial() != INVALID_SERIAL_ID:
                pSobItem = CNtlSobItem(GetNtlSobManager().GetSobObject(GetIconMoveManager().GetSrcSerial()))
                pSobItemAttr = CNtlSobItemAttr(pSobItem.GetSobAttr())

                if pSobItemAttr.GetStackNum() == GetIconMoveManager().GetStackCount():
                    SetSendMailItem(GetIconMoveManager().GetSrcSerial(), Logic_WhichBagHasItem(GetIconMoveManager().GetSrcSerial()), GetIconMoveManager().GetSrcSlotIdx(), GetIconMoveManager().GetStackCount())
            break
        case UD_RIGHT_BUTTON:
            SetSendMailItem(INVALID_SERIAL_ID)
            ShowInfoWindow(False)
            break

def OnGotFocus(self) -> None:
    GetDboGlobal().GetGameData().bChatMode = True

def OnLostFocus(self) -> None:
    GetDboGlobal().GetGameData().bChatMode = False

def OpenUserInterface(self, uiAbilityType) -> None:
    m_uiAbilityType = uiAbilityType
    if uiAbilityType == CNtlMailSystem.MAILSYSTEM_ABILITY_NONE:
        return

    if uiAbilityType & CNtlMailSystem.MAILSYSTEM_ABILITY_READ:
        m_uiIndexTab[TAB_MAILBOX] = m_pTabButton.AddTab(str())
        m_pTabButton.ChangeTabText(m_uiIndexTab[TAB_MAILBOX], str(GetDisplayStringManager().GetString("DST_MAILSYSTEM_TAB_MAILBOX")))

    if uiAbilityType & CNtlMailSystem.MAILSYSTEM_ABILITY_SEND:
        m_uiIndexTab[TAB_SENDMAIL] = m_pTabButton.AddTab(str())
        m_pTabButton.ChangeTabText(m_uiIndexTab[TAB_SENDMAIL], str(GetDisplayStringManager().GetString("DST_MAILSYSTEM_TAB_SENDMAIL")))

    if m_uiIndexTab[TAB_MAILBOX] == 0:
        OpenMailBox()
    elif m_uiIndexTab[TAB_SENDMAIL] == 0:
        OpenSendMail()

def ClearUserInterface(self) -> None:
    m_pTabButton.ClearTab()
    for i in range(0, TAB_NUM):
        m_uiIndexTab[i] = TAB_NUM
    m_uiAbilityType = CNtlMailSystem.MAILSYSTEM_ABILITY_NONE
    ClearSendMail()
    ClearMailBox()

def UpdateUserInterface(self) -> None:
    if m_pTabButton.GetSelectedButtonIndex() == m_uiIndexTab[TAB_MAILBOX]:
        UpdateMailBox()
    elif m_pTabButton.GetSelectedButtonIndex() == m_uiIndexTab[TAB_SENDMAIL]:
        UpdateSendMail()

def SetMailBoxPage(self, uiPage) -> None:
    uiMailCount = GetNtlSLGlobal().GetSobAvatar().GetMailSystem().GetMailCount()
    if uiMailCount == 0:
        m_pStbEmptyMail.Show(True)
        m_pPanEmptyMail.Show(True)
        m_uiMailBoxPageMax = 1
    elif uiMailCount > SLOT_NUM:
        m_pStbEmptyMail.Show(False)
        m_pPanEmptyMail.Show(False)

        if (uiMailCount % SLOT_NUM) == 0:
            m_uiMailBoxPageMax = (uiMailCount / SLOT_NUM)
        else:
            m_uiMailBoxPageMax = (uiMailCount / SLOT_NUM) + 1
    else:
        m_pStbEmptyMail.Show(False)
        m_pPanEmptyMail.Show(False)
        m_uiMailBoxPageMax = 1

    if uiPage >= m_uiMailBoxPageMax:
        m_uiMailBoxPageCur = m_uiMailBoxPageMax - 1
    elif uiPage <= 0:
        m_uiMailBoxPageCur = 0
    else:
        m_uiMailBoxPageCur = uiPage

    uiTopMail = m_uiMailBoxPageCur * SLOT_NUM
    for i in range(0, SLOT_NUM):
        m_apMailSlot[i].SetMailSlot(uiTopMail + i, m_mailIDReading)
        m_apMailSlot[i].CheckClear()

    m_pStbPage.Format(L"%u / %u", m_uiMailBoxPageCur + 1, m_uiMailBoxPageMax)

    if m_uiMailBoxPageCur + 1 >= m_uiMailBoxPageMax:
        m_pBtnNextPage.ClickEnable( False )
    else:
        m_pBtnNextPage.ClickEnable( True )

    if m_uiMailBoxPageCur <= 0:
        m_pBtnPrevPage.ClickEnable( False )
    else:
        m_pBtnPrevPage.ClickEnable( True )


def SetSendMailZenny(self, bIsAttachSend, bIsAttachReq, uiZenny) -> None:
    m_pBtnAttachSend.SetDown(bIsAttachSend)
    m_pBtnAttachReq.SetDown(bIsAttachReq)

    if GetIconMoveManager().GetSrcPlace() == PLACE_SUB_BAG_ZENNY and m_pBtnAttachSend.IsDown():
        m_bEffectZenny = True
    else:
        m_bEffectZenny = False

    m_uiSendMailZenny = uiZenny

    # 둘다 같은 경우는 둘 다 False 일 경우
    if bIsAttachSend == bIsAttachReq:
        m_pStbAttachZenny.Clear()
        m_pBtnAttachZenny.ClickEnable( False )
    else:
        m_pBtnAttachZenny.ClickEnable( True )
        m_pStbAttachZenny.Format(L"%s", Logic_FormatZeni(uiZenny))

    CalcSendMailStamp()

def SetSendMailItem(self, hItem, uiPlace, uiPos, uiStackCount) -> None:
    if hItem == INVALID_SERIAL_ID:
        if m_AttachItemSlot.GetSerial() != INVALID_SERIAL_ID:
            CDboEventGenerator.DialogEvent(DIALOGEVENT_END_TRADING_ITEM_IN_BAG, PLACE_SUB_MAILSYSTEM_ITEM, PLACE_BAG, Logic_ConvertContainerTypeToBagIdx(m_sSendMailAttachItem.byPlace), m_sSendMailAttachItem.byPos, m_sSendMailAttachItem.hItem)

        acBuffer = [None] * 1024  # was char[1024]
        .WideCharToMultiByte(GetACP(), 0, GetDisplayStringManager().GetString("DST_MAILSYSTEM_TOOLTIP_NOT_ATTACH"), -1, acBuffer, _countof(acBuffer) - 1, None, None)
        m_pDlgAttachItem.SetToolTip(acBuffer)
        m_AttachItemSlot.Clear()
    else:
        eSerialType: "eREGULAR_SLOT_TYPE" = None

        # peessi : Logic changes due to the addition of expired attributes
        pSobItemAttr = Logic_GetItemSobAttrFromSobSerial( hItem )
        pItemTableData = None

        if pSobItemAttr:
            pItemTableData = pSobItemAttr.GetItemTbl()

        if pItemTableData:
            if not (Logic_IsCanSellItem(pSobItemAttr) and Logic_IsCanUserTradeItem(pSobItemAttr) and Logic_IsCanSaveWarehouse(pSobItemAttr) and Logic_IsCanSaveCommonWarehouse(pSobItemAttr)):
                CMailSystemMsg.MsgSay(CMailSystemMsg.MAIL_MSG_SAY_ITEM_NOT_ATTACH)
                return

            eSerialType = REGULAR_SLOT_ITEM_SOB
        else:
            eSerialType = REGULAR_SLOT_ITEM_SOB_NOT_IDENTIFICATION
        if eSerialType != m_AttachItemSlot.GetSerialType():
            m_AttachItemSlot.Clear()
            m_AttachItemSlot.SetSerialType(eSerialType)

        CDboEventGenerator.DialogEvent(DIALOGEVENT_BEGIN_TRADING_ITEM_IN_BAG, PLACE_SUB_MAILSYSTEM_ITEM, PLACE_BAG, Logic_ConvertContainerTypeToBagIdx(uiPlace), uiPos, hItem)


        m_pDlgAttachItem.DeleteToolTip()
        m_AttachItemSlot.SetIcon(hItem, uiStackCount)
        GetIconMoveManager().IconMoveEnd()

    m_sSendMailAttachItem.hItem = hItem
    m_sSendMailAttachItem.byPlace = uiPlace
    m_sSendMailAttachItem.byPos = uiPos

    CalcSendMailStamp()

def SetSendMailDay(self, uiDay) -> None:
    if uiDay >= MAILSYSTEM_EXPIRED_DAY_MAX:
        m_uiSendMailDay = MAILSYSTEM_EXPIRED_DAY_MAX
    elif uiDay <= MAILSYSTEM_EXPIRED_DAY_MIN:
        m_uiSendMailDay = MAILSYSTEM_EXPIRED_DAY_MIN
    else:
        m_uiSendMailDay = uiDay

    m_pStbDay.Format(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_EXPIRED_DAY"), m_uiSendMailDay)

    if m_uiSendMailDay <= MAILSYSTEM_EXPIRED_DAY_MIN:
        m_pBtnUpDay.ClickEnable( True )
        m_pBtnDownDay.ClickEnable( False )
    elif m_uiSendMailDay >= MAILSYSTEM_EXPIRED_DAY_MAX:
        m_pBtnUpDay.ClickEnable( False )
        m_pBtnDownDay.ClickEnable( True )
    else:
        m_pBtnUpDay.ClickEnable( True )
        m_pBtnDownDay.ClickEnable( True )

def SetMailBoxAway(self, bAway) -> None:
    m_pBtnAway.SetDown(bAway)
    m_bMailBoxAway = bAway

    m_pBtnAway.GetSurfaceUp().clear()
    m_pBtnAway.GetSurfaceDown().clear()
    m_pBtnAway.GetSurfaceFocus().clear()
    m_pBtnAway.GetSurfaceDisable()


    acBuffer = [None] * 1024  # was char[1024]
    surface: "gui.CSurface" = None
    if bAway:
        surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("MailSystem.srf", "srfCheckBoxOn")
        .WideCharToMultiByte(GetACP(), 0, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_AWAY_ON"), -1, acBuffer, _countof(acBuffer) - 1, None, None)
    else:
        surface = GetNtlGuiManager().GetSurfaceManager().GetSurface("MailSystem.srf", "srfCheckBoxOff")
        .WideCharToMultiByte(GetACP(), 0, GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_AWAY_OFF"), -1, acBuffer, _countof(acBuffer) - 1, None, None)

    m_pBtnAway.AddSurfaceUp(surface)
    m_pBtnAway.AddSurfaceDown(surface)
    m_pBtnAway.AddSurfaceFocus(surface)
    m_pBtnAway.AddSurfaceDisabled(surface)
    m_pBtnAway.SetToolTip(acBuffer)

def SelectTab(self, uiTabIndex) -> None:
    if m_pTabButton.GetButtonCount() <= uiTabIndex:
        return

    for i in range(0, TAB_NUM):
        m_apDlgTab[i].Show(uiTabIndex == m_uiIndexTab[i])

    m_pBtnReload.Show(uiTabIndex == m_uiIndexTab[TAB_MAILBOX])
    m_pBtnDelete.Show(uiTabIndex == m_uiIndexTab[TAB_MAILBOX])
    m_pTabButton.SelectTab(uiTabIndex)

    UpdateUserInterface()

def OpenSendMail(self) -> None:
    m_pIpbTargetName.SetFocus()
    SelectTab(m_uiIndexTab[TAB_SENDMAIL])

def OpenMailBox(self) -> None:
    SetMailBoxPage(m_uiMailBoxPageCur)
    SetMailBoxAway(GetNtlSLGlobal().GetSobAvatar().GetMailSystem().IsAway() != 0)
    SelectTab(m_uiIndexTab[TAB_MAILBOX])

def ClearSendMail(self) -> None:
    SetSendMailTargetName(None)
    m_pIpbTargetName.Clear()
    m_pIpbMailContent.Clear()

    m_pcbbFriendList.SelectItem(0, False)  # unselect friend

    SetSendMailDay(MAILSYSTEM_EXPIRED_DAY_MAX)
    SetSendMailItem(INVALID_SERIAL_ID)
    SetSendMailZenny(False, False)
    GetNtlSLGlobal().GetAdjustZennyInfo().SetAdjustZenny( SAdjustZennyInfo.MAIL_BOX, 0 )
    CalcSendMailStamp()
    CalcSendMailContentMaxNum()
    m_pBtnDelete.ClickEnable( False )

def ClearMailBox(self) -> None:
    for i in range(0, SLOT_NUM):
        m_apMailSlot[i].ClearMailSlot()
    m_uiMailBoxPageCur = 0
    m_uiMailBoxPageMax = 0

def UpdateSendMail(self) -> None:
    # by daneos: fix unable to attach items when reload mail
    #	m_uiAbilityType = GetNtlSLGlobal()->GetSobAvatar()->GetMailSystem()->GetAbility();
    #	m_pDlgAttach->Enable((m_uiAbilityType & CNtlMailSystem::MAILSYSTEM_ABILITY_ATTACH_SEND) != 0);
    #	m_pStbAttachMessage->Show((m_uiAbilityType & CNtlMailSystem::MAILSYSTEM_ABILITY_ATTACH_SEND) == 0);

    m_pDlgAttach.Enable()
    m_pStbAttachMessage.Show(False)

def UpdateMailBox(self) -> None:
    SetMailBoxPage(m_uiMailBoxPageCur)

def ShowInfoWindow(self, bIsShow) -> None:
    if bIsShow and m_AttachItemSlot.GetSerial() != INVALID_SERIAL_ID:
        rect = m_pDlgAttachItem.GetScreenRect()
        if Logic_GetItemDataFromSob(m_AttachItemSlot.GetSerial()):
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_ITEM, rect.left, rect.top, m_AttachItemSlot.GetSobItem(), DIALOG_MAILSYSTEM)
        else:
            GetInfoWndManager().ShowInfoWindow( True, CInfoWndManager.INFOWND_UNIDENTIFIED_ITEM, rect.left, rect.top, None, DIALOG_MAILSYSTEM)
    else:
        if DIALOG_MAILSYSTEM == GetInfoWndManager().GetRequestGui():
            GetInfoWndManager().ShowInfoWindow(False)


#////////////////////////////////////////////////////////////////////////
# CMailSystemReadGui
#////////////////////////////////////////////////////////////////////////
def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    ,m_pStbTitle(None)
,m_pBtnClose(None)
,m_pTabButton(None)
,m_pStbTargetNameTitle(None)
,m_pIpbTargetName(None)
,m_pStbDay(None)
,m_pStbMailContentTitle(None)
,m_pStbAttachTitle(None)
,m_pStbAttachZenny(None)
,m_pPnlIconZennySend(None)
,m_pPnlIconZennyReq(None)
,m_pDlgAttachItem(None)
,m_pStbAttachCategory(None)
,m_pBtnAttachAction(None)
,m_pBtnReply(None)
,m_pBtnReturn(None)
,m_pBtnDelete(None)
,m_pDlgAttach(None)
,m_pIpbMailContent(None)
,m_pDlgLock(None)
,m_pStbSendDate(None)
,m_mailIDTemp(INVALID_MAILID)
,m_pPnlIconDay(None)
,m_pStbAttachMessage(None)
,m_uiAbilityType(0)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self) -> "RwBool":
    NTL_FUNCTION("CMailSystemReadGui::Create")

    if not CNtlPLGui.Create("", "gui\\MailSystemRead.srf", "gui\\MailSystemRead.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pStbTitle = (gui.CStaticBox*)GetComponent("stbTitle")
    m_pBtnClose = (gui.CButton*)GetComponent("btnClose")
    m_pTabButton = (gui.CTabButton*)GetComponent("tabButton")
    m_pStbTargetNameTitle = (gui.CStaticBox*)GetComponent("stbTargetNameTitle")
    m_pIpbTargetName = (gui.CInputBox*)GetComponent("ipbTargetName")
    m_pStbDay = (gui.CStaticBox*)GetComponent("stbDay")
    m_pStbMailContentTitle = (gui.CStaticBox*)GetComponent("stbMailContentTitle")
    m_pStbAttachTitle = (gui.CStaticBox*)GetComponent("stbAttachTitle")
    m_pStbAttachZenny = (gui.CStaticBox*)GetComponent("stbAttachZenny")
    m_pPnlIconZennySend = (gui.CPanel*)GetComponent("pnlIconZennySend")
    m_pPnlIconZennyReq = (gui.CPanel*)GetComponent("pnlIconZennyReq")
    m_pDlgAttachItem = (gui.CDialog*)GetComponent("dlgAttachItem")
    m_pStbAttachCategory = (gui.CStaticBox*)GetComponent("stbAttachCategory")
    m_pBtnAttachAction = (gui.CButton*)GetComponent("btnAttachAction")
    m_pDlgAttach = (gui.CDialog*)GetComponent("dlgAttach")
    m_pBtnReply = (gui.CButton*)GetComponent("btnReply")
    m_pBtnReturn = (gui.CButton*)GetComponent("btnReturn")
    m_pBtnDelete = (gui.CButton*)GetComponent("btnDelete")
    m_pIpbMailContent = (gui.CInputBox*)GetComponent("ipbMailContent")
    m_pDlgLock = (gui.CDialog*)GetComponent("dlgLock")
    m_pStbSendDate = (gui.CStaticBox*)GetComponent("stbSendDate")
    m_pPnlIconDay = (gui.CPanel*)GetComponent("pnlIconDay")
    m_pStbAttachMessage = (gui.CStaticBox*)GetComponent("stbAttachMessage")

    m_AttachItemSlot.Create(m_pDlgAttachItem, DIALOG_MAILSYSTEM, REGULAR_SLOT_ITEM_TABLE, SDS_COUNT)
    m_AttachItemSlot.SetPosition_fromParent(0, 0)

    m_AttachItemAccept.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("GameCommon.srf", "srfSlotGrayedEffect"))
    m_AttachItemAccept.SetPositionfromParent(0, 0)

    m_AttachDisable.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("MailSystemRead.srf", "srfAttachDisable"))
    m_AttachDisable.SetPositionfromParent(9, -1)

    m_feAttachAction.SetSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("MailSystemRead.srf", "srfBtnAttachActionEffect"))
    m_feAttachAction.SetTime(1000.0, 0.5)
    m_feAttachAction.SetAlpha(0, 255)

    m_slotClickedBtnClose = m_pBtnClose.SigClicked().Connect(self, CMailSystemReadGui.OnClickedBtnClose)
    m_slotMoveDlgAttachItem = m_pDlgAttachItem.SigMove().Connect(self, CMailSystemReadGui.OnMoveDlgAttachItem)
    m_slotPaintDlgAttachItem = m_pDlgAttachItem.SigPaint().Connect(self, CMailSystemReadGui.OnPaintDlgAttachItem)
    m_SlotMouseEnterDlgAttachItem = m_pDlgAttachItem.SigMouseEnter().Connect(self, CMailSystemReadGui.OnMouseEnterDlgAttachItem)
    m_SlotMouseLeaveDlgAttachItem = m_pDlgAttachItem.SigMouseLeave().Connect(self, CMailSystemReadGui.OnMouseLeaveDlgAttachItem)
    m_slotClickedBtnReply = m_pBtnReply.SigClicked().Connect(self, CMailSystemReadGui.OnClickedBtnReply)
    m_slotClickedBtnReturn = m_pBtnReturn.SigClicked().Connect(self, CMailSystemReadGui.OnClickedBtnReturn)
    m_slotClickedBtnDelete = m_pBtnDelete.SigClicked().Connect(self, CMailSystemReadGui.OnClickedBtnDelete)
    m_slotClickedBtnAttachAction = m_pBtnAttachAction.SigClicked().Connect(self, CMailSystemReadGui.OnClickedBtnAttachAction)
    m_slotMoveDlgAttach = m_pDlgAttach.SigMove().Connect(self, CMailSystemReadGui.OnMoveDlgAttach)
    m_slotPaintPostDlgAttach = m_pDlgAttachItem.SigPaint().Connect(self, CMailSystemReadGui.OnPaintPostDlgAttach)
    m_slotMoveBtnAttachAction = m_pBtnAttachAction.SigMove().Connect(self, CMailSystemReadGui.OnMoveBtnAttachAction)
    m_slotPaintBtnAttachAction = m_pBtnAttachAction.SigPaint().Connect(self, CMailSystemReadGui.OnPaintBtnAttachAction)
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect(self, CMailSystemReadGui.OnCaptureMouseDown)

    m_pIpbMailContent.SetMultilineMode(True)
    m_pIpbMailContent.SetMaxLength(NTL_MAX_LENGTH_OF_MAIL_MESSAGE)

    m_pStbTitle.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAILBOX"))
    m_pStbTitle.SetPosition(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y)
    m_pStbTargetNameTitle.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_FROM"))
    m_pStbMailContentTitle.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_CONTENT"))
    m_pStbAttachTitle.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_ATTACH_2"))
    m_pBtnReply.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_REPLY"))
    m_pBtnReturn.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_RETURN"))
    m_pBtnDelete.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_DELETE"))
    m_pStbAttachMessage.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_ATTACH_DISABLED_MSG"))

    acBuffer = [None] * 1024  # was char[1024]
    .WideCharToMultiByte(GetACP(), 0, GetDisplayStringManager().GetString("DST_MAILSYSTEM_TOOLTIP_EXPIREDDAY"), -1, acBuffer, 256, None, None)
    m_pPnlIconDay.SetToolTip(acBuffer)
    .WideCharToMultiByte(GetACP(), 0, GetDisplayStringManager().GetString("DST_MAILSYSTEM_TOOLTIP_ATTACHACTION"), -1, acBuffer, 256, None, None)
    m_pBtnAttachAction.SetToolTip(acBuffer)

    uiTabIndex = m_pTabButton.AddTab(str())
    m_pTabButton.ChangeTabText(uiTabIndex, str(GetDisplayStringManager().GetString("DST_MAILSYSTEM_TAB_READMAIL")))
    m_pTabButton.SelectTab(uiTabIndex)


    rtScreen = m_pDlgAttach.GetScreenRect()
    OnMoveDlgAttach(rtScreen.left, rtScreen.top)
    rtScreen = m_pDlgAttachItem.GetScreenRect()
    OnMoveDlgAttachItem(rtScreen.left, rtScreen.top)
    rtScreen = m_pBtnAttachAction.GetScreenRect()
    OnMoveBtnAttachAction(rtScreen.left, rtScreen.top)

    LinkMsg(g_EventSobInfoUpdate, 0)
    LinkMsg(g_EventMsgBoxResult, 0)
    LinkMsg(g_EventMailRead, 0)
    LinkMsg(g_EventMailDel, 0)
    LinkMsg(g_EventMailMultiDelRes, 0 )
    LinkMsg(g_EventMailLock, 0)
    LinkMsg(g_EventMailItemReceive, 0)
    LinkMsg(g_EventMailReturn, 0)
    LinkMsg(g_EventMailCloseNfy, 0)

    GetNtlGuiManager().AddUpdateFunc(self)

    ClearReadMail()
    Show(False)
    NTL_RETURN(True)

def Destroy(self) -> None:
    NTL_FUNCTION("CMailSystemReadGui::Destroy")

    m_AttachItemSlot.Destroy()

    UnLinkMsg(g_EventSobInfoUpdate)
    UnLinkMsg(g_EventMsgBoxResult)
    UnLinkMsg(g_EventMailRead)
    UnLinkMsg(g_EventMailDel)
    UnLinkMsg(g_EventMailMultiDelRes)
    UnLinkMsg(g_EventMailLock)
    UnLinkMsg(g_EventMailItemReceive)
    UnLinkMsg(g_EventMailReturn)
    UnLinkMsg(g_EventMailCloseNfy)

    GetNtlGuiManager().RemoveUpdateFunc(self)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

    NTL_RETURNVOID()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)
    if bOpen:
        pass  # TODO(snake): port the rest of this
    else:
        ClearReadMail()
        CDboEventGenerator.ReadingMail(m_sMailProfile.mailID, False)

    return True

def HandleEvents(self, msg) -> None:
    NTL_FUNCTION("CMailSystemReadGui::HandleEvents")

    if msg.Id == g_EventSobInfoUpdate:
        pEvent = SNtlEventSobInfoUpdate(msg.pData)
        if GetDialogManager().IsOpenDialog(DIALOG_MAILSYSTEM_READ) and Logic_IsUpdateType(EVENT_AIUT_ITEM, msg.pData):
            if pEvent.hSerialId == GetNtlSLGlobal().GetSobAvatar().GetSerialID():
                if m_uiAbilityType != GetNtlSLGlobal().GetSobAvatar().GetMailSystem().GetAbility():
                    GetDialogManager().CloseDialog(DIALOG_MAILSYSTEM_READ)
    elif msg.Id == g_EventMsgBoxResult:
        pEvent = SDboEventMsgBoxResult(msg.pData)
        pMailSystem = GetNtlSLGlobal().GetSobAvatar().GetMailSystem()

        if pEvent.eResult == MBR_OK:
            if pEvent.strID == "DST_MAILSYSTEM_MSG_DELETE":
                GetDboGlobal().GetGamePacketGenerator().SendMailDelReq(pMailSystem.GetUseObjectSerial(), m_mailIDTemp)
            elif pEvent.strID == "DST_MAILSYSTEM_MSG_RETURN":
                GetDboGlobal().GetGamePacketGenerator().SendMailReturnReq(pMailSystem.GetUseObjectSerial(), m_mailIDTemp)
            elif pEvent.strID == "DST_MAILSYSTEM_MSG_RECEIVE_ITEM_ACCEPT" or pEvent.strID == "DST_MAILSYSTEM_MSG_RECEIVE_ITEM_ZENNY_ACCEPT" or pEvent.strID == "DST_MAILSYSTEM_MSG_RECEIVE_ITEM_ZENNY_REQ_ACCEPT" or pEvent.strID == "DST_MAILSYSTEM_MSG_RECEIVE_ZENNY_ACCEPT" or pEvent.strID == "DST_MAILSYSTEM_MSG_RECEIVE_ZENNY_REQ_ACCEPT":
                GetDboGlobal().GetGamePacketGenerator().SendMailItemReceiveReq(pMailSystem.GetUseObjectSerial(), m_mailIDTemp)

        m_mailIDTemp = INVALID_MAILID
    elif msg.Id == g_EventMailRead:
        pEvent = SNtlEventMailRead(msg.pData)
        if pEvent.mailID != m_sMailProfile.mailID:
            if GetDialogManager().IsOpenDialog(DIALOG_MAILSYSTEM_READ):
                ClearReadMail()
            OpenReadMail(pEvent.mailID)
            GetDialogManager().OpenDialog(DIALOG_MAILSYSTEM_READ)
    elif msg.Id == g_EventMailItemReceive:
        pEvent = SNtlEventMailItemReceive(msg.pData)
        if m_sMailProfile.mailID == pEvent.mailID:
            OpenReadMail(pEvent.mailID)
            match m_sMailProfile.byMailType:
                case eMAIL_TYPE_BASIC:
                    break
                case eMAIL_TYPE_ITEM:
                    CMailSystemMsg.MsgSay(CMailSystemMsg.MAIL_MSG_SAY_RECEIVE_ITEM, CMailSystemMsg.GetItemName(m_sMailProfile, True))
                break
                case eMAIL_TYPE_ZENNY:
                    CMailSystemMsg.MsgSay(CMailSystemMsg.MAIL_MSG_SAY_RECEIVE_ZENNY, Logic_FormatZeni(m_sMailProfile.dwZenny))
                break
                case eMAIL_TYPE_ITEM_ZENNY:
                    CMailSystemMsg.MsgSay(CMailSystemMsg.MAIL_MSG_SAY_RECEIVE_ITEM, CMailSystemMsg.GetItemName(m_sMailProfile, True))
                CMailSystemMsg.MsgSay(CMailSystemMsg.MAIL_MSG_SAY_RECEIVE_ZENNY, Logic_FormatZeni(m_sMailProfile.dwZenny))
                break
                case eMAIL_TYPE_ITEM_ZENNY_REQ:
                    CMailSystemMsg.MsgSay(CMailSystemMsg.MAIL_MSG_SAY_RECEIVE_ITEM, CMailSystemMsg.GetItemName(m_sMailProfile, True))
                CMailSystemMsg.MsgSay(CMailSystemMsg.MAIL_MSG_SAY_RECEIVE_ZENNY_REQ, Logic_FormatZeni(m_sMailProfile.dwZenny), m_sMailProfile.wszFromName)
                break
                case eMAIL_TYPE_ZENNY_REQ:
                    CMailSystemMsg.MsgSay(CMailSystemMsg.MAIL_MSG_SAY_RECEIVE_ZENNY_REQ, Logic_FormatZeni(m_sMailProfile.dwZenny), m_sMailProfile.wszFromName)
                break
            CMailSystemMsg.MsgSay(CMailSystemMsg.MAIL_MSG_SAY_RECEIVE_ACCEPT_MAIL, m_sMailProfile.wszFromName)
    elif msg.Id == g_EventMailLock:
        pEvent = SNtlEventMailLock(msg.pData)
        if m_sMailProfile.mailID == pEvent.mailID:
            OpenReadMail(pEvent.mailID)
    elif msg.Id == g_EventMailDel or msg.Id == g_EventMailReturn:
        pEvent = SNtlEventMailDel(msg.pData)
        if m_sMailProfile.mailID == pEvent.mailID:
            GetDialogManager().CloseDialog(DIALOG_MAILSYSTEM_READ)
    elif msg.Id == g_EventMailMultiDelRes:
        pResult = SNtlEventMailMultiDelRes(msg.pData)

        for i in range(0, pResult.byCount):
            if pResult.aMailID[i] == m_sMailProfile.mailID:
                GetDialogManager().CloseDialog(DIALOG_MAILSYSTEM_READ)
    elif msg.Id == g_EventMailCloseNfy:
        GetDialogManager().CloseDialog(DIALOG_MAILSYSTEM_READ)


    NTL_RETURNVOID()

def OnClickedBtnClose(self, pComponent) -> None:
    GetDialogManager().CloseDialog(DIALOG_MAILSYSTEM_READ)

def OnMoveDlgAttachItem(self, iOldX, iOldY) -> None:
    rect = m_pDlgAttachItem.GetScreenRect()
    m_AttachItemSlot.SetParentPosition(rect.left, rect.top)
    m_AttachItemAccept.SetPositionbyParent(rect.left, rect.top)

def OnPaintDlgAttachItem(self) -> None:
    m_AttachItemSlot.Paint()

    if not m_pBtnAttachAction.IsClickEnable() and m_AttachItemSlot.GetSerial() != INVALID_SERIAL_ID:
        m_AttachItemAccept.Render()

def OnMouseEnterDlgAttachItem(self, pComponenet) -> None:
    ShowInfoWindow(True)

def OnMouseLeaveDlgAttachItem(self, pComponent) -> None:
    ShowInfoWindow(False)

def OnCaptureMouseDown(self, key) -> None:
    CAPTURE_MOUSEDOWN_RAISE(DIALOG_MAILSYSTEM_READ, key.m_fX, key.m_fY)

def OnMoveDlgAttach(self, iOldX, iOldY) -> None:
    rect = m_pDlgAttach.GetScreenRect()
    m_AttachDisable.SetPositionbyParent(rect.left, rect.top)

def OnPaintPostDlgAttach(self) -> None:
    if not m_pDlgAttach.IsEnabled():
        m_AttachDisable.Render()

def OnMoveBtnAttachAction(self, iOldX, iOldY) -> None:
    rect = m_pBtnAttachAction.GetScreenRect()
    iCenterX = rect.left + ((rect.right - rect.left) / 2)
    iCenterY = rect.top + ((rect.bottom - rect.top) / 2)

    m_feAttachAction.SetCenterPos(iCenterX, iCenterY)

def OnPaintBtnAttachAction(self) -> None:
    m_feAttachAction.Render()

def OnClickedBtnReply(self, pComponent) -> None:
    CDboEventGenerator.OpenSendMail(m_pIpbTargetName.GetText())

def OnClickedBtnReturn(self, pComponent) -> None:
    CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_RETURN)
    m_mailIDTemp = m_sMailProfile.mailID

def OnClickedBtnDelete(self, pComponent) -> None:
    CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_DELETE)
    m_mailIDTemp = m_sMailProfile.mailID

def OnClickedBtnAttachAction(self, pComponent) -> None:
    match m_sMailProfile.byMailType:
        case eMAIL_TYPE_BASIC:
            return
        case eMAIL_TYPE_ITEM:
            CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_RECEIVE_ITEM, CMailSystemMsg.GetItemName(m_sMailProfile, False))
        break
        case eMAIL_TYPE_ZENNY:
            CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_RECEIVE_ZENNY, Logic_FormatZeni(m_sMailProfile.dwZenny))
        break
        case eMAIL_TYPE_ITEM_ZENNY:
            CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_RECEIVE_ITEM_ZENNY, Logic_FormatZeni(m_sMailProfile.dwZenny), CMailSystemMsg.GetItemName(m_sMailProfile, False))
        break
        case eMAIL_TYPE_ITEM_ZENNY_REQ:
            CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_RECEIVE_ITEM_ZENNY_REQ, CMailSystemMsg.GetItemName(m_sMailProfile, False), Logic_FormatZeni(m_sMailProfile.dwZenny))
        break
        case eMAIL_TYPE_ZENNY_REQ:
            CMailSystemMsg.MsgBox(CMailSystemMsg.MAIL_MSG_BOX_RECEIVE_ZENNY_REQ, Logic_FormatZeni(m_sMailProfile.dwZenny))
        break
    m_mailIDTemp = m_sMailProfile.mailID

def OpenReadMail(self, mailID) -> None:
    pMailSystem = GetNtlSLGlobal().GetSobAvatar().GetMailSystem()

    if pMailSystem.GetMail(m_sMailProfile, mailID):
        UpdateReadMail()
        CDboEventGenerator.ReadingMail(m_sMailProfile.mailID, True)
    else:
        GetDialogManager().CloseDialog(DIALOG_MAILSYSTEM_READ)

def ClearReadMail(self) -> None:
    m_pIpbTargetName.Clear()
    m_pIpbMailContent.Clear()

    m_pStbAttachCategory.Clear()
    m_pStbAttachZenny.Clear()
    m_pStbDay.Clear()

    m_pPnlIconZennyReq.Show(False)
    m_pPnlIconZennySend.Show(False)

    m_AttachItemSlot.Clear()
    m_bAttachAccept = False
    m_sMailProfile = sMAIL_PROFILE()
    m_mailIDTemp = INVALID_MAILID

def UpdateReadMail(self) -> None:
    DisplayReadMailInit()
    match m_sMailProfile.byMailType:
        case eMAIL_TYPE_BASIC:
            DisplayReadMailBasic()
        break
        case eMAIL_TYPE_ITEM:
            DisplayReadMailBasic()
        DisplayReadMailItem()
        break
        case eMAIL_TYPE_ZENNY:
            DisplayReadMailBasic()
        DisplayReadMailZenny()
        break
        case eMAIL_TYPE_ITEM_ZENNY:
            DisplayReadMailBasic()
        DisplayReadMailItem()
        DisplayReadMailZenny()
        break
        case eMAIL_TYPE_ITEM_ZENNY_REQ:
            DisplayReadMailBasic()
        DisplayReadMailItem()
        DisplayReadMailZennyReq()
        break
        case eMAIL_TYPE_ZENNY_REQ:
            DisplayReadMailBasic()
        DisplayReadMailZennyReq()
        break

    CheckAttachEnable()
    CheckAttachActionEnable()
    CheckReplyEnable()
    CheckReturnEnable()
    CheckDeleteEnable()
    CheckAttachActionEffect()  # 꼭 마지막에 체크해야함.

def DisplayReadMailInit(self) -> None:
    m_pIpbTargetName.Clear()
    m_pIpbMailContent.Clear()
    m_pStbSendDate.Clear()
    m_pStbAttachCategory.Clear()
    m_pStbAttachCategory.SetTextColor(RGB(255, 219, 71))
    m_pStbAttachZenny.Clear()
    m_pStbAttachZenny.SetTextColor(RGB(125, 125, 125))

    m_AttachItemSlot.Clear()

    m_pStbAttachMessage.Show(False)
    m_pPnlIconZennySend.Show(False)
    m_pPnlIconZennyReq.Show(False)
    m_pBtnAttachAction.ClickEnable(False)
    m_pDlgAttach.Enable(False)
    m_pBtnReply.ClickEnable(False)
    m_pBtnReturn.ClickEnable(False)
    m_pBtnDelete.ClickEnable(False)

def DisplayReadMailBasic(self) -> None:
    m_pIpbTargetName.SetText(m_sMailProfile.wszFromName)
    if m_sMailProfile.bIsLock:
        m_pStbDay.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_EXPIRED_DAY_LOCK"))
    else:
        m_pStbDay.SetText( Logic_GetMailRemainTimeString( m_sMailProfile.endTime ) )

    uiYear = m_sMailProfile.tCreateTime.year
    uiMonth = m_sMailProfile.tCreateTime.month
    uiDay = m_sMailProfile.tCreateTime.day
    uiMinute = m_sMailProfile.tCreateTime.minute
    uiHour: "RwUInt32" = None

    #%u년 %u월 %u일 %s %u시 %u분
    if m_sMailProfile.tCreateTime.hour > 12:
        uiHour = m_sMailProfile.tCreateTime.hour - 12
        # 오후
        m_pStbSendDate.Format(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_SENDDATE"), uiYear, uiMonth, uiDay, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_NOTICE_GUIDE_TIME_PM" ), uiHour, uiMinute)
    else:
        uiHour = m_sMailProfile.tCreateTime.hour
        # 오전
        m_pStbSendDate.Format(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_SENDDATE"), uiYear, uiMonth, uiDay, GetDisplayStringManager().GetString( "DST_BUDOKAI_NEWS_NOTICE_GUIDE_TIME_AM" ), uiHour, uiMinute)

    SetReadMailContent(m_sMailProfile.wszText)
    SetReadMailLock(m_sMailProfile.bIsLock)

def DisplayReadMailItem(self) -> None:
    eSerialType = REGULAR_SLOT_ITEM_TABLE
    if m_sMailProfile.sItemProfile.bNeedToIdentify:
        eSerialType = REGULAR_SLOT_ITEM_NOT_IDENTIFICATION

    if eSerialType != m_AttachItemSlot.GetSerialType():
        m_AttachItemSlot.Clear()
        m_AttachItemSlot.SetSerialType(eSerialType)

    m_AttachItemSlot.SetIcon(m_sMailProfile.sItemProfile.tblidx, m_sMailProfile.sItemProfile.byStackcount)
    m_pStbAttachCategory.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_ZENNY"))
    m_pStbAttachZenny.SetText(L"0")

def DisplayReadMailZenny(self) -> None:
    m_pStbAttachCategory.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_ZENNY_SEND"))
    m_pStbAttachZenny.Format(L"%s", Logic_FormatZeni(m_sMailProfile.dwZenny))
    m_pPnlIconZennySend.Show(True)

def DisplayReadMailZennyReq(self) -> None:
    m_pStbAttachCategory.SetText(GetDisplayStringManager().GetString("DST_MAILSYSTEM_MAIL_ZENNY_REQ"))
    m_pStbAttachZenny.Format(L"%s", Logic_FormatZeni(m_sMailProfile.dwZenny))
    m_pPnlIconZennyReq.Show(True)

def CheckAttachEnable(self) -> None:
    m_uiAbilityType = GetNtlSLGlobal().GetSobAvatar().GetMailSystem().GetAbility()
    if m_sMailProfile.byMailType == eMAIL_TYPE_BASIC:
        return
    # by daneos: fix unable to take items when reload mail
    # if ((m_uiAbilityType & CNtlMailSystem::MAILSYSTEM_ABILITY_ATTACH_ACCEPT) == 0)
    # {
    # if (!m_sMailProfile.bIsAccept)
    # {
    # m_pStbAttachMessage->Show(true);
    # }
    # return;
    # }

    m_pDlgAttach.Enable(True)

def CheckAttachActionEnable(self) -> None:
    if m_sMailProfile.bIsAccept:
        return

    m_pStbAttachCategory.SetTextColor(RGB(255, 255, 255))
    m_pStbAttachZenny.SetTextColor(RGB(255, 255, 255))
    m_pBtnAttachAction.ClickEnable(True)

def CheckReplyEnable(self) -> None:
    if m_sMailProfile.bySenderType == eMAIL_SENDER_TYPE_SYSTEM:
        return
    if m_sMailProfile.bySenderType == eMAIL_SENDER_TYPE_GM:
        pass  # TODO(snake): port the rest of this

    m_pBtnReply.ClickEnable(True)

def CheckReturnEnable(self) -> None:
    if m_sMailProfile.bySenderType == eMAIL_SENDER_TYPE_RETURN:
        return
    if m_sMailProfile.bySenderType == eMAIL_SENDER_TYPE_REPLY:
        return
    if m_sMailProfile.byMailType == eMAIL_TYPE_BASIC:
        return
    if m_sMailProfile.bIsLock:
        return
    if m_sMailProfile.bIsAccept:
        return

    m_pBtnReturn.ClickEnable(True)

def CheckDeleteEnable(self) -> None:
    if m_sMailProfile.bIsLock:
        return

    if m_sMailProfile.byMailType != eMAIL_TYPE_BASIC and not m_sMailProfile.bIsAccept:
        return

    m_pBtnDelete.ClickEnable(True)

def ShowInfoWindow(self, bIsShow) -> None:
    if bIsShow and m_AttachItemSlot.GetSerial() != INVALID_SERIAL_ID:
        rect = m_pDlgAttachItem.GetScreenRect()

        if m_sMailProfile.sItemProfile.bNeedToIdentify:
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_UNIDENTIFIED_ITEM, rect.left, rect.top, m_sMailProfile.sItemProfile, DIALOG_MAILSYSTEM)
        else:
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_PROFILE_ITEM, rect.left, rect.top, m_sMailProfile.sItemProfile, DIALOG_MAILSYSTEM)
    else:
        GetInfoWndManager().ShowInfoWindow(False)

def SetReadMailLock(self, bIsLock) -> None:
    m_pDlgLock.GetSurface().clear()
    if bIsLock:
        m_pDlgLock.AddSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("MailSystemRead.srf", "srfLock"))
    else:
        m_pDlgLock.AddSurface(GetNtlGuiManager().GetSurfaceManager().GetSurface("MailSystemRead.srf", "srfUnLock"))

def SetReadMailContent(self, pwcMailContent) -> None:
    aMailContent = [None] * NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1]
    match m_sMailProfile.bySenderType:
        case eMAIL_SENDER_TYPE_REPLY:
            CMailSystemMsg.ModReplyMsg(aMailContent, NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1, m_sMailProfile)
        pwcMailContent = aMailContent
        break
        case eMAIL_SENDER_TYPE_RETURN:
            CMailSystemMsg.ModReturnMsg(aMailContent, NTL_MAX_LENGTH_OF_MAIL_MESSAGE + 1, m_sMailProfile)
        pwcMailContent = aMailContent
        break
    m_pIpbMailContent.SetText(pwcMailContent)

def CheckAttachActionEffect(self) -> None:
    RunableAttachActionEffect(m_pBtnAttachAction.IsClickEnable() and m_pDlgAttach.IsEnabled())

def RunableAttachActionEffect(self, bRunable) -> None:
    if bRunable:
        if not m_feAttachAction.IsWork():
            m_feAttachAction.StartProc(True)
    else:
        if m_feAttachAction.IsWork():
            m_feAttachAction.EndProc()

def Update(self, fElapsed) -> None:
    m_feAttachAction.Update(fElapsed)
