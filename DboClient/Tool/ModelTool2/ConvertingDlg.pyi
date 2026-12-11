# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/ConvertingDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/ConvertingDlg.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)


# CConvertingDlg dialog

class CConvertingDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    class EConverState(IntEnum):
        LOAD_CHARACTER = auto()
        LOAD_ITEM = auto()
        LOAD_OBJECT = auto()
        SAVE_DATA = auto()
        SAVE_COMPLETE = auto()
        SAVE_FAIL = auto()
        UPDATE_CHAR = auto()
        UPDATE_OBJ = auto()
        UPDATE_ITEM = auto()

    class EConvertType(IntEnum):
        CONVERT_BIN = auto()
        CONVERT_ENC_BIN = auto()
        CONVERT_UPDATE_PROP = auto()

    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # standard constructor
    def __del__(self): ...

    # Dialog Data
    class AnonymousEnum7006(IntEnum):
        IDD = IDD_CONVERTDLG

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def SetState(self, eState) -> None: ...
    def ConvertBinary(self, pParam) -> "DWORD WINAPI": ...
    def PropDataResave(self, pParam) -> "DWORD WINAPI": ...  #/< 프로퍼티만 업데이트하여 스크립트에 저장한다.

    def UpdateAnimData(self, szName, pAnimTable) -> "RwBool": ...  #/< 애니메이션 정보를 Update한다. (duration time)
    def CheckAnimEventTime(self, szName, pAnimData) -> None: ...  #/< 애니메이션 플레이 시간보다 더 늦은 이벤트가 있는지 체크한다.

    # public:  (we are all consenting adults here)
    def OnShowWindow(self, bShow, nStatus) -> "afx_msg void": ...

    def LoadPropertyAll(self) -> "RwBool": ...

    # public:  (we are all consenting adults here)
    self.m_msgEdit: "CEdit" = None
    self.m_progress: "CProgressCtrl" = None
    self.m_okButton: "CButton" = None
    self.m_eType: "EConvertType" = None
    # public:  (we are all consenting adults here)
    self.m_reLog: "CRichEditCtrl" = None
