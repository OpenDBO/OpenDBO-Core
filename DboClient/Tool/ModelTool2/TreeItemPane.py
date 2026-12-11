# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/TreeItemPane.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/TreeItemPane.cpp` (1014 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# TreeItemPane.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from ModelToolApplication import *  # noqa: F403 (it is fine)
from TreeItemPane import *  # noqa: F403 (it is fine)
from PropertyPane import *  # noqa: F403 (it is fine)
from PropertyListXML import *  # noqa: F403 (it is fine)
from MTItemPool import *  # noqa: F403 (it is fine)
from ModelDataList import *  # noqa: F403 (it is fine)


CTreeItemPane* CTreeItemPane.m_pInstance = None

# CTreeItemPane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CResizeFormView(CTreeItemPane::IDD)
        m_pInstance = self
        m_pImageList = None
        m_pItem = None

def __del__(self):
    for i in range(0, m_vFilePath.size()):
        szFilePath = m_vFilePath[i]
        NTL_ARRAY_DELETE(szFilePath)

    NTL_DELETE(m_pImageList)

def DoDataExchange(self, pDX) -> None:
    CResizeFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_TREE_RESOURCE, m_treeRes)
    DDX_Control(pDX, IDC_TREE_SCRIPT, m_treeScript)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SETFOCUS():
        def ON_WM_DESTROY():
            def ON_NOTIFY(arg0, arg1, OnTvnSelchangedTreeResource):
                def ON_NOTIFY(arg0, arg1, OnNMRclickTreeResource):
                    def ON_COMMAND(arg0, OnItemresourceExporttoscript):
                        def ON_NOTIFY(arg0, arg1, OnTvnSelchangedTreeScript):
                            def ON_NOTIFY(arg0, arg1, OnNMRclickTreeScript):
                                def ON_COMMAND(arg0, OnItemfolderNewfolder):
                                    def ON_COMMAND(arg0, OnItemfolderDelete):
                                        def ON_COMMAND(arg0, OnItemfolderImportscript):
                                            def ON_COMMAND(arg0, OnItemfolderRename):
                                                def ON_COMMAND(arg0, OnItemfolderSavetree):
                                                    def ON_COMMAND(arg0, OnItemscriptDelete):
                                                        def ON_COMMAND(arg0, OnItemscriptRename):
                                                            def ON_COMMAND(arg0, OnItemscriptSave):
                                                                def ON_COMMAND(arg0, OnItemscriptSaveas):
                                                                    def ON_COMMAND(arg0, OnItemscriptSaveall):
                                                                        def ON_NOTIFY(arg0, arg1, OnTvnEndlabeleditTreeScript):
                                                                            def ON_NOTIFY(arg0, arg1, OnTvnBegindragTreeScript):
                                                                                def ON_NOTIFY(arg0, arg1, OnTvnBeginlabeleditTreeScript):
                                                                                    def ON_NOTIFY(arg0, arg1, OnTvnDeleteitemTreeScript):
                                                                                        def ON_COMMAND(arg0, OnItemscriptOverwriteall):
                                                                                            def END_MESSAGE_MAP():


                                                                                                # CTreeItemPane diagnostics

                                                                                                # #ifdef _DEBUG  (preprocessor? i barely know her)
                                                                                                def AssertValid(self) -> None:
                                                                                                    CResizeFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CResizeFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CTreeItemPane message handlers

