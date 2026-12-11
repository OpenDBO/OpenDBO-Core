# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/InterfaceShakeGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/InterfaceShakeGui.h` (126 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: InterfaceShakeGui.h
# Author		: Haesung, Cho
# Copyright	: (주)NTL
# Date			: 2007. 12. 10
# Abstract		: DBO KnockDown Recovery UI(WAKE UP GUI).
#
# Desc         :
# 1. 넉다운 됐을 시 UI가 떠야 한다.
# 2. ProgressBar가 하나 뜨며 꽉 차면 넉다운이 회복된다. (최소 4초에서 8초 사이)
# 3. 마우스를 좌우로 흔들 시 게이지가 차야 한다.
# 4. 키보드의 좌우 방향키 입력을 받아야 한다. (InputActionMap)
# 5. 마우스의 흔드는 속도와 키보드의 입력 속도에 알맞게 차야 한다.
#
# Todo : 현재 키보드는 제외된 상황, 후에 키보드가 포함된다고 하면 주석을 다 지우면 된다.
# (script 포함)

# #ifndef __INTERFACE_SHAKE_H__  (preprocessor? i barely know her)
__INTERFACE_SHAKE_H__ = True

from NtlPLGui import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)

# Define
dSHAKE_MAX_WAKEUP = 8.0 // WakeUp UI의 최대 시간
dSHAKE_MIN_WAKEUP = 4.0 // WakeUp UI의 최소 시간

dSHAKE_MOVE_DISTANCE = 0 // 마우스가 반응할 최소 거리

dSHAKE_MOUSE_LEFT_X = 55 // 마우스가 왼쪽으로 움직였을 때 이동될 마우스 이미지의 위치
dSHAKE_MOUSE_RIGHT_X = 70 // 마우스가 오른쪽으로 움직였을 때 이동될 마우스 이미지의 위치

dSHAKE_MOUSE_Y = 48 // 마우스의 높이

# File Locate
dSHAKE_FILE_SURFACE = "gui\\InterfaceShakeGui.srf"
dSHAKE_FILE_FRAME = "gui\\InterfaceShakeGui.frm"

#
# 이득을 받는 시간대의 Define (첫번째 시간은 두번째 시간보다 적어야 한다.)
# 첫번째 시간	: +3
# 두번째 시간	: +2
# 그외			: +1
dSHAKE_MOUSE_FIRSTTIME = 0.3 // 마우스: 이득을 얻을 수 있는 첫번째 시간
dSHAKE_MOUSE_SECONDTIME = 0.5 // 마우스: 이득을 얻을 수 있는 두번째 시간
dSHAKE_KEYBOARD_FIRSTTIME = 0.1 // 키보드
dSHAKE_KEYBOARD_SECONDTIME = 0.3 // 키보드

#
# 이득을 받는 수치
dSHAKE_ADVANTAGE_FIRST = 3 // 첫번째 시간 내
dSHAKE_ADVANTAGE_SECOND = 2 // 두번째 시간 내
dSHAKE_ADVANTAGE_THIRD = 1 // 그외

#
# \ingroup client
# \brief 인터페이스 흔들기(WakeUp GUI)
# 게임 상의 캐릭터가 넉-다운 되었을 시 유저가 마우스 이동으로 좀 더 빠른 시간내에
# 넉다운 상태가 회복될 수 있게 한다.
class CInterfaceShakeGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    # Create & Destroy
    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    # HandleEvents & SwitchDialog
    def HandleEvents(self, msg) -> "VOID": ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...  #/< DialogManager에서의 Open/Close

    # Update
    def Update(self, fElapsed) -> "VOID": ...
    def ProgressUpdateFromMouse(self) -> "VOID": ...
    def ProgressUpdateFromKeyboard(self) -> "VOID": ...

    # Interface
    def ShowInterface(self, arg1) -> "VOID": ...  #/< WakeUp Gui 를 뛰운다.
    def CloseInterface(self, arg1) -> "VOID": ...  #/< 닫는다.

    # CallBack
    def OnKeyDown(self, pComponent, pDevice, key) -> "VOID": ...
    def OnKeyUp(self, pComponent, pDevice, key) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pPgbTrack: "gui.CProgressBar" = None  #/< Track
    self.m_pPanTrack: "gui.CPanel" = None  #/< Track Panel
    self.m_pFlashLeftArrow: "gui.CFlash" = None  #/< LeftArrow Flash
    self.m_pFlashRightArrow: "gui.CFlash" = None  #/< RightArrow Flash
    self.m_pFlashMouseBack: "gui.CFlash" = None  #/< MouseBack Flash
    self.m_pBtnLeftKey: "gui.CButton" = None  #/< Left Key
    self.m_pBtnRightKey: "gui.CButton" = None  #/< Right Key
    self.m_pStbMouse: "gui.CStaticBox" = None  #/< Mouse Static Box

    self.m_slotKeyDown: "gui.CSlot" = None  #/< KeyDown Signal
    self.m_slotKeyUp: "gui.CSlot" = None  #/< KeyUp Signal

    self.m_nOldMouseX: "RwInt32" = None  #/< Old Mouse X 좌표
    self.m_nMouseX: "RwInt32" = None  #/< 새로운 Mouse X 좌표
    self.m_nOffsetX: "RwInt32" = None  #/<  마우스 X 좌표가 이동한 거리 ( -, + )
    self.m_nTrackValue: "RwInt32" = None  #/< ProgressBar의 수치
    self.m_nTrackMax: "RwInt32" = None  #/< Track의 최대 길이
    self.m_nTrackMin: "RwInt32" = None  #/< Track의 최소 길이

    self.m_bMouseToggle: "RwBool" = None  #/< 마우스의 왼쪽, 오른쪽 (TRUE, FALSE)
    self.m_bKeyToggle: "RwBool" = None  #/< 키의 왼쪽, 오른쪽 (TRUE, FALSE)
    self.m_bComplete: "RwBool" = None  #/< 회복 성공여부

    self.m_fElapsedTime: "RwReal" = None  #/< UI가 걸린 시간
    self.m_fShakeElapsedTime: "RwReal" = None  #/< 마우스로 한번 증가될때 걸린 시간
    self.m_fKeyDownElapsedTime: "RwReal" = None  #/< 키보드로 한번 증가될때 걸린 시간
    self.m_fElapsedShakeTime: "RwReal" = None  #/< 흔드는 타임

    self.m_dwLeftKey: "RwUInt32" = None  #/< ActionMap의 좌우 방향키
    self.m_dwRightKey: "RwUInt32" = None

# #endif
