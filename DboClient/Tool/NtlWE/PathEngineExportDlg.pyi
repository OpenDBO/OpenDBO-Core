# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PathEngineExportDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PathEngineExportDlg.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)

class CPathEngineExportDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum4899(IntEnum):
        IDD = IDD_PATH_ENGINE_EXPORT

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def InitializeWorldData(self) -> None: ...

    def OnBnClickedBtnWorldPath(self) -> "afx_msg void": ...
    def OnBnClickedBtnExportPath(self) -> "afx_msg void": ...

    # protected:  (we are all consenting adults here)
    self.m_strWorldPath: "CString" = None
    self.m_strExportPath: "CString" = None
    self.m_strWorldName: "CString" = None
    self.m_strCrossFieldCntOfGroup: "CString" = None
    self.m_strOverlapSize: "CString" = None
    self.m_strAgency: "CString" = None
    self.m_strWorldID: "CString" = None
    self.m_NtlWorldParam: "sNtlWorldParam" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedBtnPathEngineDataExport(self) -> "afx_msg void": ...