def OnInitialUpdate(self) -> None:
    USES_CONVERSION

    CResizeFormView.OnInitialUpdate()

    SetResize(IDC_STATIC_SCRIPT, SZ_TOP_LEFT, SZ_MIDDLE_RIGHT)
    SetResize(IDC_TREE_SCRIPT, SZ_TOP_LEFT, SZ_MIDDLE_RIGHT)
    SetResize(IDC_STATIC_RESOURCE, SZ_MIDDLE_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_TREE_RESOURCE, SZ_MIDDLE_LEFT, SZ_BOTTOM_RIGHT)

    m_treeScript.EnableMultiSelect()
    m_treeRes.EnableMultiSelect()

    m_strResPath = (CModelToolApplication.GetInstance().GetWorkDir())
    m_strResPath += "\\Item"
    m_strScriptPath = (CModelToolApplication.GetInstance().GetWorkDir())
    m_strScriptPath += MT_PATH_ITEM
    m_strTreeXMLPath = (CModelToolApplication.GetInstance().GetWorkDir())
    m_strTreeXMLPath += "\\Tool\\ModelTool\\"

    # 이미지 리스트 설정
    m_pImageList = CImageList()
    m_pImageList.Create(16, 16, ILC_COLOR32, 4, 4)
    m_pImageList.Add(AfxGetApp().LoadIcon(IDI_ICON_OPEN))
    m_pImageList.Add(AfxGetApp().LoadIcon(IDI_ICON_ITEM))  # 리소스용 아이콘
    m_pImageList.Add(AfxGetApp().LoadIcon(IDI_ICON_OBJECT_SCRIPT))  # 스크립트용 아이콘
    m_treeScript.SetImageList(m_pImageList, TVSIL_NORMAL)
    m_treeRes.SetImageList(m_pImageList, TVSIL_NORMAL)

    #  Root 설정
    tvStruct: "TV_INSERTSTRUCT" = None
    tvStruct.hParent = None
    tvStruct.hInsertAfter = TVI_LAST
    tvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE
    tvStruct.item.pszText = "Item Resource"
    tvStruct.item.iImage = 0
    m_itemResRoot = m_treeRes.InsertItem(tvStruct)
    szResPath = char[256]
    sprintf(szResPath, "%s", m_strResPath)
    m_treeRes.SetItemData(m_itemResRoot, szResPath)
    m_vFilePath.push_back(szResPath)

    tvStruct.hParent = None
    tvStruct.hInsertAfter = TVI_LAST
    tvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE
    tvStruct.item.pszText = "Item Script"
    tvStruct.item.iImage = 0
    m_itemScriptRoot = m_treeScript.InsertItem(tvStruct)

    # 1. 폴더의 내용을 읽어와서 리소스 트리에 설정한다.
    UpdateResFolder(m_treeRes, m_strResPath, m_itemResRoot, True)
    m_treeRes.Expand(m_itemResRoot, TVE_EXPAND)
    m_treeScript.Expand(m_itemScriptRoot, TVE_EXPAND)

    # 2. 기존에 작업한 내용(TreeObject.XML)이 있으면 읽어와서 스크립트 트리에 설정한다.
    strTreeFile = m_strTreeXMLPath + TREE_ITEM_FILE_NAME
    m_treeScript.LoadTree(strTreeFile)
    m_itemScriptRoot = m_treeScript.GetRootItem()

def FillFromData(self) -> None:
    # an empty tree file gives a root without a name
    m_itemScriptRoot = m_treeScript.GetRootItem()
    if m_itemScriptRoot == None:
        m_itemScriptRoot = m_treeScript.InsertItem(TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE, _T("Item Script"), 0, 0, 0, 0, 0, TVI_ROOT, TVI_LAST)
    elif m_treeScript.GetItemText(m_itemScriptRoot).IsEmpty():
        m_treeScript.SetItemText(m_itemScriptRoot, _T("Item Script"))

    # a tree arranged by hand is kept
    if ModelDataList.KeepArrangedTree(m_treeScript, m_itemScriptRoot, 2):
        return

    wait: "CWaitCursor" = None
    vEntry: "ModelDataList.ENTRY_VECTOR" = None
    ModelDataList.GetItems(m_strScriptPath, vEntry)
    ModelDataList.FillTree(m_treeScript, m_itemScriptRoot, vEntry, _T(""), 0, 0, 2)

def SetItem(self, pItem) -> None:
    if pItem == None:
        if m_pItem:
            m_pItem.SetVisible(False)
    else:
        pItem.SetVisible(True)

    m_pItem = pItem
    CModelToolApplication.GetInstance().SetEditItem(pItem)

def OnSetFocus(self, pOldWnd) -> None:
    CResizeFormView.OnSetFocus(pOldWnd)
    if m_pItem:
        m_pItem.SetVisible(True)

    GetSafeInstance(CModelToolApplication).SetAppMode(MT_MODE_ITEM)

    #HTREEITEM hItem = m_treeScript.GetSelectedItem();
    #if(hItem)
    #{
    #    m_treeScript.SelectItem(m_treeScript.GetRootItem());
    #    m_treeScript.SelectItem(hItem);
    #}

