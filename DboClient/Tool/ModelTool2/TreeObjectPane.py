# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/TreeObjectPane.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/TreeObjectPane.cpp` (940 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# TreeObjectPane.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from shlobj import *  # noqa: F403 (it is fine)
from PropertyPane import *  # noqa: F403 (it is fine)
from PropertyListXML import *  # noqa: F403 (it is fine)
from TreeObjectPane import *  # noqa: F403 (it is fine)
from NaviMeshPane import *  # noqa: F403 (it is fine)
from ModelDataList import *  # noqa: F403 (it is fine)

CTreeObjectPane* CTreeObjectPane.m_pInstance = None
# CTreeObjectPane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CResizeFormView(CTreeObjectPane::IDD)
        m_pInstance = self
        m_pObject = None

def __del__(self):
    for i in range(0, m_vMTObject.size()):
        pMTObject = m_vMTObject[i]
        NTL_DELETE(pMTObject)

    for i in range(0, m_vFilePath.size()):
        szFilePath = m_vFilePath[i]
        NTL_ARRAY_DELETE(szFilePath)

    def NTL_DELETE(m_pImageList):
        pass  # TODO(snake): port the rest of this

    def DoDataExchange(self, pDX) -> None:
        CFormView.DoDataExchange(pDX)
        DDX_Control(pDX, IDC_TREE_SCRIPT, m_treeScript)
        DDX_Control(pDX, IDC_TREE_RESOURCE, m_treeRes)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_NOTIFY(arg0, arg1, OnNMRclickTreeResource):
        def ON_COMMAND(arg0, OnObjectresourceExporttoscript):
            def ON_NOTIFY(arg0, arg1, OnTvnSelchangedTreeResource):
                def ON_NOTIFY(arg0, arg1, OnTvnSelchangedTreeScript):
                    def ON_WM_SETFOCUS():
                        def ON_NOTIFY(arg0, arg1, OnNMRclickTreeScript):
                            def ON_COMMAND(arg0, OnObjectfolderNewfolder):
                                def ON_NOTIFY(arg0, arg1, OnTvnEndlabeleditTreeScript):
                                    def ON_COMMAND(arg0, OnObjectfolderRename):
                                        def ON_COMMAND(arg0, OnObjectfolderDelete):
                                            def ON_COMMAND(arg0, OnObjectfolderImportscript):
                                                def ON_COMMAND(arg0, OnObjectscriptRename):
                                                    def ON_COMMAND(arg0, OnObjectscriptDelete):
                                                        def ON_WM_DESTROY():
                                                            def ON_COMMAND(arg0, OnObjectscriptSave):
                                                                def ON_COMMAND(arg0, OnObjectscriptSaveas):
                                                                    def ON_COMMAND(arg0, OnObjectscriptSaveall):
                                                                        def ON_COMMAND(arg0, OnObjectfolderSavetree):
                                                                            def ON_NOTIFY(arg0, arg1, OnTvnDeleteitemTreeScript):
                                                                                def END_MESSAGE_MAP():


                                                                                    # CTreeObjectPane diagnostics

                                                                                    # #ifdef _DEBUG  (preprocessor? i barely know her)
                                                                                    def AssertValid(self) -> None:
                                                                                        CResizeFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CResizeFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CTreeObjectPane message handlers

