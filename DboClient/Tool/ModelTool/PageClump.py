# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/PageClump.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool/PageClump.cpp` (461 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PageClump.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool import *  # noqa: F403 (it is fine)
from ModelToolApplication import *  # noqa: F403 (it is fine)
from NtlText import *  # noqa: F403 (it is fine)
from RightToolView import *  # noqa: F403 (it is fine)

from PageClump import *  # noqa: F403 (it is fine)

# CPageClump dialog

CPageClump* CPageClump.m_pInstance = None

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CPropertyPage(CPageClump::IDD)
        def strEditClumpName(_T) -> ",":
            m_pInstance = self
            m_btColor.SetColor(0, 0, 255)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CPropertyPage.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_EDIT_CLUMP_NAME, strEditClumpName)
    DDX_Control(pDX, IDC_LIST_ATOMIC, m_listBoxAtomic)
    DDX_Control(pDX, IDC_BUTTON3, m_btColor)
    DDX_Control(pDX, IDC_LIST_MATERIAL, m_listBoxMaterial)
    DDX_Control(pDX, IDC_EDIT1, m_editTextureName)
    DDX_Control(pDX, IDC_EDIT2, m_editTextureSize)
    DDX_Control(pDX, IDC_BT_MATERIAL_ADD, m_btTextureAdd)
    DDX_Control(pDX, IDC_BT_MATERIAL_DEL, m_btTextureDelete)
    DDX_Control(pDX, IDC_CHECK_ALPHA, m_cbAlphaTest)
    DDX_Control(pDX, IDC_CK_2SIDE, m_cb2Side)
    DDX_Control(pDX, IDC_CK_2SIDE_EDGE, m_cb2SideEdge)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedButton1):
        def ON_LBN_SELCHANGE(arg0, OnLbnSelchangeListAtomic):
            def ON_BN_CLICKED(arg0, OnBnClickedBtDelete):
                def ON_BN_CLICKED(arg0, OnBnClickedBtClumpSave):
                    def ON_BN_CLICKED(arg0, OnBnClickedBtMaterialAdd):
                        def ON_BN_CLICKED(arg0, OnBnClickedBtMaterialDel):
                            def ON_BN_CLICKED(arg0, OnBnClickedButton3):
                                def ON_LBN_SELCHANGE(arg0, OnLbnSelchangeListMaterial):
                                    def ON_BN_CLICKED(arg0, OnBnClickedCheckAlpha):
                                        def ON_BN_CLICKED(arg0, OnBnClickedCk2side):
                                            def ON_BN_CLICKED(arg0, OnBnClickedCk2sideEdge):
                                                def END_MESSAGE_MAP():


                                                    # CPageClump message handlers

                                                    def OnBnClickedButton1(self) -> None:
                                                        # TODO: Add your control notification handler code here
                                                        # Clump 파일을 로딩한다.
                                                        USES_CONVERSION

                                                        szOpenFilter = L"Clump File (*.dff)|*.dff||"
                                                        CFileDialog fileDlg(True, None, None, OFN_HIDEREADONLY, szOpenFilter)
                                                        if fileDlg.DoModal() == IDOK:
                                                            m_strLoadFilePath = fileDlg.GetPathName()
                                                            m_strLoadFileName = fileDlg.GetFileName()
                                                            strFileExt = fileDlg.GetFileExt()

                                                            if strFileExt.MakeUpper() == "DFF":  # clump 파일
                                                                retBool = CModelToolApplication.GetInstance().LoadClump(W2A(m_strLoadFilePath))
                                                                if retBool == True:
                                                                    strEditClumpName = m_strLoadFileName
                                                                    UpdateData(False)

def OnLbnSelchangeListAtomic(self) -> None:
    # TODO: Add your control notification handler code here
    # ListBox의 Atomic을 선택햇을때 바운딩박스를 그려준다.
    USES_CONVERSION

    pCharacter = CModelToolApplication.GetInstance().GetCharcter()
    if not pCharacter:
        return

    pCharacter.ClearBB()

    nCount = m_listBoxAtomic.GetSelCount()
    if nCount > 0:
        arrIndex = int[nCount]
        m_listBoxAtomic.GetSelItems(nCount, arrIndex)
        for i in range(0, nCount):
            szAtomicName = [0,]

            m_listBoxAtomic.GetText(arrIndex[i], szAtomicName)
            pCharacter.CreateBB((W2A(szAtomicName)))

        del arrIndex

