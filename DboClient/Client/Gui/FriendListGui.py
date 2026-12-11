# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/FriendListGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/FriendListGui.cpp` (1015 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from FriendListGui import *  # noqa: F403 (it is fine)

from DialogDefine import *  # noqa: F403 (it is fine)
from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)

from DBOGlobal import *  # noqa: F403 (it is fine)
from NtlResultCode import *  # noqa: F403 (it is fine)
from DBoEvent import *  # noqa: F403 (it is fine)
from DboEventGenerator import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSlGlobal import *  # noqa: F403 (it is fine)
from NtlSobAvatar import *  # noqa: F403 (it is fine)
from NtlSobManager import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)
from DboLogic import *  # noqa: F403 (it is fine)
from NtlPacketTU import *  # noqa: F403 (it is fine)
from DisplayStringManager import *  # noqa: F403 (it is fine)
from AlarmManager import *  # noqa: F403 (it is fine)
from InfoWndManager import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)



FRIEND_LIST_X = 21
FRIEND_LIST_Y = 97
FRIEND_LIST_MARGIN = 4
FRIEND_ITEM_WITH = 274
FRIEND_ITEM_HEIGHT = 19

FRIEND_ICON_X = 15
FRIEND_ICON_Y = 97
FRIEND_LEVEL_X = 139
FRIEND_LEVE_WIDTH = 30
FRIEND_LOC_X = 177
FRIEND_LOC_WIDTH = 62
FRIEND_CHANNEL_X = 246
FRIEND_CHANNEL_WIDTH = 48

FRIEND_ITEM_COLOR_ONLINE = RGB(255, 255, 255)
FRIEND_ITEM_COLOR_OFFLINE = RGB(180, 180, 180)
FRIEND_ITEM_COLOR_FOCUS = RGB(255, 219, 71)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    Init()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Init(self) -> "VOID":
    m_pSttDialogTitle = None
    m_pBtnClose = None
    m_pBtnTitleName = None
    m_pBtnTitleLevel = None
    m_pBtnTitleLoc = None
    m_pBtnTitleChannel = None
    m_pTabMode = None
    m_pBtnAdd = None
    m_pBtnParty = None
    m_pBtnMail = None
    m_pBtnWhisper = None
    m_pBtnBlock = None
    m_pBtnDelete = None
    m_pSbScroll = None
    m_eListMode = FRIEND_LIST
    m_uiCurrentCharID = INVALID_SERIAL_ID
    m_nButtonIndex = 0

