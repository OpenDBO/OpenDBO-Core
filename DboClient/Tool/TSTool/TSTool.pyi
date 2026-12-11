# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSTool.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/TSTool.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# TSTool.h : TSTool 응용 프로그램에 대한 주 헤더 파일
#
# pragma once: Python only imports a module once, so this is now a feature

# #ifndef __AFXWIN_H__  (preprocessor? i barely know her)
# #error "include 'stdafx.h' before including this file for PCH"
# #endif

from resource.h_______.._주_기호입니다. import *  # noqa: F403 (it is fine)


# CTSApp:
# 이 클래스의 구현에 대해서는 TSTool.cpp을 참조하십시오.
#

CTSTableMng = object  # forward declaration (python: "what is a forward declaration")

class CTSApp(CWinApp):
    # protected:  (we are all consenting adults here)

    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # public:  (we are all consenting adults here)

    # 재정의입니다.
    # public:  (we are all consenting adults here)
    def InitInstance(self) -> "BOOL": ...
    def ExitInstance(self) -> "int": ...
    def Run(self) -> "int": ...

    # 구현입니다.
    def OnAppAbout(self) -> "afx_msg void": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    theApp: "CTSApp" = None