def OnInitialUpdate(self) -> None:
    USES_CONVERSION

    CResizeFormView.OnInitialUpdate()

    SetResize(IDC_STATIC_SCRIPT, SZ_TOP_LEFT, SZ_MIDDLE_RIGHT)
    SetResize(IDC_TREE_SCRIPT, SZ_TOP_LEFT, SZ_MIDDLE_RIGHT)
    SetResize(IDC_STATIC_RESOURCE, SZ_MIDDLE_LEFT, SZ_BOTTOM_RIGHT)
    SetResize(IDC_TREE_RESOURCE, SZ_MIDDLE_LEFT, SZ_BOTTOM_RIGHT)

    m_treeScript.EnableMultiSelect()
    m_treeRes.EnableMultiSelect()

    m_strObjectPath = (CModelToolApplication.GetInstance().GetWorkDir())
    m_strObjectPath += "\\Object\\Mesh"
    m_strScriptPath = (CModelToolApplication.GetInstance().GetWorkDir())
    m_strScriptPath += MT_PATH_OBJECT
    m_strTreeXMLPath = (CModelToolApplication.GetInstance().GetWorkDir())
    m_strTreeXMLPath += "\\Tool\\ModelTool\\"

    # 이미지 리스트 설정
    m_pImageList = CImageList()
    m_pImageList.Create(16, 16, ILC_COLOR32, 4, 4)
    m_pImageList.Add(AfxGetApp().LoadIcon(IDI_ICON_OPEN))
    m_pImageList.Add(AfxGetApp().LoadIcon(IDI_ICON_OBJECT))  # 리소스용 아이콘
    m_pImageList.Add(AfxGetApp().LoadIcon(IDI_ICON_OBJECT_SCRIPT))  # 오브젝트 스크립트용 아이콘
    m_treeScript.SetImageList(m_pImageList, TVSIL_NORMAL)
    m_treeRes.SetImageList(m_pImageList, TVSIL_NORMAL)

    #  Root 설정
    tvStruct: "TV_INSERTSTRUCT" = None
    tvStruct.hParent = None
    tvStruct.hInsertAfter = TVI_LAST
    tvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE
    tvStruct.item.pszText = "Object Resource"
    tvStruct.item.iImage = 0
    m_itemResRoot = m_treeRes.InsertItem(tvStruct)
    szResPath = CHAR[256]
    sprintf(szResPath, "%s", m_strObjectPath)
    m_treeRes.SetItemData(m_itemResRoot, szResPath)
    m_vFilePath.push_back(szResPath)

    tvStruct.hParent = None
    tvStruct.hInsertAfter = TVI_LAST
    tvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE
    tvStruct.item.pszText = "Object Script"
    tvStruct.item.iImage = 0
    m_itemScriptRoot = m_treeScript.InsertItem(tvStruct)

    # 1. Read the contents of the folder and set it in the resource tree.
    UpdateResFolder(m_treeRes, m_strObjectPath, m_itemResRoot, True)
    m_treeRes.Expand(m_itemResRoot, TVE_EXPAND)

    # 2. If there is any existing work (TreeObject.XML), read it and set it in the script tree.
    strTreeFile = m_strTreeXMLPath + SAVE_FILE_NAME
    m_treeScript.LoadTree(strTreeFile)
    m_itemScriptRoot = m_treeScript.GetRootItem()

def FillFromData(self) -> None:
    # an empty tree file gives a root without a name
    m_itemScriptRoot = m_treeScript.GetRootItem()
    if m_itemScriptRoot == None:
        m_itemScriptRoot = m_treeScript.InsertItem(TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE, _T("Object Script"), 0, 0, 0, 0, 0, TVI_ROOT, TVI_LAST)
    elif m_treeScript.GetItemText(m_itemScriptRoot).IsEmpty():
        m_treeScript.SetItemText(m_itemScriptRoot, _T("Object Script"))

    # a tree arranged by hand is kept
    if ModelDataList.KeepArrangedTree(m_treeScript, m_itemScriptRoot, 2):
        return

    wait: "CWaitCursor" = None
    vEntry: "ModelDataList.ENTRY_VECTOR" = None
    ModelDataList.GetObjects(m_strScriptPath, vEntry)
    ModelDataList.FillTree(m_treeScript, m_itemScriptRoot, vEntry, _T(""), 0, 0, 2)

def OnSetFocus(self, pOldWnd) -> None:
    CResizeFormView.OnSetFocus(pOldWnd)
    if m_pObject:
        m_pObject.SetVisible(True)

    CModelToolApplication.GetInstance().SetAppMode(MT_MODE_OBJECT)

    #HTREEITEM hItem = m_treeScript.GetSelectedItem();
    #if(hItem)
    #{
    #    m_treeScript.SelectItem(m_treeScript.GetRootItem());
    #    m_treeScript.SelectItem(hItem);
    #}

def SetObject(self, pObject) -> None:
    if pObject == None:
        if m_pObject:
            m_pObject.SetVisible(False)
    else:
        pObject.SetVisible(True)

    m_pObject = pObject
    CModelToolApplication.GetInstance().SetEditObject(pObject)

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
            #pTreeCtrl->Expand(hItem, TVE_EXPAND);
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
                hItem = pTreeCtrl.InsertItem(tvStruct)

    finder.Close()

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
            subMenu = menuPopup.GetSubMenu(4)
            subMenu.TrackPopupMenu(TPM_LEFTALIGN | TPM_RIGHTBUTTON, point.x, point.y, self)
        else:  # 스크립트
            subMenu = menuPopup.GetSubMenu(5)
            subMenu.TrackPopupMenu(TPM_LEFTALIGN | TPM_RIGHTBUTTON, point.x, point.y, self)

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
            subMenu = menuPopup.GetSubMenu(3)
            subMenu.TrackPopupMenu(TPM_LEFTALIGN | TPM_RIGHTBUTTON, point.x, point.y, self)

    *pResult = 0

