# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/EntityRegisterDiag.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/EntityRegisterDiag.cpp` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# EntityRegisterDiag.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from EntityRegisterDiag import *  # noqa: F403 (it is fine)
from Attr_Page import *  # noqa: F403 (it is fine)


# CEntityRegisterDiag 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: COptionSheet(_T("Entity Register Dialog"), pParent)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetEditedAttrPage(self) -> "CAttr_Page":
    return m_pEditedPage

def AddAttrPage(self, pPage) -> None:
    AddGroup( pPage )

def ClearAttrPage(self) -> None:
    m_Pages.RemoveAll()

def DoModal(self) -> "INT_PTR":
    return COptionSheet.DoModal()

def DoDataExchange(self, pDX) -> None:
    COptionSheet.DoDataExchange(pDX)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():


        # CEntityRegisterDiag 메시지 처리기입니다.

        def OnCommand(self, wParam, lParam) -> "BOOL":
            # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.

            if IDOK == LOWORD( wParam ) and None != lParam:
                m_pEditedPage = DYNAMIC_DOWNCAST( CAttr_Page, GetActivePage() )
            else:
                m_pEditedPage = None

            return COptionSheet.OnCommand(wParam, lParam)
