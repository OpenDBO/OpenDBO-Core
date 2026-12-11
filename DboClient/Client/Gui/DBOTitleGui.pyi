# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DBOTitleGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DBOTitleGui.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DBOTitle.h
# Author		: Hong Sungbock
# Copyright	: (주)NTL
# Date			: 2009. 4. 2
# Abstract		:
#
# Desc         : DBO Title screen when starting game
#

# pragma once: Python only imports a module once, so this is now a feature

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from SurfaceGui import *  # noqa: F403 (it is fine)

class CDBOTitleGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def SwitchEnableButtons(self, bEnable) -> "VOID": ...  #/< Exit 버튼을 제외한 버튼의 이용가능 설정

    def LocateComponent(self, iWidth, iHeight) -> "VOID": ...

    def OnClicked_CinemaButton(self, pComponent) -> "VOID": ...
    def OnClicked_ContractButton(self, pComponent) -> "VOID": ...
    def OnClicked_ConnectGameServerButton(self, pComponent) -> "VOID": ...
    def OnClicked_ExitButton(self, pComponent) -> "VOID": ...

    def OnPaint(self) -> "VOID": ...

    def CallBackMoviePlayStop(self) -> "int": ...

    def LogInStageEnterEventHandler(self, msg) -> "VOID": ...
    def LogInStageExitEventHandler(self, msg) -> "VOID": ...
    def LogInStageTimeOutEventHandler(self, msg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotPaint: "gui.CSlot" = None
    self.m_slotCinemaButton: "gui.CSlot" = None
    self.m_slotContractButton: "gui.CSlot" = None
    self.m_slotConnectGameServerButton: "gui.CSlot" = None
    self.m_slotExitButton: "gui.CSlot" = None

    self.m_pCinemaButton: "gui.CButton" = None  #/< 동영상 재생 버튼
    self.m_pContractButton: "gui.CButton" = None  #/< 약관 보기 버튼
    self.m_pConnectGameServerButton: "gui.CButton" = None  #/< 게임 서버 접속 버튼
    self.m_pExitButton: "gui.CButton" = None  #/< 나가기 버튼

    self.m_pVersion: "gui.CStaticBox" = None  #/< Dbo 버전 표시

    self.m_pFlashBackground: "gui.CFlash" = None

    self.m_srfTitle: "CSurfaceGui" = None  #/< 제목 서페이스
