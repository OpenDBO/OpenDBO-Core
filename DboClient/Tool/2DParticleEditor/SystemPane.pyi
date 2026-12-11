# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/SystemPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/2DParticleEditor/SystemPane.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from resource import *  # noqa: F403 (it is fine)

# CSystemPane 폼 뷰입니다.

class CSystemPane(CResizeFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum9853(IntEnum):
        IDD = IDD_SYSTEMPANE
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    self.m_pInstance: "CSystemPane" = None
    def GetInstance(self) -> "CSystemPane":
        return m_pInstance

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def SetBackData(self, pBackName, nOffSetX, nOffsetY) -> None: ...

    self.m_szBackName: "CString" = None  #/< File Name
    self.m_szOffsetX: "CString" = None  #/< Offset X
    self.m_szOffsetY: "CString" = None  #/< Offset Y

    def OnBnClickedSystemBackFind(self) -> "afx_msg void": ...
    def OnBnClickedSystemApply(self) -> "afx_msg void": ...

def GetSystemPane() -> "CSystemPane":
    return CSystemPane.GetInstance()
