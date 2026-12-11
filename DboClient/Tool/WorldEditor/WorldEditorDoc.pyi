# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/WorldEditorDoc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/WorldEditorDoc.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# WorldEditorDoc.h : CWorldEditorDoc 클래스의 인터페이스
#


# pragma once: Python only imports a module once, so this is now a feature

class CWorldEditorDoc(CDocument):
    # protected:  (we are all consenting adults here)  # serialization에서만 만들어집니다.
    def __init__(self): ...

    def OnFileSave(self) -> "afx_msg void": ...
    def OnFileSaveAs(self) -> "afx_msg void": ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # 특성
        # public:  (we are all consenting adults here)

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

    # 메시지 맵 함수를 생성했습니다.
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