def OnBnClickedBtDelete(self) -> None:
    # TODO: Add your control notification handler code here
    USES_CONVERSION

    # 선택되지 않은 Atomic을 골라서 삭제한다.
    nCount = m_listBoxAtomic.GetSelCount()
    if nCount > 0:
        pCharacter = CModelToolApplication.GetInstance().GetCharcter()
        if not pCharacter:
            return

        arrIndex = int[nCount]
        m_listBoxAtomic.GetSelItems(nCount, arrIndex)

        bExist = False
        for i in range(0, m_listBoxAtomic.GetCount()):
            bExist = False
            for j in range(0, nCount):
                if i == arrIndex[j]:
                    bExist = True
                    break

            if bExist == False:  # 리스트 박스에 존재하지 않으면 삭제한다.
                szAtomicName = [0,]
                m_listBoxAtomic.GetText(i, szAtomicName)
                retBool = pCharacter.RemoveAtomic(W2A(szAtomicName))
                if retBool == False:
                    MessageBox(L"Atomic Remove Error!", szAtomicName)

        pCharacter.UpdateClumpInfo()

        del arrIndex

def OnBnClickedBtClumpSave(self) -> None:
    # TODO: Add your control notification handler code here
    USES_CONVERSION

    # 선택한 Atomic들만 Save한다.

    szOpenFilter = L"Clump File (*.dff)|*.dff||"
    CFileDialog fileDlg(False, L"dff", m_strLoadFileName, OFN_HIDEREADONLY | OFN_OVERWRITEPROMPT, szOpenFilter)

    if fileDlg.DoModal() == IDOK:
        strFileName = fileDlg.GetPathName()

        pCharacter = CModelToolApplication.GetInstance().GetCharcter()
        if pCharacter:
            OnBnClickedBtDelete()

            retBool = pCharacter.SaveClump(W2A(strFileName))
            if retBool == False:
                MessageBox(L"Clump File Save Fail")

            retBool = CModelToolApplication.GetInstance().LoadClump(W2A(m_strLoadFilePath))
            if retBool == True:
                strEditClumpName = m_strLoadFileName
                UpdateData(False)

def OnBnClickedBtMaterialAdd(self) -> None:
    # TODO: Add your control notification handler code here
    USES_CONVERSION

    # 멀티텍스처 추가 기능
    szOpenFilter = L"Texture File (*.dds;*.png)|*.dds; *.png||"
    CFileDialog dlgTextureFile(True, None, None, OFN_HIDEREADONLY, szOpenFilter)
    if dlgTextureFile.DoModal() == IDOK:
        strFileName = dlgTextureFile.GetFileName()
        strFilePath = dlgTextureFile.GetPathName()
        strFilePath.Replace(strFileName, L"")
        strFileName.Replace(L".dds", L"")

        pCharacter = CModelToolApplication.GetInstance().GetCharcter()
        if pCharacter:
            # ListBox에서 Material 이름을 가져온다.
            nIndex = m_listBoxMaterial.GetCurSel()
            szMaterialName = [0,]
            m_listBoxMaterial.GetText(nIndex, szMaterialName)

            bReturn = pCharacter.SetMultiTexture(W2A(szMaterialName), W2A(strFileName), W2A(strFilePath))
            if bReturn == True:
                # 화면 정보를 갱신한다.
                pCharacter.DisplayMaterialAttribute(W2A(szMaterialName))
            else:
                MessageBox(L"Set MultiTexture Fail")

def OnBnClickedBtMaterialDel(self) -> None:
    # TODO: Add your control notification handler code here
    USES_CONVERSION

    # 기존에 있던 멀티 텍스처를 제거한다.

    pCharacter = CModelToolApplication.GetInstance().GetCharcter()
    if pCharacter:
        # ListBox에서 Material 이름을 가져온다.
        nIndex = m_listBoxMaterial.GetCurSel()
        szMaterialName = [0,]
        m_listBoxMaterial.GetText(nIndex, szMaterialName)

        bReturn = pCharacter.SetMultiTexture(W2A(szMaterialName), None, None)
        if bReturn == True:
            # 화면 정보를 갱신한다.
            pCharacter.DisplayMaterialAttribute(W2A(szMaterialName))
        else:
            MessageBox(L"Set MultiTexture Fail")

def OnBnClickedButton3(self) -> None:
    # TODO: Add your control notification handler code here
    USES_CONVERSION

    dlgColor: "CColorDialog" = None
    if dlgColor.DoModal() == IDOK:
        color = dlgColor.GetColor()

        m_btColor.SetColor(GetRValue(color), GetGValue(color), GetBValue(color))
        Invalidate(False)

        # Material에 Color를 적용한다.
        nIndex = m_listBoxMaterial.GetCurSel()
        if nIndex < 0:  # Material이 선택되지 않았을때
            return

        pCharacter = CModelToolApplication.GetInstance().GetCharcter()
        if not pCharacter:  # Character가 Load 되지 않았을때
            return

        strMaterialName = [0,]
        m_listBoxMaterial.GetText(nIndex, strMaterialName)
        pCharacter.SetMaterialColor(W2A(strMaterialName), GetRValue(color), GetGValue(color), GetBValue(color))

