# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/AnimationSetDialog.py

Python module, lovingly hand-ported from `DboClient/Tool/CharacterEditor/AnimationSetDialog.cpp` (93 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# AnimAssetAnimSetDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from CharacterEditor import *  # noqa: F403 (it is fine)
from ..animationsetdialog import *  # noqa: F403 (it is fine)
from NewAssetOpen import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)

# CAnimAssetAnimSetDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CAnimationSetDialog::IDD, pParent)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_ANIM_PROPERTY_LIST, m_propertyControl)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():


        # CAnimAssetAnimSetDlg 메시지 처리기입니다.

        def OnInitDialog(self) -> "BOOL":
            CDialog.OnInitDialog()

            theApp.m_pAnimationSetDialog = self

            # TODO:  여기에 추가 초기화 작업을 추가합니다.


            return True  # return TRUE unless you set the focus to a control
            # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def UpdateTree(self) -> None:
    m_propertyAnimDataManager.SetData(m_propertyAnimData)
    m_propertyAnimDataManager.AttachCallBack(self)
    m_propertyControl.SetPropertyItemManager(m_propertyAnimDataManager)

def SetAnimDataInfoChange(self, pToolAnimData) -> None:
    m_propertyControl.ResetContent()
    m_propertyAnimDataManager.UpdateData(pToolAnimData)

    m_propertyAnimDataManager.SetData(m_propertyAnimData)
    m_propertyAnimDataManager.AttachCallBack(self)
    m_propertyControl.SetPropertyItemManager(m_propertyAnimDataManager)
    theApp.m_DboApplication.SetAllChannelChangeAnimation(pToolAnimData.uiAnimKey)

def SetAnimationFileOpen(self, pToolAnimData) -> None:
    curDirectory = [None] * 256  # was char[256]
    GetCurrentDirectory(strlen(curDirectory), curDirectory)

    CNewAssetOpen dlg(True)
    if dlg.DoModal() != IDOK:
        return
    else:
        SetCurrentDirectory(curDirectory)
        if pToolAnimData != None:
            pToolAnimData.pAnimData.strAnimFileName = dlg.GetFileName()

            if pToolAnimData.pAnimData.pAnimRes:
                CNtlPLResourceManager.GetInstance().UnLoad(pToolAnimData.pAnimData.pAnimRes)
                pToolAnimData.pAnimData.pAnimRes = None

            SetAnimDataInfoChange(pToolAnimData)

            #theApp.m_DboApplication.SetAllChannelChangeAnimation(pToolAnimData->uiAnimKey);
