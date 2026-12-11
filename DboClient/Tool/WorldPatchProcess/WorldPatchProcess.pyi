# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldPatchProcess/WorldPatchProcess.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldPatchProcess/WorldPatchProcess.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# WorldPatchProcess.h : PROJECT_NAME 응용 프로그램에 대한 주 헤더 파일입니다.
#

dGET_APP = lambda : (theApp)
dGET_DLG = lambda : (((theApp).m_pMainWnd))

# pragma once: Python only imports a module once, so this is now a feature

# #ifndef __AFXWIN_H__  (preprocessor? i barely know her)
# #error "PCH에 대해 이 파일을 포함하기 전에 'stdafx.h'를 포함합니다."
# #endif

from resource.h__.._주_기호입니다. import *  # noqa: F403 (it is fine)

# CWorldPatchProcessApp:
# 이 클래스의 구현에 대해서는 WorldPatchProcess.cpp을 참조하십시오.
#

class CWorldPatchProcessApp(CWinApp):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # 재정의입니다.
    # public:  (we are all consenting adults here)
    def InitInstance(self) -> "BOOL": ...

    # 구현입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    theApp: "CWorldPatchProcessApp" = None
