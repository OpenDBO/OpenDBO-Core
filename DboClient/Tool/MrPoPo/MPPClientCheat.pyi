# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/MPPClientCheat.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/MrPoPo/MPPClientCheat.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)

#
# \ingroup MrPoPo
# \brief 클라이언트의 치트키들을 실행시키는 클래스
#
# \date 2008-09-04
# \author agebreak
class CMPPClientCheat(CFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum3040(IntEnum):
        IDD = IDD_MPPCLIENTCHEAT
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...
    def OnBnClickedBtElapsed(self) -> "afx_msg void": ...
    def OnBnClickedBtDumpConsole(self) -> "afx_msg void": ...
    def OnBnClickedBtDumpGui(self) -> "afx_msg void": ...
    def OnBnClickedBtDumpFile(self) -> "afx_msg void": ...
    def OnBnClickedDumpTarget(self) -> "afx_msg void": ...
    def OnBnClickedDumpReg(self) -> "afx_msg void": ...
    def OnBnClickedDumpUnreg(self) -> "afx_msg void": ...
    def OnBnClickedBtLowspecChar(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    self.m_edElapsed: "CEdit" = None
    self.m_cbDump: "CComboBox" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedBtLowspecEffect(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedBtLowspecMesh(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedBtLowspecDecal(self) -> "afx_msg void": ...
