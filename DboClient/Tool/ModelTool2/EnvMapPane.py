# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/EnvMapPane.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/EnvMapPane.cpp` (207 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# EnvMapPane.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from ClumpPane import *  # noqa: F403 (it is fine)
from NormEnvMap import *  # noqa: F403 (it is fine)
from ModelToolApplication import *  # noqa: F403 (it is fine)
from EnvMapPane import *  # noqa: F403 (it is fine)


# CEnvMapPane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CResizeFormView(CEnvMapPane::IDD)
        m_pEnvMapTexture = None

def __del__(self):
    if m_pEnvMapTexture:
        RwTextureDestroy(m_pEnvMapTexture)
        m_pEnvMapTexture = None

def DoDataExchange(self, pDX) -> None:
    CResizeFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_CK_NORM_MAP, m_ckNormalMap)
    DDX_Control(pDX, IDC_CK_ENV_MAP, m_ckEnvMap)
    DDX_Control(pDX, IDC_ED_ENV_MAP, m_edEnvBrowse)
    DDX_Control(pDX, IDC_SL_SHINE, m_slShininess)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedCkEnvMap):
        def ON_BN_CLICKED(arg0, OnBnClickedCkNormMap):
            def ON_EN_CHANGE(arg0, OnEnChangeEdEnvMap):
                def ON_NOTIFY(arg0, arg1, OnNMCustomdrawSlShine):
                    def ON_NOTIFY(arg0, arg1, OnNMReleasedcaptureSlShine):
                        def ON_WM_HSCROLL():
                            def END_MESSAGE_MAP():


                                # CEnvMapPane diagnostics

                                # #ifdef _DEBUG  (preprocessor? i barely know her)
                                def AssertValid(self) -> None:
                                    CResizeFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CResizeFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CEnvMapPane message handlers

def OnInitialUpdate(self) -> None:
    CResizeFormView.OnInitialUpdate()

    m_edEnvBrowse.EnableFileBrowseButton(None, FILTER_TEXTURE)

    m_slShininess.SetRange(0, 100)
    m_slShininess.SetPos(70)

def OnBnClickedCkNormMap(self) -> None:
    pMTClump = CClumpPane.GetInstance().GetEditClump()
    if not pMTClump:
        return

    bCheck = m_ckNormalMap.GetCheck()
    it = pMTClump.m_mapMaterialtable.begin()
    while True:  # was: for(; it != pMTClump->m_mapMaterialtable.end(); ++it)  TODO(snake): figure out what this loop does
        pMaterial = it.second
        if pMaterial:
            CNormEnvMap.SetNormMap(pMaterial, bCheck)

    if not bCheck and not m_ckEnvMap.GetCheck():
        CNormEnvMap.SetEnableNormMap(pMTClump.GetClump(), bCheck)
    else:
        CNormEnvMap.SetEnableNormMap(pMTClump.GetClump(), bCheck)


def OnBnClickedCkEnvMap(self) -> None:
    pMTClump = CClumpPane.GetInstance().GetEditClump()
    if not pMTClump:
        return

    bCheck = m_ckEnvMap.GetCheck()

    m_edEnvBrowse.EnableWindow(bCheck)
    m_slShininess.EnableWindow(bCheck)

    it = pMTClump.m_mapMaterialtable.begin()
    while True:  # was: for(; it != pMTClump->m_mapMaterialtable.end(); ++it)  TODO(snake): figure out what this loop does
        pMaterial = it.second
        if pMaterial:
            if bCheck and m_pEnvMapTexture:
                CNormEnvMap.SetEnvMap(pMaterial, m_pEnvMapTexture)
            else:
                CNormEnvMap.SetEnvMap(pMaterial, None)

    if not bCheck and not m_ckEnvMap.GetCheck():
        CNormEnvMap.SetEnableNormMap(pMTClump.GetClump(), bCheck)
    else:
        CNormEnvMap.SetEnableNormMap(pMTClump.GetClump(), bCheck)

def OnEnChangeEdEnvMap(self) -> None:
    USES_CONVERSION

    pMTClump = CClumpPane.GetInstance().GetEditClump()
    if not pMTClump:
        return

    if m_pEnvMapTexture:
        RwTextureDestroy(m_pEnvMapTexture)
        m_pEnvMapTexture = None

    strFilePath: "CString" = None
    m_edEnvBrowse.GetWindowText(strFilePath)
    if strFilePath != "":
        m_pEnvMapTexture = CNtlPLResourceManager.GetInstance().LoadTexture((strFilePath), CModelToolApplication.GetInstance().GetTexturePath())
        if not m_pEnvMapTexture:
            return

        OnBnClickedCkEnvMap()

def OnNMCustomdrawSlShine(self, pNMHDR, pResult) -> None:
    #LPNMCUSTOMDRAW pNMCD = reinterpret_cast<LPNMCUSTOMDRAW>(pNMHDR);

    *pResult = 0

def OnNMReleasedcaptureSlShine(self, pNMHDR, pResult) -> None:

    *pResult = 0

def OnHScroll(self, nSBCode, nPos, pScrollBar) -> None:
    if not m_pEnvMapTexture:
        return

    pMTClump = CClumpPane.GetInstance().GetEditClump()
    if not pMTClump:
        return

    fShininess = m_slShininess.GetPos() / m_slShininess.GetRangeMax()

    it = pMTClump.m_mapMaterialtable.begin()
    while True:  # was: for(; it != pMTClump->m_mapMaterialtable.end(); ++it)  TODO(snake): figure out what this loop does
        pMaterial = it.second
        if pMaterial:
            CNormEnvMap.SetEnvMapShininess(pMaterial, fShininess)

    CResizeFormView.OnHScroll(nSBCode, nPos, pScrollBar)