def OnTvnSelchangedTreeScript(self, pNMHDR, pResult) -> None:
    USES_CONVERSION

    pNMTreeView = LPNMTREEVIEW(pNMHDR)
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
        pObject = m_treeScript.GetItemData(hItem)
        if m_pObject and m_pObject != pObject:
            m_pObject.SetVisible(False)
            m_pObject = pObject

        pObject.SetVisible(True)
        CModelToolApplication.GetInstance().SetEditObject(pObject)
    else:
        strFilePath = m_strScriptPath
        strFilePath += m_treeScript.GetItemText(hItem)
        strFilePath += ".XML"

        .SetCurrentDirectoryA(CModelToolApplication.GetInstance().GetWorkDir())

        # a model of the packed data gets its script written the first time
        ModelDataList.EnsureScript(PLENTITY_OBJECT, strFilePath, m_treeScript.GetItemText(hItem))

        pObject = CMTObject()
        if pObject.GetProperty().LoadScript((strFilePath)):
            #UVAnim 데이터가 있으면 Clump를 Load하기 전에 적용한다.
            if pObject.GetProperty().m_strUVAnimFileName.size() > 0:
                pObject.SetUVAnim(pObject.GetProperty().m_strUVAnimFileName.c_str())

            strFileName = (pObject.GetProperty().GetDffName())
            strFilePath = FindFileFromPath(strFileName, m_strObjectPath)
            if strFilePath != "":
                if pObject.LoadClump((strFilePath)):
                    if m_pObject:
                        m_pObject.SetVisible(False)

                    .SetCurrentDirectoryA(CModelToolApplication.GetInstance().GetWorkDir())

                    # Anim이 있으면 적용한다.
                    if pObject.GetProperty().m_strAnimFileName.size():
                        pObject.SetAnimation(pObject.GetProperty().m_strAnimFileName.c_str())

                    m_pObject = pObject
                    m_treeScript.SetItemData(hItem, pObject)
                    CModelToolApplication.GetInstance().SetEditObject(pObject)
                    m_vMTObject.push_back(pObject)
                    return

        # Fail
        pObject.Destroy()
        del pObject

        MessageBox("Object Script Load Fail", "Error", MB_ICONERROR)


    *pResult = 0


def OnTvnSelchangedTreeResource(self, pNMHDR, pResult) -> None:
    USES_CONVERSION

    pNMTreeView = LPNMTREEVIEW(pNMHDR)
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
        pObject = m_treeRes.GetItemData(hItem)
        if pObject and m_pObject != pObject:
            m_pObject = pObject
            CModelToolApplication.GetInstance().SetEditObject(pObject)
    else:
        hItemFolder = m_treeRes.GetParentItem(hItem)
        if hItemFolder and m_treeRes.GetItemData(hItemFolder):
            strObjectPath = m_treeRes.GetItemData(hItemFolder)
            strObjectPath += "\\"
            strObjectPath += m_treeRes.GetItemText(hItem)

            pObject = CMTObject()
            if pObject.LoadClump((strObjectPath)):
                m_treeRes.SetItemData(hItem, pObject)
                m_pObject = pObject
                CModelToolApplication.GetInstance().SetEditObject(pObject)
                m_vMTObject.push_back(pObject)
            else:
                pObject.Destroy()
                del pObject
                pObject = None

    *pResult = 0

