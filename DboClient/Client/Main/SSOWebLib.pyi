# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/SSOWebLib.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Main/SSOWebLib.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SSOWebLib.h: interface for the CSSOWebLib class.
#
#////////////////////////////////////////////////////////////////////

# #if !defined(AFX_SSOWEBLIB_H__B6EC3473_CBDF_4B60_8B92_75E4962873EE__INCLUDED_)  (preprocessor? i barely know her)
AFX_SSOWEBLIB_H__B6EC3473_CBDF_4B60_8B92_75E4962873EE__INCLUDED_ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000


#////////////////////////////////////////////////////////////////////
HWEBCTRL = void

# typedef void (SWEBCALLBACK_ONBN2)(LPCTSTR lpszURL, DWORD nFlags, LPCTSTR lpszTargetFrameName, LPCTSTR lpszPostedData, LPCTSTR lpszHeaders, BOOL* pbCancel)
# typedef void (SWEBCALLBACK_ONNC2)(LPCTSTR strURL)
# typedef void (SWEBCALLBACK_ONQUIT)()

# SSO 웹브라우저를 Shared DLL로 사용하기 위해 호출하는 함수(InitSSOWebBrowser() 이전에 호출되어야 함)
def PresetSSOWebBrowserToSharedDll() -> None: ...

# 서비스 사이트에 따른 쿠키 이름을 변경하기 위하여 호출하는 함수(InitSSOWebBrowser() 이전에 호출되어야 함)
# 다음게임인 경우 "daum"을 넘김(넷마블인 경우는 호출할 필요가 없음)
def PresetSSOWebBrowserSetSiteName(strSiteName) -> None: ...

def PresetSSOWebBrowserBaseFolder(strFolder) -> None: ...

# SSO 웹브라우저 초기화 함수
def InitSSOWebBrowser(hWndMain, strAuthCookie, strDataCookie, strCpCookie) -> "BOOL": ...

# 테스트용 초기화 함수
def InitSSOWebBrowser2(strBaseDir, hWndMain, strAuthCookie, strDataCookie, strCpCookie) -> "BOOL": ...

# SSO 웹브라우저 파괴 함수(메인 윈도우가 파괴되기 전에 호출해야한다)
def UnInitSSOWebBrowser() -> "BOOL": ...

# 쿠키 활성화 페이지 URL을 얻는 함수
def GetActCookieURL() -> "LPCTSTR": ...

# 쿠키 리프레쉬 페이지 URL을 얻는 함수
def GetRefreshCookieURL() -> "LPCTSTR": ...

# SSO 웹브라우저로부터 쿠키를 얻는 함수(내부적으로 변환되기 때문에 얻은 그대로 put_cookie하면 된다)
def GetSSOWebCookieString(pstrAuth, pstrData, pstrCp) -> "BOOL": ...

#////////////////////////////////////////////////////////////////////
# SSO 웹브라우저 클래스

class CSSOWebBrowser:
    # public:  (we are all consenting adults here)

    self.m_hWeb: "HWEBCTRL" = None

    def __init__(self): ...
    def __del__(self): ...

    # 웹 브라우저 초기화 및 생성
    def Create(self, dwStyle, rect, hWndParent, nID) -> "BOOL": ...
    def Destroy(self) -> None: ...

    def SetOption(self, bHideBorder) -> None: ...
    def PutCharSet(self, strCharset) -> "BOOL": ...
    def InsertHTML(self, strHtml) -> "BOOL": ...
    def ExecJavascript(self, strScript) -> "BOOL": ...

    def Navigate(self, strURL) -> "BOOL": ...
    def GetNetmarbleCookie(self, pstrAuthCookie, pstrDataCookie, pstrCpCookie) -> "BOOL": ...

    def GetWnd(self) -> None: ...
    def GetUserNavigatedCount(self) -> "int": ...
    def SetUserNavigatedCount(self, count) -> None: ...
    def ResetUserNavigatedCount(self) -> None: ...

    self.m_hDllModule: "HMODULE" = None
    self.m_bInitialized: "BOOL" = None

    #virtual void OnBeforeNavigate2(LPCTSTR lpszURL, DWORD nFlags, LPCTSTR lpszTargetFrameName, CByteArray& baPostedData, LPCTSTR lpszHeaders, BOOL* pbCancel);
    #virtual void OnNavigateComplete2( LPCTSTR strURL );
    #virtual void OnQuit();

    # 콜백 함수
    #void (*m_pCallback_OnBeforeNavigate2)(LPCTSTR lpszURL, DWORD nFlags, LPCTSTR lpszTargetFrameName, void* pbaPostedData, LPCTSTR lpszHeaders, BOOL* pbCancel);
    #void (*m_pCallback_OnNavigateComplete2)( LPCTSTR strURL );
    #void (*m_pCallback_OnQuit)();

    def SetCallback_OnBeforeNavigate2(self, pCallback) -> None: ...
    def SetCallback_OnNavigateComplete2(self, pCallback) -> None: ...
    def SetCallback_OnQuit(self, pCallback) -> None: ...

# #endif // !defined(AFX_SSOWEBLIB_H__B6EC3473_CBDF_4B60_8B92_75E4962873EE__INCLUDED_)
