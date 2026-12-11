# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/TreePCPane.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/TreePCPane.cpp` (963 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# TreePCPane.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from NtlMTXml import *  # noqa: F403 (it is fine)
from BBoxPane import *  # noqa: F403 (it is fine)
from PropertyListXML import *  # noqa: F403 (it is fine)

from TreePCPane import *  # noqa: F403 (it is fine)

CTreePCPane* CTreePCPane.m_pInstance = None

# CTreePCPane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        # the mob, npc and vehicle trees derive from this one: the pc tree is created first and keeps the instance
        if m_pInstance == None:
            m_pInstance = self

        m_pImageList = None
        m_pCharacter = None
        m_bDrag = False

        m_strRootName = "PC"

def __del__(self):
    if m_pInstance == self:
        m_pInstance = None

    if m_pImageList:
        del m_pImageList
        m_pImageList = None

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_NOTIFY_REFLECT(arg0, OnNMRclick):
        def ON_COMMAND(arg0, OnMenuAddFolder):
            def ON_COMMAND(arg0, OnMenuRenameFolder):
                def ON_COMMAND(arg0, OnMenuDeleteFolder):
                    def ON_COMMAND(arg0, OnMenuNewScript):
                        def ON_COMMAND(arg0, OnMenuLoadScript):
                            def ON_COMMAND(arg0, OnScriptSetclump):
                                def ON_COMMAND(arg0, OnMenuScriptSave):
                                    def ON_COMMAND(arg0, OnMenuScriptSaveas):
                                        def ON_COMMAND(arg0, OnMenuScriptRename):
                                            def ON_COMMAND(arg0, OnMenuDeleteScript):
                                                def ON_NOTIFY_REFLECT(arg0, OnTvnEndlabeledit):
                                                    def ON_NOTIFY_REFLECT(arg0, OnTvnBeginlabeledit):
                                                        def ON_WM_DESTROY():
                                                            def ON_NOTIFY_REFLECT(arg0, OnTvnSelchanged):
                                                                def ON_COMMAND(arg0, OnScriptSaveall):
                                                                    def ON_WM_SETFOCUS():
                                                                        def ON_NOTIFY_REFLECT(arg0, OnTvnBegindrag):
                                                                            def ON_WM_MOUSEMOVE():
                                                                                def ON_WM_LBUTTONUP():
                                                                                    def END_MESSAGE_MAP():


                                                                                        # CTreePCPane diagnostics

                                                                                        # #ifdef _DEBUG  (preprocessor? i barely know her)
                                                                                        def AssertValid(self) -> None:
                                                                                            CTreeView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CTreeView.Dump(dc)
# #endif
# #endif //_DEBUG


# CTreePCPane message handlers

def OnInitialUpdate(self) -> None:
    CTreeView.OnInitialUpdate()

    ModifyStyle(0, TVS_SHOWSELALWAYS | TVS_EDITLABELS | TVS_HASBUTTONS | TVS_HASLINES)

    # 이미지 리스트 설정
    m_pImageList = CImageList()
    m_pImageList.Create(16, 16, ILC_COLOR32, 4, 4)
    m_pImageList.Add(AfxGetApp().LoadIcon(IDI_ICON_CLOSE))
    m_pImageList.Add(AfxGetApp().LoadIcon(IDI_ICON_OPEN))
    m_pImageList.Add(AfxGetApp().LoadIcon(IDI_ICON_SCRIPT))
    GetTreeCtrl().SetImageList(m_pImageList, TVSIL_NORMAL)

    # 트리 컨트롤 초기화
    tvStruct: "TV_INSERTSTRUCT" = None
    tvStruct.hParent = None
    tvStruct.hInsertAfter = TVI_LAST
    tvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
    tvStruct.item.pszText = m_strRootName
    tvStruct.item.iImage = 0
    tvStruct.item.iSelectedImage = 1
    GetTreeCtrl().InsertItem(tvStruct)

    InitClass()
    LoadTreeXML(m_strTreeFileName)