def UpdateResFolder(self, pTreeCtrl, pstr, hItemParent, bFile) -> None:
    USES_CONVERSION

    # 재귀로 돌면서 리소스 폴더의 내용을 읽어와서 리소스 트리에 설정한다.
    finder: "CFileFind" = None
    CString strWildcard(pstr)
    strWildcard += _T("\\*.*")  # start working for files

    bWorking = finder.FindFile(strWildcard)

    while bWorking:
        bWorking = finder.FindNextFile()

        # skip . and .. files; otherwise, we'd
        # recur infinitely!
        if finder.IsDots():
            continue

        # if it's a directory, recursively search it
        if finder.IsDirectory():
            str = finder.GetFilePath()
            strPathName = finder.GetFileName()

            tvStruct: "TV_INSERTSTRUCT" = None
            tvStruct.hParent = hItemParent
            tvStruct.hInsertAfter = TVI_SORT
            tvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE
            tvStruct.item.pszText = strPathName
            tvStruct.item.iImage = 0
            hItem = pTreeCtrl.InsertItem(tvStruct)

            # 아이템 데이터로 경로를 설정한다.
            strFilePath = finder.GetFilePath()
            szFilePath = CHAR[256]
            sprintf(szFilePath, "%s", strFilePath)
            pTreeCtrl.SetItemData(hItem, szFilePath)
            m_vFilePath.push_back(szFilePath)

            UpdateResFolder(pTreeCtrl, str, hItem, bFile)
        elif bFile:  # file
            strFileName = finder.GetFileName()
            strFileName.MakeUpper()
            if strFileName.Find("DFF") != -1:
                tvStruct: "TV_INSERTSTRUCT" = None
                tvStruct.hParent = hItemParent
                tvStruct.hInsertAfter = TVI_SORT
                tvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
                tvStruct.item.pszText = strFileName
                tvStruct.item.iImage = 1
                tvStruct.item.iSelectedImage = 1
                pTreeCtrl.InsertItem(tvStruct)

    finder.Close()



def OnTvnSelchangedTreeResource(self, pNMHDR, pResult) -> None:
    pNMTreeView = LPNMTREEVIEW(pNMHDR)

    USES_CONVERSION

    hItem = m_treeRes.GetSelectedItem()
    if not hItem:
        return


    # 선택된 아이템은 Bold로 나타내기 위해서 설정
    m_treeRes.SetItemBold(pNMTreeView.itemOld.hItem, False)
    m_treeRes.SetItemBold(hItem, True)


    int nImage, nSelectedImage
    m_treeRes.GetItemImage(hItem, nImage, nSelectedImage)

    if nImage == 0:  # 폴더
        return

    # 기존에 Object 데이터가 있으면 화면에 보여주고, 없으면 로드한다.
    if m_treeRes.GetItemData(hItem):
        pItem = m_treeRes.GetItemData(hItem)
        if pItem and m_pItem != pItem:
            m_pItem = pItem
            CModelToolApplication.GetInstance().SetEditItem(m_pItem)
            pItem.SetVisible(True)
    else:
        hItemFolder = m_treeRes.GetParentItem(hItem)
        if hItemFolder and m_treeRes.GetItemData(hItemFolder):
            strObjectPath = m_treeRes.GetItemData(hItemFolder)
            strObjectPath += "\\"
            strObjectPath += m_treeRes.GetItemText(hItem)

            strKeyName = m_treeRes.GetItemText(hItem)
            strKeyName.Replace(".DFF", "")

            pItem = None

            # ItemPool에 이미 생성된 Item이 있는지 체크한다.
            pItem = CMTItemPool.GetInstance().GetItem((strKeyName))
            if not pItem:
                pItem = CMTItem()
                if not pItem.Create((strObjectPath)):
                    NTL_DELETE(pItem)
                    MessageBox("Item Clump Load Fail", "Error", MB_ICONERROR)
                    *pResult = 0
                    del pItem
                    return

                pItem.GetProperty().SetName((strKeyName))
                GetSafeInstance(CMTItemPool).AddItem(pItem)

            m_treeRes.SetItemData(hItem, pItem)
            m_pItem = pItem
            CModelToolApplication.GetInstance().SetEditItem(m_pItem)
            pItem.SetVisible(True)

    *pResult = 0


