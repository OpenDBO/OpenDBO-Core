# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/TBRequestGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/TBRequestGui.h` (135 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: TBRequestGui.h
# Author		: Haesung, Cho
# Copyright		: (주)NTL
# Date			: 2008. 10. 22
# Abstract		: DBO 천하제일 무도회 소식지 리뉴얼
#
# Desc         :

# #ifndef __TBREQUESTGUI_H__  (preprocessor? i barely know her)
__TBREQUESTGUI_H__ = True

# pragma once: Python only imports a module once, so this is now a feature

from NumberGui import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)

# 천하제일 무도회 신청서 GUI 스크립트 파일
dTBREQUEST_GUI_FRAMEWORK_FILE = "gui\\TBRequestGui.frm"
dTBREQUEST_GUI_SURFACE_FILE = "gui\\TBRequestGui.srf"

dTBREQUEST_TEAM_MEMBER = 5

#
# \ingroup client
# \brief 천하제일 무도회 신청서 GUI
class CTBRequestGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class eRequestType(IntEnum):
        REQUEST_INDIVIDUAL = auto()
        REQUEST_TEAM = auto()

        REQUEST_NUMS = auto()
        INVALID_REQUEST = 0xFF

    class eGuiType(IntEnum):
        TYPE_REQUEST = auto()
        TYPE_TICKET = auto()

        TYPE_NUMS = auto()
        INVALID_TYPE = 0xFF

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def HandleEvents(self, msg) -> None: ...

    def SetRequestType(self, byRequestType) -> None: ...

    def UpdateJoinInfo(self) -> None: ...
    def UpdateInterface(self) -> None: ...

    def ClearRequestMemberInfo(self) -> None: ...
    def ClearTicketMemberInfo(self) -> None: ...

    def OnClickedBtnClose(self, pComponent) -> None: ...
    def OnClickedBtnAccept(self, pComponent) -> None: ...
    # void	OnClickedBtnCancel(gui::CComponent* pComponent);

    def OnMove(self, iOldX, iOldY) -> None: ...
    def OnPaint(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_byGuiType: "RwUInt8" = None
    self.m_byRequestType: "RwUInt8" = None

    # Common Gui
    self.m_pStbTitle: "gui.CStaticBox" = None
    self.m_pBtnClose: "gui.CButton" = None
    self.m_pBtnAccept: "gui.CButton" = None
    self.m_pBtnCancel: "gui.CButton" = None

    self.m_slotClickedBtnClose: "gui.CSlot" = None
    self.m_slotClickedBtnAccept: "gui.CSlot" = None
    self.m_slotClickedBtnCancel: "gui.CSlot" = None

    # 개인 신청서
    self.m_pDlgIndividual: "gui.CDialog" = None
    self.m_pStbIndiName: "gui.CStaticBox" = None
    self.m_pStbIndiNameDisplay: "gui.CStaticBox" = None
    self.m_pStbIndiLevel: "gui.CStaticBox" = None
    self.m_pStbIndiLevelDisplay: "gui.CStaticBox" = None
    self.m_pStbIndiClass: "gui.CStaticBox" = None
    self.m_pStbIndiClassDisplay: "gui.CStaticBox" = None
    self.m_pStbIndiRecord: "gui.CStaticBox" = None
    self.m_pStbIndiRecordDisplay: "gui.CStaticBox" = None
    self.m_pStbIndiRankingPoint: "gui.CStaticBox" = None
    self.m_pStbIndiRankingPointDisplay: "gui.CStaticBox" = None
    self.m_pStbIndiGuild: "gui.CStaticBox" = None
    self.m_pStbIndiGuildDisplay: "gui.CStaticBox" = None

    # 팀 신청서
    self.m_pDlgTeam: "gui.CDialog" = None
    self.m_pStbTeamName: "gui.CStaticBox" = None
    self.m_pIpbTeamName: "gui.CInputBox" = None
    self.m_paMemberClass = [None] * dTBREQUEST_TEAM_MEMBER  # was gui.CPanel[dTBREQUEST_TEAM_MEMBER]
    self.m_paMemberName = [None] * dTBREQUEST_TEAM_MEMBER  # was gui.CStaticBox[dTBREQUEST_TEAM_MEMBER]
    self.m_paMemberLevel = [None] * dTBREQUEST_TEAM_MEMBER  # was gui.CStaticBox[dTBREQUEST_TEAM_MEMBER]
    self.m_paMemberRankingPoint = [None] * dTBREQUEST_TEAM_MEMBER  # was gui.CStaticBox[dTBREQUEST_TEAM_MEMBER]

    # 개인 접수증
    self.m_pDlgIndiTicket: "gui.CDialog" = None
    self.m_pStbTicketGuide: "gui.CStaticBox" = None
    self.m_pStbTicketNumber: "gui.CStaticBox" = None
    self.m_numTicket: "CNumberGui" = None
    self.m_surEmblem: "CSurfaceGui" = None
    self.m_texEmblem: "gui.CTexture" = None
    self.m_pStbDojoRecommned: "gui.CStaticBox" = None
    self.m_strEmblemTextureName: "str" = None

    # 팀 접수증
    self.m_pDlgTeamTicket: "gui.CDialog" = None
    self.m_pStbTicketTeamGuide: "gui.CStaticBox" = None
    self.m_pStbTicketTeamNumber: "gui.CStaticBox" = None
    self.m_pStbTicketTeamMember: "gui.CStaticBox" = None
    self.m_paTicketTeamMember = [None] * dTBREQUEST_TEAM_MEMBER  # was gui.CStaticBox[dTBREQUEST_TEAM_MEMBER]

    self.m_slotMove: "gui.CSlot" = None
    self.m_slotPaint: "gui.CSlot" = None

# #endif//__TBREQUEST_GUI_H__
