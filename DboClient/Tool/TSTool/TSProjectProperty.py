# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSProjectProperty.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/TSProjectProperty.cpp` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# TSProjectProperty.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from TSProjectProperty import *  # noqa: F403 (it is fine)
from TSToolDefine import *  # noqa: F403 (it is fine)
from DirDialog import *  # noqa: F403 (it is fine)


# CTSProjectProperty 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CTSProjectProperty::IDD, pParent)
        def m_strProjPath(_T) -> ",":
            def m_strProjName(_T) -> ",":
                pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_EDIT2, m_strProjPath)
    DDX_Text(pDX, IDC_EDIT1, m_strProjName)
    DDX_Control(pDX, IDC_COMBO1, m_ctrTSMode)

def OnOK(self) -> None:
    m_dwMode = m_ctrTSMode.GetItemData( m_ctrTSMode.GetCurSel() )

    CDialog.OnOK()

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedButton1):
        def END_MESSAGE_MAP():


            # CTSProjectProperty 메시지 처리기입니다.

            def OnInitDialog(self) -> "BOOL":
                CDialog.OnInitDialog()

                # TODO:  여기에 추가 초기화 작업을 추가합니다.
                nIdx = m_ctrTSMode.AddString( _T("Quest CS") )
                m_ctrTSMode.SetItemData( nIdx, TS_TYPE_QUEST_CS )
                m_ctrTSMode.SetItemData( m_ctrTSMode.AddString( _T("Trigger CS") ), TS_TYPE_PC_TRIGGER_CS )
                m_ctrTSMode.SetItemData( m_ctrTSMode.AddString( _T("Object S") ), TS_TYPE_OBJECT_TRIGGER_S )
                m_ctrTSMode.SetCurSel( nIdx )

                return True  # return TRUE unless you set the focus to a control
                # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def OnBnClickedButton1(self) -> None:
    CDirDialog clDir( None, None, self )
    clDir.m_ofn.lpstrTitle = _T("Trigger system project path")

    if IDOK == clDir.DoModal():
        strPath = clDir.GetPath()

        m_strProjPath = strPath

        UpdateData( False )