def OnNMRclickTreeResource(self, pNMHDR, pResult) -> None:
    point: "CPoint" = None
    .GetCursorPos(point)

    tempPoint = point
    m_treeRes.ScreenToClient(tempPoint)
    hItem = m_treeRes.HitTest(tempPoint)
    if hItem:
        m_treeRes.SelectItem(hItem)

        nImage = 0
        nSelectedImage = 0
        m_treeRes.GetItemImage(hItem, nImage, nSelectedImage)

        menuPopup: "CMenu" = None
        subMenu = None
        menuPopup.LoadMenu(IDR_MENU_POPUP)

        if nImage == 1:  # 리소스
            subMenu = menuPopup.GetSubMenu(6)
            subMenu.TrackPopupMenu(TPM_LEFTALIGN | TPM_RIGHTBUTTON, point.x, point.y, self)

    *pResult = 0

def OnItemresourceExporttoscript(self) -> None:
    USES_CONVERSION

    hItem = m_treeRes.GetFirstSelectedItem()
    while hItem != None:
        #리소스의 이름을 확장자만 바꿔(DFF->XML) 스크립트 이름으로 저장한다.
        strResName = m_treeRes.GetItemText(hItem)
        strResName.MakeUpper()

        strKeyName = strResName
        strKeyName.Replace(".DFF", "")  #/< 확장자를 뺀이름이 keyName이 된다.

        strScriptPath = m_strScriptPath + strResName
        strScriptPath.Replace(".DFF", ".XML")

        pItem = None

        if not m_treeRes.GetItemData(hItem):
            # 데이터가 없으면 생성하여 준다.
            pItem = CMTItemPool.GetInstance().GetItem((strKeyName))
            if not pItem:
                pItem = CMTItem()
                pItem.GetProperty().SetName((strKeyName))
                GetSafeInstance(CMTItemPool).AddItem(pItem)
        else:
            pItem = m_treeRes.GetItemData(hItem)
            if not pItem.GetProperty():
                continue

        # 기존의 파일이 존재하는지 확인한다.
        hExistItem = m_treeScript.FindItem(strKeyName,True, True, True)
        if hExistItem:
            m_treeScript.SelectItem(hExistItem)
            MessageBox("Same KeyName File is Exist", None, MB_ICONERROR)
            return

        # Mesh Path를 찾는다. (폴더 아이템의 Data에 포함되어 있다)
        strMeshPath: "CString" = None
        hItemParent = m_treeRes.GetParentItem(hItem)
        if hItemParent:
            strMeshPath = m_treeRes.GetItemData(hItemParent)
            strMeshPath.Replace((CModelToolApplication.GetInstance().GetWorkDir()), ".")
            strMeshPath += "\\"

        # property를 설정한다.
        pItem.GetProperty().SetName((strKeyName))
        pItem.GetProperty().SetMeshPath((strMeshPath))
        pItem.GetProperty().SetMeshFileName((strResName))


        # 스크립트를 저장하고, 스크립트 트리의 루트폴더에 추가한다.
        if pItem.GetProperty().SaveScript((strScriptPath)):
            tvStruct: "TV_INSERTSTRUCT" = None
            tvStruct.hParent = None
            tvStruct.hInsertAfter = TVI_SORT
            tvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
            tvStruct.item.pszText = strKeyName
            tvStruct.item.iImage = 2
            tvStruct.item.iSelectedImage = 2
            hInsertItem = m_treeScript.InsertItem(tvStruct)
            m_treeScript.SetItemData(hInsertItem, pItem)
            m_treeScript.SelectItem(hInsertItem)
        else:
            MessageBox("Export Script Process Fail", "Error", MB_ICONERROR)

        hItem = m_treeRes.GetNextSelectedItem(hItem)

