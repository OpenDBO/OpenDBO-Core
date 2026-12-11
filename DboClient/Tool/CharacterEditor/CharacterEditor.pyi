# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/CharacterEditor.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/CharacterEditor/CharacterEditor.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# CharacterEditor.h : CharacterEditor 응용 프로그램에 대한 주 헤더 파일
#
# pragma once: Python only imports a module once, so this is now a feature

# #ifndef __AFXWIN_H__  (preprocessor? i barely know her)
# #error PCH에서 이 파일을 포함하기 전에 'stdafx.h'를 포함하십시오.
# #endif

from resource.h_______.._주_기호 import *  # noqa: F403 (it is fine)


# CCharacterEditorApp:
# 이 클래스의 구현에 대해서는 CharacterEditor.cpp을 참조하십시오.
#
from DboCharacterApplication import *  # noqa: F403 (it is fine)
from AnimationTreeDialog import *  # noqa: F403 (it is fine)
from AnimationSetDialog import *  # noqa: F403 (it is fine)
class CCharacterEditorApp(CWinApp):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # public:  (we are all consenting adults here)
    self.m_DboApplication: "CDboCharacterApplication" = None

    self.m_pAnimationTreeDialog: "CAnimationTreeDialog" = None
    self.m_pAnimationSetDialog: "CAnimationSetDialog" = None
    # 재정의
    # public:  (we are all consenting adults here)
    def InitInstance(self) -> "BOOL": ...

    # 구현
    def OnAppAbout(self) -> "afx_msg void": ...
    def DECLARE_MESSAGE_MAP(self):
        def OnIdle(self, lCount) -> "BOOL": ...
    def ExitInstance(self) -> "int": ...


    def OnAssetNew(self) -> "afx_msg void": ...
    def OnAssetOpen(self) -> "afx_msg void": ...
    def OnAssetSave(self) -> "afx_msg void": ...

theApp: "CCharacterEditorApp" = None