def OnObjectresourceExporttoscript(self) -> None:
    USES_CONVERSION

    hItem = m_treeRes.GetFirstSelectedItem()
    while hItem != None:
        pObject = None

        if not m_treeRes.GetItemData(hItem):
            # 데이터가 없으면 생성하여 준다.
            pObject = CMTObject()
            m_vMTObject.push_back(pObject)
        else:
            pObject = m_treeRes.GetItemData(hItem)
            if not pObject.GetProperty():
                continue

        #리소스의 이름을 확장자만 바꿔(DFF->XML) 스크립트 이름으로 저장한다.
        strResName = m_treeRes.GetItemText(hItem)
        strResName.MakeUpper()

        strKeyName = strResName
        strKeyName.Replace(".DFF", "")  #/< 확장자를 뺀이름이 keyName이 된다.

        strScriptPath = m_strScriptPath + strResName
        strScriptPath.Replace(".DFF", ".XML")

        # 기존의 파일이 존재하는지 확인한다.
        hExistItem = m_treeScript.FindItem(strKeyName,True, True, True)
        if hExistItem:
            m_treeScript.SelectItem(hExistItem)
            MessageBox("Same KeyName File is Exist", None, MB_ICONERROR)
            return

        # property를 설정한다.
        pObject.GetProperty().SetName((strKeyName))
        pObject.GetProperty().SetDffName((strResName))
        pObject.GetProperty().m_strMeshPath = (OBJECT_MESH_PATH)
        pObject.GetProperty().m_strTexPath = (OBJECT_TEXTURE_PATH)

        # 스크립트를 저장하고, 스크립트 트리의 루트폴더에 추가한다.
        if pObject.GetProperty().SaveScript((strScriptPath)):
            tvStruct: "TV_INSERTSTRUCT" = None
            #tvStruct.hParent      = m_itemScriptRoot;
            tvStruct.hParent = None
            tvStruct.hInsertAfter = TVI_SORT
            tvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
            tvStruct.item.pszText = strKeyName
            tvStruct.item.iImage = 2
            tvStruct.item.iSelectedImage = 2
            hInsertItem = m_treeScript.InsertItem(tvStruct)
            m_treeScript.SelectItem(hInsertItem)
        else:
            MessageBox("Export Script Process Fail", "Error", MB_ICONERROR)

        hItem = m_treeRes.GetNextSelectedItem(hItem)


def OnObjectfolderNewfolder(self) -> None:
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



def OnTvnEndlabeleditTreeScript(self, pNMHDR, pResult) -> None:
    USES_CONVERSION

    pTVDispInfo = LPNMTVDISPINFO(pNMHDR)

    strText = pTVDispInfo.item.pszText
    if strText != "":
        m_treeScript.SetItemText(pTVDispInfo.item.hItem, strText)

        hItem = m_treeScript.GetSelectedItem()
        int nImage, nSelectedImage
        m_treeScript.GetItemImage(hItem, nImage, nSelectedImage)

        if nImage == 2:  # 스크립트라면 파일명도 변경하여 준다.
            pObject = m_treeScript.GetItemData(hItem)
            if pObject:
                strOrgFileName = m_strScriptPath + m_strPrevFileName
                strNewFileName = m_strScriptPath + strText + ".XML"
                nModify = strOrgFileName.Remove('*')
                strNewFileName.Remove('*')

                CFile.Rename(strOrgFileName, strNewFileName)

                pObject.GetProperty().SetName((strText))
                CModelToolApplication.GetInstance().SetEditObject(pObject)

                # 원래 "*" 붙어있는것은 이름 변경후에 다시 "*"를 붙여준다.
                if nModify > 0:
                    OnDataChanged()


    *pResult = 0

def OnObjectfolderRename(self) -> None:
    hItem = m_treeScript.GetSelectedItem()
    if hItem:
        m_treeScript.EditLabel(hItem)

def OnObjectfolderDelete(self) -> None:
    hItem = m_treeScript.GetSelectedItem()
    if hItem:
        strMsg: "CString" = None
        strMsg.Format("Sure Delete This Folder? [%s]", m_treeScript.GetItemText(hItem))
        if MessageBox(strMsg, None, MB_YESNO) == IDYES:
            vItems: "TREEITEM_VECTOR" = None
            m_treeScript.GetAllChildNode(hItem, vItems)
            for i in range(0, vItems.size()):
                int nImage, nSelectedImage
                m_treeScript.GetItemImage(vItems[i], nImage, nSelectedImage)
                if nImage == 0:  # 폴더
                    continue

                strItemName = m_treeScript.GetItemText(vItems[i])
                strXmlFileName = m_strScriptPath
                strXmlFileName += strItemName
                strXmlFileName += ".XML"
                CFile.Remove(strXmlFileName)
            m_treeScript.DeleteItem(hItem)

def OnObjectfolderImportscript(self) -> None:
    szFilter = "Object Script File (*.XML)|*.XML||"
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


def OnObjectscriptRename(self) -> None:
    hItem = m_treeScript.GetSelectedItem()
    if hItem:
        m_strPrevFileName = m_treeScript.GetItemText(hItem)
        m_strPrevFileName += ".XML"

        m_treeScript.EditLabel(hItem)

