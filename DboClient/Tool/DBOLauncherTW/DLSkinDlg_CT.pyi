# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/DLSkinDlg_CT.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/DLSkinDlg_CT.h` (83 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : DLSkinDlg_CT.h
* Author :
    pass  # TODO(snake): port the rest of this
* Copyright : (주) NTL
* Date :
    pass  # TODO(snake): port the rest of this
* Abstract :
    pass  # TODO(snake): port the rest of this
*****************************************************************************
* Desc : Skin of the Cayenne (CT_TW / CT_HK) publisher.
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
# CDLSkinDlg_CT
#
#////////////////////////////////////////////////////////////////////////


class CDLSkinDlg_CT(CDLSkinBaseDlg):
    # public:  (we are all consenting adults here)
    CT_MAX_PROGRESS_RANGE = (1000)

    # protected:  (we are all consenting adults here)
    self.m_ctrExplorerInfo: "CExplorer_information" = None

    self.m_ctrDownload: "COutputBox" = None
    self.m_ctrVersionInfo: "COutputBox" = None
    self.m_ctrPatch: "COutputBox" = None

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

    def ShowVersion(self, strClientVer, strDate, strLauncherVer) -> None: ...

    def OnPaint(self) -> "afx_msg void": ...
    def OnQueryDragIcon(self) -> "afx_msg HCURSOR": ...
    def OnClose(self) -> "afx_msg void": ...
    def OnNcHitTest(self, point) -> "afx_msg LRESULT": ...
    def OnBnClickedCTGameStart(self) -> "afx_msg void": ...
    def OnBnClickedCTCancel(self) -> "afx_msg void": ...
    def OnBnClickedCTIntegrityCheck(self) -> "afx_msg void": ...
    def OnBnClickedCTOption(self) -> "afx_msg void": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
