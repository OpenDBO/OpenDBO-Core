# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/Venus.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/Venus.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Venus.h : Venus 응용 프로그램에 대한 주 헤더 파일
#
# pragma once: Python only imports a module once, so this is now a feature

# #ifndef __AFXWIN_H__  (preprocessor? i barely know her)
# #error PCH에서 이 파일을 포함하기 전에 'stdafx.h'를 포함하십시오.
# #endif

from resource.h_______.._주_기호 import *  # noqa: F403 (it is fine)


# CVenusApp:
# 이 클래스의 구현에 대해서는 Venus.cpp을 참조하십시오.
#

class CVenusApp(CWinApp):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    def DeleteVenus(self) -> None: ...

    self.m_bInitialize: "BOOL" = None

    # 재정의
    # public:  (we are all consenting adults here)
    def InitInstance(self) -> "BOOL": ...

    # 구현
    def DECLARE_MESSAGE_MAP(self):
        def OnIdle(self, lCount) -> "BOOL": ...

theApp: "CVenusApp" = None

def gMainApp() -> "CVenusApp":
    return &theApp
    #	CGaiaApp* pMainApp = (CGaiaApp*)AfxGetApp();
    #	return pMainApp;
