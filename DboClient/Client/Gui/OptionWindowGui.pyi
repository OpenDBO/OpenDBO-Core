# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/OptionWindowGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/OptionWindowGui.h` (348 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: OptionWindowGui.h
# Author		: Kim Jinsung
# Copyright		: (주)NTL
# Date			: 2007. .
# Abstract		:
#
# Desc			: COptionWindowGui
# Modify		: 2007. 10. 1 - Cho haesung 추가(COptionControl)
#
# 옵션 윈도우 GUI

# #ifndef _OPTIONWINDOWGUI_H_  (preprocessor? i barely know her)
_OPTIONWINDOWGUI_H_ = True

from OptionBase import *  # noqa: F403 (it is fine)

# pragma once: Python only imports a module once, so this is now a feature

COptionBase = object  # forward declaration (python: "what is a forward declaration")
COptionGraphic = object  # forward declaration (python: "what is a forward declaration")
COptionSound = object  # forward declaration (python: "what is a forward declaration")
COptionControl = object  # forward declaration (python: "what is a forward declaration")
COptionInfo = object  # forward declaration (python: "what is a forward declaration")
COptionETC = object  # forward declaration (python: "what is a forward declaration")
COptionChatting = object  # forward declaration (python: "what is a forward declaration")
COptionFilter = object  # forward declaration (python: "what is a forward declaration")

dOPTION_VIRTUAL_NUM = 9 // 보여질 리스트의 갯수
dOPTION_VIRTUAL_NUM_CONTROL = 9 // 조작키에서 보여질 리스트의 갯수
dOPTION_VIRTUAL_HEIGHT = 21 // The height of the list
dOPTION_VIRTUAL_HEIGHT_EX = 300 // 콤보박스 클릭 후 높이
dOPTION_SCROLL_HEIGHT = 345 // 스크롤바 높이
dOPTION_SCROLL_HEIGHT_CONRTOL = 200 // 조작키에서 스크롤바 높이
#
#// Video Mode 리스트
#typedef struct _SVideoModeInfo
#{
#	RwInt32 iWidth;
#	RwInt32 iHeight;
#	RwInt32 iColorDepth;
#}SVideoModeInfo;
#
#typedef std::list<SVideoModeInfo> ListVideoMode;

#
# \ingroup Client
# 옵션윈도우의 매니저 클래스
class COptionWindowGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    class eOPTION_TYPE(IntEnum):
        NONE = -1
        SYSTEM = 0
        GAME = 1
        EXTRA = 2  # New category "Extra" added to add additional options

    class eOPTION_CATEGORY(IntEnum):
        OPTION_NONE = -1
        SYSTEM_GRAPHIC = 0
        SYSTEM_SOUND = 1
        GAME_CONTROL = 2
        GAME_INFO = 3
        GAME_ETC = 4
        GAME_CHATTING = 5
        EXTRA_FILTER = 6  # New tab Filter added to Extra
        OPTION_NUM = 7  # Updated the total number of options

    # protected:  (we are all consenting adults here)
    self.m_ePresentOption: "eOPTION_CATEGORY" = None
    self.m_eLastType: "eOPTION_TYPE" = None
    self.m_eLastTab: "eOPTION_CATEGORY" = None
    self.m_apOptionTab = [None] * OPTION_NUM  # was COptionBase[OPTION_NUM]

    # Component
    self.m_pTitle: "gui.CStaticBox" = None
    self.m_pTabButton: "gui.CTabButton" = None
    self.m_pCloseButton: "gui.CButton" = None

    self.m_pResetButton: "gui.CButton" = None
    self.m_pOkButton: "gui.CButton" = None
    self.m_pCancelButton: "gui.CButton" = None

    self.m_pScrollBar: "gui.CScrollBar" = None

    self.m_pHideComponent: "gui.CComponent" = None
    self.m_apVirtualComponent = [None] * dOPTION_VIRTUAL_NUM  # was gui.CComponent[dOPTION_VIRTUAL_NUM]

    # Option Button
    self.m_apOptionButton = [None] * OPTION_NUM  # was gui.CButton[OPTION_NUM]

    # Slot
    self.m_slotTabChanged: "gui.CSlot" = None
    self.m_slotCloseButtonClicked: "gui.CSlot" = None

    self.m_slotCaptureMouseDown: "gui.CSlot" = None

    self.m_slotResetButtonClicked: "gui.CSlot" = None
    self.m_slotOKButtonClicked: "gui.CSlot" = None
    self.m_slotCancelButtonClicked: "gui.CSlot" = None

    self.m_slotScrollBarChanged: "gui.CSlot" = None
    self.m_slotScrollBarSliderMoved: "gui.CSlot" = None

    self.m_slotOptionButtonClicked = [None] * 4  # was gui.CSlot[4]

    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def InitDialog(self) -> None: ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def SwitchOptionTab(self, eID) -> "RwInt32": ...
    def SelectOptionTab(self, eID) -> None: ...

    def HandleEvents(self, msg) -> None: ...

    # CallBack
    def OnCaptureMouseDown(self, key) -> None: ...
    def OnTabChanged(self, nIndex, nOldIndex) -> None: ...
    def OnCloseButtonClicked(self, pComponent) -> None: ...
    def OnResetButtonClicked(self, pComponent) -> None: ...
    def OnOkButtonClicked(self, pComponent) -> None: ...
    def OnCancelButtonClicked(self, pComponent) -> None: ...
    def OnScrollBarChanged(self, iParam) -> None: ...
    def OnOptionButtonToggled1(self, pComponent, bToggled) -> None: ...
    def OnOptionButtonToggled2(self, pComponent, bToggled) -> None: ...
    def OnOptionButtonToggled3(self, pComponent, bToggled) -> None: ...
    def OnOptionButtonToggled4(self, pComponent, bToggled) -> None: ...

    # Tab Setting
    def ButtonTextSystem(self) -> None: ...
    def ButtonTextGame(self) -> None: ...
    def ButtonTextExtra(self) -> None: ...

    def OptionReset(self) -> None: ...
    def OptionOk(self) -> None: ...
    def OptionCancel(self) -> None: ...

    def SetComponentPos(self, iPos, pComponent) -> None: ...

    # GetComponet
    def GetScrollBar(self) -> "gui.CScrollBar":
        return m_pScrollBar