def OnTvnSelchangedTreeScript(self, pNMHDR, pResult) -> None:
    pNMTreeView = LPNMTREEVIEW(pNMHDR)

    USES_CONVERSION

    hItem = m_treeScript.GetSelectedItem()
    if not hItem:
        return

    # 선택된 아이템은 Bold로 나타내기 위해서 설정
    m_treeScript.SetItemBold(pNMTreeView.itemOld.hItem, False)
    m_treeScript.SetItemBold(hItem, True)

    int nImage, nSelectedImage
    m_treeScript.GetItemImage(hItem, nImage, nSelectedImage)

    if nImage == 0:  # 폴더
        return

    # 기존에 Object 데이터가 있으면 화면에 보여주고, 없으면 로드한다.
    if m_treeScript.GetItemData(hItem):
        pItem = m_treeScript.GetItemData(hItem)
        if m_pItem == pItem:
            return

        m_pItem = pItem
        CModelToolApplication.GetInstance().SetEditItem(pItem)

        # Matrix를 초기화 하고, 프로퍼티에 설정된 Offset값으로 변경하여 준다.
        matItem = CModelToolApplication.GetInstance().GetStageMatrix(pItem.GetSubWeaponOffset())
        pItem.SetMatrix(matItem)
    else:
        strFilePath = m_strScriptPath
        strFilePath += m_treeScript.GetItemText(hItem)
        strFilePath += ".XML"

        # We originally created an Item Pool to write something like Item Pane
        # I have a bug in the top code change
        # Finally, create and use a separate object. -_-; (by agebreak)
        # Check if it exists in ItemPool.
        #CMTItem* pItem = CMTItemPool::GetInstance()->GetItem(W2A(m_treeScript.GetItemText(hItem)));
        #if(pItem)
        #{
        #    if(pItem->GetProperty()->LoadScript(W2A(strFilePath)))
        #    {
        #        RwMatrix matIdentity;
        #        RwMatrixSetIdentity(&matIdentity);
        #        pItem->SetMatrix(matIdentity);
        #
        #        m_treeScript.SetItemData(hItem, (DWORD_PTR)pItem);
        #        CModelToolApplication::GetInstance()->SetEditItem(pItem);
        #
        #        m_pItem = pItem;
        #
        #        return;
        #    }
        #}
        #else
        #{
        # a model of the packed data gets its script written the first time
        ModelDataList.EnsureScript(PLENTITY_ITEM, strFilePath, m_treeScript.GetItemText(hItem))

        pItem = CMTItem()
        if pItem.GetProperty().LoadScript((strFilePath)):
            strFileName = (pItem.GetProperty().GetMeshFileName().c_str())
            strFilePath = FindFileFromPath(strFileName, m_strResPath)
            if strFilePath != "" and pItem.Create((strFilePath)):
                m_pItem = pItem
                m_treeScript.SetItemData(hItem, pItem)
                CModelToolApplication.GetInstance().SetEditItem(pItem)
                GetSafeInstance(CMTItemPool).AddItem(pItem)
                return
        #}

        # Fail
        pItem.Destroy()
        del pItem
        MessageBox("Object Script Load Fail", "Error", MB_ICONERROR)

    *pResult = 0

def OnDestroy(self) -> None:
    USES_CONVERSION

    strSaveFileName = m_strTreeXMLPath + TREE_ITEM_FILE_NAME
    m_treeScript.SaveTree(strSaveFileName)

    # 프로퍼티 리스트를 저장한다.
    OnSavePropertyList()


    CResizeFormView.OnDestroy()

def OnNMRclickTreeScript(self, pNMHDR, pResult) -> None:
    point: "CPoint" = None
    .GetCursorPos(point)

    tempPoint = point
    m_treeScript.ScreenToClient(tempPoint)
    hItem = m_treeScript.HitTest(tempPoint)
    if hItem:
        m_treeScript.SelectItem(hItem)

        int nImage, nSelectedImage
        m_treeScript.GetItemImage(hItem, nImage, nSelectedImage)

        menuPopup: "CMenu" = None
        subMenu = None
        menuPopup.LoadMenu(IDR_MENU_POPUP)

        if nImage == 0:  # 폴더
            subMenu = menuPopup.GetSubMenu(7)
            subMenu.TrackPopupMenu(TPM_LEFTALIGN | TPM_RIGHTBUTTON, point.x, point.y, self)
        else:  # 스크립트
            subMenu = menuPopup.GetSubMenu(8)
            subMenu.TrackPopupMenu(TPM_LEFTALIGN | TPM_RIGHTBUTTON, point.x, point.y, self)

    *pResult = 0