def Create(self) -> "RwBool":
    if not CNtlPLGui.Create("", "gui\\FriendList.srf", "gui\\FriendList.frm"):
        return False

    CNtlPLGui.CreateComponents(CNtlPLGuiManager.GetInstance().GetGuiManager())

    m_pThis = (gui.CDialog*)GetComponent("dlgMain")
    m_pSttDialogTitle = (gui.CStaticBox*)GetComponent("sttDialogTitle")
    m_pBtnClose = (gui.CButton*)GetComponent("btnClose")
    m_pTabMode = (gui.CTabButton*)GetComponent("tabList")
    m_pBtnTitleName = (gui.CButton*)GetComponent("btnTitleName")
    m_pBtnTitleLevel = (gui.CButton*)GetComponent("btnTitleLevel")
    m_pBtnTitleLoc = (gui.CButton*)GetComponent("btnTitleLoc")
    m_pBtnTitleChannel = (gui.CButton*)GetComponent("btnTitleChannel")
    m_pBtnAdd = (gui.CButton*)GetComponent("btnAdd")
    m_pBtnParty = (gui.CButton*)GetComponent("btnParty")
    m_pBtnMail = (gui.CButton*)GetComponent("btnMail")
    m_pBtnWhisper = (gui.CButton*)GetComponent("btnWhisper")
    m_pBtnBlock = (gui.CButton*)GetComponent("btnBlock")
    m_pBtnDelete = (gui.CButton*)GetComponent("btnDelete")
    m_pSbScroll = (gui.CScrollBar*)GetComponent("scbScroll")
    m_pBtnHelp = (gui.CButton*)GetComponent("btnHelp")

    m_pBtnAdd.SetToolTip(GetDisplayStringManager().GetString("DST_FRIEND_ADD"))
    m_pBtnParty.SetToolTip(GetDisplayStringManager().GetString("DST_FRIEND_INVITE"))
    m_pBtnMail.SetToolTip(GetDisplayStringManager().GetString("DST_FRIEND_MAIL"))
    m_pBtnWhisper.SetToolTip(GetDisplayStringManager().GetString("DST_FRIEND_WHISPER"))
    m_pBtnBlock.SetToolTip(GetDisplayStringManager().GetString("DST_FRIEND_BLOCK"))
    m_pBtnDelete.SetToolTip(GetDisplayStringManager().GetString("DST_FRIEND_DELETE"))

    CreateInfoStaticBox()

    # 슬롯 설정
    m_slotMouseLeave = m_pThis.SigMouseLeave().Connect(self, CFriendListGui.OnMouseLeave)
    m_slotClose = m_pBtnClose.SigClicked().Connect(self, CFriendListGui.OnCloseBtnClicked)
    m_slotBtnTitleName = m_pBtnTitleName.SigClicked().Connect(self, CFriendListGui.OnTitleNameClicked)
    m_slotBtnTitleLevel = m_pBtnTitleLevel.SigClicked().Connect(self, CFriendListGui.OnTitleLevelClicked)
    m_slotBtnTitleLoc = m_pBtnTitleLoc.SigClicked().Connect(self, CFriendListGui.OnTitleLocClicked)
    m_slotBtnTitleChannel = m_pBtnTitleChannel.SigClicked().Connect(self, CFriendListGui.OnTitleChannelClicked)
    m_slotBtnAdd = m_pBtnAdd.SigClicked().Connect(self, CFriendListGui.OnAddBtnClicked)
    m_slotBtnParty = m_pBtnParty.SigClicked().Connect(self, CFriendListGui.OnPartyBtnClicked)
    m_slotBtnMail = m_pBtnMail.SigClicked().Connect(self, CFriendListGui.OnMailBtnClicked)
    m_slotBtnWhisper = m_pBtnWhisper.SigClicked().Connect(self, CFriendListGui.OnWhisperClicked)
    m_slotBtnBlock = m_pBtnBlock.SigClicked().Connect(self, CFriendListGui.OnBlockClicked)
    m_slotBtnDelete = m_pBtnDelete.SigClicked().Connect(self, CFriendListGui.OnDeleteClicked)
    m_slotScroll = m_pSbScroll.SigValueChanged().Connect(self, CFriendListGui.OnScrollChanged)
    m_slotScrollMove = m_pSbScroll.SigSliderMoved().Connect(self, CFriendListGui.OnScrollChanged)
    m_slotTabChange = m_pTabMode.SigSelectChanged().Connect(self, CFriendListGui.OnTabChanged)
    m_slotCaptureWheelMove = m_pThis.SigMouseWheel().Connect(self, CFriendListGui.OnCaptureWheelMove)
    m_slotClickedBtnHelp = m_pBtnHelp.SigClicked().Connect( self, CFriendListGui.OnClickedBtnHelp )
    m_slotCaptureMouseDown = GetNtlGuiManager().GetGuiManager().SigCaptureMouseDown().Connect(self, CFriendListGui.OnCaptureMouseDown)  # required to put friendlist above other UI's


    # 상점 이름 위치 설정
    m_pSttDialogTitle.SetPosition(DBOGUI_DIALOG_TITLE_X, DBOGUI_DIALOG_TITLE_Y)
    m_pSttDialogTitle.SetText(GetDisplayStringManager().GetString("DST_FRIEND_TAB_FRIEND"))

    # 탭 설정
    wstrTabFriend = GetDisplayStringManager().GetString("DST_FRIEND_TAB_FRIEND")
    wstrTabBlack = GetDisplayStringManager().GetString("DST_FRIEND_TAB_BLACKLIST")
    m_pTabMode.AddTab(wstrTabFriend)
    m_pTabMode.AddTab(wstrTabBlack)
    m_pTabMode.SelectTab(0)

    # 텍스트 설정
    m_pBtnTitleName.SetText(GetDisplayStringManager().GetString("DST_FRIEND_SUBJECT_NAME"))
    m_pBtnTitleLevel.SetText(GetDisplayStringManager().GetString("DST_FRIEND_SUBJECT_LEVEL"))
    m_pBtnTitleLoc.SetText(GetDisplayStringManager().GetString("DST_FRIEND_SUBJECT_LOC"))
    m_pBtnTitleChannel.SetText(GetDisplayStringManager().GetString("DST_FRIEND_SUBJECT_CHANNEL"))

    # 리스트 설정
    m_InfoList.Create(m_pThis, self, CFriendListGui.OnCreateItem, CFriendListGui.OnDestroyItem, CFriendListGui.OnClickedItem, FRIEND_LIST_X, FRIEND_LIST_Y, FRIEND_LIST_MARGIN, FRIEND_LIST_MAX_VISIBLE)

    for i in range(0, FRIEND_LIST_MAX_VISIBLE):
        rectIcon: "CRectangle" = None
        # 아이콘 생성
        rectIcon.left = FRIEND_ICON_X
        rectIcon.right = rectIcon.left + 19
        rectIcon.top = FRIEND_ICON_Y + i * (19 + FRIEND_LIST_MARGIN)
        rectIcon.bottom = rectIcon.top + 19

        m_pPnlIcon[i] = NTL_NEW gui.CPanel(rectIcon, m_pThis, GetNtlGuiManager().GetSurfaceManager())

    LinkMsg(g_EventFriendInfoNotify)
    LinkMsg(g_EventMsgBoxResult)
    LinkMsg(g_EventIconPopupResult)

    Show(False)
    m_InfoList.Show(False)

    return True

def Destroy(self) -> "VOID":
    m_InfoList.Destroy()

    UnLinkMsg(g_EventFriendInfoNotify)
    UnLinkMsg(g_EventMsgBoxResult)
    UnLinkMsg(g_EventIconPopupResult)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()