def OnObjectscriptDelete(self) -> None:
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
            m_treeScript.DeleteItem(vItems[i])
            CFile.Remove(strXmlFileName)


def OnDestroy(self) -> None:
    USES_CONVERSION

    strSaveFileName = m_strTreeXMLPath + SAVE_FILE_NAME
    m_treeScript.SaveTree(strSaveFileName)

    # 프로퍼티 리스트를 저장한다.
    OnSavePropertyList()


    CResizeFormView.OnDestroy()

def OnObjectscriptSave(self) -> None:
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

def OnObjectscriptSaveas(self) -> None:
    USES_CONVERSION

    hItem = m_treeScript.GetSelectedItem()
    if not hItem:
        return

    pObject = m_treeScript.GetItemData(hItem)
    if not pObject:
        return

    strItemName = m_treeScript.GetItemText(hItem)
    strItemName.Replace("*", "")

    szFilter = "Object Script File (*.XML)|*.XML||"
    strPath = m_strScriptPath + strItemName + ".XML"
    CFileDialog dlg(False, "XML", strPath, OFN_HIDEREADONLY | OFN_OVERWRITEPROMPT, szFilter)

    if dlg.DoModal() == IDOK:
        #  파일을 저장한다.
        strSaveFileName = dlg.GetFileName()
        strSaveFilePath = dlg.GetPathName()

        strSaveFileName.MakeUpper()
        strSaveFileName.Replace(".XML", "")

        strTempKeyName = (pObject.GetProperty().GetName())
        pObject.GetProperty().SetName((strSaveFileName))
        if pObject.GetProperty().SaveScript((strSaveFilePath)):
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

        pObject.GetProperty().SetName((strTempKeyName))

def OnObjectscriptSaveall(self) -> None:
    vItems: "TREEITEM_VECTOR" = None
    m_treeScript.GetAllChildNode(m_treeScript.GetRootItem(), vItems)

    for i in range(0, vItems.size()):
        int nImage, nSelectedImage
        m_treeScript.GetItemImage(vItems[i], nImage, nSelectedImage)

        if nImage != 0:  # 스크립트만 저장한다.
            OnSaveScript(vItems[i])

def OnSaveScript(self, hItem) -> "RwBool":
    USES_CONVERSION

    if not hItem:
        return False

    pObject = m_treeScript.GetItemData(hItem)
    if pObject:
        scriptName = m_treeScript.GetItemText(hItem)
        scriptName.Replace("*", "")
        strFileName = m_strScriptPath + scriptName
        strFileName += ".XML"

        pObject.GetProperty().SetName((scriptName))

        if pObject.GetProperty().SaveScript((strFileName)):
            # * 표시가 있으면 없애준다.
            m_treeScript.SetItemText(hItem, scriptName)
            return True

    return False

def OnObjectfolderSavetree(self) -> None:
    # 현재 트리구조를 저장한다.
    strSaveFileName = m_strTreeXMLPath + SAVE_FILE_NAME
    m_treeScript.SaveTree(strSaveFileName)

    # 프로퍼티 리스트도 저장한다.
    OnSavePropertyList()

    MessageBox("Tree Save Complete")

def OnSavePropertyList(self) -> None:
    strPropertyListFileName = m_strScriptPath + OBJECT_PROPERTY_LIST_FILE_NAME

    vItem: "TREEITEM_VECTOR" = None
    m_treeScript.GetAllChildNode(m_treeScript.GetRootItem(), vItem)
    xmlPropertyList: "CPropertyListXML" = None
    xmlPropertyList.Save(strPropertyListFileName, CPropertyListXML.PROPERTY_OBJECT, m_treeScript, vItem)

def OnDataChanged(self) -> None:
    # 데이터가 변경되면 스크립트명앞에 '*'를 붙여줘서 표시한다.
    hSelectedItem = m_treeScript.GetSelectedItem()
    if hSelectedItem:
        strItemName = m_treeScript.GetItemText(hSelectedItem)
        if strItemName.Find("*") < 0:
            strItemName.Insert(0, "*")
            m_treeScript.SetItemText(hSelectedItem, strItemName)

def OnTvnDeleteitemTreeScript(self, pNMHDR, pResult) -> None:
    pNMTreeView = LPNMTREEVIEW(pNMHDR)
    *pResult = 0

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
        strTitle.Format("< Object > Save Changes to following Items?\n\n")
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