def FillFromData(self) -> None:
    tree = GetTreeCtrl()

    # an empty tree file gives a root without a name
    hRoot = tree.GetRootItem()
    if hRoot == None:
        hRoot = tree.InsertItem(TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE, m_strRootName, 0, 1, 0, 0, 0, TVI_ROOT, TVI_LAST)
    elif tree.GetItemText(hRoot).IsEmpty():
        tree.SetItemText(hRoot, m_strRootName)

    # a tree arranged by hand is kept
    if ModelDataList.KeepArrangedTree(tree, hRoot, 2):
        return

    wait: "CWaitCursor" = None
    vEntry: "ModelDataList.ENTRY_VECTOR" = None
    ModelDataList.GetCharacters(m_sSaveFolderName, GetCharacterKind(), vEntry)
    ModelDataList.FillTree(tree, hRoot, vEntry, _T(".XML"), 0, 1, 2)

def InitClass(self) -> None:
    USES_CONVERSION

    sWorkFolder = (CModelToolApplication.GetInstance().GetWorkDir())
    m_sSaveFolderName = sWorkFolder
    m_sSaveFolderName += MT_PATH_CHARACTER

    m_strTreeFileName = sWorkFolder
    m_strTreeFileName += "\\Tool\\ModelTool\\TreePC.xml"

    m_strPropertyListFileName = m_sSaveFolderName
    m_strPropertyListFileName += "CharacterPropertyList.xml"

def SetModel(self, pCharacter) -> None:
    if m_pCharacter == pCharacter:
        return

    if m_pCharacter:
        m_pCharacter.SetVisible(False)

    m_pCharacter = pCharacter

def LoadTreeXML(self, szXmlFileName) -> "RwBool":
    if not szXmlFileName:
        return False

    xmlLoad: "CNtlMTXml" = None
    xmlLoad.LoadTreeXML(szXmlFileName, m_itemNode)

    GetTreeCtrl().DeleteAllItems()
    InsertItemRecursive(m_itemNode, None)

    GetTreeCtrl().Expand(GetTreeCtrl().GetRootItem(), TVE_EXPAND)

    return True

def GetAllChildNode(self, hItem, vTreeItem) -> None:
    while hItem:
        vTreeItem.push_back(hItem)

        if GetTreeCtrl().ItemHasChildren(hItem):
            GetAllChildNode(GetTreeCtrl().GetChildItem(hItem), vTreeItem)  #재귀호출

        hItem = GetTreeCtrl().GetNextSiblingItem(hItem)

def SaveTreeXML(self, szXmlFileName) -> "RwBool":
    if not szXmlFileName:
        return False

    strRootName = GetTreeCtrl().GetItemText(GetTreeCtrl().GetRootItem())

    xmlSave: "CNtlMTXml" = None
    xmlSave.CreateXML(strRootName)

    vTreeItem: "TREEITEM_VECTOR" = None
    GetAllChildNode(GetTreeCtrl().GetRootItem(), vTreeItem)
    for i in range(0, vTreeItem.size()):
        pItem = GetTreeCtrl().GetParentItem(vTreeItem[i])
        if not pItem:
            continue
        nImage = 0, nSelectedImage = 0
        GetTreeCtrl().GetItemImage(vTreeItem[i], nImage, nSelectedImage)
        sParentName = GetTreeCtrl().GetItemText(pItem)
        sItemName = GetTreeCtrl().GetItemText(vTreeItem[i])

        sItemName.Replace("*", "")

        if sItemName.Find("*") == -1:  # '*' 표시가 없는 것들만 저장한다.
            # XML에 추가한다.
            if nImage == 0:  # 폴더
                xmlSave.AddFolderNode(sParentName, sItemName)
            elif nImage == 2:  # 스크립트
                xmlSave.AddScriptNode(sParentName, sItemName)
    xmlSave.Save(szXmlFileName)

    # 프로퍼티 리스트 저장
    xmlPropertyList: "CPropertyListXML" = None
    xmlPropertyList.Save(m_strPropertyListFileName, CPropertyListXML.PROPERTY_CHARACTER, GetTreeCtrl(), vTreeItem)

    return True


