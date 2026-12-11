# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/InfomationPane.py

Python module, lovingly hand-ported from `DboClient/Tool/2DParticleEditor/InfomationPane.cpp` (93 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# InfomationPane.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from 2DParticleEditor import *  # noqa: F403 (it is fine)
from InfomationPane import *  # noqa: F403 (it is fine)

CInfomationPane* CInfomationPane.m_pInstance = None

# CInfomationPane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CResizeFormView(CInfomationPane::IDD)
        def m_szClientMouseX(_T) -> ",":
            def m_szClientMouseY(_T) -> ",":
                def m_szParticleMouseX(_T) -> ",":
                    def m_szParticleMouseY(_T) -> ",":
                        def m_szResolutionWidth(_T) -> ",":
                            def m_szResoultionHeight(_T) -> ",":
                                m_pInstance = self

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CResizeFormView.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_CLIENT_MOUSE_X, m_szClientMouseX)
    DDX_Text(pDX, IDC_CLIENT_MOUSE_Y, m_szClientMouseY)
    DDX_Text(pDX, IDC_PARTICLE_MOUSE_X, m_szParticleMouseX)
    DDX_Text(pDX, IDC_PARTICLE_MOUSE_Y, m_szParticleMouseY)
    DDX_Text(pDX, IDC_RESOLUTION_WIDTH, m_szResolutionWidth)
    DDX_Text(pDX, IDC_RESOLUTION_HEIGHT, m_szResoultionHeight)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():


        # CInfomationPane 진단입니다.

        # #ifdef _DEBUG  (preprocessor? i barely know her)
        def AssertValid(self) -> None:
            CResizeFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CResizeFormView.Dump(dc)

# #endif
# #endif //_DEBUG

def SetClientMouse(self, nX, nY) -> None:
    m_szClientMouseX.Format( _T("%d"), nX )
    m_szClientMouseY.Format( _T("%d"), nY )
    UpdateData( False )

def SetParticleMouse(self, nX, nY) -> None:
    m_szParticleMouseX.Format( _T("%d"), nX )
    m_szParticleMouseY.Format( _T("%d"), nY )
    UpdateData( False )

def SetResolution(self, nWidth, nHeight) -> None:
    m_szResolutionWidth.Format( _T("%d"), nWidth )
    m_szResoultionHeight.Format( _T("%d"), nHeight )
    UpdateData( False )



# CInfomationPane 메시지 처리기입니다.

def OnInitialUpdate(self) -> None:
    CResizeFormView.OnInitialUpdate()

    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