def SwitchDialog(self, bOpen) -> "RwInt32":
    Show(bOpen)
    m_InfoList.Show(bOpen)

    return True

def HandleEvents(self, pMsg) -> "VOID":
    if pMsg.Id == g_EventFriendInfoNotify:
        pData = pMsg.pData
        match pData.nNotifyMsg:
            case TU_FRIEND_ADD_RES:
                OnFriendAddRes(pData.targetID)
            break
            case TU_FRIEND_DEL_RES:
                OnFriendDelRes(pData.targetID)
            break
            case TU_FRIEND_MOVE_RES:
                OnFriendMoveRes(pData.targetID)
            break
            case TU_FRIEND_LIST_INFO:
                OnFriendListInfo()
            break
            case TU_FRIEND_INFO:
                OnFriendInfo(pData.targetID)
            break
            case TU_FRIEND_INFO_CHANGE:
                OnFriendInfoChange(pData.targetID)
            break
            case TU_FRIEND_BLACK_ADD_RES:
                OnBlackListAddRes(pData.targetID)
            break
            case TU_FRIEND_BLACK_DEL_RES:
                OnBlackListDelRes(pData.targetID)
            break
            case SLFE_FRIEND_LOGIN:
                OnFriendLogin(pData.targetID)
            break
    elif pMsg.Id == g_EventMsgBoxResult:  # 친구 삭제에서 확인 버튼 클릭시
        pMsgBoxResult = SDboEventMsgBoxResult( pMsg.pData )
        if pMsgBoxResult.eResult == MBR_OK:
            if pMsgBoxResult.strID == "DST_FRIEND_MSG_FRIEND_ADD":
                if IsEnableAdd(pMsgBoxResult.pData.pwcText, FRIEND_LIST):
                    len = wcslen(pMsgBoxResult.pData.pwcText)

                    if len > NTL_MAX_SIZE_CHAR_NAME:
                        GetAlarmManager().AlarmMessage("DST_FRIEND_TOO_OVER_NAME")
                    elif len < NTL_MIN_SIZE_CHAR_NAME:
                        GetAlarmManager().AlarmMessage("CHARACTER_TOO_SHORT_NAME")
                    else:
                        GetDboGlobal().GetChatPacketGenerator().SendFriend_Add_Req(pMsgBoxResult.pData.pwcText)
            elif pMsgBoxResult.strID == "DST_FRIEND_MSG_BLACK_ADD":
                if IsEnableAdd(pMsgBoxResult.pData.pwcText, FRIEND_LIST):
                    len = wcslen(pMsgBoxResult.pData.pwcText)

                    if len > NTL_MAX_SIZE_CHAR_NAME:
                        GetAlarmManager().AlarmMessage("DST_FRIEND_TOO_OVER_NAME")
                    elif len < NTL_MIN_SIZE_CHAR_NAME:
                        GetAlarmManager().AlarmMessage("CHARACTER_TOO_SHORT_NAME")
                    else:
                        GetDboGlobal().GetChatPacketGenerator().SendFriend_Black_Add_Req(pMsgBoxResult.pData.pwcText)
            elif pMsgBoxResult.strID == "DST_FRIEND_MSG_FRIEND_DEL":
                GetDboGlobal().GetChatPacketGenerator().SendFriend_Del_Req(m_uiCurrentCharID, GetNtlSLGlobal().GetSobAvatar().GetFriendList().GetMemberbyKey(m_uiCurrentCharID).wszMemberName)
            elif pMsgBoxResult.strID == "DST_FRIEND_MSG_BLACk_DEL":
                GetDboGlobal().GetChatPacketGenerator().SendFriend_Black_Del_Req(m_uiCurrentCharID, GetNtlSLGlobal().GetSobAvatar().GetBlackList().GetMemberbyKey(m_uiCurrentCharID).wszMemberName)
    elif pMsg.Id == g_EventIconPopupResult:  # 타겟의 메뉴창에서 친구추가 버튼을 클릭했을때
        pData = pMsg.pData
        if pData.nWorkId == PMW_FRIEND_ADD:
            pSob = GetNtlSobManager().GetSobObject(pData.uiSerial)
            if pSob == None:
                return

            wstrCharName = Logic_GetName(pSob)
            if IsEnableAdd(wstrCharName.c_str(), FRIEND_LIST):
                GetDboGlobal().GetChatPacketGenerator().SendFriend_Add_Req(wstrCharName.c_str())
        elif pData.nWorkId == PMW_USER_BLOCK:
            pSob = GetNtlSobManager().GetSobObject(pData.uiSerial)
            if pSob == None:
                return

            wchName = Logic_GetName(pSob)

            if GetNtlSLGlobal().GetSobAvatar().GetBlackList().GetMemberbyName(wchName) == False and GetNtlSLGlobal().GetSobAvatar().GetFriendList().GetMemberbyName(wchName) == False:
                GetDboGlobal().GetChatPacketGenerator().SendFriend_Black_Add_Req(wchName)
        elif pData.nWorkId == PMW_SEND_WHISPER:
            pSob = GetNtlSobManager().GetSobObject(pData.uiSerial)
            if pSob == None:
                return

            wchCharName = Logic_GetName(pSob)

            buf = [ 0, ]
            swprintf_s(buf, L"/w %s", wchCharName)
            CDboEventGenerator.SetTextToInputChat(buf)

