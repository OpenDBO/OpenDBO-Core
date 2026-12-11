# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/stdafx.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool/stdafx.cpp` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.cpp : source file that includes just the standard includes
# ModelTool.pch will be the pre-compiled header
# stdafx.obj will contain the pre-compiled type information

from stdafx import *  # noqa: F403 (it is fine)


# 생성자 : 반드시 윈도우 핸들을 인자로 설정해야 한다
def __init__(self, hWnd):
    # 멤버 변수 초기화
    m_hWnd = hWnd
    m_pGraphics = None
    m_pMemBmp = None

    rcClient: "CRect" = None
    .GetClientRect(hWnd, rcClient)

    # 메모리 비트맵을 생성한다
    m_pMemBmp = Bitmap(rcClient.Width(), rcClient.Height())
    # 메모리 비트맵에 그래픽을 출력할 수 있는 Graphics 객체를 생성한다
    m_pGraphics = Graphics.FromImage(m_pMemBmp)



# 소멸자 : 버퍼에 출력된 그래픽을 화면에 출력한다
def __del__(self):

    # 만약 객체들이 생성되어 있다면
    if m_pGraphics and m_pMemBmp:
        # 윈도우의 DC를 얻는다
        hDC = .GetDC(m_hWnd)
        # 윈도우의 화면 Graphics 객체를 생성한다
        Graphics graphics(hDC)

        # 화면 Graphics 객체를 사용하여 메모리 비트맵의 내용을 복사하여 캐쉬 비트맵을 생성한다
        pCachedBmp = CachedBitmap(m_pMemBmp, graphics)

        # 캐쉬 비트맵을 화면에 출력한다
        graphics.DrawCachedBitmap(pCachedBmp, 0, 0)

        # 캐쉬 비트맵을 제거한다
        del pCachedBmp
        # DC를 반환한다
        .ReleaseDC(m_hWnd, hDC)

    # 객체들을 제거한다
    if m_pGraphics:
        del m_pGraphics
    if m_pMemBmp:
        del m_pMemBmp
