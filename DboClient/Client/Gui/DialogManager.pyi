# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DialogManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/DialogManager.h` (247 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: DialogManager.h
# Author		: Hong SungBock
# Copyright		: (占쏙옙)NTL
# Date			: 2006. 8. 11
# Abstract		:
#
# Desc			: Dialog Manager

# pragma once: Python only imports a module once, so this is now a feature

import map  # surely this is on PyPI
import set  # surely this is on PyPI

# core
from NtlDebug import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlCallbackWidget import *  # noqa: F403 (it is fine)

# gui
from gui_guimanager import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# Dbo
from DialogDefine import *  # noqa: F403 (it is fine)
from DialogPriority import *  # noqa: F403 (it is fine)

CNtlPLGui = object  # forward declaration (python: "what is a forward declaration")
CNtlSob = object  # forward declaration (python: "what is a forward declaration")
CNtlSobItem = object  # forward declaration (python: "what is a forward declaration")

dREGULARDIALOG_FIRST_X = 37
dREGULARDIALOG_GAP = 10
dCHARM_Y = 450
dNEED_SIZE_MORE_REGULAR = 379 ///< Regular Dialog占쏙옙 占싹놂옙占쏙옙 占쏙옙 占쏙옙 占쌍깍옙 占쏙옙占쏙옙 占십울옙占쏙옙 占쏙옙占쏙옙占쏙옙
dDAFAULT_REGULAR_COUNT = 2 ///< 기본적으로 열 수 있는 레귤러 다이얼로그의 갯수



