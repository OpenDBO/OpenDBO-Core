# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/FileNewDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/FileNewDlg.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)


# CFileNewDlg 대화 상자입니다.

class CFileNewDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum5352(IntEnum):
        IDD = IDD_FILE_NEW

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...

    # private:  (we are all consenting adults here)
    def Update(self) -> None: ...

    # public:  (we are all consenting adults here)
    def OnEnChangeWorldHeightFieldNum(self) -> "afx_msg void": ...
    def OnEnChangeWorldSectorTileSize(self) -> "afx_msg void": ...
    def OnEnChangeWorldSectorTileNum(self) -> "afx_msg void": ...
    def OnEnChangeWorldFieldSectorNum(self) -> "afx_msg void": ...
    def OnEnChangeWorldTexAddr(self) -> "afx_msg void": ...
    def OnEnChangeWorldBlockSize(self) -> "afx_msg void": ...
    def OnBnClickedLoadRaw(self) -> "afx_msg void": ...

    def OnCbnSelchangeSkyType(self) -> "afx_msg void": ...
    def OnCbnSelchangeWorldType(self) -> "afx_msg void": ...
    def OnBnClickedOk(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    self.m_RAWFileName: "CString" = None
    self.m_SkyTypeIdxCombo: "CComboBox" = None
    self.m_WorldTypeCombo: "CComboBox" = None

    self.m_WorldHeightfieldNum: "CEdit" = None
    self.m_WorldSectorTileSize: "CEdit" = None
    self.m_WorldSectorTileNum: "CEdit" = None
    self.m_WorldFieldSectorNum: "CEdit" = None
    self.m_WorldTexAddr: "CEdit" = None
    self.m_WorldBlockSize: "CEdit" = None

    self.m_IsDialogInitialize: "bool" = None
