# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/CommunityGuild.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/CommunityGuild.h` (205 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: CommunityGuild.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2007. 4. 19
# Abstract		:
#
# Desc			: 길드 커뮤니티 창

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# shared
from NtlSharedType import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# dbo
from CommunityBase import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)
from Windowby3 import *  # noqa: F403 (it is fine)
from RwTextureGui import *  # noqa: F403 (it is fine)

sGuildMember = object  # forward declaration (python: "what is a forward declaration")
CGuildEmblemMakerGui = object  # forward declaration (python: "what is a forward declaration")
CGuildNoticeGui = object  # forward declaration (python: "what is a forward declaration")
CNtlGuild = object  # forward declaration (python: "what is a forward declaration")

class CGuildMemberGui:
    # public:  (we are all consenting adults here)
    def __init__(self, pParent): ...
    def __del__(self): ...

    def Destory(self) -> "VOID": ...
    def Clear(self) -> "VOID": ...

    def SetPosition(self, iParentiX, iParentiY, iX, iY) -> "VOID": ...
    def GetPosition(self, rect) -> "VOID": ...

    def SetMember(self, pGuildMember) -> "VOID": ...

    def GetCharID(self) -> "CHARACTERID": ...

    def Show(self, bShow) -> "VOID": ...
    def PtInRect(self, iXPos, iYPos) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    def SetMasterColor(self) -> "VOID": ...
    def SetSecondMasterColor(self) -> "VOID": ...
    def SetNormalColor(self) -> "VOID": ...
    def SetOffLineColor(self) -> "VOID": ...

    def ClickedMemberButton(self, pComponent) -> "VOID": ...

    # public:  (we are all consenting adults here)
    self.m_slotMemberMenuButton: "gui.CSlot" = None

    self.m_pParent: "CNtlPLGui" = None

    self.pTributarySimbol: "gui.CPanel" = None  #/< 종족과 직업 그림
    self.m_pName: "gui.CStaticBox" = None
    self.m_pLevel: "gui.CStaticBox" = None
    self.m_pArea: "gui.CStaticBox" = None
    self.m_pMemberMenuButton: "gui.CButton" = None

    self.m_rtPos: "CRectangle" = None

    self.m_charID: "CHARACTERID" = None

dVISIBLE_LIST_COUNT = 8