def OnLbnSelchangeListMaterial(self) -> None:
    # TODO: Add your control notification handler code here
    USES_CONVERSION

    # Material (Texture) 정보를 가져와서 리스트 박스에 세팅한다.
    pCharacter = CModelToolApplication.GetInstance().GetCharcter()
    if pCharacter:
        nIndex = m_listBoxMaterial.GetCurSel()
        strMaterialName = [0,]
        m_listBoxMaterial.GetText(nIndex, strMaterialName)
        pCharacter.DisplayMaterialAttribute(W2A(strMaterialName))

def SetMultiTextureInfo(self, chTextureName, iWidth, iHeight) -> None:
    USES_CONVERSION

    if chTextureName == None:
        # MultiTexture 정보가 없을때, Add 버튼만 활성화 시킨다.
        m_btTextureAdd.EnableWindow(True)
        m_btTextureDelete.EnableWindow(False)
        m_editTextureName.SetWindowText(L"")
        m_editTextureSize.SetWindowText(L"")

    else:
        # MultiTexture 정보가 있을때, Delete 버튼만 활성화 시킨다.
        m_btTextureAdd.EnableWindow(False)
        m_btTextureDelete.EnableWindow(True)

        m_editTextureName.SetWindowText(A2W(chTextureName))

        temp = [0,]
        RsSprintf(temp, RWSTRING("%d X %d"), iWidth, iHeight)
        m_editTextureSize.SetWindowText(A2W(temp))
def OnInitDialog(self) -> "BOOL":
    CPropertyPage.OnInitDialog()

    # TODO:  Add extra initialization here
    m_btTextureAdd.EnableWindow(False)
    m_btTextureDelete.EnableWindow(False)



    return True  # return TRUE unless you set the focus to a control
    # EXCEPTION: OCX Property Pages should return FALSE



def OnBnClickedCheckAlpha(self) -> None:
    USES_CONVERSION

    pCharacter = CModelToolApplication.GetInstance().GetCharcter()
    if not pCharacter:
        return

    nCount = m_listBoxAtomic.GetSelCount()
    if nCount > 0:
        arrIndex = int[nCount]
        m_listBoxAtomic.GetSelItems(nCount, arrIndex)
        for i in range(0, nCount):
            szAtomicName = [0,]

            m_listBoxAtomic.GetText(arrIndex[i], szAtomicName)

            bFlag = m_cbAlphaTest.GetCheck()
            pCharacter.SetAlphaTest(W2A(szAtomicName), bFlag)

        del arrIndex

def OnSetActive(self) -> "BOOL":
    pCharacter = CModelToolApplication.GetInstance().GetCharcter()
    if pCharacter:
        pCharacter.SetVisible(True)
        CModelToolApplication.GetInstance().SetEditChar(pCharacter)

    return CPropertyPage.OnSetActive()

def OnKillActive(self) -> "BOOL":
    pCharacter = CModelToolApplication.GetInstance().GetCharcter()
    if pCharacter:
        pCharacter.SetVisible(False)

    return CPropertyPage.OnKillActive()

def OnBnClickedCk2side(self) -> None:
    USES_CONVERSION

    pCharacter = CModelToolApplication.GetInstance().GetCharcter()
    if not pCharacter:
        return

    nCount = m_listBoxAtomic.GetSelCount()
    if nCount > 0:
        arrIndex = int[nCount]
        m_listBoxAtomic.GetSelItems(nCount, arrIndex)
        for i in range(0, nCount):
            strAtomicName: "CString" = None
            m_listBoxAtomic.GetText(arrIndex[i], strAtomicName)
            if m_cb2Side.GetCheck():
                pCharacter.Set2Side(W2A(strAtomicName), True)
                m_cb2SideEdge.SetCheck(BST_UNCHECKED)
            else:
                pCharacter.Set2Side(W2A(strAtomicName), False)

def OnBnClickedCk2sideEdge(self) -> None:
    USES_CONVERSION

    pCharacter = CModelToolApplication.GetInstance().GetCharcter()
    if not pCharacter:
        return

    nCount = m_listBoxAtomic.GetSelCount()
    if nCount > 0:
        arrIndex = int[nCount]
        m_listBoxAtomic.GetSelItems(nCount, arrIndex)
        for i in range(0, nCount):
            strAtomicName: "CString" = None
            m_listBoxAtomic.GetText(arrIndex[i], strAtomicName)
            if m_cb2SideEdge.GetCheck():
                pCharacter.Set2SideEdge(W2A(strAtomicName), True)
                m_cb2Side.SetCheck(BST_UNCHECKED)
            else:
                pCharacter.Set2SideEdge(W2A(strAtomicName), False)
