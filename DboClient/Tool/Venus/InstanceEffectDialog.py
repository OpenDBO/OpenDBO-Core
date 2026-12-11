# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/InstanceEffectDialog.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/InstanceEffectDialog.cpp` (110 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# InstanceEffectDialog.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from InstanceEffectDialog import *  # noqa: F403 (it is fine)
from ..instanceeffectdialog import *  # noqa: F403 (it is fine)


from ..venusvisualmanager import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlInstanceEffect import *  # noqa: F403 (it is fine)

# CInstanceEffectDialog 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CInstanceEffectDialog::IDD, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_EFFECT_LIST, m_EffectList)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_LBN_SELCHANGE(arg0, arg1):
            def END_MESSAGE_MAP():


                # CInstanceEffectDialog 메시지 처리기입니다.
                def GetInstance(self) -> "CInstanceEffectDialog":
                    dlg: "CInstanceEffectDialog" = None
                    return dlg

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.
    rect: "CRect" = None
    GetWindowRect(rect)
    posStart: "CPoint" = None
    posStart.x = GetSystemMetrics(SM_CXSCREEN) / 2 - rect.Width() / 2
    posStart.y = GetSystemMetrics(SM_CYSCREEN) / 2 - rect.Height() / 2

    rect.left += posStart.x
    rect.right += posStart.x
    rect.top += posStart.y
    rect.bottom += posStart.y
    MoveWindow(rect)

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    if pMsg.message == WM_KEYDOWN:
        pass  # TODO(snake): port the rest of this
    return CDialog.PreTranslateMessage(pMsg)
def BuildInstanceEffect(self) -> None:
    m_EffectList.ResetContent()


def OnLbnSelchangeEffectList(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    CVenusVisualManager.GetInstance().m_svSelectInstanceEffect.clear()

    nSelectCount = m_EffectList.GetSelCount()
    if nSelectCount <= 0:
        return

    pListIndex = NTL_NEW int[nSelectCount]
    m_EffectList.GetSelItems(nSelectCount, pListIndex)
    for i in range(0, nSelectCount):
        pass  # TODO(snake): port the rest of this
        #		CNtlInstanceEffect* pInstanceEffect = (CNtlInstanceEffect*)m_EffectList.GetItemData(pListIndex[i]);
        #		CVenusVisualManager::GetInstance().m_slSelectInstanceEffect.push_back(pInstanceEffect->GetEffectHandle());

    NTL_ARRAY_DELETE(pListIndex)
