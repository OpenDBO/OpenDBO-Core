# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/SideDialogManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/SideDialogManager.h` (140 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: SideDialogManager.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2007. 11. 6
# Abstract		:
#
# Desc			: 클라이언트의 오른쪽 중앙에 나타나는 다이얼로그를 관리한다
# 높이가 겹치는 경우 Open/close 이펙트가 없이 화면에 표시중이면
# 겹치는 모든 기존의 SideDialog를 닫는다

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlCallbackWidget import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

# dbo
from DialogPriority import *  # noqa: F403 (it is fine)
from SideDialogDefine import *  # noqa: F403 (it is fine)

class CSideDialogManager(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CSideDialogManager": ...

    class eOpenType(IntEnum):
        OPENTYPE_OPEN = auto()  #/< 현재 화면에 보여지고 있는 상태
        OPENTYPE_MINIMAM = auto()  #/< 현재 화면에 보여지고 있으나 최소화된 상태
        OPENTYPE_CONCEAL = auto()  #/< 다른 창에 가려져 있는 상태

    @dataclass  # was a struct
    class DialogInfo:
        self.pDialog: "CNtlPLGui" = None  #/< 다이얼로그로의 포인터
        self.pCallSwitch: "CNtlCallbackParam1bool" = None  #/< 다이얼로그 열고 닫는 함수로의 콜백

        def __init__(self):
            pDialog = None
            pCallSwitch = None

    @dataclass  # was a struct
    class sPresentationDialog:
        self.eSDialog: "eSideDialogType" = None
        self.pDialogInfo: "DialogInfo" = None
        self.openType: "eOpenType" = None

    MAP_SDIALOG = dict
    MAP_SDIALOG_ITER = dict.iterator

    MAP_PRESENTATION = dict
    MAP_PRESENTATION_ITER = dict.iterator

    MAP_ATTRIBUTE = dict
    MAP_ATTRIBUTE_ITER = dict.iterator


    def __init__(self, pName): ...
    def __del__(self): ...

    def CreateInstance(self) -> "VOID": ...
    def DestoryInstance(self) -> "VOID": ...

    # template <class Callbackclass>  (duck typing has entered the chat)
    def RegistDialog(self, iSideDialog, pDialog, bOpen) -> "VOID": ...
    def UnRegistDialog(self, iSideDialog) -> "VOID": ...

    def Update(self, fElapsed) -> "VOID": ...
    def SwitchDialog(self, bOpen) -> "RwInt32": ...
    def SwitchDialog(self, iDialog) -> "RwBool": ...  #/< 사이드 다이얼로그를 열거나 닫는다

    def OpenDefaultDialog(self) -> "VOID": ...
    def OpenDialog(self, iSideDialog, bPlaySound=True) -> "RwBool": ...

    def CloseDialog(self, iSideDialog, bPlaySound=True) -> "RwBool": ...
    def CloseAll(self) -> "VOID": ...

    def GetDialogInfo(self, iSideDialog) -> "DialogInfo": ...
    def GetDialog(self, iSideDialog) -> "CNtlPLGui": ...

    def IsOpenDialog(self, iSideDialog) -> "RwBool": ...
    def IsConcealDialg(self, iSideDialog) -> "RwBool": ...
    def IsDefaultDialog(self, iSideDialog) -> "RwBool": ...
    def IsEventDialog(self, iSideDialog) -> "RwBool": ...
    def IsNormalDialog(self, iSideDialog) -> "RwBool": ...
    #// Test Func		/// woosungs_test 20090723
    def GetpDialogTEST(self, szFrmFileName) -> "CNtlPLGui* const": ...
    def ShowDialogTEST(self, iDialog, bOpen=True) -> "RwBool": ...
    def ShowAllDialogTEST(self, bOpen=True) -> "VOID": ...
    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def IsAttribute(self, iSideDialog, uiFlag) -> "RwBool": ...

    def PlayOpenSound(self, iSideDialog) -> "VOID": ...
    def PlayCloseSound(self, iSideDialog) -> "VOID": ...

    def RegisterAttribute(self) -> "VOID": ...

    def OnMove(self, iOldX, iOldY) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CSideDialogManager" = None

    self.m_slotMove: "gui.CSlot" = None

    self.m_mapDialog: "MAP_SDIALOG" = None  #/< 등록된 다이얼로그들의 포인터 모음
    self.m_mapPresentDialog: "MAP_PRESENTATION" = None  #/< 현재 보여지고 있는 다이얼로그의 정보

    self.m_mapAttribute: "MAP_ATTRIBUTE" = None

def GetSideDialogManager() -> "CSideDialogManager":
    return CSideDialogManager.GetInstance()

# template <class Callbackclass>  (duck typing has entered the chat)
def RegistDialog(self, iSideDialog, pDialog, bOpen) -> "VOID":
    info: "DialogInfo" = None

    info.pDialog = pDialog
    info.pCallSwitch = NTL_NEW CNtlCallbackWidget1bool<Callbackclass>(Callbackclass(pDialog), callback)

    m_mapDialog[iSideDialog] = info

    info.pDialog.GetDialog().SetPriority(dDIALOGPRIORITY_SIDE_DIALOG)
