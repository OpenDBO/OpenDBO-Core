# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLSkinDlg_Dev.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLSkinDlg_Dev.h` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLSkinDlg_Dev.h
* Author :
    pass  # TODO(snake): port the rest of this
* Copyright : (주) NTL
* Date :
    pass  # TODO(snake): port the rest of this
* Abstract :
    pass  # TODO(snake): port the rest of this
*****************************************************************************
* Desc : Skin of the NTL publisher.
*
*****************************************************************************/


# pragma once: Python only imports a module once, so this is now a feature


from resource import *  # noqa: F403 (it is fine)
from DLSkinBaseDlg import *  # noqa: F403 (it is fine)
from Explorer_information import *  # noqa: F403 (it is fine)
from OutputBox import *  # noqa: F403 (it is fine)
from ImageTextButton import *  # noqa: F403 (it is fine)


#////////////////////////////////////////////////////////////////////////
#
# CDLSkinDlg_Dev
#
#////////////////////////////////////////////////////////////////////////


class CDLSkinDlg_Dev(CDLSkinBaseDlg):
    # public:  (we are all consenting adults here)
    MAX_PROGRESS_RANGE = (1000)

    # protected:  (we are all consenting adults here)
    self.m_ctrExplorerInfo: "CExplorer_information" = None
    self.m_ctrDownload: "COutputBox" = None
    self.m_ctrPatch: "COutputBox" = None
    self.m_ctrDownloadInfo: "COutputBox" = None
    self.m_ctrLog: "COutputBox" = None
    self.m_ctrCancel: "CImageTextButton" = None
    self.m_ctrGameStart: "CImageTextButton" = None
    self.m_ctrGameIntegrity: "CImageTextButton" = None
    self.m_ctrOption: "CImageTextButton" = None

    self.m_nIDDownloadProgress: "int" = None
    self.m_nIDPatchProgress: "int" = None

    self.m_hIcon: "HICON" = None

    self.m_uiTotalFilesInUpdateFile: "int" = None
    self.m_uiCurFilesInUpdateFile: "int" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def CreateDlg(self) -> "bool": ...

    def DLMessageProc(self, eMsg, pData) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...
    def OnInitDialog(self) -> "BOOL": ...
    def DestroyWindow(self) -> "BOOL": ...

    def OnPaint(self) -> "afx_msg void": ...
    def OnQueryDragIcon(self) -> "afx_msg HCURSOR": ...
    def OnClose(self) -> "afx_msg void": ...
    def OnBnClickedDevGameStart(self) -> "afx_msg void": ...
    def OnBnClickedDevCancel(self) -> "afx_msg void": ...
    def OnBnClickedDevIntegrityCheck(self) -> "afx_msg void": ...
    def OnBnClickedDevOption(self) -> "afx_msg void": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