def OnNMRclick(self, pNMHDR, pResult) -> None:
    point: "CPoint" = None
    .GetCursorPos(point)

    tempPoint = point
    ScreenToClient(tempPoint)
    hItem = GetTreeCtrl().HitTest(tempPoint)
    if hItem:
        GetTreeCtrl().SelectItem(hItem)

        nImage = 0
        nSelectedImage = 0
        GetTreeCtrl().GetItemImage(hItem, nImage, nSelectedImage)

        menuPopup: "CMenu" = None
        subMenu = None
        menuPopup.LoadMenu(IDR_MENU_POPUP)

        if nImage == 0:  # 폴더
            # 메뉴를 연다.
            subMenu = menuPopup.GetSubMenu(0)
            subMenu.TrackPopupMenu(TPM_LEFTALIGN | TPM_RIGHTBUTTON, point.x, point.y, self)
        elif nImage == 2:  # 스크립트
            subMenu = menuPopup.GetSubMenu(1)
            subMenu.TrackPopupMenu(TPM_LEFTALIGN | TPM_RIGHTBUTTON, point.x, point.y, self)

    *pResult = 0

def OnMenuAddFolder(self) -> None:
    # 새 폴더를 추가한다.
    hSelectedItem = GetTreeCtrl().GetSelectedItem()

    if not hSelectedItem:
        return

    tvStruct: "TV_INSERTSTRUCT" = None
    tvStruct.hParent = hSelectedItem
    tvStruct.hInsertAfter = TVI_LAST
    tvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
    tvStruct.item.pszText = "New Folder"
    tvStruct.item.iImage = 0
    tvStruct.item.iSelectedImage = 1
    hAddItem = GetTreeCtrl().InsertItem(tvStruct)

    GetTreeCtrl().SelectItem(hAddItem)
    GetTreeCtrl().EditLabel(hAddItem)

def OnMenuRenameFolder(self) -> None:
    hSelectedItem = GetTreeCtrl().GetSelectedItem()
    GetTreeCtrl().EditLabel(hSelectedItem)

def OnMenuDeleteFolder(self) -> None:
    if MessageBox("Sure Delete Folder?", None, MB_OKCANCEL) == IDOK:
        hSelectedItem = GetTreeCtrl().GetSelectedItem()
        GetTreeCtrl().DeleteItem(hSelectedItem)

def OnMenuNewScript(self) -> None:
    USES_CONVERSION

    # 새로운 스크립트를 폴더에 추가한다.

    # 스크립트 항목 추가
    tvStruct: "TV_INSERTSTRUCT" = None
    tvStruct.hParent = GetTreeCtrl().GetSelectedItem()
    tvStruct.hInsertAfter = TVI_LAST
    tvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
    tvStruct.item.pszText = "New Script"
    tvStruct.item.iImage = 2
    tvStruct.item.iSelectedImage = 2
    hAddItem = GetTreeCtrl().InsertItem(tvStruct)

    GetTreeCtrl().SelectItem(hAddItem)

    if not OnSetClump():
        MessageBox("Clump Load Fail!")
    else:
        # 스크립트 명을 DFF 이름으로 바꾼다.
        # 저장되지 않은 스크립트는 이름 앞에 '*'를 붙인다.
        pCharacter = GetTreeCtrl().GetItemData(hAddItem)
        if pCharacter:
            strScriptName = "*"
            strScriptName += (pCharacter.GetProperty().GetBaseMeshFileName().c_str())
            strScriptName = strScriptName.MakeUpper()
            strScriptName .Replace(".DFF", ".XML")

            GetTreeCtrl().SetItemText(hAddItem, strScriptName)

