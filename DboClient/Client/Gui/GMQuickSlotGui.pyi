# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GMQuickSlotGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/GMQuickSlotGui.h` (117 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: ScouterGui.h
# Author		: Hong SungBock
# Copyright		: (占쏙옙)NTL
# Date			: 2008. 11. 17
# Abstract		:
#
# Desc			: GM 占쏙옙占쏙옙 占쏙옙占쏙옙 占쌨댐옙 占쏙옙占쏙옙占쏙옙占싱쏙옙

# pragma once: Python only imports a module once, so this is now a feature

CGMPopupGui = object  # forward declaration (python: "what is a forward declaration")
CPlayerInfoGui = object  # forward declaration (python: "what is a forward declaration")

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)


class CGMQuickSlotGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class eMenuGroup(IntEnum):
        MENU_GROUP_MAIN = auto()
        MENU_GROUP_TENKAICHI = auto()

    MAP_POPUP = dict


    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def GetPopupGui(self) -> "CGMPopupGui":
        return m_pPopupGui
    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def SetMenuGroup(self, eGroup) -> "VOID": ...
    def ShowMainButtons(self, bShow) -> "VOID": ...
    def ShowTenkaichiButtons(self, bShow) -> "VOID": ...

    def AddPlayerInfo(self, hPlayer) -> "VOID": ...
    def RemovePlayerInfo(self, hPlayer) -> "VOID": ...

    def ShowPopup(self, bShow, bySlot) -> "VOID": ...

    def OnClicked_CharShowHide(self, pComponent) -> "VOID": ...
    def OnClicked_Tenkaichi(self, pComponent) -> "VOID": ...
    def OnClicked_Portal(self, pComponent) -> "VOID": ...
    def OnClicked_FreeCamera(self, pComponent) -> "VOID": ...

    def OnClicked_Tenkaichi_CameraLoc(self, pComponent) -> "VOID": ...
    def OnClicked_Tenkaichi_CameraMove(self, pComponent) -> "VOID": ...
    def OnClicked_Tenkaichi_MenuShowHide(self, pComponent) -> "VOID": ...
    def OnClicked_Tenkaichi_Player(self, pComponent) -> "VOID": ...
    def OnClicked_Tenkaichi_Tournament(self, pComponent) -> "VOID": ...
    def OnClicked_Return(self, pComponent) -> "VOID": ...

    def OnMove(self, iOldX, iOldY) -> "VOID": ...

    def ActionMapQuickSlotDown(self, uiKey) -> "RwInt32": ...
    def ActionMapQuickSlotUp(self, uiKey) -> "RwInt32": ...

    # protected:  (we are all consenting adults here)
    self.m_slotCharShowButton: "gui.CSlot" = None
    self.m_slotCharHideButton: "gui.CSlot" = None
    self.m_slotTenkaichiButton: "gui.CSlot" = None
    self.m_slotPortalButton: "gui.CSlot" = None
    self.m_slotFreeCameraButton: "gui.CSlot" = None
    self.m_slotNormalCameraButton: "gui.CSlot" = None

    self.m_slotTenkaichi_CameraLoc: "gui.CSlot" = None
    self.m_slotTenkaichi_CameraMove: "gui.CSlot" = None
    self.m_slotTenkaichi_MenuShow: "gui.CSlot" = None
    self.m_slotTenkaichi_MenuHide: "gui.CSlot" = None
    self.m_slotTenkaichi_Player: "gui.CSlot" = None
    self.m_slotTenkaichi_Tournament: "gui.CSlot" = None
    self.m_slotReturn: "gui.CSlot" = None
    self.m_slotMove: "gui.CSlot" = None

    self.m_pCharShowButton: "gui.CButton" = None  #/< GM 캐占쏙옙占쏙옙 占쏙옙占싱깍옙 占쏙옙튼
    self.m_pCharHideButton: "gui.CButton" = None  #/< GM 캐릭터 숨기기 버튼
    self.m_pTenkaichiButton: "gui.CButton" = None  #/< 천占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙회 占쌨댐옙 占쏙옙占쏙옙 占쏙옙튼
    self.m_pPortalButton: "gui.CButton" = None  #/< 占싣뱄옙타 占싱듸옙 占쏙옙튼
    self.m_pFreeCameraButton: "gui.CButton" = None  #/< 占쏙옙占쏙옙 카占쌨띰옙 占쏙옙튼
    self.m_pNormalCameraButton: "gui.CButton" = None  #/< 3占쏙옙칭 카占쌨띰옙 占쏙옙튼

    self.m_pTenkaichi_CameraLocButton: "gui.CButton" = None  #/< 천占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙회 카占쌨띰옙 占쏙옙치 占쏙옙占쏙옙 占쏙옙튼
    self.m_pTenkaichi_CameraMoveButton: "gui.CButton" = None  #/< 천占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙회 카占쌨띰옙 占싱듸옙 占쏙옙튼
    self.m_pTenkaichi_MenuShowButton: "gui.CButton" = None  #/< 천占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙회 占쏙옙占쏙옙占쏙옙 占쌨댐옙 Show 占쏙옙튼
    self.m_pTenkaichi_MenuHideButton: "gui.CButton" = None  #/< 천占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙회 占쏙옙占쏙옙占쏙옙 占쌨댐옙 Hide 占쏙옙튼
    self.m_pTenkaichi_PlayerButton: "gui.CButton" = None  #/< 천占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙회 占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙튼
    self.m_pTenkaichi_TournamentButton: "gui.CButton" = None  #/< 천占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙회 占쏙옙占쏙옙표 占쏙옙占쏙옙 占쏙옙튼
    self.m_pReturnButton: "gui.CButton" = None  #/< 占쏙옙占싣곤옙占쏙옙 占쏙옙튼

    self.m_pPopupGui: "CGMPopupGui" = None  #/< GM Popup 占쌨댐옙

    self.m_eMenuGroup: "eMenuGroup" = None
    self.m_bAvatarShow: "RwBool" = None
    self.m_byPopupSlot: "RwInt8" = None  #/< 占싯억옙 占쌨댐옙占쏙옙 占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占싸듸옙占쏙옙

    self.m_mapPlayerInfo: "MAP_POPUP" = None
