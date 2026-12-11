# -*- coding: utf-8 -*-
"""
DboClient/Tool/CJIRegistryEditor/CJIRegistryEditor.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/CJIRegistryEditor/CJIRegistryEditor.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# CJIRegistryEditor.h : PROJECT_NAME 응용 프로그램에 대한 주 헤더 파일입니다.
#

# pragma once: Python only imports a module once, so this is now a feature

# #ifndef __AFXWIN_H__  (preprocessor? i barely know her)
# #error "PCH에 대해 이 파일을 포함하기 전에 'stdafx.h'를 포함합니다."
# #endif

from resource.h__.._주_기호입니다. import *  # noqa: F403 (it is fine)


# CCJIRegistryEditorApp:
# 이 클래스의 구현에 대해서는 CJIRegistryEditor.cpp을 참조하십시오.
#

class CCJIRegistryEditorApp(CWinApp):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # 재정의입니다.
    # public:  (we are all consenting adults here)
    def InitInstance(self) -> "BOOL": ...

    # 구현입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    theApp: "CCJIRegistryEditorApp" = None
