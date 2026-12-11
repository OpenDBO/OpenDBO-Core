# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/SSOWebBrowsingManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Main/SSOWebBrowsingManager.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

#
# \ingroup Client
# \brief
# Netmarble에서 제공하는 CSSOWebBrowser를 멤버로 구성해서 통제하는 매니징 클래스 CSSOWebBrowsingManager
#
# 여러개의 웹브라우저를 뛰울 수 있다.
#
# 웹브라우저는 옮길 수 없다.
#
#
# \date 2009-08-22
# \author woosung_test

from SSOWebLib import *  # noqa: F403 (it is fine)
#
# #ifdef _DEBUG
# #pragma comment(lib, "SSOWebLib_MDd.lib")
# #else
# #pragma comment(lib, "SSOWebLib_MD.lib")
# #endif
#
# #include <vector>
#
# using namespace std;
#
# class CSSOWebBrowserInfo
# {
# public:
#
# CSSOWebBrowser*		m_pSSOWebBrowser;
# int					m_iID;
# RECT				m_rectPosition;
#
# CSSOWebBrowserInfo();
# void				SetCallBackFuncs( SWEBCALLBACK_ONBN2* pCallbackOnBeforeNavigate, SWEBCALLBACK_ONNC2* pCallbackOnNavigateComplete, SWEBCALLBACK_ONQUIT* pCallbackOnQuit );
#
# SWEBCALLBACK_ONBN2* m_pCallbackOnBeforeNavigate;
# SWEBCALLBACK_ONNC2* m_pCallbackOnNavigateComplete;
# SWEBCALLBACK_ONQUIT* m_pCallbackOnQuit;
# };
#
# class CSSOWebBrowsingManager
# {
# public:
# CSSOWebBrowsingManager( void) ;
# ~CSSOWebBrowsingManager( void );
#
# BOOL	Create( HWND hWndMain, LPCTSTR strAuthCookie, LPCTSTR strDataCookie, LPCTSTR strCpCookie );
# void	Destroy();
#
# void	AddMember( CSSOWebBrowserInfo& member, LPCTSTR strURL = NULL);
# void	DelMember( int iID );
# CSSOWebBrowserInfo* FindMember( int iID );
#
# BOOL	Navigate( int iID, LPCTSTR strURL);
# private:
# HWND						m_hWnd;
# vector<CSSOWebBrowserInfo>	m_vecMembers;
# };
