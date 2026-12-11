# -*- coding: utf-8 -*-
"""
DboClient/Tool/PackEditor/PackEditorDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/PackEditor/PackEditorDlg.h` (93 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PackEditorDlg.h : header file
#

# pragma once: Python only imports a module once, so this is now a feature

from NotifyDlg import *  # noqa: F403 (it is fine)
from afxcmn import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)

from NtlPLResourcePack import *  # noqa: F403 (it is fine)


EXPORT_TIMER_ID = 20

PACK_USER_MASTER_ALL = 0
PACK_USER_MASTER_PACK = 1
PACK_USER_MASTER_UNPACK = 2


# CPackEditorDlg dialog
class CPackEditorDlg(CDialog):
    # Construction
    # public:  (we are all consenting adults here)

    self.m_hThread: "HANDLE" = None
    self.m_uiThreaID: "int" = None

    self.m_byPackUserLevel: "BYTE" = None
    self.m_bThreadExport: "BOOL" = None
    self.m_nResult: "INT" = None
    self.m_dwPackTime: "DWORD" = None

    self.m_bUnPack: "BOOL" = None
    self.m_byPackType: "BYTE" = None

    self.m_dlgNotify: "CNotifyDlg" = None

    def CreateThread(self) -> None: ...
    def DeleteThread(self) -> None: ...

    def PackExport(self, pParam) -> "int __stdcall": ...

    def EnableAll(self) -> None: ...
    def DisableAll(self) -> None: ...

    def UpdateNotifyWindow(self) -> None: ...

    def MakePackNotify(self, uiNotifyString, uiPersent) -> "int": ...

    def __init__(self, pParent=None): ...  # standard constructor

    # Dialog Data
    class AnonymousEnum9625(IntEnum):
        IDD = IDD_PACKEDITOR_DIALOG

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support


    # Implementation
    # protected:  (we are all consenting adults here)
    self.m_hIcon: "HICON" = None

    # Generated message map functions
    def OnInitDialog(self) -> "BOOL": ...
    def OnSysCommand(self, nID, lParam) -> "afx_msg void": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnQueryDragIcon(self) -> "afx_msg HCURSOR": ...
    def DECLARE_MESSAGE_MAP(self):

        def ExportPack(self, eType) -> None: ...
    # public:  (we are all consenting adults here)
    def OnBnClickedBtnTextureExport(self) -> "afx_msg void": ...
    def OnTimer(self, nIDEvent) -> "afx_msg void": ...
    def OnBnClickedCancel(self) -> "afx_msg void": ...
    def OnDestroy(self) -> "afx_msg void": ...
    def OnBnClickedBtnObjectExport(self) -> "afx_msg void": ...
    def OnBnClickedBtnTerrainExport(self) -> "afx_msg void": ...
    def OnBnClickedBtnGuiExport(self) -> "afx_msg void": ...
    def OnBnClickedBtnFlashExport(self) -> "afx_msg void": ...
    def OnBnClickedBtnSoundExport(self) -> "afx_msg void": ...
    def OnBnClickedBtnLanguageExport(self) -> "afx_msg void": ...
    def OnBnClickedBtnScriptExport(self) -> "afx_msg void": ...
    def OnBnClickedBtnTableExport(self) -> "afx_msg void": ...
    def OnBnClickedBtnPropertyExport(self) -> "afx_msg void": ...

    def OnBnClickedBtnUnpack(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    self.m_ctrlPackPersent: "CProgressCtrl" = None
    self.m_ctrlPackNotify: "CStatic" = None
