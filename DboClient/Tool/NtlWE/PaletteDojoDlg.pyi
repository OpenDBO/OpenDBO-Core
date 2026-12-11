# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteDojoDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteDojoDlg.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)
from NtlMtXml import *  # noqa: F403 (it is fine)

from NtlPLDojo import *  # noqa: F403 (it is fine)

# CPaletteDojoDlg 대화 상자입니다.

class CPaletteDojoDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum1566(IntEnum):
        IDD = IDD_ORNAMENT_DOJO

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def InitializeWorldData(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...

    # public:  (we are all consenting adults here)
    def OnBnClickedOk(self) -> "afx_msg void": ...
    def OnBnClickedCancel(self) -> "afx_msg void": ...

    def OnTvnSelchangedTree(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnLbnSelchangeListLevel(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    def UpdatePropertyData(self, pEntity) -> None: ...

    def InsertItemRecursive(self, pItemNode, hParentItem) -> None: ...

    def UpdatePreview(self) -> None: ...
    def RenderPreview(self) -> None: ...

    def GetCreateParam(self, pEntity) -> "SPLDojoCreateParam": ...


    # public:  (we are all consenting adults here)
    self.m_pPLDojoCur: "CNtlPLDojo" = None
    self.m_sDojoCreateParam: "SPLDojoCreateParam" = None

    self.m_hRoot: "HTREEITEM" = None
    self.m_TreeOrnament: "CTreeCtrl" = None
    self.m_listLevel: "CListBox" = None

    self.m_strTapMovementEdit: "CString" = None
    self.m_strRotTabValue: "CString" = None
    self.m_StrScaleValue: "CString" = None
    self.m_CurDoodadScaleX: "CString" = None
    self.m_CurDoodadScaleY: "CString" = None
    self.m_CurDoodadScaleZ: "CString" = None