def OnCloseBtnClicked(self, pComponent) -> "VOID":
    if not Logic_CanMouseInput_in_Tutorial( ETL_MOUSE_INPUT_TYPE_FRIEND_WND_CLOSE_BTN ):
        return

    GetDialogManager().CloseDialog(DIALOG_FRIEND_LIST)

def OnAddBtnClicked(self, pComponent) -> "VOID":
    if m_eListMode == FRIEND_LIST:
        GetAlarmManager().AlarmMessage( "DST_FRIEND_MSG_FRIEND_ADD" )
    elif m_eListMode == BLACK_LIST:
        GetAlarmManager().AlarmMessage( "DST_FRIEND_MSG_BLACK_ADD" )

def OnFriendAddRes(self, uiTargetID) -> "VOID":
    if m_eListMode != FRIEND_LIST:
        return

    pFriendList = GetNtlSLGlobal().GetSobAvatar().GetFriendList()
    pMember = sFriendMember( pFriendList.GetMemberbyKey(uiTargetID) )
    if not pMember:
        return

    m_InfoList.AddItem(pMember.wszMemberName, pMember)
    UpdateInfo(pMember.charID)

def OnBlackListAddRes(self, uiTargetID) -> "VOID":
    if m_eListMode != BLACK_LIST:
        return

    pBlackList = GetNtlSLGlobal().GetSobAvatar().GetBlackList()
    pMember = sBlackListMember( pBlackList.GetMemberbyKey(uiTargetID) )
    if not pMember:
        return

    m_InfoList.AddItem(pMember.wszMemberName, pMember)
    UpdateInfo(pMember.charID)

# 파티 초대 버튼을 클릭했을때
def OnPartyBtnClicked(self, pComponent) -> "VOID":
    if m_uiCurrentCharID == INVALID_SERIAL_ID:
        GetAlarmManager().AlarmMessage( "DST_FRIEND_INVALID_USER" )
        return

    pFriendList = GetNtlSLGlobal().GetSobAvatar().GetFriendList()
    pMember = sFriendMember( pFriendList.GetMemberbyKey(m_uiCurrentCharID) )
    if not pMember:
        return

    GetDboGlobal().GetGamePacketGenerator().SendPartyInvite_CharID(m_uiCurrentCharID)

def OnWhisperClicked(self, pComponent) -> "VOID":
    if m_uiCurrentCharID == INVALID_SERIAL_ID:
        GetAlarmManager().AlarmMessage( "DST_FRIEND_INVALID_USER" )
        return

    pFriendList = GetNtlSLGlobal().GetSobAvatar().GetFriendList()
    pMember = sFriendMember( pFriendList.GetMemberbyKey(m_uiCurrentCharID) )
    if not pMember:
        return

    buf = [0,]
    swprintf_s(buf, L"/w %s", pMember.wszMemberName)
    CDboEventGenerator.SetTextToInputChat(buf)

def OnMailBtnClicked(self, pComponent) -> "VOID":
    if m_uiCurrentCharID == INVALID_SERIAL_ID:
        GetAlarmManager().AlarmMessage( "DST_FRIEND_INVALID_USER" )
        return

    pFriendList = GetNtlSLGlobal().GetSobAvatar().GetFriendList()
    pMember = sFriendMember( pFriendList.GetMemberbyKey(m_uiCurrentCharID) )
    if not pMember:
        return

    # 메일 전송 이벤트
    CDboEventGenerator.OpenSendMail(pMember.wszMemberName)

# 친구리스트에 있는 친구를 블랙리스트로 이동을 요청한다.
def OnBlockClicked(self, pComponent) -> "VOID":
    if m_uiCurrentCharID == INVALID_SERIAL_ID:
        GetAlarmManager().AlarmMessage( "DST_FRIEND_INVALID_USER" )
        return

    GetDboGlobal().GetChatPacketGenerator().SendFriend_Move_Req(m_uiCurrentCharID, GetNtlSLGlobal().GetSobAvatar().GetFriendList().GetMemberbyKey(m_uiCurrentCharID).wszMemberName)

def OnFriendMoveRes(self, uiTargetID) -> "VOID":
    if uiTargetID == GetDboGlobal().GetCommunityTarget():
        # UI 제거
        CNtlSLEventGenerator.CommuTargetRelease(uiTargetID)

        Logic_SobTarget(INVALID_HOBJECT, INVALID_BYTE)

    RefreshList()