#
# \ingroup client
# \brief 사운드 옵션
# 현재 볼륨을 지정하는 수치를 0 부터 50까지 설정해놓음
# 사운드 라이브러리와 BGM의 동기를 맞추기 위하여
# BGM의 볼륨만 Get * 200  ,  Set * 0.005 를 함. Comment by Kell(2007. 12. 31)
class COptionSound(COptionBase):
    # protected:  (we are all consenting adults here)
    self.m_pSoundMain: "gui.CScrollBar" = None
    self.m_pSoundBGM: "gui.CScrollBar" = None
    self.m_pSoundSE: "gui.CScrollBar" = None
    self.m_pSoundENV: "gui.CScrollBar" = None

    self.m_iVolumeMain: "RwInt32" = None
    self.m_iVolumeBGM: "RwInt32" = None
    self.m_iVolumeSE: "RwInt32" = None
    self.m_iVolumeENV: "RwInt32" = None

    self.m_slotMainSliderMoved: "gui.CSlot" = None
    self.m_slotMainValueChanged: "gui.CSlot" = None
    self.m_slotBGMSliderMoved: "gui.CSlot" = None
    self.m_slotBGMValueChanged: "gui.CSlot" = None
    self.m_slotSESliderMoved: "gui.CSlot" = None
    self.m_slotSEValueChanged: "gui.CSlot" = None
    self.m_slotENVSliderMoved: "gui.CSlot" = None
    self.m_slotENVValueChanged: "gui.CSlot" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pOptionWindow) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def OnInit(self) -> None: ...
    def OnReset(self) -> None: ...
    def OnOk(self) -> None: ...
    def OnCancel(self) -> None: ...
    def OnHandleEvents(self, pMsg) -> None: ...

    def OnMainVolumeChanged(self, iParam) -> None: ...
    def OnBGMVolumeChanged(self, iParam) -> None: ...
    def OnSEVolumeChanged(self, iParam) -> None: ...
    def OnENVVolumeChanged(self, iParam) -> None: ...

    # private:  (we are all consenting adults here)  # component setting
    def SetComponentVolume(self, bDefault=False) -> None: ...

    # private:  (we are all consenting adults here)  # system setting
    def SetMainVolume(self, iVolume) -> None: ...
    def GetMainVolume(self) -> "RwInt32": ...
    def SetBGMVolume(self, iVolume) -> None: ...
    def GetBGMVolume(self) -> "RwInt32": ...
    def SetSEVolume(self, iVolume) -> None: ...
    def GetSEVolume(self) -> "RwInt32": ...
    def SetENVVolume(self, iVolume) -> None: ...
    def GetENVVolume(self) -> "RwInt32": ...

class COptionInfo(COptionBase):
    # protected:  (we are all consenting adults here)
    self.m_pGuildOn: "gui.CButton" = None
    self.m_pGuildOff: "gui.CButton" = None
    self.m_pDojoOn: "gui.CButton" = None
    self.m_pDojoOff: "gui.CButton" = None
    self.m_pScouterOn: "gui.CButton" = None
    self.m_pScouterOff: "gui.CButton" = None
    self.m_pItemDropOn: "gui.CButton" = None
    self.m_pItemDropOff: "gui.CButton" = None

    self.m_onoffGuild: "SOnOff" = None
    self.m_onoffDojo: "SOnOff" = None
    self.m_onoffScouter: "SOnOff" = None
    self.m_onoffItemDrop: "SOnOff" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pOptionWindow) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def OnInit(self) -> None: ...
    def OnReset(self) -> None: ...
    def OnOk(self) -> None: ...
    def OnCancel(self) -> None: ...
    def OnHandleEvents(self, pMsg) -> None: ...

    # private:  (we are all consenting adults here)  # system setting
    def SetGuildEmblemOnOff(self, bOnOff) -> None: ...
    def GetGuildEmblemOnOff(self) -> "RwBool": ...
    def SetDojoMarkOnOff(self, bOnOff) -> None: ...
    def GetDojoMarkOnOff(self) -> "RwBool": ...
    def SetScouterModelOnOff(self, bOnOff) -> None: ...
    def GetScouterModelOnOff(self) -> "RwBool": ...
    def SetItemDropOnOff(self, bOnOff) -> None: ...
    def GetItemDropOnOff(self) -> "RwBool": ...

