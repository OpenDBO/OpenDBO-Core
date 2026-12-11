# -*- coding: utf-8 -*-
"""
DboClient/Tool/AutoPatchTool/AutoPatchToolDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/AutoPatchTool/AutoPatchToolDlg.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# AutoPatchToolDlg.h : header file
#

# pragma once: Python only imports a module once, so this is now a feature


# CAutoPatchToolDlg dialog
class CAutoPatchToolDlg(CDialog):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # standard constructor

    # Dialog Data
    class AnonymousEnum6604(IntEnum):
        IDD = IDD_AUTOPATCHTOOL_DIALOG

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    self.m_strCmd: "CString" = None

    # Implementation
    # protected:  (we are all consenting adults here)
    self.m_hIcon: "HICON" = None

    # Generated message map functions
    def OnInitDialog(self) -> "BOOL": ...
    def OnSysCommand(self, nID, lParam) -> "afx_msg void": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnQueryDragIcon(self) -> "afx_msg HCURSOR": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
