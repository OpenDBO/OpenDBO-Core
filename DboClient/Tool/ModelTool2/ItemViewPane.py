# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/ItemViewPane.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/ItemViewPane.cpp` (274 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ItemViewPane.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from TreeItemPane import *  # noqa: F403 (it is fine)
from ItemViewPane import *  # noqa: F403 (it is fine)
from MTItemPool import *  # noqa: F403 (it is fine)
from UITheme import *  # noqa: F403 (it is fine)

# CItemViewPane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    CItemViewPane* CItemViewPane.m_pInstance = None

def __init__(self):
    super().__init__()  # was a C++ initializer list: CResizeFormView(CItemViewPane::IDD)
    m_pImageList = None
    m_pCharacter = None

    m_colorSelect = RGB(0, 0, 255)
    m_colorNon = RGB(0, 0, 0)

    m_pInstance = self

def __del__(self):
    NTL_DELETE(m_pImageList)

def DoDataExchange(self, pDX) -> None:
    CResizeFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_TREE_ITEM, m_treeItem)
    DDX_Control(pDX, IDC_CHECK_ITEM, m_ckItemView)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SHOWWINDOW():
        def ON_NOTIFY(arg0, arg1, arg2):
            def ON_BN_CLICKED(arg0, OnBnClickedCheckItem):
                def END_MESSAGE_MAP():


                    # CItemViewPane diagnostics

                    # #ifdef _DEBUG  (preprocessor? i barely know her)
                    def AssertValid(self) -> None:
                        CResizeFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CResizeFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CItemViewPane message handlers

def OnInitialUpdate(self) -> None:
    CResizeFormView.OnInitialUpdate()

    SetResize(IDC_TREE_ITEM, SZ_TOP_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_CHECK_ITEM, SZ_BOTTOM_LEFT, SZ_BOTTOM_RIGHT)

    # 이미지 리스트 설정
    m_pImageList = CImageList()
    m_pImageList.Create(16, 16, ILC_COLOR32, 4, 4)
    m_pImageList.Add(AfxGetApp().LoadIcon(IDI_ICON_OPEN))
    m_pImageList.Add(AfxGetApp().LoadIcon(IDI_ICON_ITEM))  # 리소스용 아이콘
    m_pImageList.Add(AfxGetApp().LoadIcon(IDI_ICON_OBJECT_SCRIPT))  # 스크립트용 아이콘
    m_treeItem.SetImageList(m_pImageList, TVSIL_NORMAL)

    m_ckItemView.SetCheck(True)

def OnShowWindow(self, bShow, nStatus) -> None:
    CResizeFormView.OnShowWindow(bShow, nStatus)

    if not bShow:
        return

    # 윈도우가 나타날때 내용을 Update한다.
    UpdateTree()

    # 현재 Edit중인 캐릭터를 설정한다.
    SetCharacter(CModelToolApplication.GetInstance().GetEditChar())

def UpdateTree(self) -> None:
    USES_CONVERSION

    strXmlFile = (CModelToolApplication.GetInstance().GetWorkDir())
    strXmlFile += MT_PATH_TOOL
    strXmlFile += MT_TREE_ITEM
    m_treeItem.LoadTree(strXmlFile)

def SetCharacter(self, pCharacter) -> None:
    if m_pCharacter == pCharacter:
        return

    m_pCharacter = pCharacter

    if pCharacter:
        m_treeItem.ResetBoldColor()
        m_treeItem.EnableWindow(True)
    else:
        m_treeItem.EnableWindow(False)

