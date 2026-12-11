# -*- coding: utf-8 -*-
"""
DboClient/Tool/Chaoz/ChaozDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Chaoz/ChaozDlg.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ChaozDlg.h : 헤더 파일
#

# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)


# CChaozDlg 대화 상자
class CChaozDlg(CDialog):
    # 생성입니다.
    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.

    # 대화 상자 데이터입니다.
    class AnonymousEnum6073(IntEnum):
        IDD = IDD_CHAOZ_DIALOG

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.


    # 구현입니다.
    # protected:  (we are all consenting adults here)
    self.m_hIcon: "HICON" = None

    # 생성된 메시지 맵 함수
    def OnInitDialog(self) -> "BOOL": ...
    def OnSysCommand(self, nID, lParam) -> "afx_msg void": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnQueryDragIcon(self) -> "afx_msg HCURSOR": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def OnBnClickedButton_CheatPlayManyEffectSound(self) -> "afx_msg void": ...
    def OnBnClickedButton_CheatPitchRate(self) -> "afx_msg void": ...
    def OnBnClickedButton_OpenSound(self) -> "afx_msg void": ...
    def OnBnClickedButton_PlaySound(self) -> "afx_msg void": ...
    def OnBnClickedButton_StopSound(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    def SendMessageToDBO(self, pMessage) -> "bool": ...
    def DisplayMessage(self, pText) -> None: ...

    # protected:  (we are all consenting adults here)
    # Cheat
    self.m_Edit_PitchRate: "CEdit" = None
    self.m_Combo_Channel: "CComboBox" = None

    # message
    self.m_Static_Message: "CEdit" = None

    # Play sound
    self.m_Edit_FileName: "CEdit" = None
    self.m_Edit_SoundPosX: "CEdit" = None
    self.m_Edit_SoundPosY: "CEdit" = None
    self.m_Edit_SoundPosZ: "CEdit" = None
    self.m_Edit_Min: "CEdit" = None
    self.m_Edit_Max: "CEdit" = None
    self.m_Edit_Volume: "CEdit" = None
    self.m_CheckBox_Loop: "CButton" = None
