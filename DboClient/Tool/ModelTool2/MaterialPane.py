# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/MaterialPane.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/MaterialPane.cpp` (238 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MaterialPane.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from MaterialPane import *  # noqa: F403 (it is fine)

CMaterialPane* CMaterialPane.m_pInstance = None

# CMaterialPane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CResizeFormView(CMaterialPane::IDD)
        m_pInstance = self
        m_pMTClump = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CResizeFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_LIST_MATERIAL, m_listBoxMaterial)
    DDX_Control(pDX, IDC_EDIT_NAME, m_editTextureName)
    DDX_Control(pDX, IDC_EDIT_SIZE, m_editTextureSize)
    DDX_Control(pDX, IDC_BT_MATERIAL_ADD, m_btTextureAdd)
    DDX_Control(pDX, IDC_BT_MATERIAL_DEL, m_btTextureDelete)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_LBN_SELCHANGE(arg0, OnLbnSelchangeListMaterial):
        def ON_BN_CLICKED(arg0, OnBnClickedBtMaterialAdd):
            def ON_BN_CLICKED(arg0, OnBnClickedBtMaterialDel):
                def END_MESSAGE_MAP():


                    # CMaterialPane diagnostics

                    # #ifdef _DEBUG  (preprocessor? i barely know her)
                    def AssertValid(self) -> None:
                        CResizeFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CResizeFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CMaterialPane message handlers

def OnInitialUpdate(self) -> None:
    CResizeFormView.OnInitialUpdate()

    SetResize(IDC_FRAME_MATERIAL, SZ_TOP_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_LIST_MATERIAL, SZ_TOP_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_STATIC_MULTI_TEXTURE, SZ_BOTTOM_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_ST_NAME, SZ_BOTTOM_LEFT, SZ_BOTTOM_LEFT)
    SetResize(IDC_ST_SIZE, SZ_BOTTOM_LEFT, SZ_BOTTOM_LEFT)
    SetResize(IDC_EDIT_NAME, SZ_BOTTOM_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_EDIT_SIZE, SZ_BOTTOM_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_BT_MATERIAL_ADD, SZ_BOTTOM_LEFT, SZ_BOTTOM_LEFT)
    SetResize(IDC_BT_MATERIAL_DEL, SZ_BOTTOM_LEFT, SZ_BOTTOM_LEFT)

    SetClump(None)

def SetClump(self, pMTClump) -> None:
    if not pMTClump:
        m_pMTClump = None
        SetEnable(False)
    else:
        m_pMTClump = pMTClump
        OnDataUpdate()
        SetEnable(True)

def SetEnable(self, bEnable) -> None:
    if bEnable == False:
        m_listBoxMaterial.ResetContent()
        m_editTextureName.SetWindowText("")
        m_editTextureSize.SetWindowText("")

    m_listBoxMaterial.EnableWindow(bEnable)
    m_editTextureName.EnableWindow(bEnable)
    m_editTextureSize.EnableWindow(bEnable)
    m_btTextureAdd.EnableWindow(bEnable)
    m_btTextureDelete.EnableWindow(bEnable)

def OnDataUpdate(self) -> None:
    USES_CONVERSION

    if not m_pMTClump:
        return

    m_listBoxMaterial.ResetContent()

    list vMaterialNames = m_pMTClump.GetMaterialNames()
    for i in range(0, vMaterialNames.size()):
        m_listBoxMaterial.AddString((vMaterialNames[i]))

def OnLbnSelchangeListMaterial(self) -> None:
    USES_CONVERSION
    if not m_pMTClump:
        return

    # Material 정보를 가져와서 리스트 박스에 세팅한다. (멀티 텍스쳐)
    nIndex = m_listBoxMaterial.GetCurSel()
    szMaterialName = [0,]
    m_listBoxMaterial.GetText(nIndex, szMaterialName)
    OnDisplayMaterialInfo(szMaterialName)

def OnBnClickedBtMaterialAdd(self) -> None:
    USES_CONVERSION
    if not m_pMTClump:
        return

    # 멀티텍스처 추가 기능
    szOpenFilter = "Texture File (*.dds;*.png)|*.dds; *.png||"
    CFileDialog dlgTextureFile(True, None, None, OFN_HIDEREADONLY, szOpenFilter)
    if dlgTextureFile.DoModal() == IDOK:
        strFileName = dlgTextureFile.GetFileName()
        strFilePath = dlgTextureFile.GetPathName()
        strFilePath.Replace(strFileName, "")
        strFileName.MakeUpper()
        strFileName.Replace(".DDS", "")
        #strFileName.Replace(".PNG", "");


        # ListBox에서 Material 이름을 가져온다.
        nIndex = m_listBoxMaterial.GetCurSel()
        szMaterialName = [0,]
        m_listBoxMaterial.GetText(nIndex, szMaterialName)

        bReturn = m_pMTClump.SetMultiTexture((szMaterialName), strFileName.GetBuffer(), strFilePath.GetBuffer())
        if bReturn == True:
            OnDisplayMaterialInfo(szMaterialName)
        else:
            m_editTextureName.SetWindowText("")
            m_editTextureSize.SetWindowText("")
            MessageBox("Set MultiTexture Fail")

def OnBnClickedBtMaterialDel(self) -> None:
    USES_CONVERSION

    if not m_pMTClump:
        return

    # 기존에 있던 멀티 텍스처를 제거한다.


    # ListBox에서 Material 이름을 가져온다.
    nIndex = m_listBoxMaterial.GetCurSel()
    szMaterialName = [0,]
    m_listBoxMaterial.GetText(nIndex, szMaterialName)

    bReturn = m_pMTClump.SetMultiTexture((szMaterialName), None, None)
    if bReturn == True:
        # 화면 정보를 갱신한다.
        m_editTextureName.SetWindowText("")
        m_editTextureSize.SetWindowText("")
    else:
        MessageBox("Delete MultiTexture Fail")


def OnDisplayMaterialInfo(self, szMaterialName) -> None:
    USES_CONVERSION

    if not m_pMTClump or not szMaterialName:
        return

    pMaterial = m_pMTClump.GetMaterialByName((szMaterialName))
    if pMaterial:
        # 텍스쳐 설정
        pTexture = NtlMatExtGetMultiTexture(pMaterial)
        if pTexture:
            # 이름 설정
            strTextureName = RwTextureGetName(pTexture)
            pRaster = RwTextureGetRaster(pTexture)
            nWidth = RwRasterGetWidth(pRaster)
            nHeight = RwRasterGetHeight(pRaster)

            m_editTextureName.SetWindowText((strTextureName.c_str()))
            strTextureSize: "CString" = None
            strTextureSize.Format("WIDTH:%d, HEIGHT:%d", nWidth, nHeight)
            m_editTextureSize.SetWindowText(strTextureSize)
        else:
            # MultiTexture가 없을때
            m_editTextureName.SetWindowText("")
            m_editTextureSize.SetWindowText("")