def OnTvnSelchangedTreeItem(self, pNMHDR, pResult) -> None:
    if m_ckItemView.GetCheck() == False:
        return

    USES_CONVERSION

    pNMTreeView = LPNMTREEVIEW(pNMHDR)

    hItem = m_treeItem.GetSelectedItem()
    if not hItem:
        return

    int nImage, nSelectImage
    m_treeItem.GetItemImage(hItem, nImage, nSelectImage)
    if nImage == 0:
        return

    strXMLFilePath = (CModelToolApplication.GetInstance().GetWorkDir())
    strXMLFilePath += MT_PATH_ITEM
    strXMLFilePath += m_treeItem.GetItemText(hItem)
    strXMLFilePath += ".XML"

    if m_treeItem.GetItemData(hItem):
        # 만약 Item Pane에 수정한 값이 있다면 적용한다.
        pItem = m_treeItem.GetItemData(hItem)
        pItem.GetProperty().LoadScript((strXMLFilePath))
        EquipItem(hItem)
    else:
        # 원래는 Item Pane과 같이 쓰기 위해서 Item Pool을 만들어서
        # 공용으로 썻는데.. 상위 코드의 변경으로 버그가 생겨서
        # 결국 따로 객체를 생성해서 사용한다. -_-; (by agebreak)
        #CMTItem* pItem = NULL;
        #pItem = CMTItemPool::GetInstance()->GetItem(W2A(m_treeItem.GetItemText(hItem)));
        #if(pItem)
        #{
        #    m_treeItem.SetItemData(hItem, (DWORD_PTR)pItem);
        #    EquipItem(hItem);
        #    return;
        #}
        #else
        #{

        pItem = CMTItem()
        if pItem.GetProperty().LoadScript((strXMLFilePath)):
            pItem.SetProperty(pItem.GetProperty())

            .SetCurrentDirectoryA(CModelToolApplication.GetInstance().GetWorkDir())
            strClumpFilePath = (pItem.GetProperty().GetMeshPath().c_str())
            strClumpFilePath += (pItem.GetProperty().GetMeshFileName().c_str())
            if pItem.Create((strClumpFilePath), True):
                m_treeItem.SetItemData(hItem, pItem)
                GetSceneManager().AddPLEntity(pItem)
                EquipItem(hItem)
                return
        #}

        MessageBox("Item Script Load Fail!", "Item View", MB_ICONERROR)
        NTL_DELETE(pItem)

    *pResult = 0

def EquipItem(self, hItem) -> None:
    USES_CONVERSION

    if not m_pCharacter or not hItem:
        return

    pItem = m_treeItem.GetItemData(hItem)
    if not pItem:
        return

    pItem.SetAnimation(ITEM_IDLE)
    pItem.SetAnimUpdate(True)

    m_treeItem.SetItemBold(hItem)
    m_treeItem.SetItemColor(hItem, UITheme.GetAccentColor())

    pRemoveItem = m_pCharacter.SetChangeEquipItemForTool(pItem)

    # 테스트
    #pItem->SetUpgradeEffect(1);

    if pRemoveItem and pRemoveItem != pItem:
        pRemoveItem.SetVisible(False)
        strRemoveItemName = (pRemoveItem.GetProperty().GetName())
        hRemoveItem = m_treeItem.FindItem(strRemoveItemName, False, True, True)
        if hRemoveItem:
            m_treeItem.SetItemBold(hRemoveItem, False)
            m_treeItem.SetItemColor(hRemoveItem, m_colorNon)
def OnBnClickedCheckItem(self) -> None:
    if not m_pCharacter:
        return

    bCheck = m_ckItemView.GetCheck()
    if bCheck:
        m_treeItem.EnableWindow(True)

        # 기존에 붙어있던 Item들을 부착한다.
        for i in range(0, m_vAttachItem.size()):
            m_pCharacter.SetChangeEquipItem(m_vAttachItem[i])
    else:
        m_treeItem.EnableWindow(False)

        # Attach된 모든 Item을 제거한다
        m_vAttachItem.clear()
        while m_pCharacter.GetEquipItem().GetEquipItemList().size():
            pItem = *(m_pCharacter.GetEquipItem().GetEquipItemList().begin())
            if pItem:
                m_vAttachItem.push_back(pItem)
                m_pCharacter.SetRemoveEquipItem(pItem)

        # 사실상 Clump를 다시 Loading 한다.
        m_pCharacter.LoadClump(m_pCharacter.GetClumpName())
        uiAnimKey = m_pCharacter.GetCurrentAnimKey()
        if uiAnimKey:
            m_pCharacter.SetAnim(m_pCharacter.GetCurrentAnimKey())
