# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/InfomationPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/2DParticleEditor/InfomationPane.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from resource import *  # noqa: F403 (it is fine)

# CInfomationPane 폼 뷰입니다.

class CInfomationPane(CResizeFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum2175(IntEnum):
        IDD = IDD_INFOMATION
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
    def SetClientMouse(self, nX, nY) -> None: ...
    def SetParticleMouse(self, nX, nY) -> None: ...
    def SetResolution(self, nWidth, nHeight) -> None: ...

    self.m_pInstance: "CInfomationPane" = None
    def GetInstance(self) -> "CInfomationPane":
        return m_pInstance

    # public:  (we are all consenting adults here)
    self.m_szClientMouseX: "CString" = None  #/< 클라이언트 영역 ( 0 ~ View 사이즈 )
    self.m_szClientMouseY: "CString" = None
    self.m_szParticleMouseX: "CString" = None  #/< 파티클 영역 ( Offset값을 포함한 )
    self.m_szParticleMouseY: "CString" = None
    self.m_szResolutionWidth: "CString" = None
    self.m_szResoultionHeight: "CString" = None

    # protected:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...

def GetInfomationPane() -> "CInfomationPane":
    return CInfomationPane.GetInstance()
