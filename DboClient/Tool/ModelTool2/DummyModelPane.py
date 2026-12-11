# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/DummyModelPane.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/DummyModelPane.cpp` (193 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# DummyModelPane.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from DummyModelPane import *  # noqa: F403 (it is fine)


# CDummyModelPane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CResizeFormView(CDummyModelPane::IDD)
        m_pCharacter = None
        m_fSensitive = 0.05

def __del__(self):
    if m_pCharacter:
        m_pCharacter.Destroy()
        del m_pCharacter
        m_pCharacter= None

def DoDataExchange(self, pDX) -> None:
    CResizeFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_EDIT_FILENAME, m_edClumpName)
    DDX_Control(pDX, IDC_CHECK_VISIBLE, m_ckVisible)
    DDX_Control(pDX, IDC_EDIT_POSX, m_edPosX)
    DDX_Control(pDX, IDC_EDIT_POSY, m_edPosY)
    DDX_Control(pDX, IDC_SPIN1, m_spPosX)
    DDX_Control(pDX, IDC_SPIN2, m_spPosZ)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_EN_CHANGE(arg0, OnEnChangeEditFilename):
        def ON_BN_CLICKED(arg0, OnBnClickedCheckVisible):
            def ON_EN_CHANGE(arg0, OnEnChangeEditPosx):
                def ON_EN_CHANGE(arg0, OnEnChangeEditPosy):
                    def ON_NOTIFY(arg0, arg1, OnDeltaposSpin1):
                        def ON_NOTIFY(arg0, arg1, OnDeltaposSpin2):
                            def END_MESSAGE_MAP():


                                # CDummyModelPane diagnostics

                                # #ifdef _DEBUG  (preprocessor? i barely know her)
                                def AssertValid(self) -> None:
                                    CResizeFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CResizeFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CDummyModelPane message handlers

def OnInitialUpdate(self) -> None:
    CResizeFormView.OnInitialUpdate()

    szOpenFilter = "Clump File (*.dff)|*.dff||"
    m_edClumpName.EnableFileBrowseButton(None, szOpenFilter)

def OnEnChangeEditFilename(self) -> None:
    USES_CONVERSION

    strFileName: "CString" = None
    m_edClumpName.GetWindowText(strFileName)

    if m_pCharacter:
        m_pCharacter.LoadClump((strFileName))
    else:
        m_pCharacter = CMTCharacter()
        m_pCharacter.Create()
        if m_pCharacter.LoadClump((strFileName)):
            # beside the edited model; the edit boxes place it again when they change
            m_edPosX.SetWindowText("1.50")
            m_edPosY.SetWindowText("0.00")
            PlaceModel()

        m_ckVisible.EnableWindow(True)
        m_edPosX.EnableWindow(True)
        m_edPosY.EnableWindow(True)

    m_ckVisible.SetCheck(True)

def OnBnClickedCheckVisible(self) -> None:
    bCheck = m_ckVisible.GetCheck()
    if m_pCharacter:
        m_pCharacter.SetVisible(bCheck)

def PlaceModel(self) -> None:
    if not m_pCharacter:
        return

    CString strPosX, strPosZ
    m_edPosX.GetWindowText(strPosX)
    m_edPosY.GetWindowText(strPosZ)

    # the edit boxes hold the offset from the edited model, the stage turns and moves it
    vOffset: "RwV3d" = None
    vOffset.x = atof(strPosX)
    vOffset.y = 0.0
    vOffset.z = atof(strPosZ)

    vPos = CModelToolApplication.GetInstance().ToStage(vOffset)
    m_pCharacter.SetPosition(vPos)
    m_pCharacter.SetAngleY(CModelToolApplication.GetInstance().GetStageAngle())

def OnEnChangeEditPosx(self) -> None:
    PlaceModel()

def OnEnChangeEditPosy(self) -> None:
    PlaceModel()

def OnDeltaposSpin1(self, pNMHDR, pResult) -> None:
    pNMUpDown = LPNMUPDOWN(pNMHDR)
    strPosX: "CString" = None
    fPosX: "RwReal" = None
    m_edPosX.GetWindowText(strPosX)
    fPosX = atof(strPosX)

    if pNMUpDown.iDelta < 0:
        fPosX += m_fSensitive
    else:
        fPosX -= m_fSensitive

    strPosX.Format("%.2f", fPosX)
    m_edPosX.SetWindowText(strPosX)

    *pResult = 0

def OnDeltaposSpin2(self, pNMHDR, pResult) -> None:
    pNMUpDown = LPNMUPDOWN(pNMHDR)
    strPosZ: "CString" = None
    fPosZ: "RwReal" = None
    m_edPosY.GetWindowText(strPosZ)
    fPosZ = atof(strPosZ)

    if pNMUpDown.iDelta < 0:
        fPosZ += m_fSensitive
    else:
        fPosZ -= m_fSensitive

    strPosZ.Format("%.2f", fPosZ)
    m_edPosY.SetWindowText(strPosZ)

    *pResult = 0