def OnMenuLoadScript(self) -> None:
    USES_CONVERSION
    # Load the script file. (The script file must be in the. \ Character \ folder.)
    sLoadFilter = "Character Script File (*.XML)|*.XML||"
    workDir = (CModelToolApplication.GetInstance().GetWorkDir())
    workDir += "\\Character\\*.XML"
    CFileDialog fileDlg(True, None, workDir, OFN_HIDEREADONLY | OFN_OVERWRITEPROMPT, sLoadFilter)
    if fileDlg.DoModal() == IDOK:
        sFilePath = fileDlg.GetPathName()
        sLoadFileName = fileDlg.GetFileName()

        # 트리에 항목을 추가한다.
        # 항목 추가
        sTvStruct: "TV_INSERTSTRUCT" = None
        sTvStruct.hParent = GetTreeCtrl().GetSelectedItem()
        sTvStruct.hInsertAfter = TVI_SORT
        sTvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
        sTvStruct.item.iImage = 2
        sTvStruct.item.iSelectedImage = 2
        sTvStruct.item.pszText = sLoadFileName
        hItem = GetTreeCtrl().InsertItem(sTvStruct)
        GetTreeCtrl().SelectItem(hItem)


def OnScriptSetclump(self) -> None:
    if not OnSetClump():
        MessageBox("Clump Load Fail!")

def OnMenuScriptSave(self) -> None:
    # 현재 선택된 스크립트를 저장한다.
    hSelectedItem = GetTreeCtrl().GetSelectedItem()
    if not hSelectedItem:
        return

    sScriptName = GetTreeCtrl().GetItemText(hSelectedItem)
    strMsg: "CString" = None

    # 만약 '*'붙은 새로운 스크립트라면 '*'를 빼고 저장한다.
    nIndex = sScriptName.Replace("*", "")

    if OnSaveScript(hSelectedItem, sScriptName, False):
        if nIndex:
            GetTreeCtrl().SetItemText(hSelectedItem, sScriptName)

def OnMenuScriptSaveas(self) -> None:
    # 새로운 이름으로 스크립트를 저장한다.
    hItem = GetTreeCtrl().GetSelectedItem()
    if hItem:
        OnSaveScript(hItem, "", True)

def OnMenuScriptRename(self) -> None:
    hSelectedItem = GetTreeCtrl().GetSelectedItem()
    if not hSelectedItem:
        return

    GetTreeCtrl().EditLabel(hSelectedItem)

def OnTvnBeginlabeledit(self, pNMHDR, pResult) -> None:
    pTVDispInfo = LPNMTVDISPINFO(pNMHDR)
    # 스크립트 이름이 변경되기전에 저장해둔다.
    if pTVDispInfo.item.iImage == 2:
        m_strPrevScriptName = pTVDispInfo.item.pszText

    *pResult = 0

def OnTvnEndlabeledit(self, pNMHDR, pResult) -> None:
    USES_CONVERSION

    pTVDispInfo = LPNMTVDISPINFO(pNMHDR)

    # 이름이 변경되었을때, 스크립트 이름이 변경되었으면 파일명도 변경해준다.
    strChangedName = pTVDispInfo.item.pszText
    if strChangedName != "":
        hSelectedItem = GetTreeCtrl().GetSelectedItem()

        GetTreeCtrl().SetItemText(hSelectedItem, strChangedName)

        if pTVDispInfo.item.iImage == 2:
            pCharacter = GetTreeCtrl().GetItemData(hSelectedItem)
            if pCharacter and pCharacter.GetProperty():
                strPropName = strChangedName
                strPropName.Replace(".XML", "")
                pCharacter.GetProperty().SetName((strChangedName))

                sOrgScriptName = m_sSaveFolderName + m_strPrevScriptName
                sNewScriptName = m_sSaveFolderName + strChangedName
                CFile.Rename(sOrgScriptName, sNewScriptName)

    *pResult = 0

