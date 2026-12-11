# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWE.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWE.h` (85 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# NtlWE.h : NtlWE 응용 프로그램에 대한 주 헤더 파일
#
# pragma once: Python only imports a module once, so this is now a feature

# #ifndef __AFXWIN_H__  (preprocessor? i barely know her)
# #error PCH에서 이 파일을 포함하기 전에 'stdafx.h'를 포함하십시오.
# #endif

from resource.h_______.._주_기호 import *  # noqa: F403 (it is fine)
from ntlweapplication import *  # noqa: F403 (it is fine)
from NtlWorldDI import *  # noqa: F403 (it is fine)
from NtlWEFrm import *  # noqa: F403 (it is fine)


# CNtlWEApp:
# 이 클래스의 구현에 대해서는 NtlWE.cpp을 참조하십시오.
#

CNtlWEFrm = object  # forward declaration (python: "what is a forward declaration")
CNtlWEView = object  # forward declaration (python: "what is a forward declaration")
CNtlWEDoc = object  # forward declaration (python: "what is a forward declaration")


class CNtlWEApp(CWinApp):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    self.m_pFrm: "CNtlWEFrm" = None
    self.m_pView: "CNtlWEView" = None
    self.m_pDoc: "CNtlWEDoc" = None
    self.m_DI: "CDI" = None
    self.m_NtlWEApplication: "CNtlWEApplication" = None

    # private:  (we are all consenting adults here)
    self.m_menuIdle: "CMenu" = None
    self.m_menuOutdoor: "CMenu" = None
    self.m_menuIndoor: "CMenu" = None

    # public:  (we are all consenting adults here)
    def SetDiffusePickerClr(self, R, G, B) -> None: ...

    # 재정의
    # public:  (we are all consenting adults here)
    def InitInstance(self) -> "BOOL": ...

    # 구현
    def OnAppAbout(self) -> "afx_msg void": ...
    def DECLARE_MESSAGE_MAP(self):
        def OnIdle(self, lCount) -> "BOOL": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def ExitInstance(self) -> "int": ...
    #	virtual void OnFinalRelease();

    # 인도어
    # public:  (we are all consenting adults here)
    def SetIdleMode(self) -> None: ...
    def SetIndoorMode(self) -> None: ...
    def SetOutdoorMode(self) -> None: ...

# 응용 프로그램 정보에 사용되는 CAboutDlg 대화 상자입니다.

class CAboutDlg(CDialog):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # 대화 상자 데이터
    class AnonymousEnum9977(IntEnum):
        IDD = IDD_ABOUTBOX

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원

    # 구현
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...

theApp: "CNtlWEApp" = None
