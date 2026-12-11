# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/AnimationListDialog.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/AnimationListDialog.cpp` (97 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# AnimationListDialog.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from AnimationListDialog import *  # noqa: F403 (it is fine)
from ..animationlistdialog import *  # noqa: F403 (it is fine)

from rwcore import *  # noqa: F403 (it is fine)

from NtlResourceEffect import *  # noqa: F403 (it is fine)

from NtlEffectSystemFreeList import *  # noqa: F403 (it is fine)


# CAnimationListDialog 대화 상자입니다.

def IMPLEMENT_DYNCREATE(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CAnimationListDialog::IDD, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_ANIMATION_LIST, m_AnimationList)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def END_MESSAGE_MAP():


            # CAnimationListDialog 메시지 처리기입니다.

            def OnInitDialog(self) -> "BOOL":
                CDialog.OnInitDialog()

                # TODO:  여기에 추가 초기화 작업을 추가합니다.
                m_AnimationList.InitTreeCtrl()

                return True  # return TRUE unless you set the focus to a control
                # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.


def PreTranslateMessage(self, pMsg) -> "BOOL":
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    if pMsg.message == WM_KEYDOWN:
        if pMsg.wParam == VK_RETURN:
            return False
        if pMsg.wParam == VK_ESCAPE:
            return False
        if pMsg.wParam == VK_F5:
            OnRefresh()
    return CDialog.PreTranslateMessage(pMsg)

#------------------------------------------------------------------
#	FuncName	: SerializeList
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SerializeList(self) -> None:
    it: "CNtlResourceFileManager.svdef_String.iterator" = None
    for it in range(CNtlEffectSystemFreeList.m_AnimationFileManager.m_svExt.begin(), CNtlEffectSystemFreeList.m_AnimationFileManager.m_svExt.end()):
        m_AnimationList.AddExt((*it).c_str())
    m_AnimationList.SerializeList(CNtlEffectSystemFreeList.m_AnimationFileManager.m_strPath.c_str())

def OnRefresh(self) -> None:
    m_AnimationList.DeleteAllItems()
    SerializeList()