def OnMenuDeleteScript(self) -> None:
    hSeledtedItem = GetTreeCtrl().GetSelectedItem()
    if not hSeledtedItem:
        return

    pCharacter = GetTreeCtrl().GetItemData(hSeledtedItem)
    if pCharacter:
        # 메모리에서 제거는 나중에 한다.
        pCharacter.SetVisible(False)

    GetTreeCtrl().DeleteItem(hSeledtedItem)


def OnSetClump(self) -> "RwBool":
    # Clump 파일을 로드한다.
    hSelectedItem = GetTreeCtrl().GetSelectedItem()
    if not hSelectedItem:
        return False

    USES_CONVERSION

    szOpenFilter = "Clump File (*.dff)|*.dff||"
    CFileDialog fileDlg(True, None, None, OFN_HIDEREADONLY, szOpenFilter)
    if fileDlg.DoModal() == IDOK:
        sLoadFilePath = "."
        sLoadFilePath += fileDlg.GetPathName()
        sLoadFileName = fileDlg.GetFileName()

        pCharacter = None
        pCharacter = GetTreeCtrl().GetItemData(hSelectedItem)
        if not pCharacter:
            # 없으면 추가해준다.
            pCharacter = CMTCharacter
            pCharacter.Create()
            GetTreeCtrl().SetItemData(hSelectedItem, pCharacter)
            m_vCharacter.push_back(pCharacter)

        retBool = pCharacter.LoadClump((sLoadFilePath))
        if retBool == True:
            #//  정보를 구조체에 설정한다.
            #CString sWorkPath = (CModelToolApplication::GetInstance()->GetWorkDir());

            #sWorkPath = sWorkPath.MakeUpper();
            #sLoadFilePath = sLoadFilePath.MakeUpper();
            #sLoadFileName = sLoadFileName.MakeUpper();

            #sLoadFilePath.Replace(sWorkPath, "");
            #pCharacter->GetProperty()->SetBaseMeshFileName(W2A(sLoadFilePath));

            m_pCharacter = pCharacter

            CModelToolApplication.GetInstance().SetEditChar(pCharacter)

            return True

    return False

def OnSaveScript(self, hItem, szScriptName, bVisible) -> "RwBool":
    if not szScriptName or not hItem:
        return False

    USES_CONVERSION

    strMsg: "CString" = None
    strMsg.Format("[%s] ", szScriptName)
    bReturn = False

    pCharacter = GetTreeCtrl().GetItemData(hItem)
    if not pCharacter:
        strMsg += "Not Exist Character Data"
        MessageBox(strMsg, None, MB_ICONERROR)
        return False

    sCurrentScriptFileName = szScriptName
    if bVisible == False:
        # 그냥 스크립트 이름으로 바로 저장한다.
        sCurrentScriptFileName.Replace(".XML", "")
        pCharacter.GetProperty().SetName((sCurrentScriptFileName))

        sSaveFileName = m_sSaveFolderName
        sSaveFileName += szScriptName

        bReturn = pCharacter.GetProperty().SaveScript((sSaveFileName))
    else:
        # 다이얼로그를 뛰워서 새로 저장한다.
        sSavePath = m_sSaveFolderName
        sSavePath += GetTreeCtrl().GetItemText(hItem)
        sSavePath.Replace("*", "")

        szSaveFilter = "Character Script File (*.XML)|*.XML||"
        CFileDialog fileDlg(False, "XML", sSavePath, OFN_HIDEREADONLY | OFN_OVERWRITEPROMPT, szSaveFilter)
        if fileDlg.DoModal() == IDOK:
            sSaveFilePath = fileDlg.GetPathName()
            sSaveFileName = fileDlg.GetFileName()

            sSaveFileName.Replace(".XML", "")  # 프로퍼티의 네임에서는 확장자를 제외한다.
            pCharacter.GetProperty().SetName((sSaveFileName))
            bReturn = pCharacter.GetProperty().SaveScript((sSaveFilePath))
            if bReturn:
                sSaveFileName += ".XML"  # 다시 확장자를 붙여준다.
                GetTreeCtrl().SetItemText(hItem, sSaveFileName)

    if not bReturn:
        strMsg += "Script File Save Fail!"
        MessageBox(strMsg, None, MB_ICONERROR)

    return bReturn


