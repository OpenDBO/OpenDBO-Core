# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CommunityParty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/CommunityParty.h` (208 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: ScouterGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2006. 9. 13S
# Abstract		:
#
# Desc			: 커뮤니티 관련 다이얼로그 형틀
# 각각의 페이지 내용은 PageType에 따라 세팅되고
# 메세지와 이벤트도 활성화된 Page에 전달된다.

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# shared
from NtlParty import *  # noqa: F403 (it is fine)

# gui

from gui_panel import *  # noqa: F403 (it is fine)

# simulation
from NtlSLParty import *  # noqa: F403 (it is fine)

# dbo
from CommunityBase import *  # noqa: F403 (it is fine)
from SlotGui import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)

class CCommunityParty(CCommunityBase):
    # public:  (we are all consenting adults here)
    class eZennyDivType(IntEnum):
        ZDT_PICKUP_PERSON = auto()  #/< 주은 사람이 임자
        ZDT_EQUAL = auto()  #/< 공동 분배

        NUM_ZDT = auto()

    class eItemDivType(IntEnum):
        IDT_PICKUP_PERSON = auto()  #/< 주은 사람이 임자
        IDT_ORDER = auto()  #/< 순서되로
        IDT_GRADE_ITEM = auto()  #/< 아이템 등급에 따라 기여도 분배
        IDT_CONTIBUTION = auto()  #/< 기여도 분배

        NUM_IDT = auto()

    @dataclass  # was a struct
    class PartyMemberUI:
        self.hSerial: "SERIAL_HANDLE" = None  #/< 맴버의 시리얼
        self.pName: "gui.CStaticBox" = None  #/< 파티원 이름
        self.pScore: "gui.CStaticBox" = None  #/< 파티원 기여점수
        self.pTributarySimbol: "gui.CPanel" = None  #/< 종족과 직업 그림

        def __init__(self):
            super().__init__()  # was a C++ initializer list: pName(NULL)
            ,pScore(None)

    #/< 좌/중/우로 분리되어 각각 확대되는 3등분 윈도우
    @dataclass  # was a struct
    class Windowby3:
        self.Left: "CSurfaceGui" = None
        self.Center: "CSurfaceGui" = None
        self.Right: "CSurfaceGui" = None

        def Render(self) -> "VOID":
            Left.Render()
            Center.Render()
            Right.Render()

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pParent) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "VOID": ...

    def Clear(self) -> "VOID": ...
    def ActiveTab(self, bActive) -> "VOID": ...

    def HandleEvents(self, msg) -> "VOID": ...

    def OnMouseDown(self, key) -> "VOID": ...
    def OnMouseUp(self, key) -> "VOID": ...
    def OnMove(self, iOldX, iOldY) -> "VOID": ...
    def OnMouseMove(self, nFlags, nX, nY) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...

    def OnPaint(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def PartyLeave(self) -> "VOID": ...

    def SetZennyDivision(self, byIndex) -> "VOID": ...
    def SetItemDivision(self, byIndex) -> "VOID": ...

    def LockZennyButton(self, bLock) -> "VOID": ...
    def LockItemButton(self, bLock) -> "VOID": ...

    def SetMember(self, pMember, byIndex) -> "VOID": ...
    def DelMember(self, byIndex) -> "VOID": ...

    def CheckInfoWindow(self) -> "VOID": ...

    def OnGotFocus(self) -> "VOID": ...
    def OnLostFocus(self) -> "VOID": ...

    def OnReturn_PartyNameInput(self) -> "VOID": ...

    def ClickedPartyCreateButton(self, pComponent) -> "VOID": ...
    def ClickedSelectDivButton(self, pComponent) -> "VOID": ...
    def ClickedLockButton(self, pComponent) -> "VOID": ...

    def OnClicked_InvenButton(self, pComponent) -> "VOID": ...
    def OnClicked_CharmButton(self, pComponent) -> "VOID": ...
    def OnClicked_CPButton(self, pComponent) -> "VOID": ...
    def OnClicked_ItemtoCPButton(self, pComponent) -> "VOID": ...

    def LocateLeaderMark(self, iIndex) -> "VOID": ...  #/< 리더의 위치에 마크를 표시한다. iIndex <= 0 이면 표시하지 않는다.

    def CalcSurfacePosition(self) -> "VOID": ...

    def AdjustSurface(self, surface) -> "VOID": ...  #/< 버튼에서 쓸 좌표로 surface를 이동시킨다

    # protected:  (we are all consenting adults here)
    self.m_slotReturnInput: "gui.CSlot" = None
    self.m_slotSelectZennyDivButton: "gui.CSlot" = None
    self.m_slotSelectItemDivButton: "gui.CSlot" = None
    self.m_slotZennyLockButton: "gui.CSlot" = None
    self.m_slotItemLockButton: "gui.CSlot" = None
    self.m_slotPartyCreateButton: "gui.CSlot" = None
    self.m_slotInvenButton: "gui.CSlot" = None
    self.m_slotCharmButton: "gui.CSlot" = None
    self.m_slotCPButton: "gui.CSlot" = None
    self.m_slotItemtoCPButton: "gui.CSlot" = None
    self.m_slotGotFocus: "gui.CSlot" = None
    self.m_slotLostFocus: "gui.CSlot" = None

    self.m_pParent: "CNtlPLGui" = None  #/< Owner class

    self.m_pPartyName: "gui.CStaticBox" = None  #/< '파티이름'
    self.m_PartyNameBack: "CSurfaceGui" = None  #/< 파티 이름 백보드

    self.m_pMyPartyNameStatic: "gui.CStaticBox" = None  #/< 현재 파티 이름
    self.m_pPartNameInput: "gui.CInputBox" = None  #/< 파티 이름 입력란
    self.m_pPartyButtonCreate: "gui.CButton" = None  #/< 파티 생성



    self.m_ZennySurface: "CSurfaceGui" = None  #/< 'Zenny' 서페이스
    self.m_ZennyDivSurface = [None] * NUM_ZDT  # was CSurfaceGui[NUM_ZDT]  #/< 제니 분배 방식
    self.m_pSelectZennyDivButton: "gui.CButton" = None  #/< 제니 분배 방식 변경 버튼
    self.m_ZennyExplainPanel: "CSurfaceGui" = None  #/< 제니 분배 설명 배경
    self.m_pZennyDivExplain: "gui.CStaticBox" = None  #/< 제니 분배 설명
    self.m_pZennyLockButton: "gui.CButton" = None  #/< 제니 분배 잠금 버튼

    self.m_ItemSurface: "CSurfaceGui" = None  #/< 'Item' 서페이스
    self.m_ItemDivSurface = [None] * NUM_IDT  # was CSurfaceGui[NUM_IDT]  #/< 아이템 분배 방식
    self.m_pSelectItemDivButton: "gui.CButton" = None  #/< 아이템 분배 방식 변경 버튼
    self.m_ItemExplainPanel: "CSurfaceGui" = None  #/< 아이템 분배 설명 배경
    self.m_pItemDivExplain: "gui.CStaticBox" = None  #/< 아이템 분배 설명
    self.m_pItemLockButton: "gui.CButton" = None  #/< 아이템 분배 잠금 버튼


    self.m_MemberHeadLine: "CSurfaceGui" = None  #/< 파티 맴버 해드라인
    self.m_MemberStatic: "gui.CStaticBox" = None  #/< '파티 맴버'
    self.m_ScoreStatic: "gui.CStaticBox" = None  #/< '기여점수'
    self.m_LeaderMark: "CSurfaceGui" = None  #/< 파티장 마크
    self.m_srfMemberboard: "CSurfaceGui" = None  #/< 맴버 리스트 배경
    self.m_PartyMemberInfo = [None] * NTL_MAX_MEMBER_IN_PARTY  # was PartyMemberUI[NTL_MAX_MEMBER_IN_PARTY]  #/< 파티원 정보


    self.m_PartyInvenButton: "gui.CButton" = None  #/< 파티 인벤 버튼
    self.m_pCharmButton: "gui.CButton" = None  #/< 부적 버튼
    self.m_PartyCharmSlot = [None] * NTL_PARTY_CHARM_INVENTORY_COUNT  # was CSlotGui[NTL_PARTY_CHARM_INVENTORY_COUNT]  #/< 파티 부적 슬롯
    self.m_CharmBackpanel: "CSurfaceGui" = None  #/< 부적 패널

    self.m_CPHeadLine: "CSurfaceGui" = None  #/< CP 해드라인
    self.m_CPStatic: "gui.CStaticBox" = None  #/< 'CP 변환'
    self.m_CPPoint: "gui.CStaticBox" = None  #/< 실제 보유 CP
    self.m_CPExplain: "gui.CStaticBox" = None  #/< CP 설명
    self.m_pCPButton: "gui.CButton" = None  #/< CP 버튼
    self.m_pItemtoCPButton: "gui.CButton" = None  #/< 아이템을 CP로 전환 버튼

    self.m_iLeaderIndex: "RwInt32" = None  #/< 파티장 인덱스
    self.m_byInfoWindowIndex: "RwInt8" = None

    self.m_byItemDivisionType: "RwUInt8" = None  #/< 현재 그려지고 있는 아이템 분배 방식
    self.m_byZennyDivisionType: "RwUInt8" = None  #/< 현재 그려지고 있는 제니 분배 방식

    self.m_bySelectedItemDivisionType: "RwUInt8" = None  #/< 현재 아이템 분배 방식
    self.m_bySelectedZennyDivisionType: "RwUInt8" = None  #/< 현재 제니 분배 방식