def OnItemfolderNewfolder(self) -> None:
    hItem = m_treeScript.GetSelectedItem()
    if hItem:
        m_treeScript.SelectAll(False)

        tvStruct: "TV_INSERTSTRUCT" = None
        tvStruct.hParent = hItem
        tvStruct.hInsertAfter = TVI_LAST
        tvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
        tvStruct.item.pszText = "New Folder"
        tvStruct.item.iImage = 0
        tvStruct.item.iSelectedImage = 0
        hItem = m_treeScript.InsertItem(tvStruct)
        m_treeScript.SelectItem(hItem)
        m_treeScript.EditLabel(hItem)

def OnItemfolderDelete(self) -> None:
    hItem = m_treeScript.GetSelectedItem()
    if hItem:
        strMsg: "CString" = None
        strMsg.Format("Sure Delete This Folder? [%s]", m_treeScript.GetItemText(hItem))
        if MessageBox(strMsg, None, MB_YESNO) == IDYES:
            vItems: "TREEITEM_VECTOR" = None
            m_treeScript.GetAllChildNode(hItem, vItems)
            for i in range(0, vItems.size()):
                strItemName = m_treeScript.GetItemText(vItems[i])
                strXmlFileName = m_strScriptPath
                strXmlFileName += strItemName
                strXmlFileName += ".XML"
                CFile.Remove(strXmlFileName)
            m_treeScript.DeleteItem(hItem)

def OnItemfolderImportscript(self) -> None:
    szFilter = "Item Script File (*.XML)|*.XML||"
    strPath = m_strScriptPath + "*.XML"
    CFileDialog dlg(True, None, strPath, OFN_HIDEREADONLY | OFN_OVERWRITEPROMPT, szFilter)
    if dlg.DoModal() == IDOK:
        sLoadFileName = dlg.GetFileName()
        sLoadFileName.MakeUpper()
        sLoadFileName.Replace(".XML", "")

        # 트리에 항목을 추가한다. (파일명만 추가하면 된다)

        sTvStruct: "TV_INSERTSTRUCT" = None
        sTvStruct.hParent = m_treeScript.GetSelectedItem()
        sTvStruct.hInsertAfter = TVI_SORT
        sTvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
        sTvStruct.item.iImage = 2
        sTvStruct.item.iSelectedImage = 2
        sTvStruct.item.pszText = sLoadFileName
        hItem = m_treeScript.InsertItem(sTvStruct)
        m_treeScript.SelectItem(hItem)

def OnItemfolderRename(self) -> None:
    hItem = m_treeScript.GetSelectedItem()
    if hItem:
        m_treeScript.EditLabel(hItem)

def OnItemfolderSavetree(self) -> None:
    # Save the current tree structure.
    strSaveFileName = m_strTreeXMLPath + TREE_ITEM_FILE_NAME
    m_treeScript.SaveTree(strSaveFileName)

    # PropertyList is also stored.
    OnSavePropertyList()

    MessageBox("Tree Save Complete")

def OnItemscriptDelete(self) -> None:
    hItem = m_treeScript.GetFirstSelectedItem()

    vItems: "TREEITEM_VECTOR" = None
    strMsg = "Sure Delete This Script?\n\n"
    while hItem:
        vItems.push_back(hItem)

        strMsg += m_treeScript.GetItemText(hItem) + "\n"
        hItem = m_treeScript.GetNextSelectedItem(hItem)

    if MessageBox(strMsg, None, MB_YESNO) == IDYES:
        for i in range(0, vItems.size()):
            strItemName = m_treeScript.GetItemText(vItems[i])
            strXmlFileName = m_strScriptPath
            strXmlFileName += strItemName
            strXmlFileName += ".XML"
            CFile.Remove(strXmlFileName)
            m_treeScript.DeleteItem(vItems[i])

def OnItemscriptRename(self) -> None:
    hItem = m_treeScript.GetSelectedItem()
    if hItem:
        m_strPrevFileName = m_treeScript.GetItemText(hItem)
        m_strPrevFileName += ".XML"

        m_treeScript.EditLabel(hItem)

def OnItemscriptSave(self) -> None:
    hItem = m_treeScript.GetFirstSelectedItem()
    while hItem:
        int nImage, nSelectedImage
        m_treeScript.GetItemImage(hItem, nImage, nSelectedImage)
        if nImage != 0:
            bRet = OnSaveScript(hItem)
            if not bRet:
                strMsg: "CString" = None
                strMsg.Format("[%s] Script Save Fail", m_treeScript.GetItemText(hItem))
                MessageBox(strMsg, None, MB_ICONERROR)

        hItem = m_treeScript.GetNextSelectedItem(hItem)

