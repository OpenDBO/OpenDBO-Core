# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/GDIPlusDBuffer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/GDIPlusDBuffer.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import gdiplus  # surely this is on PyPI
from Gdiplus import *

# GDI+용 더블 버퍼링 클래스
class CGDIPlusDBuffer:
    self.m_hWnd: "HWND" = None  # 더블 버퍼링을 실행할 윈도우 핸들
    self.m_pGraphics: "Graphics" = None  # 더블 버퍼링용 Graphics 포인터
    self.m_pMemBmp: "Bitmap" = None  # 메모리 비트맵 포인터

    # public:  (we are all consenting adults here)
    # 생성자 : 반드시 윈도우 핸들을 인자로 설정해야 한다
    def __init__(self, hWnd): ...


    # 소멸자 : 버퍼에 출력된 그래픽을 화면에 출력한다
    def __del__(self): ...


    # 더블 버퍼링용 Graphics 포인터를 리턴하는 함수
    def GetGraphics(self) -> "Graphics":
        return m_pGraphics
