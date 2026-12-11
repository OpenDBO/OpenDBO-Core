# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/FieldSoundPropDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/FieldSoundPropDlg.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)

dFSP_EXPORT_SOUND_BGM = 0x00000001
dFSP_EXPORT_SOUND_ENV = 0x00000002
dFSP_EXPORT_SOUND_SHARE = 0x00000003


# CFieldSoundPropDlg 대화 상자입니다.

class CFieldSoundPropDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum4312(IntEnum):
        IDD = IDD_ATTR_FIELD_SOUND

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...

    def OnBnClickedOk(self) -> "afx_msg void": ...
    def OnBnClickedCancel(self) -> "afx_msg void": ...
    def OnBnClickedButtonExportBgm(self) -> "afx_msg void": ...
    def OnBnClickedButtonExportEnv(self) -> "afx_msg void": ...
    def OnBnClickedButtonExportShare(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    def SetBGMData(self, iIdx) -> None: ...
    def SetENVData(self, iIdx) -> None: ...
    def SetShareData(self, iArrayIdx, iIdx) -> None: ...

    def ExportFieldSound(self, iExportType, iIdx) -> None: ...

    # public:  (we are all consenting adults here)
    self.m_cbBGMSound: "CComboBox" = None
    self.m_cbENVSound: "CComboBox" = None
    self.m_cbShareSound = [None] * 5  # was CComboBox[5]
