# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/AnimationTreeDialog.py

Python module, lovingly hand-ported from `DboClient/Tool/CharacterEditor/AnimationTreeDialog.cpp` (147 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# AnimAssetDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from CharacterEditor import *  # noqa: F403 (it is fine)
from AnimationTreeDialog import *  # noqa: F403 (it is fine)
from ..AnimationTreeDialog import *  # noqa: F403 (it is fine)
from ToolData import *  # noqa: F403 (it is fine)

# CAnimAssetDlg 대화 상자입니다.
def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CAnimationTreeDialog::IDD, pParent)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_TREE2, m_AnimAssetTreeCtrl)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_NOTIFY(arg0, arg1, arg2):
        #	ON_NOTIFY(TVN_SELCHANGING, IDC_TREE2, OnTvnSelchangingTree2)
        def ON_WM_DESTROY():
            def END_MESSAGE_MAP():


                # CAnimAssetDlg 메시지 처리기입니다.

                def OnInitDialog(self) -> "BOOL":
                    CDialog.OnInitDialog()
                    theApp.m_pAnimationTreeDialog = self


                    #theDbo.
                    # TODO:  여기에 추가 초기화 작업을 추가합니다.
                    return True  # return TRUE unless you set the focus to a control
                    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def UpdateTree(self, pDboApp) -> None:
    pActionName = pDboApp.GetActionName()
    pConditionName = pDboApp.GetConditionName()
    pAnimationTable = pDboApp.GetAnimaitonTable()

    m_AnimAssetTreeCtrl.DeleteAllItems()
    tv: "TV_INSERTSTRUCT" = None

    for m in range(ACTION_DEFAULT, ACTION_END):
        if pAnimationTable.CheckData(m):
            memset (tv,0,len(tv))
            tv.hParent = None
            tv.hInsertAfter = None
            tv.item.mask = TVIF_STATE | TVIF_TEXT  # | TVIF_IMAGE | TVIF_SELECTEDIMAGE;
            tv.item.pszText = pActionName.GetString(m).c_str()
            tv.item.cchTextMax = 255
            hDirParent = m_AnimAssetTreeCtrl.InsertItem(tv)


            for n in range(COND_DEFAULT, COND_END):
                if pAnimationTable.CheckData(n, m):
                    memset (tv,0,len(tv))
                    tv.hParent = hDirParent
                    tv.hInsertAfter = None
                    tv.item.mask = TVIF_STATE | TVIF_TEXT  # | TVIF_IMAGE | TVIF_SELECTEDIMAGE;
                    tv.item.pszText = pConditionName.GetString(n).c_str()
                    tv.item.cchTextMax = 255
                    hItem = m_AnimAssetTreeCtrl.InsertItem(tv)

                    pAnimData = pAnimationTable.GetData( n, m )
                    pToolAnimData = SToolAnimData
                    pToolAnimData.pAnimData = pAnimData
                    pToolAnimData.uiAnimKey = CREATE_KEY(m, n)

                    m_AnimAssetTreeCtrl.SetItemData(hItem, pToolAnimData)
def OnTvnSelchangedTree2(self, pNMHDR, pResult) -> None:
    pNMTreeView = LPNMTREEVIEW(pNMHDR)
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.

    pToolAnimData = m_AnimAssetTreeCtrl.GetItemData(pNMTreeView.itemNew.hItem)
    if pToolAnimData != None:
        theApp.m_pAnimationSetDialog.SetAnimDataInfoChange(pToolAnimData)
    *pResult = 0

def OnDestroy(self) -> None:
    CDialog.OnDestroy()

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

    DeleteRecursiveToolAnimData(m_AnimAssetTreeCtrl.GetRootItem())

def DeleteToolAnimData(self, hItem) -> None:
    if hItem == None:
        return

    pToolAnimData = m_AnimAssetTreeCtrl.GetItemData(hItem)
    if pToolAnimData == None:
        return

    del pToolAnimData

    m_AnimAssetTreeCtrl.SetItemData(hItem, None)

def DeleteRecursiveToolAnimData(self, hItem) -> None:
    if hItem == None:
        return

    DeleteToolAnimData(hItem)

    hChild = m_AnimAssetTreeCtrl.GetChildItem(hItem)

    if hChild:
        DeleteRecursiveToolAnimData(hChild)

    hSibling = m_AnimAssetTreeCtrl.GetNextSiblingItem(hItem)
    if hSibling:
        DeleteRecursiveToolAnimData(hSibling)
