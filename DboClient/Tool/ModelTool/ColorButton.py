# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/ColorButton.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool/ColorButton.cpp` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ColorButton.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from ColorButton import *  # noqa: F403 (it is fine)
from ..colorbutton import *  # noqa: F403 (it is fine)


# CColorButton

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self):
        m_Color = RGB(255, 255, 255)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():



        # CColorButton 메시지 처리기입니다.

        def DrawItem(self, lpDrawItemStruct) -> None:
            # TODO:  지정된 항목을 그리는 코드를 추가합니다.
            pDC = CDC.FromHandle(lpDrawItemStruct.hDC)

            DWORD r, g, b

            r = (m_Color >> 16) & 0xff
            g = (m_Color >> 8) & 0xff
            b = m_Color & 0xff

            pDC.FillSolidRect(&(lpDrawItemStruct.rcItem), m_Color)


def SetColor(self, r, g, b) -> None:
    m_Color = RGB(r, g, b)
