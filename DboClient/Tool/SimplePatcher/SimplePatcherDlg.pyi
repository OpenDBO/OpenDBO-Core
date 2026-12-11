# -*- coding: utf-8 -*-
"""
DboClient/Tool/SimplePatcher/SimplePatcherDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/SimplePatcher/SimplePatcherDlg.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SimplePatcherDlg.h : header file
#

# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)
from resource import *  # noqa: F403 (it is fine)


CLocalConfig = object  # forward declaration (python: "what is a forward declaration")
CPatchHistory = object  # forward declaration (python: "what is a forward declaration")
CPatcher = object  # forward declaration (python: "what is a forward declaration")


class CSimplePatcherDlg(CDialog):
    # public:  (we are all consenting adults here)
    class AnonymousEnum2219(IntEnum):
        IDD = IDD_SIMPLEPATCHER_DIALOG

    class AnonymousEnum8011(IntEnum):
        ePROGRESS_RANGE = 10000

    # protected:  (we are all consenting adults here)
    self.m_hIcon: "HICON" = None
    self.m_ctrProgress: "CProgressCtrl" = None

    self.m_pLocalConfig: "CLocalConfig" = None
    self.m_pPatchHistory: "CPatchHistory" = None
    self.m_pPatcher: "CPatcher" = None

    self.m_nPatchTotalCnt: "int" = None
    self.m_nPatchCurCnt: "int" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # standard constructor

    # public:  (we are all consenting adults here)
    def PatchBegin(self, nPatchCnt) -> None: ...
    def PatchUpdate(self) -> None: ...
    def PatchEnd(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def UpdateProgress(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support
    def DestroyWindow(self) -> "BOOL": ...

    # protected:  (we are all consenting adults here)
    # Generated message map functions
    def OnInitDialog(self) -> "BOOL": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnQueryDragIcon(self) -> "afx_msg HCURSOR": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def OnBnClickedSimplepatcherPatchStart(self) -> "afx_msg void": ...
    def OnCancel(self) -> None: ...
