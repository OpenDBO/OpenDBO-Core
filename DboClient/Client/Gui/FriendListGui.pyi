# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/FriendListGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/FriendListGui.h` (144 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from ButtonList import *  # noqa: F403 (it is fine)
from NtlSLFriendList import *  # noqa: F403 (it is fine)
from NtlSLBlackList import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)

FRIEND_LIST_MAX_VISIBLE = 13

#
# \ingroup Client
# \brief 친구 리스트/블랙 리스트 UI를 구현하는 클래스
# \date 2007-12-07
# \author agebreak
class CFriendListGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class EFriendListMode(IntEnum):  #/< UI 리스트 모드
        FRIEND_LIST = auto()
        BLACK_LIST = auto()

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, pName): ...
    def __del__(self): ...

    def Init(self) -> "VOID": ...
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    # Event
    def HandleEvents(self, pMsg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    # CallBack
    def OnCloseBtnClicked(self, pComponent) -> "VOID": ...
    def OnTitleNameClicked(self, pComponent) -> "VOID": ...
    def OnTitleLevelClicked(self, pComponent) -> "VOID": ...
    def OnTitleLocClicked(self, pComponent) -> "VOID": ...
    def OnTitleChannelClicked(self, pComponent) -> "VOID": ...
    def OnAddBtnClicked(self, pComponent) -> "VOID": ...
    def OnPartyBtnClicked(self, pComponent) -> "VOID": ...
    def OnMailBtnClicked(self, pComponent) -> "VOID": ...
    def OnWhisperClicked(self, pComponent) -> "VOID": ...
    def OnBlockClicked(self, pComponent) -> "VOID": ...
    def OnDeleteClicked(self, pComponent) -> "VOID": ...
    def OnScrollChanged(self, nNewOffset) -> "VOID": ...
    def OnTabChanged(self, nIndex, nOldIndex) -> "VOID": ...
    def OnPaint(self) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...
    def OnToggled(self, pComponent, bToggled) -> "VOID": ...
    def OnCaptureWheelMove(self, nFlag, sDelta, pos) -> "VOID": ...
    def OnClickedBtnHelp(self, pComponent) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> None: ...

    def OnCreateItem(self) -> "gui.CButton": ...
    def OnDestroyItem(self, pButton) -> None: ...
    def OnClickedItem(self, iIndex) -> None: ...

    # 수신 패킷 처리 함수
    def OnFriendAddRes(self, uiTargetID) -> "VOID": ...
    def OnFriendDelRes(self, uiTargetID) -> "VOID": ...
    def OnFriendMoveRes(self, uiTargetID) -> "VOID": ...
    def OnFriendListInfo(self) -> "VOID": ...
    def OnBlackListAddRes(self, uiTargetID) -> "VOID": ...
    def OnBlackListDelRes(self, uiTargetID) -> "VOID": ...
    def OnFriendInfo(self, uiTargetID) -> "VOID": ...
    def OnFriendInfoChange(self, uiTargetID) -> "VOID": ...
    def OnFriendLogin(self, uiTargetID) -> "VOID": ...

    def CreateInfoStaticBox(self) -> "VOID": ...  #/< 정보를 표시하기위한 스태틱박스들을 생성한다.
    def RefreshList(self) -> "VOID": ...  #/< 현재 보이는 정보들을 갱신한다.
    def UpdateInfo(self, uiCharID=None) -> "VOID": ...  #/< 정보를 업데이트한다.
    def IsEnableAdd(self, pwszName, eMode) -> "RwBool": ...  #/< 친구 or 블랙리스트에 추가가 가능한지 확인한다.
    def OnTargeting(self, pMember) -> "VOID": ...  #/< 커뮤니티 타겟팅을 설정한다.

    # protected:  (we are all consenting adults here)
    # 컨트롤
    self.m_pSttDialogTitle: "gui.CStaticBox" = None
    self.m_pTabMode: "gui.CTabButton" = None
    self.m_pBtnClose: "gui.CButton" = None
    self.m_pBtnTitleName: "gui.CButton" = None
    self.m_pBtnTitleLevel: "gui.CButton" = None
    self.m_pBtnTitleLoc: "gui.CButton" = None
    self.m_pBtnTitleChannel: "gui.CButton" = None
    self.m_pBtnAdd: "gui.CButton" = None
    self.m_pBtnParty: "gui.CButton" = None
    self.m_pBtnMail: "gui.CButton" = None
    self.m_pBtnWhisper: "gui.CButton" = None
    self.m_pBtnBlock: "gui.CButton" = None
    self.m_pBtnDelete: "gui.CButton" = None
    self.m_pSbScroll: "gui.CScrollBar" = None
    CButtonList<CFriendListGui, sCommunityMember*> m_InfoList
    self.m_pSttLevel = [None] * FRIEND_LIST_MAX_VISIBLE  # was gui.CStaticBox[FRIEND_LIST_MAX_VISIBLE]
    self.m_pSttLoc = [None] * FRIEND_LIST_MAX_VISIBLE  # was gui.CStaticBox[FRIEND_LIST_MAX_VISIBLE]
    self.m_pSttChannel = [None] * FRIEND_LIST_MAX_VISIBLE  # was gui.CStaticBox[FRIEND_LIST_MAX_VISIBLE]
    self.m_pPnlBackSpace = [None] * FRIEND_LIST_MAX_VISIBLE  # was gui.CPanel[FRIEND_LIST_MAX_VISIBLE]
    self.m_pPnlIcon = [None] * FRIEND_LIST_MAX_VISIBLE  # was gui.CPanel[FRIEND_LIST_MAX_VISIBLE]

    # 슬롯
    self.m_slotClose: "gui.CSlot" = None
    self.m_slotTab: "gui.CSlot" = None
    self.m_slotBtnAdd: "gui.CSlot" = None
    self.m_slotBtnParty: "gui.CSlot" = None
    self.m_slotBtnMail: "gui.CSlot" = None
    self.m_slotBtnWhisper: "gui.CSlot" = None
    self.m_slotBtnBlock: "gui.CSlot" = None
    self.m_slotBtnDelete: "gui.CSlot" = None
    self.m_slotScroll: "gui.CSlot" = None
    self.m_slotScrollMove: "gui.CSlot" = None
    self.m_slotTabChange: "gui.CSlot" = None
    self.m_slotMouseLeave: "gui.CSlot" = None
    self.m_slotCaptureWheelMove: "gui.CSlot" = None
    self.m_slotMouseMove = [None] * FRIEND_LIST_MAX_VISIBLE  # was gui.CSlot[FRIEND_LIST_MAX_VISIBLE]
    self.m_slotBtnMouseLeave = [None] * FRIEND_LIST_MAX_VISIBLE  # was gui.CSlot[FRIEND_LIST_MAX_VISIBLE]
    self.m_slotListWheelMove = [None] * FRIEND_LIST_MAX_VISIBLE  # was gui.CSlot[FRIEND_LIST_MAX_VISIBLE]
    self.m_slotToggled = [None] * FRIEND_LIST_MAX_VISIBLE  # was gui.CSlot[FRIEND_LIST_MAX_VISIBLE]
    self.m_slotBtnTitleName: "gui.CSlot" = None
    self.m_slotBtnTitleLevel: "gui.CSlot" = None
    self.m_slotBtnTitleLoc: "gui.CSlot" = None
    self.m_slotBtnTitleChannel: "gui.CSlot" = None

    self.m_eListMode: "EFriendListMode" = None
    self.m_uiCurrentCharID: "RwUInt32" = None
    self.m_nButtonIndex: "RwInt32" = None  #/< 버튼에 이벤트 슬롯을 달기위한 변수

    # Help Button
    self.m_pBtnHelp: "gui.CButton" = None
    self.m_slotClickedBtnHelp: "gui.CSlot" = None

    self.m_slotCaptureMouseDown: "gui.CSlot" = None