#/ 친구/블랙리스트 삭제 요청
def OnDeleteClicked(self, pComponent) -> "VOID":
    if m_uiCurrentCharID == INVALID_SERIAL_ID:
        GetAlarmManager().AlarmMessage( "DST_FRIEND_INVALID_USER" )
        return

    # 확인 UI 출력
    if m_eListMode == FRIEND_LIST:
        GetAlarmManager().FormattedAlarmMessage( "DST_FRIEND_MSG_FRIEND_DEL", False, 0.0, None, GetNtlSLGlobal().GetSobAvatar().GetFriendList().GetMemberbyKey(m_uiCurrentCharID).wszMemberName )
    elif m_eListMode == BLACK_LIST:
        GetAlarmManager().FormattedAlarmMessage( "DST_FRIEND_MSG_BLACk_DEL", False, 0.0, None, GetNtlSLGlobal().GetSobAvatar().GetBlackList().GetMemberbyKey(m_uiCurrentCharID).wszMemberName )

def OnFriendDelRes(self, uiTargetID) -> "VOID":
    if m_eListMode != FRIEND_LIST:
        return

    if uiTargetID == GetDboGlobal().GetCommunityTarget():
        # UI 제거
        CNtlSLEventGenerator.CommuTargetRelease(uiTargetID)

        Logic_SobTarget(INVALID_HOBJECT, INVALID_BYTE)

    RefreshList()

def OnBlackListDelRes(self, uiTargetID) -> "VOID":
    if m_eListMode != BLACK_LIST:
        return

    RefreshList()

# Receive friend list information when first connecting.
def OnFriendListInfo(self) -> "VOID":
    # UI를 갱신한다.
    OnTabChanged(m_eListMode, None)

# 친구리스트에 있는 친구중에 새로 접속한 친구가 있을때 날라온다.
def OnFriendInfo(self, uiTargetID) -> "VOID":
    if m_eListMode != FRIEND_LIST:
        return

    UpdateInfo(uiTargetID)

# 접속중인 친구의 정보가 변경되었을때 날라온다.
def OnFriendInfoChange(self, uiTargetID) -> "VOID":
    if m_eListMode != FRIEND_LIST:
        return

    UpdateInfo(uiTargetID)

# 처음 친구가 로그인했을때 알림 아이콘을 표시한다.
def OnFriendLogin(self, uiTargetID) -> "VOID":
    # 메인 알림UI에 친구의 접속을 알린다.
    pFriendList = GetNtlSLGlobal().GetSobAvatar().GetFriendList()
    pMember = sFriendMember( pFriendList.GetMemberbyKey(uiTargetID) )
    if not pMember:
        return

    GetAlarmManager().FormattedAlarmMessage("DST_FRIEND_MSG_LOGIN", False, None, pMember.wszMemberName)

    awcBuffer = [None] * 128  # was WCHAR[128]
    swprintf_s( awcBuffer, 128, GetDisplayStringManager().GetString( "DST_SIDEICON_HINT_FRIEND_TEXT") , pMember.wszMemberName )

    CNtlSLEventGenerator.PopoNotify( GetDisplayStringManager().GetString( "DST_SIDEICON_HINT_FRIEND_TITLE" ), awcBuffer, True, 5.0 )


#////////////////////////////////////////////////////////////////////////
def OnScrollChanged(self, nNewOffset) -> "VOID":
    m_InfoList.SetValue(nNewOffset)
    UpdateInfo(None)

