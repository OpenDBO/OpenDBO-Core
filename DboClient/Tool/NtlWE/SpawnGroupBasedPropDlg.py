# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/SpawnGroupBasedPropDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/SpawnGroupBasedPropDlg.cpp` (101 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SpawnGroupBasedPropDlg.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from SpawnGroupBasedPropDlg import *  # noqa: F403 (it is fine)
from NtlWEDoc import *  # noqa: F403 (it is fine)


# CSpawnGroupBasedPropDlg dialog

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CSpawnGroupBasedPropDlg::IDD, pParent)
        def m_strSGroupIdx(_T) -> ",":
            def m_strSPlayScriptIdx(_T) -> ",":
                def m_strSPlayScriptSceneIdx(_T) -> ",":
                    def m_strSAIScriptIdx(_T) -> ",":
                        def m_strSAIScriptSceneIdx(_T) -> ",":
                            pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_SPAWN_GROUP_INDEX, m_strSGroupIdx)
    DDX_Text(pDX, IDC_SPAWN_PLAYSCRIPT_INDEX, m_strSPlayScriptIdx)
    DDX_Text(pDX, IDC_SPAWN_PLAYSCRIPT_SCENE_INDEX, m_strSPlayScriptSceneIdx)
    DDX_Text(pDX, IDC_SPAWN_AISCRIPT_INDEX, m_strSAIScriptIdx)
    DDX_Text(pDX, IDC_SPAWN_AISCRIPT_SCENE_INDEX, m_strSAIScriptSceneIdx)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOk):
        def ON_BN_CLICKED(arg0, OnBnClickedCancel):
            def END_MESSAGE_MAP():


                # CSpawnGroupBasedPropDlg message handlers

                def OnInitDialog(self) -> "BOOL":
                    CDialog.OnInitDialog()

                    # TODO:  Add extra initialization here

                    return True  # return TRUE unless you set the focus to a control
                    # EXCEPTION: OCX Property Pages should return FALSE

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # prevent keys; escape, return
    if pMsg.message == WM_KEYDOWN:
        match pMsg.wParam:
            case VK_ESCAPE:
                return True
                break
            case VK_RETURN:
                return True
                break
            case _:
                break

    return CDialog.PreTranslateMessage(pMsg)

def OnBnClickedOk(self) -> None:
    UpdateData(True)

    dGETDOC().m_CurSGroupIdx = m_strSGroupIdx
    dGETDOC().m_CurSPlayScriptIdx = m_strSPlayScriptIdx
    dGETDOC().m_CurSPlayScriptSceneIdx = m_strSPlayScriptSceneIdx
    dGETDOC().m_CurSAIScriptIdx = m_strSAIScriptIdx
    dGETDOC().m_CurSAIScriptSceneIdx = m_strSAIScriptSceneIdx

    OnOK()

def OnBnClickedCancel(self) -> None:
    # TODO: Add your control notification handler code here
    OnCancel()
