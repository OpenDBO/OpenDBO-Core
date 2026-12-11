# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/GUIFileInfoView.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/GUIFileInfoView.cpp` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# GUIFileInfoView.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from GUIEditor import *  # noqa: F403 (it is fine)
from GUIFileInfoView import *  # noqa: F403 (it is fine)

g_pFileInfoView = None
# CGUIFileInfoView

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CFormView(CGUIFileInfoView::IDD)
        def m_strRsrFilename(_T) -> ",":
            def m_strSrfFilename(_T) -> ",":
                def m_strFrmFilename(_T) -> ",":
                    def m_strWorkDir(_T) -> ",":
                        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CFormView.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_STATIC_RSRFILE, m_strRsrFilename)
    DDX_Text(pDX, IDC_STATIC_SRFFILE, m_strSrfFilename)
    DDX_Text(pDX, IDC_STATIC_FRMFILE, m_strFrmFilename)
    DDX_Text(pDX, IDC_STATIC_WORKDIR, m_strWorkDir)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def END_MESSAGE_MAP():


            # CGUIFileInfoView diagnostics

            # #ifdef _DEBUG  (preprocessor? i barely know her)
            def AssertValid(self) -> None:
                CFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CGUIFileInfoView message handlers

def OnInitialUpdate(self) -> None:
    CFormView.OnInitialUpdate()

    # TODO: Add your specialized code here and/or call the base class

def OnSize(self, nType, cx, cy) -> None:
    CFormView.OnSize(nType, cx, cy)

    # TODO: Add your message handler code here

def SetRsrText(self, strFilename) -> None:
    m_strRsrFilename = strFilename
    UpdateData( False )

def SetSrfText(self, strFilename) -> None:
    m_strSrfFilename = strFilename
    UpdateData( False )

def SetFrmText(self, strFilename) -> None:
    m_strFrmFilename = strFilename
    UpdateData( False )

def SetWorkDirText(self, strPath) -> None:
    m_strWorkDir = strPath
    UpdateData( False )
