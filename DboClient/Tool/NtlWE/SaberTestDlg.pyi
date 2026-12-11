# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/SaberTestDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/SaberTestDlg.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)


# CSaberTestDlg 대화 상자입니다.

class CSaberTestDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum5564(IntEnum):
        IDD = IDD_SABER_TEST_DLG

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def InitializeWorldData(self) -> None: ...

    # protected:  (we are all consenting adults here)
    #void	TerrainTextrueCombine(RwUInt32 iSectorIdx);

    # public:  (we are all consenting adults here)
    self.m_strTest1: "CString" = None
    self.m_strTest2: "CString" = None

    def OnBnClickedButton6(self) -> "afx_msg void": ...
    def OnBnClickedButton7(self) -> "afx_msg void": ...
    def OnBnClickedButton8(self) -> "afx_msg void": ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