class CCommunityGuild(CCommunityBase):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pParent) -> "RwBool": ...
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
    def OnCaptureWheelMove(self, iFlag, sDelta, pos) -> "VOID": ...
    def OnCaptureMouseDown(self, key) -> "VOID": ...

    def OnPaint(self) -> "VOID": ...

    def GetSeletedID(self) -> "SERIAL_HANDLE": ...

    # protected:  (we are all consenting adults here)
    def GuildLeave(self) -> "VOID": ...

    def AddMember(self, charID) -> "VOID": ...
    def DelMember(self, charID) -> "VOID": ...

    def SetOnlineMemberCount(self, pGuild) -> "VOID": ...
    def RefreshList(self, iOffSet) -> "VOID": ...

    def EmblemButton_Change(self) -> "VOID": ...
    def EmblemButton_Reset(self) -> "VOID": ...

    def ClearEmblemMaker(self) -> "VOID": ...
    def ClearNoticeGui(self) -> "VOID": ...
    def CheckInfoWindow(self) -> "VOID": ...

    # Sig
    def OnScrollChanged(self, iOffset) -> "VOID": ...

    def ClickedEmblemButton(self, pComponent) -> "VOID": ...
    def ClickedLeaveButton(self, pComponent) -> "VOID": ...
    def ClickedGhymButton(self, pComponent) -> "VOID": ...

    def ClickedNameButton(self, pComponent) -> "VOID": ...
    def ClickedLevelButton(self, pComponent) -> "VOID": ...
    def ClickedAreaButton(self, pComponent) -> "VOID": ...

    def ClickedNoticeButton(self, pComponent) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotServerScrollChanged: "gui.CSlot" = None
    self.m_slotServerScrollSliderMoved: "gui.CSlot" = None
    self.m_slotEmblemButton: "gui.CSlot" = None
    self.m_slotEmblemModifyButton: "gui.CSlot" = None
    self.m_slotLeaveButton: "gui.CSlot" = None
    self.m_slotGhymButton: "gui.CSlot" = None
    self.m_slotNameButton: "gui.CSlot" = None
    self.m_slotLevelButton: "gui.CSlot" = None
    self.m_slotAreaButton: "gui.CSlot" = None
    self.m_slotNoticeButton: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotCaptureWheelMove: "gui.CSlot" = None
    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    self.m_pParent: "CNtlPLGui" = None  #/< Owner class

    self.m_pEmblemButton: "gui.CButton" = None  #/< 길드 문장 버튼
    self.m_pEmblemModifyButton: "gui.CButton" = None  #/< 길드 문장 수정 버튼
    self.m_pLeaveButton: "gui.CButton" = None  #/< 길드 탈퇴 버튼
    self.m_pGhymButton: "gui.CButton" = None  #/< 길드 도장 버튼
    self.m_pNameButton: "gui.CButton" = None  #/< 이름 정렬 버튼
    self.m_pLevelButton: "gui.CButton" = None  #/< 레벨 정렬 버튼
    self.m_pAreaButton: "gui.CButton" = None  #/< 지역 정렬 버튼
    self.m_pNoticeButton: "gui.CButton" = None  #/< 공지 버튼

    self.m_pGuildName: "gui.CStaticBox" = None  #/< 길드 이름

    self.m_pCurGuildPointText: "gui.CStaticBox" = None  #/< Current guild points
    self.m_pMaxGuildPointText: "gui.CStaticBox" = None  #/< Max guild points

    self.m_pCurGuildPoint: "gui.CStaticBox" = None  #/< Current guild points
    self.m_pMaxGuildPoint: "gui.CStaticBox" = None  #/< Max guild points


    self.m_pGuildNum: "gui.CStaticBox" = None  #/< 길드인원
    self.m_pGuildNoticeStatic: "gui.CStaticBox" = None  #/< '길드 공지'
    self.m_pGuildNoticeTime: "gui.CStaticBox" = None  #/< 공지 날짜
    self.m_pGuildNoticer: "gui.CStaticBox" = None  #/< 공지자
    self.m_pNotice: "gui.COutputBox" = None  #/< 공지내용

    self.m_pScrollbar: "gui.CScrollBar" = None

    self.m_pEmblemButtonImage: "CRwTextureGui" = None

    self.m_GuildMemBackSurface: "CWindowby3" = None  #/< 길드 맴버 배경
    self.m_NoticeSurface: "CWindowby3" = None  #/< 길드 공지 배경

    self.m_srfHumanShapeSurface: "CSurfaceGui" = None  #/< 사람 모양
    self.m_srfNoticeBar: "CSurfaceGui" = None  #/< 길드 공지 바

    self.m_bNameAscendingSort: "RwBool" = None  #/< 이름의 오름차순인지 여부
    self.m_bLevelAscendingSort: "RwBool" = None  #/< 레벨의 오름차순인지 여부
    self.m_bAreaAscendingSort: "RwBool" = None  #/< 지역의 오름차순이지 여부

    self.m_iOnlineMember: "RwInt32" = None  #/< 현재 접속중인 길드 맴버수

    self.m_SelectedCharID: "CHARACTERID" = None  #/< 현재 선택된 길드원 ID

    self.m_iVisibleStart: "RwInt32" = None  #/< 화면에 보이는 MemGUI의 최초 인덱스
    self.m_byInfoMemberIndex: "RwInt8" = None

    self.m_aGuildMemberGui = [None] * dVISIBLE_LIST_COUNT  # was CGuildMemberGui[dVISIBLE_LIST_COUNT]

    self.m_pEmblemMakerGui: "CGuildEmblemMakerGui" = None
    self.m_pNoticeGui: "CGuildNoticeGui" = None