class COptionETC(COptionBase):
    # protected:  (we are all consenting adults here)
    self.m_pFriendOn: "gui.CButton" = None
    self.m_pFriendOff: "gui.CButton" = None
    self.m_pGuildOn: "gui.CButton" = None
    self.m_pGuildOff: "gui.CButton" = None
    self.m_pQuestOn: "gui.CButton" = None
    self.m_pQuestOff: "gui.CButton" = None
    self.m_pTradeOn: "gui.CButton" = None
    self.m_pTradeOff: "gui.CButton" = None
    self.m_pWindowMoveOn: "gui.CButton" = None
    self.m_pWindowMoveOff: "gui.CButton" = None
    self.m_pExQuickSlot1On: "gui.CButton" = None
    self.m_pExQuickSlot1Off: "gui.CButton" = None
    self.m_pExQuickSlot2On: "gui.CButton" = None
    self.m_pExQuickSlot2Off: "gui.CButton" = None
    self.m_pExQuickSlotLockOn: "gui.CButton" = None
    self.m_pExQuickSlotLockOff: "gui.CButton" = None

    self.m_pWindowMoveDefault: "gui.CButton" = None
    self.m_slotClickedWindowMoveDefault: "gui.CSlot" = None

    self.m_pScbMouseDash: "gui.CScrollBar" = None
    self.m_iMouseDash: "RwInt32" = None

    self.m_pScbMouseFOV: "gui.CScrollBar" = None
    self.m_pScbMouseViewPoint: "gui.CScrollBar" = None

    self.m_slotDashSliderMoved: "gui.CSlot" = None
    self.m_slotDashValueChanged: "gui.CSlot" = None


    self.m_onoffFriend: "SOnOff" = None
    self.m_onoffGuild: "SOnOff" = None
    self.m_onoffQuest: "SOnOff" = None
    self.m_onoffTrade: "SOnOff" = None
    self.m_onoffWindowMove: "SOnOff" = None
    self.m_onoffExQuickslot1: "SOnOff" = None
    self.m_onoffExQuickslot2: "SOnOff" = None
    self.m_onoffExQuickslotLock: "SOnOff" = None

    self.m_slotExQuickSlot1OffToggled: "gui.CSlot" = None
    self.m_slotExQuickSlot2OnToggled: "gui.CSlot" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pOptionWindow) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def OnInit(self) -> None: ...
    def OnReset(self) -> None: ...
    def OnOk(self) -> None: ...
    def OnCancel(self) -> None: ...
    def OnHandleEvents(self, pMsg) -> None: ...

    def OnClickedBtnWindowMoveDefault(self, pComponent) -> None: ...
    def OnToggledBtnExQuickSlot1(self, pComponent, bToggled) -> None: ...
    def OnToggledBtnExQuickSlot2(self, pComponent, bToggled) -> None: ...

    def OnMouseDashChanged(self, iParam) -> None: ...


    # private:  (we are all consenting adults here)  # system setting
    def SetFriendConnectOnOff(self, bOnOff) -> None: ...
    def GetFriendConnectOnOff(self) -> "RwBool": ...
    def SetGuildMemberConnectOnOff(self, bOnOff) -> None: ...
    def GetGuildMemberConnectOnOff(self) -> "RwBool": ...
    def SetQuestTextEffectOnOff(self, bOnOff) -> None: ...
    def GetQuestTextEffectOnOff(self) -> "RwBool": ...
    def SetUserTradeOnOff(self, bOnOff) -> None: ...
    def GetUserTradeOnOff(self) -> "RwBool": ...
    def SetWindowMoveOnOff(self, bOnOff) -> None: ...
    def GetWindowMoveOnOff(self) -> "RwBool": ...
    def SetMouseDash(self, iDashInterval) -> None: ...
    def GetMouseDash(self) -> "RwInt32": ...

    def SetMouseFOV(self, nValue) -> None: ...
    def GetMouseFOV(self) -> "float": ...
    def SetMouseViewPoint(self, nValue) -> None: ...
    def GetMouseViewPoint(self) -> "float": ...

    def SetExQuickSlot1OnOff(self, bOnOff) -> None: ...
    def GetExQuickSlot1OnOff(self) -> "RwBool": ...
    def SetExQuickSlot2OnOff(self, bOnOff) -> None: ...
    def GetExQuickSlot2OnOff(self) -> "RwBool": ...
    def SetQuickSlotLockOnOff(self, bOnOff) -> None: ...
    def GetQuickSlotLockOnOff(self) -> "RwBool": ...

# #endif//OPTIONREFACTOR
