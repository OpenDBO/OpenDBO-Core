# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureBuild/TextureBuild.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TextureBuild/TextureBuild.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# #ifndef __AFXWIN_H__  (preprocessor? i barely know her)
# #error PCH에서 이 파일을 포함하기 전에 'stdafx.h'를 포함하십시오.
# #endif

from resource.h__.._주_기호입니다. import *  # noqa: F403 (it is fine)
from ConverterDirectX import *  # noqa: F403 (it is fine)

# CTextureBuildApp:
# 이 클래스의 구현에 대해서는 TextureBuild.cpp을 참조하십시오.
#

class CTextureBuildApp(CWinApp):
    # protected:  (we are all consenting adults here)
    self.m_Converter: "CConverterDirectX" = None

    # public:  (we are all consenting adults here)
    def GetConverter(self) -> "CConverterDirectX":
        return &m_Converter


    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # 재정의입니다.
    # public:  (we are all consenting adults here)
    def InitInstance(self) -> "BOOL": ...

    # 구현입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    theApp: "CTextureBuildApp" = None
