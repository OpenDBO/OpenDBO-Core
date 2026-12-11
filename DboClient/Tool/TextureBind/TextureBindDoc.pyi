# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureBind/TextureBindDoc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TextureBind/TextureBindDoc.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# TextureBindDoc.h : CTextureBindDoc 클래스의 인터페이스
#


# pragma once: Python only imports a module once, so this is now a feature


class CTextureBindDoc(CDocument):
    # protected:  (we are all consenting adults here)  # serialization에서만 만들어집니다.
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # 특성입니다.
        # public:  (we are all consenting adults here)

    # 작업입니다.
    # public:  (we are all consenting adults here)

    # 재정의입니다.
    # public:  (we are all consenting adults here)
    def OnNewDocument(self) -> "BOOL": ...
    def Serialize(self, ar) -> None: ...

    # 구현입니다.
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)

    # 생성된 메시지 맵 함수
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