class CDialogManager(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CDialogManager": ...

    @dataclass  # was a struct
    class DialogInfo:
        self.pDialog: "CNtlPLGui" = None  #/< 다이얼로그로의 포인터
        self.pCallSwitch: "CNtlCallbackParam1bool" = None  #/< 다이얼로그 열고 닫는 함수로의 콜백

        def __init__(self):
            pDialog = None
            pCallSwitch = None

    @dataclass  # was a struct
    class sOpenTarget:
        self.pOpenedTarget: "CNtlSob" = None  #/< NPC Pointer to the target that opened the window
        self.v3Pos: "RwV3d" = None

    @dataclass  # was a struct
    class sRequestedOpenDialog:
        self.eRequestedDialogType: "RwInt32" = None
        self.hSerial: "SERIAL_HANDLE" = None
        self.bSound: "RwBool" = None

    LIST_OPENED_REGULAR_DIALOG = list
    LIST_OPENED_REGULAR_ITER = list.iterator

    DIALOG_MAP = dict
    DIALOG_MAP_ITER = dict.iterator
    DIALOG_MAP_VALUE = dict.value_type

    REGULAR_MAP = dict
    REGULAR_MAP_ITER = dict.iterator

    LIST_REQUESTED_OPENDIALOG_IN_NARRATION = list
    LIST_REQUESTED_OPENDIALOG_IN_NARRATION_ITER = list.iterator

    # Entire Focusing Dialog
    FE_MAP = REGULAR_MAP
    FE_MAP_ITER = REGULAR_MAP_ITER

    DIALOG_RAISE = list

    self.m_pInstance: "CDialogManager" = None

    def __del__(self): ...

    def CreateInstance(self, pGuiManager) -> "VOID": ...  #/< 占신댐옙占쏙옙 占십깍옙화
    def DestoryInstance(self) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def RegistDialog(self, iDialog, pDialog, bOpen) -> "VOID": ...  #/< 다이얼로그를 등록한다.
    def UnRegistDialog(self, iDialog) -> "VOID": ...  #/< 해당 다이얼로그를 해제한다.

    def SwitchBag(self, bOpen) -> "VOID": ...  #/< 占쏙옙占쏙옙 占쏙옙占쏙옙占쌍깍옙 On/Off
    def SwitchBagByIndex(self, nIndex) -> "VOID": ...
    def SwitchDialog(self, iDialog) -> "RwBool": ...  #/< 다이얼로그를 열거나 닫는다.

    def OpenGMDialog(self) -> "VOID": ...  #/< GM 다이얼로그를 전부 연다
    def OpenDefaultDialog(self) -> "VOID": ...  #/< 기본 다이얼로그를 연다
    def OpenDialog(self, iDialog, hSerial=INVALID_SERIAL_ID, bPlaySound=True) -> "RwBool": ...  #/< 다이얼로그를 연다, uiNPCSerial : NPC 다이얼로그일 사용

    def CloseDialog(self, iDialog, bPlaySound=True) -> "RwBool": ...  #/< 다이얼로그를 닫는다.
    def CloseGMDialog(self) -> "VOID": ...  #/< GM 다이얼로그를 전부 닫는다
    def CloseNotDefaultDialog(self) -> "VOID": ...  #/< 기본 다이얼로그를 제외한 모든 다이얼로그를 닫는다.
    def CloseAll(self) -> "VOID": ...  #/< 모든 다이얼로그를 닫는다.


    def RaiseDialogbyUser(self, iDialog) -> "VOID": ...  #/< ������ ���� ���̾�αװ� ȭ�鿡 ��Ÿ���� ���� ���� ���� �׷����� ������ �˸���.
    def HideDialogbyUser(self, iDialog) -> "VOID": ...  #/< ������ ���� ���̾�αװ� ȭ�鿡�� ������� ���� ȭ�鿡 �׷����� ������ �˸���.

    def GetOpendNPCDIalog(self) -> "RwInt32": ...  #/< 열려있는 NPC 다이얼로그를 검사한다.
    def GetOpenedTarget(self) -> "CNtlSob": ...

    def GetDialogInfo(self, iDialog) -> "DialogInfo": ...  #/< 해당 다이얼로그의 정보를 반환한다.
    def GetDialog(self, iDialog) -> "CNtlPLGui": ...  #/< 해당 다이얼로그의 포인터를 반환한다.
    def GetTopDialog(self) -> "RwInt32": ...  #/< 가장 위에서 그려지고 있는 다이얼로그의 인덱스를 반환한다.

    def HandleDialogAction(self, iAction) -> "int": ...  #/< 占쌓쇽옙占쏙옙 처占쏙옙占싼댐옙. by Kell
    def HandleMouse(self, key) -> "VOID": ...  #/< ���콺�� ó���Ѵ�

    def OnMode(self, eMode) -> "VOID": ...  #/< 모드 설정
    def OffMode(self) -> "VOID": ...  #/< ��带 �����Ѵ�
    def GetMode(self) -> "eDialogMode": ...
    def HowManyOpenMaxRegular(self) -> "RwInt32": ...  #/< 현재 클라이언트의 넓이에서 열 수 있는 최대 레귤러 다이얼로그의 갯수를 반환한다
    def GetPosY_of_HalfRegular(self) -> "RwInt32": ...  #/< 길이가 절반정도인 레귤러 다이얼로그의 Y 좌표를 반환한다
    def Disable_OnObserver(self, bVisible) -> "VOID": ...  #/< Observer ��忡�� �Ϻ� ���̾�α׸� �������� ���θ� ���Ѵ�

    def LocateBag(self, iWidth, iHeight, bForce=False) -> "VOID": ...  #/< 占쏙옙占쏙옙占쏙옙 占싯몌옙占쏙옙 占쏙옙치占쏙옙 占쏙옙占쏙옙占싼댐옙
    def LocationDialogs(self, iWidth, iHeight) -> "VOID": ...
    def LocationMascotStatusBar(self, arg1) -> "VOID": ...  #/< places the mascot and summon pet bars without moving other dialogs
    def Locate_MovableDefaultPosition(self) -> "VOID": ...  #/< 다이얼로그가 움직일 수 있을 때의 기본 위치를 지정

    def IsExistDialog(self, iDialog) -> "RwBool": ...  #/< 다이얼로그가 존재하는지 여부
    def CanMoveItem_in_Capsule(self) -> "RwBool": ...  #/< 캡占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙 占쌍댐옙占쏙옙 占실댐옙
    def CanPickupItem_in_Capsule(self) -> "RwBool": ...  #/< 캡占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占쏙옙 占쌍댐옙占쏙옙 占실댐옙
    def IsOpenDialog(self, iDialog) -> "RwBool": ...  #/< 다이얼로그가 열려있는지 검사한다.
    def IsBagOpen(self) -> "RwBool": ...  #/< t : 占쏙옙占쏙옙占쏙옙 占싹놂옙 占싱삼옙 占쏙옙占쏙옙占쌍댐옙.
    def IsOpenNPCDialog(self) -> "RwBool": ...  #/< NPC 관련 다이얼로그가 열려있는지 검사한다.
    def IsNPCDialog(self, iDialog) -> "RwBool": ...  #/< NPC 관련 다이얼로그인지 검사한다.
    def IsTriggerSystemDialogOpen(self) -> "RwBool": ...  #/< Quest, Trigger占쏙옙占쏙옙 창占쏙옙 占쏙옙占쏙옙占쌍댐옙占쏙옙 占싯삼옙占싼댐옙. by peessi
    def IsMode(self, eMode) -> "RwBool": ...  #/< ���̾�α� ���� ��带 �˾ƺ���
    def IsRegularDialog(self, eType) -> "RwBool": ...
    def IsEFDialog(self, eType) -> "RwBool": ...
    def IsOpenEFDialog(self) -> "RwBool": ...
    def IsHaveAttribute(self, eType, uiAttr) -> "RwBool": ...
    def CanOpenRegularDialog(self) -> "RwBool": ...
    def IsDialogMovable(self) -> "RwBool": ...
    #// Test Func				/// woosungs_test 20090723
    def GetpDialogTEST(self, szFrmFileName) -> "CNtlPLGui* const": ...
    def ShowDialogTEST(self, iDialog, bOpen=True) -> "RwBool": ...
    def ShowAllDialogTEST(self, bOpen=True) -> "VOID": ...

    def SetClickedItem(self, pItem) -> None:
        m_pClickedItem = pItem
    def GetClickedItem(self) -> "CNtlSobItem":
        return m_pClickedItem

    # protected:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, dialog):
        pass

    def HandleEvents(self, msg) -> "VOID": ...

    def RegisteRegularDialog(self) -> "VOID": ...
    def RegisteEntireFocusingDialog(self) -> "VOID": ...

    def ProcessESC(self) -> "VOID": ...  #/< ESC키占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙 처占쏙옙
    def ProcessOpenRegular(self, eDialog) -> "VOID": ...
    def ProcessLayer(self, eDialog) -> "VOID": ...  #/< 다이얼로그의 레이어를 정리한다
    def ProcessCloseRegular(self, eDialog) -> "VOID": ...
    def ProcessMovableDialogs(self, bMovable) -> "VOID": ...

    def Locate_AutoPosition(self, iWidth, iHeight) -> "VOID": ...
    def Locate_UserPosition(self, iWidth, iHeight) -> "VOID": ...
    def Locate_UserDefaultPosition(self, iWidth, iHeight) -> "VOID": ...

    def PlayOpenSound(self, iDialog) -> "VOID": ...  #/< 유저가 다이얼로그를 열 때의 효과음
    def PlayCloseSound(self, iDialog) -> "VOID": ...  #/< 유저가 다이얼로그를 닫을 때의 효과음

    # protected:  (we are all consenting adults here)
    self.m_slotMouse: "gui.CSlot" = None

    self.m_mapDialog: "DIALOG_MAP" = None  #/< 등록된 다이얼로그들의 포인터 모음
    self.m_OpenedTarget: "sOpenTarget" = None

    self.m_eMode: "eDialogMode" = None  #/< 모드
    self.m_iRegularStrartY: "RwInt32" = None
    self.m_iOldWidth: "RwInt32" = None
    self.m_iOldHeight: "RwInt32" = None

    self.m_bExpectingCloseNPCDialog: "RwBool" = None
    self.m_bESCSkip: "RwBool" = None
    self.m_bDialogMovable: "RwBool" = None
    self.m_bCanVisible_OnOberserver: "RwBool" = None

    self.m_listOpenedRegularDilaog: "LIST_OPENED_REGULAR_DIALOG" = None
    self.m_listRequestedOpenDialogInNarration: "LIST_REQUESTED_OPENDIALOG_IN_NARRATION" = None

    self.m_listRaiseDialogbyUser: "DIALOG_RAISE" = None  #/< ������ ���ۿ� ���� ȭ�鿡 ��Ÿ���� GUI�� ����
    #/< 가장 나중에 그리는 다이얼로그 순으로 오름차순 정렬

    self.m_mapRegular: "REGULAR_MAP" = None  #/< 화면의 지정된 위치에 열리는 다이얼로그의 모음
    self.m_mapEntireFocuing: "FE_MAP" = None  #/< 화면의 전체 영역을 이용하며 유저의 시점을 집중시키기 위한 다이얼로그

    # If we clicked an item (like dogi ball)
    self.m_pClickedItem: "CNtlSobItem" = None

def GetDialogManager(arg0) -> "CDialogManager":
    return CDialogManager.GetInstance()

# template <class Callbackclass>  (duck typing has entered the chat)
def RegistDialog(self, iDialog, pDialog, bOpen) -> "VOID":
    pDialogInfo = GetDialogInfo(iDialog)
    if pDialogInfo:
        return

    info: "DialogInfo" = None

    pDialog.SetMovable(m_bDialogMovable)

    info.pDialog = pDialog
    info.pCallSwitch = NTL_NEW CNtlCallbackWidget1bool<Callbackclass>(Callbackclass(pDialog), callback)

    m_mapDialog[iDialog] = info

    # EFDialog �켱���� ����
    if IsEFDialog(iDialog):
        info.pDialog.GetDialog().SetPriority(dDIALOGPRIORITY_EFDIALOG)

    # Regular Dialog, 가방, 사이드 다이얼로그는 dDIALOGPRIORITY_EFDIALOG 를 쓴다