def CreateInfoStaticBox(self) -> "VOID":
    CRectangle rectLevel, rectLoc, rectChannel, rectJob, rectBackSpace, rectIcon
    for i in range(0, FRIEND_LIST_MAX_VISIBLE):
        # 버튼 배경 생성
        rectBackSpace.left = FRIEND_LIST_X
        rectBackSpace.right = rectBackSpace.left + FRIEND_ITEM_WITH
        rectBackSpace.top = FRIEND_LIST_Y + i * (FRIEND_ITEM_HEIGHT + FRIEND_LIST_MARGIN)
        rectBackSpace.bottom = rectBackSpace.top + FRIEND_ITEM_HEIGHT

        m_pPnlBackSpace[i] = NTL_NEW gui.CPanel(rectBackSpace, m_pThis, GetNtlGuiManager().GetSurfaceManager(), GetNtlGuiManager().GetSurfaceManager().GetSurface("FriendList.srf", "srfBackSpace"))

        #// 아이콘 생성
        #rectIcon.left = FRIEND_ICON_X;
        #rectIcon.right = rectIcon.left + 19;
        #rectIcon.top = FRIEND_ICON_Y + i * (19 + FRIEND_LIST_MARGIN);
        #rectIcon.bottom = rectIcon.top + 19;

        #m_pPnlIcon[i] = NTL_NEW gui::CPanel(rectIcon, m_pThis, GetNtlGuiManager()->GetSurfaceManager());

        # Info 버튼및 객체 생성
        rectLevel.left = FRIEND_LEVEL_X
        rectLevel.right = FRIEND_LEVEL_X + FRIEND_LEVE_WIDTH
        rectLoc.left = FRIEND_LOC_X
        rectLoc.right = FRIEND_LOC_X + FRIEND_LOC_WIDTH
        rectChannel.left = FRIEND_CHANNEL_X
        rectChannel.right = FRIEND_CHANNEL_X + FRIEND_CHANNEL_WIDTH

        rectLevel.top = rectLoc.top = rectChannel.top = FRIEND_LIST_Y + i * (FRIEND_ITEM_HEIGHT + FRIEND_LIST_MARGIN)
        rectLevel.bottom = rectLoc.bottom = rectChannel.bottom = rectLevel.top + FRIEND_ITEM_HEIGHT

        m_pSttLevel[i] = NTL_NEW gui.CStaticBox(rectLevel, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
        m_pSttLoc[i] = NTL_NEW gui.CStaticBox(rectLoc, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)
        m_pSttChannel[i] = NTL_NEW gui.CStaticBox(rectChannel, m_pThis, GetNtlGuiManager().GetSurfaceManager(), COMP_TEXT_CENTER)

        m_pSttLevel[i].CreateFontStd(DETAIL_FONT, 90, None)
        m_pSttLoc[i].CreateFontStd(DETAIL_FONT, 90, None)
        m_pSttChannel[i].CreateFontStd(DETAIL_FONT, 90, None)

        m_pSttLevel[i].Clear()
        m_pSttLoc[i].Clear()
        m_pSttChannel[i].Clear()

def OnCreateItem(self) -> "gui.CButton":
    pButton = NTL_NEW gui.CButton(CRectangle(0, 0, FRIEND_ITEM_WITH, FRIEND_ITEM_HEIGHT), L"", None, GetNtlGuiManager().GetSurfaceManager())

    pButton.AddSurfaceDown(GetNtlGuiManager().GetSurfaceManager().GetSurface("FriendList.srf", "srfListFoc"))

    pButton.SetTextStyle(0)
    pButton.SetTextCoord(20, 4)
    pButton.SetTextDownCoordDiff(0, 0)
    pButton.SetToggleMode(True)
    pButton.SetTextFont(DETAIL_FONT, 90, None)

    pButton.ApplyText()

    m_slotMouseMove[m_nButtonIndex] = pButton.SigMouseMove().Connect(self, CFriendListGui.OnMouseMove)
    m_slotBtnMouseLeave[m_nButtonIndex] = pButton.SigMouseLeave().Connect(self, CFriendListGui.OnMouseLeave)
    m_slotListWheelMove[m_nButtonIndex] = pButton.SigMouseWheel().Connect(self, CFriendListGui.OnCaptureWheelMove)
    m_slotToggled[m_nButtonIndex] = pButton.SigToggled().Connect(self, CFriendListGui.OnToggled)
    m_nButtonIndex += 1

    return pButton

def OnDestroyItem(self, pButton) -> None:
    NTL_DELETE(pButton)

def OnClickedItem(self, iIndex) -> None:
    CButtonList<CFriendListGui, sCommunityMember*>.SItem sItem = m_InfoList.GetItem(iIndex)
    pMember = sFriendMember( sItem.TData )

    if m_eListMode == FRIEND_LIST:
        if pMember.bOnline:  # 온라인이면
            m_pBtnParty.Show(True)
            m_pBtnWhisper.Show(True)
        else:  # 오프라인이면
            m_pBtnParty.Show(False)
            m_pBtnWhisper.Show(False)

        # 커뮤니티 타겟팅을 설정한다.
        OnTargeting(pMember)

    m_uiCurrentCharID = pMember.charID


#/ function that is called when the button in the button list changes toggle state
#/ Make sure that all toggles are deselected. If there is no toggled button, the current selection is INVALID.
def OnToggled(self, pComponent, bToggled) -> "VOID":
    if m_InfoList.GetSelect() == -1:
        m_uiCurrentCharID = INVALID_SERIAL_ID

def OnTargeting(self, pMember) -> "VOID":
    if pMember.uiSerialID == INVALID_SERIAL_ID:
        return

    if pMember.bOnline:  # check if online
        hTargetSerialId = INVALID_SERIAL_ID

        if pMember.byChannel == Logic_GetCurrentChannel():
            hTargetSerialId = pMember.uiSerialID

        Logic_SobTarget(hTargetSerialId, INVALID_BYTE)

        hTargetSerialId = GetDboGlobal().GetCommunityTarget()

        if pMember.uiSerialID != hTargetSerialId:
            if hTargetSerialId != INVALID_SERIAL_ID:
                CNtlSLEventGenerator.CommuTargetRelease(hTargetSerialId)

            if GetDialogManager().GetDialog(DIALOG_TARGER_UI).IsShow() == False:
                CNtlSLEventGenerator.CommuTargetSelect(pMember.charID, pMember.uiSerialID, pMember.wszMemberName, COMMU_TARGET_FRIEND)

    else:  # else offline
        # If your community is targeted -> Turn off community target UI
        if GetDboGlobal().GetCommunityTarget() != INVALID_SERIAL_ID:
            # UI 제거
            CNtlSLEventGenerator.CommuTargetRelease(pMember.uiSerialID)
            Logic_SobTarget(INVALID_HOBJECT, INVALID_BYTE)
        # No community targeting -> No change (UI not available)

def OnTabChanged(self, nIndex, nOldIndex) -> "VOID":
    m_InfoList.ClearItem()
    for i in range(0, FRIEND_LIST_MAX_VISIBLE):
        m_pSttLevel[i].Clear()
        m_pSttLoc[i].Clear()
        m_pSttChannel[i].Clear()
        m_pPnlIcon[i].ClearSurface()

    match nIndex:
        case FRIEND_LIST:
            # 컨트롤 활성화
            m_pBtnParty.Show(True)
            m_pBtnMail.Show(True)
            m_pBtnWhisper.Show(True)
            m_pBtnBlock.Show(True)

            pFriendList = GetNtlSLGlobal().GetSobAvatar().GetFriendList()
            for it in range(pFriendList.Begin(), pFriendList.End()):
                pMember = sFriendMember( *it )
                m_InfoList.AddItem(pMember.wszMemberName, pMember)
        break
        case BLACK_LIST:
            # 컨트롤 비활성화
            m_pBtnParty.Show(False)
            m_pBtnMail.Show(False)
            m_pBtnWhisper.Show(False)
            m_pBtnBlock.Show(False)

            pBlackList = GetNtlSLGlobal().GetSobAvatar().GetBlackList()
            for it in range(pBlackList.Begin(), pBlackList.End()):
                pMember = sBlackListMember( *it )
                m_InfoList.AddItem(pMember.wszMemberName, pMember)
        break

    m_eListMode = nIndex
    m_uiCurrentCharID = INVALID_SERIAL_ID

    UpdateInfo(None)


def RefreshList(self) -> "VOID":
    nCurValue = m_InfoList.GetValue()
    OnTabChanged(m_eListMode, m_eListMode)
    m_InfoList.SetValue(nCurValue)
    UpdateInfo(None)

# NULL이면 현재 화면에 보이는 리스트상의 모든 내용을 업데이트한다.
def UpdateInfo(self, uiCharID) -> "VOID":
    nCurValue = m_InfoList.GetValue()
    for i in range(nCurValue, nCurValue + FRIEND_LIST_MAX_VISIBLE):
        if i >= m_InfoList.GetSize():
            break

        CButtonList<CFriendListGui, sCommunityMember*>.SItem sItem = m_InfoList.GetItem(i)

        if m_eListMode == FRIEND_LIST:
            pMember = sFriendMember( sItem.TData )

            if uiCharID == None or pMember.charID == uiCharID:
                if pMember.bOnline:  # 온라인
                    # 정보및 버튼
                    m_pSttLevel[i - nCurValue].SetText(pMember.byLevel)
                    m_pSttChannel[i - nCurValue].SetText(pMember.byChannel)
                    m_pSttChannel[i - nCurValue].SetTextColor(FRIEND_ITEM_COLOR_ONLINE, True)
                    strAreaName: "str" = None
                    Logic_GetAreaNameFromTblIDX(pMember.mapTblIdx, strAreaName)
                    m_pSttLoc[i - nCurValue].SetText(strAreaName.c_str())

                    pButton = m_InfoList.GetButton(i - nCurValue)
                    if pButton:
                        pButton.SetText(pMember.wszMemberName)
                        pButton.SetTextUpColor(FRIEND_ITEM_COLOR_ONLINE)
                        pButton.SetTextFocusColor(FRIEND_ITEM_COLOR_ONLINE)
                        pButton.SetTextDownColor(FRIEND_ITEM_COLOR_FOCUS)
                        pButton.ApplyText()

                    if m_uiCurrentCharID == pMember.charID:
                        m_pBtnParty.Show(True)
                        m_pBtnWhisper.Show(True)

                    # 직업 아이콘 표시
                    m_pPnlIcon[i - nCurValue].AddSurface(Logic_GetPCClassIconSurface(pMember.byClass, False))

                else:  # 오프라인
                    m_pSttLevel[i - nCurValue].Clear()
                    m_pSttLoc[i - nCurValue].Clear()
                    m_pSttChannel[i - nCurValue].SetText(GetDisplayStringManager().GetString("DST_FRIEND_OFFLINE"))
                    m_pSttChannel[i - nCurValue].SetTextColor(FRIEND_ITEM_COLOR_OFFLINE, True)

                    pButton = m_InfoList.GetButton(i - nCurValue)
                    if pButton:
                        pButton.SetTextUpColor(FRIEND_ITEM_COLOR_OFFLINE)
                        pButton.SetTextFocusColor(FRIEND_ITEM_COLOR_OFFLINE)
                        pButton.SetTextDownColor(FRIEND_ITEM_COLOR_FOCUS)
                        pButton.ApplyText()

                    if m_uiCurrentCharID == pMember.charID:
                        m_pBtnParty.Show(False)
                        m_pBtnWhisper.Show(False)

                    m_pPnlIcon[i - nCurValue].ClearSurface()

                # 한명에 대한 갱신이면 갱신이 끝난후 더돌지않고 끝낸다.
                if pMember.charID == uiCharID:
                    break
        elif m_eListMode == BLACK_LIST:
            pButton = m_InfoList.GetButton(i - nCurValue)
            if pButton:
                pButton.SetText(sItem.strText)
                pButton.SetTextUpColor(FRIEND_ITEM_COLOR_OFFLINE)
                pButton.SetTextFocusColor(FRIEND_ITEM_COLOR_OFFLINE)
                pButton.SetTextDownColor(FRIEND_ITEM_COLOR_FOCUS)
                pButton.ApplyText()

            m_pSttLevel[i - nCurValue].Clear()
            m_pSttLoc[i - nCurValue].Clear()
            m_pSttChannel[i - nCurValue].Clear()
            m_pPnlIcon[i - nCurValue].ClearSurface()

    # 스크롤바 업데이트
    nMax = m_InfoList.GetSize() - FRIEND_LIST_MAX_VISIBLE
    m_pSbScroll.SetRange(0, max(0, nMax))
    m_pSbScroll.SetValue(nCurValue)

def IsEnableAdd(self, pwszName, eMode) -> "RwBool":
    if not pwszName:
        return False

    match eMode:
        case FRIEND_LIST:
            if GetNtlSLGlobal().GetSobAvatar().GetBlackList().GetMemberbyName(pwszName):
                GetAlarmManager().AlarmMessage( "DST_FRIEND_ERR_EXIST_BLACK" )
                return False
        break
        case BLACK_LIST:
            if GetNtlSLGlobal().GetSobAvatar().GetFriendList().GetMemberbyName(pwszName):
                GetAlarmManager().AlarmMessage( "DST_FRIEND_ERR_EXIST_FRIEND" )
                return False
        break

    return True

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    # Displays the tooltip when the mouse hovers over the button.

    nX = CMouse.GetX()
    nY = CMouse.GetY()

    nCurValue = m_InfoList.GetValue()
    rect: "CRectangle" = None
    for i in range(nCurValue, nCurValue + FRIEND_LIST_MAX_VISIBLE):
        if i >= m_InfoList.GetSize():
            break

        if m_eListMode != FRIEND_LIST:
            break

        CButtonList<CFriendListGui, sCommunityMember*>.SItem sItem = m_InfoList.GetItem(i)
        pMember = sFriendMember( sItem.TData )

        # 오프라인은 표시하지 않는다.
        if not pMember.bOnline:
            continue

        pButton = m_InfoList.GetButton(i - nCurValue)
        if not pButton:
            continue

        rect = pButton.GetScreenRect()
        if rect.PtInRect(nX, nY):
            GetInfoWndManager().ShowInfoWindow(True, CInfoWndManager.INFOWND_FRIEND_LIST, rect.left, rect.top, pMember, DIALOG_FRIEND_LIST)
            return

    if GetInfoWndManager().GetRequestGui() == DIALOG_FRIEND_LIST:
        GetInfoWndManager().ShowInfoWindow(False)

def OnMouseLeave(self, pComponent) -> "VOID":
    if GetInfoWndManager().GetRequestGui() == DIALOG_FRIEND_LIST:
        GetInfoWndManager().ShowInfoWindow(False)

def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> "VOID":
    if not IsShow():
        return

    nDelta = m_pSbScroll.GetValue() - sDelta / GUI_MOUSE_WHEEL_DELTA
    nDelta = max(0, min(nDelta, m_pSbScroll.GetMaxValue()))

    m_pSbScroll.SetValue(nDelta)

def OnClickedBtnHelp(self, pComponent) -> "VOID":
    CDboEventGenerator.OpenHelpContent( DIALOG_FRIEND_LIST )

def OnCaptureMouseDown(self, key) -> None:
    CAPTURE_MOUSEDOWN_RAISE(DIALOG_FRIEND_LIST, key.m_fX, key.m_fY)

def OnTitleNameClicked(self, pComponent) -> "VOID":
    bAscentName = False
    bAscentName = not bAscentName

    pFriendList = GetNtlSLGlobal().GetSobAvatar().GetFriendList()
    pFriendList.Sort(COMMUNITY_DATA_NAME, bAscentName)
    RefreshList()

def OnTitleLevelClicked(self, pComponent) -> "VOID":
    bAscentLevel = False
    bAscentLevel = not bAscentLevel

    pFriendList = GetNtlSLGlobal().GetSobAvatar().GetFriendList()
    pFriendList.Sort(COMMUNITY_DATA_LEVEL, bAscentLevel)
    RefreshList()

def OnTitleLocClicked(self, pComponent) -> "VOID":
    bAscentLoc = False
    bAscentLoc = not bAscentLoc

    pFriendList = GetNtlSLGlobal().GetSobAvatar().GetFriendList()
    pFriendList.Sort(COMMUNITY_DATA_LOC, bAscentLoc)
    RefreshList()


def OnTitleChannelClicked(self, pComponent) -> "VOID":
    bAscentChannel = False
    bAscentChannel = not bAscentChannel

    pFriendList = GetNtlSLGlobal().GetSobAvatar().GetFriendList()
    pFriendList.Sort(COMMUNITY_DATA_CHANNEL, bAscentChannel)
    RefreshList()