def OnItemscriptSaveas(self) -> None:
    USES_CONVERSION

    hItem = m_treeScript.GetSelectedItem()
    if not hItem:
        return

    pItem = m_treeScript.GetItemData(hItem)
    if not pItem:
        return

    strItemName = m_treeScript.GetItemText(hItem)
    strItemName.Replace("*", "")

    szFilter = "Item Script File (*.XML)|*.XML||"
    strPath = m_strScriptPath + strItemName + ".XML"
    CFileDialog dlg(False, "XML", strPath, OFN_HIDEREADONLY | OFN_OVERWRITEPROMPT, szFilter)

    if dlg.DoModal() == IDOK:
        #  파일을 저장한다.
        strSaveFileName = dlg.GetFileName()
        strSaveFilePath = dlg.GetPathName()

        strSaveFileName.MakeUpper()
        strSaveFileName.Replace(".XML", "")

        strTempKeyName = (pItem.GetProperty().GetName())
        pItem.GetProperty().SetName((strSaveFileName))
        if pItem.GetProperty().SaveScript((strSaveFilePath)):
            # 트리에 항목을 추가한다. (파일명만 추가하면 된다)
            sTvStruct: "TV_INSERTSTRUCT" = None
            sTvStruct.hParent = m_treeScript.GetParentItem(hItem)
            sTvStruct.hInsertAfter = TVI_SORT
            sTvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
            sTvStruct.item.iImage = 2
            sTvStruct.item.iSelectedImage = 2
            sTvStruct.item.pszText = strSaveFileName
            hItem = m_treeScript.InsertItem(sTvStruct)
            m_treeScript.SelectItem(hItem)

        pItem.GetProperty().SetName((strTempKeyName))

def OnItemscriptSaveall(self) -> None:
    vItems: "TREEITEM_VECTOR" = None
    m_treeScript.GetAllChildNode(m_treeScript.GetRootItem(), vItems)

    for i in range(0, vItems.size()):
        int nImage, nSelectedImage
        m_treeScript.GetItemImage(vItems[i], nImage, nSelectedImage)

        if nImage != 0:  # 스크립트만 저장한다.
            OnSaveScript(vItems[i])

def OnItemscriptOverwriteall(self) -> None:
    USES_CONVERSION

    vItems: "TREEITEM_VECTOR" = None
    m_treeScript.GetAllChildNode(m_treeScript.GetRootItem(), vItems)

    for each(HTREEITEM hItem in vItems)
        int nImage, nSelectedImage
        m_treeScript.GetItemImage(hItem, nImage, nSelectedImage)

        if nImage != 0:  # 스크립트만 저장한다.
            pItem = m_treeScript.GetItemData(hItem)
            if pItem:
                OnSaveScript(hItem)
            else:  # 생선된 객체가 없으면 생성을 한후에 저장을한다.
                strFilePath = m_strScriptPath
                strFilePath += m_treeScript.GetItemText(hItem)
                strFilePath += ".XML"

                pProperty = NTL_NEW CNtlPLItemProperty()
                if pProperty.LoadScript((strFilePath)):
                    pass  # TODO(snake): port the rest of this
                    # MSXML에서 300개 이상정도 되는 파일들을 new->로드->delete하면 뻑이 난다. -_-;
                    #pItem->GetProperty()->SaveScript(W2A(strFilePath));
                NTL_DELETE(pProperty)

def OnSaveScript(self, hItem) -> "RwBool":
    USES_CONVERSION

    if not hItem:
        return False

    pItem = m_treeScript.GetItemData(hItem)
    if pItem:
        scriptName = m_treeScript.GetItemText(hItem)
        scriptName.Replace("*", "")
        strFileName = m_strScriptPath + scriptName
        strFileName += ".XML"

        pItem.GetProperty().SetName((scriptName))

        if pItem.GetProperty().SaveScript((strFileName)):
            # * 표시가 있으면 없애준다.
            m_treeScript.SetItemText(hItem, scriptName)
            return True

    return False

