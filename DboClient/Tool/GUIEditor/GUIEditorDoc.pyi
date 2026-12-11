# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/GUIEditorDoc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/GUIEditorDoc.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# GUIEditorDoc.h : CGUIEditorDoc 클래스의 인터페이스
#
# pragma once: Python only imports a module once, so this is now a feature

from DataManager import *  # noqa: F403 (it is fine)

class CGUIEditorDoc(CDocument):
    # protected:  (we are all consenting adults here)  # serialization에서만 만들어집니다.
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # 특성
        # public:  (we are all consenting adults here)
    def GetDataManager(self) -> "CDataManager":
        return m_DataManager

    # 작업
    # public:  (we are all consenting adults here)

    # 재정의
    # public:  (we are all consenting adults here)
    def OnNewDocument(self) -> "BOOL": ...
    def Serialize(self, ar) -> None: ...

    # 구현
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)
    self.m_DataManager: "CDataManager" = None

    # 메시지 맵 함수를 생성했습니다.
    # protected:  (we are all consenting adults here)
    def OnFileOpen(self) -> "afx_msg void": ...
    def OnFileSave(self) -> "afx_msg void": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    g_pDocument: "CGUIEditorDoc" = None
