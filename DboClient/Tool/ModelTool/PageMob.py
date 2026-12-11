# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/PageMob.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool/PageMob.cpp` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PageMob.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool import *  # noqa: F403 (it is fine)
from PageMob import *  # noqa: F403 (it is fine)
from RightToolView import *  # noqa: F403 (it is fine)


# CPageMob dialog


def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CPagePC(CPageMob::IDD)


def __del__(self):
    pass  # TODO(snake): port the rest of this


def OnInitDialog(self) -> "BOOL":
    USES_CONVERSION

    CPropertyPage.OnInitDialog()

    m_treePC.SetRoot(L"MOB")
    m_treePC.SetParent(self)
    m_btSaveScript.EnableWindow(False)

    m_pInstance = self

    sWorkFolder = A2W(CModelToolApplication.GetInstance().GetWorkDir())
    sWorkFolder += L"\\TreeMOB.xml"
    m_treePC.LoadTree(sWorkFolder)

    # Save할 폴더이름을 설정한다.
    m_sSaveFolderName = A2W(CModelToolApplication.GetInstance().GetWorkDir())
    m_sSaveFolderName += L"\\Character\\"

    return True  # return TRUE unless you set the focus to a control
    # EXCEPTION: OCX Property Pages should return FALSE

def OnDestroy(self) -> None:
    # 창이 없어지기 전에 XML로 내용을 저장한다.
    USES_CONVERSION

    sWorkFolder = A2W(CModelToolApplication.GetInstance().GetWorkDir())
    sWorkFolder += L"\\TreeMOB.xml"
    m_treePC.SaveTree(L"MOB", sWorkFolder)

    CPropertyPage.OnDestroy()

def OnSetActive(self) -> "BOOL":
    # 활성화 될때 RightView에 자신의 종류를 알려줘야 한다.
    # RightView는 공통으로 사용되고, LeftView의 종류에 따라서
    # 애니메이션 종류가 달라져야 하기 때문
    CRightToolView.GetInstance().SetActiveLeftView(CRightToolView.LEFT_PAGE_MOB)

    # 선택된 아이템을 다시한번 선택해 준다. (오른쪽 툴뷰의 활성화를 위해)
    hSelectedItem = m_treePC.GetSelectedItem()
    if hSelectedItem:
        m_treePC.SelectItem(m_treePC.GetRootItem())
        m_treePC.SelectItem(hSelectedItem)

    return CPropertyPage.OnSetActive()
