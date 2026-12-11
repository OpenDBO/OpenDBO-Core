# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/WeatherDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/WeatherDlg.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)


# WeatherDlg 대화 상자입니다.

class CWeatherDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum9918(IntEnum):
        IDD = IDD_ATTR_WEATHER

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):

        def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def OnInitDialog(self) -> "BOOL": ...

    # public:  (we are all consenting adults here)
    self.m_cbWeather = [None] * 5  # was CComboBox[5]

    # protected:  (we are all consenting adults here)
    def SelectCbWeather(self, pNtlFieldProp) -> None: ...
    def UpdateCbWeather(self) -> "RwBool": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedOk(self) -> "afx_msg void": ...
    def OnBnClickedRefresh(self) -> "afx_msg void": ...