def OnDestroy(self) -> None:
    # 창이 닫히기 전에 XML로 내용을 저장한다.
    SaveTreeXML(m_strTreeFileName)

    for i in range(0, m_vCharacter.size()):
        pCharacter = m_vCharacter[i]
        if pCharacter:
            pCharacter.Destroy()
            del pCharacter
            pCharacter = None
    m_vCharacter.clear()


    CTreeView.OnDestroy()


def OnTvnSelchanged(self, pNMHDR, pResult) -> None:
    USES_CONVERSION

    pNMTreeView = LPNMTREEVIEW(pNMHDR)

    hItem = pNMTreeView.itemOld.hItem
    hSelectedItem = GetTreeCtrl().GetSelectedItem()
    nImage = 0, nSelectedImage = 0
    GetTreeCtrl().GetItemImage(hSelectedItem, nImage, nSelectedImage)

    if hItem:
        # 기존에 캐릭터가 있으면 화면에서 제거한다.
        pCharacter = GetTreeCtrl().GetItemData(hItem)
        if pCharacter:
            pCharacter.SetVisible(False)

        GetTreeCtrl().SetItemState(hItem, None, TVIS_BOLD)


    if nImage == 0:  # 폴더를 선택했을때.
        CModelToolApplication.GetInstance().SetEditChar(None)
    elif nImage == 2:  # 스크립트를 선택했을때.
        GetTreeCtrl().SetItemState(hSelectedItem, TVIS_BOLD, TVIS_BOLD)

        # 스크립트 노드가 선택되었을때 파일내용을 표시한다.
        sScriptFileName = GetTreeCtrl().GetItemText(hSelectedItem)
        if sScriptFileName != "" and sScriptFileName != "New Script":

            pCharacter = GetTreeCtrl().GetItemData(hSelectedItem)
            if pCharacter:
                pCharacter.SetVisible(True)
            else:
                # 캐릭터가 아직 생성되지 않았을때는 캐릭터를 생성한다.
                pCharacter = CMTCharacter()
                pCharacter.Create()

                strXmlFileName = (m_sSaveFolderName)
                strXmlFileName += (sScriptFileName)

                # a model of the packed data gets its script written the first time
                ModelDataList.EnsureScript(PLENTITY_CHARACTER, strXmlFileName.c_str(), sScriptFileName)

                if pCharacter.GetProperty().LoadScript(strXmlFileName):
                    strClumpFileName = CModelToolApplication.GetInstance().GetWorkDir()
                    strClumpFileName += pCharacter.GetProperty().GetBaseMeshFilePath().c_str()
                    strClumpFileName += pCharacter.GetProperty().GetBaseMeshFileName().c_str()

                    if pCharacter.LoadClump(strClumpFileName.c_str()):
                        GetTreeCtrl().SetItemData(hSelectedItem, pCharacter)
                        m_vCharacter.push_back(pCharacter)
                    else:
                        msg: "CString" = None
                        msg.Format("[%S] Clump File Load Fail!", pCharacter.GetProperty().GetBaseMeshFileName().c_str())
                        MessageBox(msg, None, MB_ICONERROR)

                        pCharacter.Destroy()
                        del pCharacter
                        pCharacter = None
                else:
                    msg: "CString" = None
                    msg.Format("[%s] Script File Load Fail!", sScriptFileName)
                    MessageBox(msg, None, MB_ICONERROR)

                    pCharacter.Destroy()
                    del pCharacter
                    pCharacter = None

            m_pCharacter = pCharacter
            CModelToolApplication.GetInstance().SetEditChar(pCharacter)
    *pResult = 0