def OnTvnEndlabeleditTreeScript(self, pNMHDR, pResult) -> None:
    pTVDispInfo = LPNMTVDISPINFO(pNMHDR)

    USES_CONVERSION

    strText = pTVDispInfo.item.pszText
    if strText != "":
        m_treeScript.SetItemText(pTVDispInfo.item.hItem, strText)

        hItem = m_treeScript.GetSelectedItem()
        int nImage, nSelectedImage
        m_treeScript.GetItemImage(hItem, nImage, nSelectedImage)

        if nImage == 2:  # 스크립트라면 파일명도 변경하여 준다.
            pItem = m_treeScript.GetItemData(hItem)
            if pItem:
                strOrgFileName = m_strScriptPath + m_strPrevFileName
                strNewFileName = m_strScriptPath + strText + ".XML"
                nModify = strOrgFileName.Remove('*')
                strNewFileName.Remove('*')

                CFile.Rename(strOrgFileName, strNewFileName)

                pItem.GetProperty().SetName((strText))
                CModelToolApplication.GetInstance().SetEditItem(pItem)

                # 원래 "*" 붙어있는것은 이름 변경후에 다시 "*"를 붙여준다.
                if nModify > 0:
                    OnDataChanged()

    *pResult = 0

def OnTvnBegindragTreeScript(self, pNMHDR, pResult) -> None:
    #LPNMTREEVIEW pNMTreeView = reinterpret_cast<LPNMTREEVIEW>(pNMHDR);
    *pResult = 0

def OnTvnBeginlabeleditTreeScript(self, pNMHDR, pResult) -> None:
    #LPNMTVDISPINFO pTVDispInfo = reinterpret_cast<LPNMTVDISPINFO>(pNMHDR);
    *pResult = 0

def OnDataChanged(self) -> None:
    # 데이터가 변경되면 스크립트명앞에 '*'를 붙여줘서 표시한다.
    hSelectedItem = m_treeScript.GetSelectedItem()
    if hSelectedItem:
        strItemName = m_treeScript.GetItemText(hSelectedItem)
        if strItemName.Find("*") < 0:
            strItemName.Insert(0, "*")
            m_treeScript.SetItemText(hSelectedItem, strItemName)

def OnShowSaveForChanges(self) -> None:
    vTreeItem: "TREEITEM_VECTOR" = None
    vChangeItem: "TREEITEM_VECTOR" = None
    m_treeScript.GetAllChildNode(m_treeScript.GetRootItem(), vTreeItem)

    # *표시가 있는 아이템들을 리스트에 담는다.
    for i in range(0, vTreeItem.size()):
        hItem = vTreeItem[i]
        if m_treeScript.GetItemData(hItem):
            strScriptName = m_treeScript.GetItemText(hItem)
            if strScriptName.Find("*") >= 0:
                strScriptName.Replace("*", "")
                m_treeScript.SetItemText(hItem, strScriptName)
                vChangeItem.push_back(hItem)


    if vChangeItem.size():
        CString strTitle, strScriptList, strMsg
        strTitle.Format("< Item > Save Changes to following Items?\n\n")
        for i in range(0, vChangeItem.size()):
            hItem = vChangeItem[i]
            strScriptList += m_treeScript.GetItemText(hItem)
            strScriptList += "\n"

        strScriptList += "\n"
        strMsg = strTitle + strScriptList
        if MessageBox(strMsg, "Item", MB_YESNO) == IDYES:
            for i in range(0, vChangeItem.size()):
                strScriptName = m_treeScript.GetItemText(vChangeItem[i])
                OnSaveScript(vChangeItem[i])

def OnSavePropertyList(self) -> None:
    strPropertyListFileName = m_strScriptPath + ITEM_PROPERTY_LIST_FILE_NAME

    vItem: "TREEITEM_VECTOR" = None
    m_treeScript.GetAllChildNode(m_treeScript.GetRootItem(), vItem)
    xmlPropertyList: "CPropertyListXML" = None
    xmlPropertyList.Save(strPropertyListFileName, CPropertyListXML.PROPERTY_ITEM, m_treeScript, vItem)

def OnTvnDeleteitemTreeScript(self, pNMHDR, pResult) -> None:
    #LPNMTREEVIEW pNMTreeView = reinterpret_cast<LPNMTREEVIEW>(pNMHDR);
    *pResult = 0
