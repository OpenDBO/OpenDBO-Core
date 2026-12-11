# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSProjectMainMenuBar.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/TSProjectMainMenuBar.cpp` (112 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ProjectMainMenu.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from TSProjectMainMenuBar import *  # noqa: F403 (it is fine)


# CTSProjectMainMenuBar

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        pRuntimeClass = RUNTIME_CLASS(CFrameWnd)
        m_pFrameWnd = pRuntimeClass.CreateObject()

        ZeroMemory( m_Context, len(m_Context) )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Create(self, pParentWnd, pViewClass, pContext, lpszWindowName, dwStyle, nID) -> "BOOL":
    ASSERT( pViewClass )
    ASSERT( pViewClass.IsDerivedFrom( RUNTIME_CLASS(CWnd) ) )

    if pContext:
        memcpy(m_Context, pContext, len(m_Context))
    else:
        pfw = AfxGetMainWnd()
        if pfw:
            m_Context.m_pCurrentFrame = pfw

    m_Context.m_pNewViewClass = pViewClass

    return CSizingControlBarCF.Create( lpszWindowName, pParentWnd, nID, dwStyle )

def DoDataExchange(self, pDX) -> None:
    CSizingControlBarCF.DoDataExchange(pDX)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_SIZE():
            def END_MESSAGE_MAP():


                # CTSProjectMainMenuBar 진단입니다.

                # #ifdef _DEBUG  (preprocessor? i barely know her)
                def AssertValid(self) -> None:
                    CSizingControlBarCF.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CSizingControlBarCF.Dump(dc)
# #endif
# #endif //_DEBUG


# CTSProjectMainMenuBar 메시지 처리기입니다.
def OnCreate(self, lpCreateStruct) -> "int":
    if CSizingControlBarCF.OnCreate( lpCreateStruct ) == -1:
        return -1

    if not m_pFrameWnd.Create( None, None, WS_CHILD|WS_CLIPCHILDREN|WS_VISIBLE, CRect(0,0,0,0), self, None, 0, m_Context ):
        return -1

    return 0

def OnSize(self, nType, cx, cy) -> None:
    CSizingControlBarCF.OnSize( nType, cx, cy )

    rc: "CRect" = None
    GetClientRect( rc )
    m_pFrameWnd.MoveWindow( rc )