def OnDataChanged(self) -> None:
    # 데이터가 변경되면 스크립트명앞에 '*'를 붙여줘서 표시한다.
    hSelectedItem = GetTreeCtrl().GetSelectedItem()
    if hSelectedItem:
        strItemName = GetTreeCtrl().GetItemText(hSelectedItem)
        if strItemName.Find("*") < 0:
            strItemName.Insert(0, "*")
            GetTreeCtrl().SetItemText(hSelectedItem, strItemName)
def OnScriptSaveall(self) -> None:
    # 모든 스크립트를 저장한다.
    vTreeItem: "TREEITEM_VECTOR" = None
    GetAllChildNode(GetTreeCtrl().GetRootItem(), vTreeItem)
    for i in range(0, vTreeItem.size()):
        hItem = vTreeItem[i]
        if hItem and GetTreeCtrl().GetItemData(hItem):
            strScriptName = GetTreeCtrl().GetItemText(hItem)
            nIndex = strScriptName.Replace("*", "")
            if OnSaveScript(hItem, strScriptName, False):
                if nIndex:
                    GetTreeCtrl().SetItemText(hItem, strScriptName)

def OnShowSaveForChanges(self) -> None:
    vTreeItem: "TREEITEM_VECTOR" = None
    vChangeItem: "TREEITEM_VECTOR" = None
    GetAllChildNode(GetTreeCtrl().GetRootItem(), vTreeItem)

    # *표시가 있는 아이템들을 리스트에 담는다.
    for i in range(0, vTreeItem.size()):
        hItem = vTreeItem[i]
        if GetTreeCtrl().GetItemData(hItem):
            strScriptName = GetTreeCtrl().GetItemText(hItem)
            if strScriptName.Find("*") >= 0:
                strScriptName.Replace("*", "")
                GetTreeCtrl().SetItemText(hItem, strScriptName)
                vChangeItem.push_back(hItem)


    if vChangeItem.size():
        CString strTitle, strScriptList, strMsg
        strTitle.Format("< %s > Save Changes to following Items?\n\n", m_strRootName)
        for i in range(0, vChangeItem.size()):
            hItem = vChangeItem[i]
            strScriptList += GetTreeCtrl().GetItemText(hItem)
            strScriptList += "\n"

        strScriptList += "\n"
        strMsg = strTitle + strScriptList
        if MessageBox(strMsg, m_strRootName, MB_YESNO) == IDYES:
            for i in range(0, vChangeItem.size()):
                strScriptName = GetTreeCtrl().GetItemText(vChangeItem[i])
                OnSaveScript(vChangeItem[i], strScriptName, False)


def OnSetFocus(self, pOldWnd) -> None:
    CTreeView.OnSetFocus(pOldWnd)

    CModelToolApplication.GetInstance().SetAppMode(MT_MODE_PC)

    #HTREEITEM hItem = GetTreeCtrl().GetSelectedItem();
    #if(hItem)
    #{
    #    GetTreeCtrl().SelectItem(GetTreeCtrl().GetRootItem());
    #    GetTreeCtrl().SelectItem(hItem);
    #}

def InsertItemRecursive(self, pItemNode, hParentItem) -> None:
    # 자신을 추가한다.
    sTvStruct: "TV_INSERTSTRUCT" = None
    sTvStruct.hParent = hParentItem
    sTvStruct.hInsertAfter = TVI_SORT
    sTvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
    sTvStruct.item.pszText = pItemNode.strNodeName

    if pItemNode.eNodeType == NODE_SCIRPT:
        # 스크립트라면 자신을 추가하고 끝낸다.
        sTvStruct.item.iImage = 2
        sTvStruct.item.iSelectedImage = 2
        GetTreeCtrl().InsertItem(sTvStruct)
    else:  # 폴더라면 자식들을 재귀로 돈다.
        sTvStruct.item.iImage = 0
        sTvStruct.item.iSelectedImage = 1
        hItem = GetTreeCtrl().InsertItem(sTvStruct)

        for each(SItemNode* pChildNode in pItemNode.vecChildList)
            if pChildNode:
                InsertItemRecursive(pChildNode, hItem)
def OnTvnBegindrag(self, pNMHDR, pResult) -> None:
    pNMTreeView = LPNMTREEVIEW(pNMHDR)

    if pNMTreeView.itemNew.hItem:
        SetClassLongPtr(self.m_hWnd, GCLP_HCURSOR, AfxGetApp().LoadCursor(IDC_CURSOR1))
        m_bDrag = True
        SetCapture()
        m_hDragItem = pNMTreeView.itemNew.hItem

    *pResult = 0

def OnMouseMove(self, nFlags, point) -> None:
    if m_bDrag:
        if point.y <= 0 and m_hCurItem:
            pass  # TODO(snake): port the rest of this
            #m_hCurItem = GetTreeCtrl().GetPrevItem(m_hCurItem);

        else:
            m_hCurItem = GetTreeCtrl().HitTest(point)

        if m_hCurItem:
            GetTreeCtrl().SelectDropTarget(m_hCurItem)
            GetTreeCtrl().EnsureVisible(m_hCurItem)

    CTreeView.OnMouseMove(nFlags, point)

def OnLButtonUp(self, nFlags, point) -> None:
    if m_bDrag and m_hCurItem:
        ReleaseCapture()

        #커서를 원래대로 변경
        SetClassLongPtr(self.m_hWnd, GCLP_HCURSOR, LoadCursor(None, IDC_ARROW))
        m_bDrag = False

        nImageIndex = 0, nSelectImageIndex = 0
        GetTreeCtrl().GetItemImage(m_hCurItem, nImageIndex, nSelectImageIndex)
        if nImageIndex == 0:  # 폴더 밑에만 이동이 가능하다
            OnMoveItem(m_hDragItem, m_hCurItem)

        GetTreeCtrl().SelectDropTarget(None)

    CTreeView.OnLButtonUp(nFlags, point)

def OnMoveItem(self, hItem, hParentItem, bRecrusive=False*/) -> None:
    while hItem:
        if hItem == hParentItem:
            #hItem = GetTreeCtrl().GetNextSelectedItem(hItem);
            continue

        nImageIndex = 0, nSelectedImage = 0
        GetTreeCtrl().GetItemImage(hItem, nImageIndex, nSelectedImage)
        strItemName = GetTreeCtrl().GetItemText(hItem)

        sTvStruct: "TV_INSERTSTRUCT" = None
        sTvStruct.hParent = hParentItem
        sTvStruct.hInsertAfter = TVI_SORT
        sTvStruct.item.mask = TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE
        sTvStruct.item.iImage = nImageIndex
        sTvStruct.item.iSelectedImage = nSelectedImage
        sTvStruct.item.pszText = strItemName
        hNewItem = GetTreeCtrl().InsertItem(sTvStruct)

        hDeleteItem = hItem

        if GetTreeCtrl().ItemHasChildren(hItem):
            OnMoveItem(GetTreeCtrl().GetChildItem(hItem), hNewItem, True)

        if bRecrusive:
            hItem = GetTreeCtrl().GetNextSiblingItem(hItem)
        else:
            #hItem = GetTreeCtrl().GetNextSelectedItem(hItem);
            hItem = None

        GetTreeCtrl().DeleteItem(hDeleteItem)
        GetTreeCtrl().SelectItem(hNewItem)
