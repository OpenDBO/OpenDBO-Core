# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/ObjectPane.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/ObjectPane.cpp` (941 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ObjectPane.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from PaneHost import *  # noqa: F403 (it is fine)
from DTEditor import *  # noqa: F403 (it is fine)
from DTEditorDoc import *  # noqa: F403 (it is fine)
from ObjectPane import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)

from resource import *  # noqa: F403 (it is fine)

from DTEditorGlobal import *  # noqa: F403 (it is fine)
from CreatePropDlg import *  # noqa: F403 (it is fine)
from RenamePropDlg import *  # noqa: F403 (it is fine)

# simulation
from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlDTProp import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
##include <map>
##include <string>


def WindowProc(self, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_NCPAINT:
            CTreeCtrl.WindowProc(message, wParam, lParam)

            rc: "CRect" = None
            GetWindowRect(rc)
            CWindowDC dc(self)
            rc.OffsetRect(-rc.TopLeft())
            clr = .GetSysColor(COLOR_3DSHADOW)
            dc.Draw3dRect(rc, clr, clr)
            return True
    return CTreeCtrl.WindowProc(message, wParam, lParam)

def BEGIN_MESSAGE_MAP(CObjectTree, arg1):
    def ON_NOTIFY_REFLECT(arg0, OnTvnSelchanged):
        def ON_WM_DESTROY():
            def END_MESSAGE_MAP():

                def OnTvnSelchanged(self, pNMHDR, pResult) -> None:
                    pNMTreeView = LPNMTREEVIEW(pNMHDR)
                    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.

                    hItem = GetSelectedItem()
                    pTreeData = GetItemData(hItem)
                    if pTreeData:

                        pMainFrame = AfxGetMainWnd()
                        pPropertyPane = pMainFrame.GetPropertyPane()
                        pControlPane = pMainFrame.GetControlPane()

                        if pTreeData.byType == OBJ_TREE_OBJECT:
                            pDTProp = pTreeData.pData
                            if pDTProp:
                                SetActiveDTProp(pDTProp)
                                pPropertyPane.ActiveSplineProp(pDTProp, pDTProp.GetData())
                                pControlPane.ActiveSplineProp(pDTProp, pDTProp.GetData())
                        else:
                            SetActiveDTProp(None)

                            pPropertyPane.DeActiveSplineProp()
                            pControlPane.DeActiveSplineProp()
                            SetActiveSelectControlPoint(-1, -1)
                    else:
                        pMainFrame = AfxGetMainWnd()
                        pPropertyPane = pMainFrame.GetPropertyPane()
                        pControlPane = pMainFrame.GetControlPane()

                        SetActiveDTProp(None)

                        pPropertyPane.DeActiveSplineProp()
                        pControlPane.DeActiveSplineProp()
                        SetActiveSelectControlPoint(-1, -1)

                    *pResult = 0

def OnDestroy(self) -> None:
    CTreeCtrl.OnDestroy()

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.



#///////////////////////////////////////////////////////////////////////////
# CObjectPan

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def LoadReset(self) -> None:
    pMainFrame = AfxGetMainWnd()
    pPropertyPane = pMainFrame.GetPropertyPane()
    pControlPane = pMainFrame.GetControlPane()

    pPropertyPane.DeActiveSplineProp()
    pControlPane.DeActiveSplineProp()
    SetActiveDTProp(None)
    SetActiveSelectControlPoint(-1, -1)

def IsTreeItemFolder(self, hItem) -> "BOOL":
    if hItem == None:
        return False

    pTreeData = m_wndTreeCtrl.GetItemData(hItem)
    if pTreeData.byType == OBJ_TREE_FOLDER:
        return True

    return False

def IsTreeItemObject(self, hItem) -> "BOOL":
    if hItem == None:
        return False

    pTreeData = m_wndTreeCtrl.GetItemData(hItem)
    if pTreeData.byType == OBJ_TREE_OBJECT:
        return True

    return False

def GetTreeItemData(self, hItem) -> None:
    if hItem == None:
        return None

    pTreeData = m_wndTreeCtrl.GetItemData(hItem)
    return pTreeData.pData



def IsExistChildName(self, hItem, strFindName) -> "BOOL":
    hChildItem = m_wndTreeCtrl.GetChildItem(hItem)
    if hChildItem == None:
        hSiblingItem = m_wndTreeCtrl.GetNextSiblingItem(hItem)
        if hSiblingItem == None:
            return False
        else:
            str = m_wndTreeCtrl.GetItemText(hSiblingItem)
            if str == strFindName:
                return True

            return IsExistChildName(hSiblingItem, strFindName)
    else:
        str = m_wndTreeCtrl.GetItemText(hChildItem)
        if str == strFindName:
            return True

        return IsExistChildName(hChildItem, strFindName)

    return False

def IsExistName(self, strFindName) -> "BOOL":
    hRootItem = m_wndTreeCtrl.GetRootItem()
    if hRootItem == None:
        return False

    str = m_wndTreeCtrl.GetItemText(hRootItem)
    if str == strFindName:
        return True

    hSiblingItem = hRootItem

    while hSiblingItem:
        if IsExistChildName(hSiblingItem, strFindName):
            return True

        hSiblingItem = m_wndTreeCtrl.GetNextSiblingItem(hSiblingItem)
        if hSiblingItem:
            str = m_wndTreeCtrl.GetItemText(hSiblingItem)
            if str == strFindName:
                return True

    return False

def DeleteTreeItem(self, hItem) -> None:
    if hItem == None:
        return

    pTreeData = m_wndTreeCtrl.GetItemData(hItem)
    pTreeData.pData = None
    del pTreeData.pData

    m_wndTreeCtrl.DeleteItem(hItem)

def DeleteTreeItemData(self, hItem) -> None:
    if hItem == None:
        return

    pTreeData = m_wndTreeCtrl.GetItemData(hItem)
    if pTreeData:
        pTreeData.pData = None
        del pTreeData.pData

    m_wndTreeCtrl.SetItemData(hItem, 0)

def DeleteChildTreeItemData(self, hItem) -> None:
    hChildItem = m_wndTreeCtrl.GetChildItem(hItem)
    if hChildItem == None:
        hSiblingItem = m_wndTreeCtrl.GetNextSiblingItem(hItem)
        if hSiblingItem == None:
            return
        else:
            DeleteTreeItemData(hSiblingItem)
            DeleteChildTreeItemData(hSiblingItem)
    else:
        DeleteTreeItemData(hChildItem)
        DeleteChildTreeItemData(hChildItem)

def DeleteAllTreeItemData(self) -> None:
    hRootItem = m_wndTreeCtrl.GetRootItem()
    if hRootItem == None:
        return

    m_wndTreeCtrl.GetItemData(hRootItem)

    DeleteTreeItemData(hRootItem)

    hSiblingItem = hRootItem

    while hSiblingItem:
        DeleteTreeItemData(hSiblingItem)

        hSiblingItem = m_wndTreeCtrl.GetNextSiblingItem(hSiblingItem)

        if hSiblingItem:
            DeleteTreeItemData(hSiblingItem)

def FindItemMapping(self, pKey) -> "HTREEITEM":
    it = m_mapItemMapping.find(pKey)
    if it == m_mapItemMapping.end():
        return None

    return (*it).second

def CreateSplineProp(self, nShape) -> "CNtlDTProp":
    # test 용...
    sProp: "SSplineProp" = None
    sProp.eShape = nShape
    sProp.iCtrlNum = 20
    sProp.iCurveSubDivision = 3
    sProp.fRadius = 1.0
    sProp.fTime = 6.0
    sProp.iRotNum = 3
    sProp.fDist = 2.0

    return API_GetDTContainter().CreateSplineProp(sProp)

def LoadItem(self, s) -> None:
    byType: "BYTE" = None
    nParentNameSize: "INT" = None
    CHAR chParentBuffer[128], chBuffer[128]

    while 1:
        s >> byType

        match byType:
            case OBJECT_PANE_SERIALIZE_PARENTRNAME:
                s >> nParentNameSize
                if nParentNameSize > 0:
                    s.Out(chParentBuffer, nParentNameSize)
                    chParentBuffer[nParentNameSize] = 0
            break
            case OBJECT_PANE_SERIALIZE_FOLDERNAME:
                nSize: "INT" = None
                s >> nSize
                s.Out(chBuffer, nSize)
                chBuffer[nSize] = 0

                hParentItem = None
                if nParentNameSize > 0:
                    hParentItem = FindItemMapping(chParentBuffer)

                hItem = m_wndTreeCtrl.InsertItem(chBuffer, 0, 0, hParentItem)

                pTreeData = SObjTreeData
                pTreeData.byType = OBJ_TREE_FOLDER
                pTreeData.pData = None

                m_wndTreeCtrl.SetItemData(hItem, pTreeData)

                m_mapItemMapping[chBuffer] = hItem
            break
            case OBJECT_PANE_SERIALIZE_OBJECTNAME:
                nSize: "INT" = None
                s >> nSize
                s.Out(chBuffer, nSize)
                chBuffer[nSize] = 0

                hParentItem = None
                if nParentNameSize > 0:
                    hParentItem = FindItemMapping(chParentBuffer)

                hItem = m_wndTreeCtrl.InsertItem(chBuffer, 1, 1, hParentItem)

                pDTProp = API_GetDTContainter().Find(chBuffer)
                NTL_ASSERT(pDTProp, "CObjectPane::LoadItem")

                pTreeData = SObjTreeData
                pTreeData.byType = OBJ_TREE_OBJECT
                pTreeData.pData = pDTProp

                m_wndTreeCtrl.SetItemData(hItem, pTreeData)

                m_mapItemMapping[chBuffer] = hItem
            break
            case OBJECT_PANE_SERIALIZE_END:
                return
            break

def SaveItem(self, s, hItem, hParentItem) -> None:
    # parent name을 저장한다.

    s << OBJECT_PANE_SERIALIZE_PARENTRNAME
    if hParentItem == None:
        s << (INT)0
    else:
        strParent = m_wndTreeCtrl.GetItemText(hParentItem)
        s << strParent.GetLength()
        s.In(strParent.GetString(), strParent.GetLength())

    # tree item을 저장한다.
    pData = m_wndTreeCtrl.GetItemData(hItem)
    if pData.byType == OBJ_TREE_FOLDER:
        s << OBJECT_PANE_SERIALIZE_FOLDERNAME
        strFolder = m_wndTreeCtrl.GetItemText(hItem)
        s << strFolder.GetLength()
        s.In(strFolder.GetString(), strFolder.GetLength())
    else:
        s << OBJECT_PANE_SERIALIZE_OBJECTNAME
        strObj = m_wndTreeCtrl.GetItemText(hItem)
        s << strObj.GetLength()
        s.In(strObj.GetString(), strObj.GetLength())

def SaveChildItem(self, s, hItem) -> None:
    hNextItem = m_wndTreeCtrl.GetChildItem(hItem)
    if hNextItem == None:
        return

    while hNextItem:
        s << OBJECT_PANE_SERIALIZE_TREEITEM
        SaveItem(s, hNextItem, m_wndTreeCtrl.GetParentItem(hNextItem))

        hNextItem = m_wndTreeCtrl.GetNextSiblingItem(hNextItem)


    #
    # HTREEITEM hChildItem = m_wndTreeCtrl.GetChildItem(hItem);
    # if(hChildItem == NULL)
    # {
    # HTREEITEM hSiblingItem = m_wndTreeCtrl.GetNextSiblingItem(hItem);
    # if(hSiblingItem == NULL)
    # return;
    # else
    # {
    # s << (BYTE)OBJECT_PANE_SERIALIZE_TREEITEM;
    # SaveItem(s, hSiblingItem, m_wndTreeCtrl.GetParentItem(hItem));
    #
    # SaveChildItem(s, hSiblingItem);
    # }
    # }
    # else
    # {
    # s << (BYTE)OBJECT_PANE_SERIALIZE_TREEITEM;
    # SaveItem(s, hChildItem, hItem);
    #
    # SaveChildItem(s, hChildItem);
    # }

def Load(self, s) -> "RwBool":
    m_mapItemMapping.clear()
    DeleteAllTreeItemData()
    m_wndTreeCtrl.DeleteAllItems()

    byType: "BYTE" = None

    while 1:
        if s.IsEmpty():
            LoadReset()
            return True

        s >> byType
        match byType:
            case OBJECT_PANE_SERIALIZE_TREEITEM:
                LoadItem(s)
            break
            case OBJECT_PANE_SERIALIZE_END:
                LoadReset()
            return True
            break

    LoadReset()

    return True

def Save(self, s) -> "RwBool":
    hRootItem = m_wndTreeCtrl.GetRootItem()
    if hRootItem == None:
        s << OBJECT_PANE_SERIALIZE_END
        return True

    s << OBJECT_PANE_SERIALIZE_TREEITEM
    SaveItem(s, hRootItem, None)

    hSiblingItem = hRootItem

    while hSiblingItem:
        SaveChildItem(s, hSiblingItem)

        hSiblingItem = m_wndTreeCtrl.GetNextSiblingItem(hSiblingItem)

        if hSiblingItem:
            SaveItem(s, hSiblingItem, None)

    s << OBJECT_PANE_SERIALIZE_END

    return True


def ImportItem(self, s, pDTContainer) -> None:
    byType: "BYTE" = None
    nParentNameSize: "INT" = None
    CHAR chParentBuffer[128], chBuffer[128]

    while 1:
        s >> byType

        match byType:
            case OBJECT_PANE_SERIALIZE_PARENTRNAME:
                s >> nParentNameSize
                if nParentNameSize > 0:
                    s.Out(chParentBuffer, nParentNameSize)
                    chParentBuffer[nParentNameSize] = 0
            break
            case OBJECT_PANE_SERIALIZE_FOLDERNAME:
                nSize: "INT" = None
                s >> nSize
                s.Out(chBuffer, nSize)
                chBuffer[nSize] = 0

                hParentItem = None
                if nParentNameSize > 0:
                    hParentItem = FindItemMapping(chParentBuffer)

                strName = chBuffer
                if IsExistName(strName):
                    strName += "_New"

                hItem = m_wndTreeCtrl.InsertItem(strName.GetBuffer(), 0, 0, hParentItem)

                pTreeData = SObjTreeData
                pTreeData.byType = OBJ_TREE_FOLDER
                pTreeData.pData = None

                m_wndTreeCtrl.SetItemData(hItem, pTreeData)

                m_mapItemMapping[chBuffer] = hItem

                return
            break
            case OBJECT_PANE_SERIALIZE_OBJECTNAME:
                nSize: "INT" = None
                s >> nSize
                s.Out(chBuffer, nSize)
                chBuffer[nSize] = 0

                hParentItem = None
                if nParentNameSize > 0:
                    hParentItem = FindItemMapping(chParentBuffer)

                pDTProp = pDTContainer.Find(chBuffer)
                NTL_ASSERT(pDTProp, "CObjectPane::LoadItem")

                strName = chBuffer
                if IsExistName(strName):
                    while 1:
                        strName += "_New"
                        if not IsExistName(strName):
                            break

                    pDTContainer.RenameProp(pDTProp, strName.GetBuffer())

                hItem = m_wndTreeCtrl.InsertItem(strName.GetBuffer(), 1, 1, hParentItem)

                pTreeData = SObjTreeData
                pTreeData.byType = OBJ_TREE_OBJECT
                pTreeData.pData = pDTProp

                m_wndTreeCtrl.SetItemData(hItem, pTreeData)

                m_mapItemMapping[chBuffer] = hItem

                return
            break

def Import(self, s, pDTContainer) -> "RwBool":
    m_mapItemMapping.clear()
    byType: "BYTE" = None

    while 1:
        if s.IsEmpty():
            return True

        s >> byType
        match byType:
            case OBJECT_PANE_SERIALIZE_TREEITEM:
                ImportItem(s, pDTContainer)
            break
            case OBJECT_PANE_SERIALIZE_END:
                return True
            break

    return True


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_SIZE():
            def ON_COMMAND(arg0, arg1):
                def ON_UPDATE_COMMAND_UI(arg0, arg1):
                    def ON_COMMAND(arg0, arg1):
                        def ON_UPDATE_COMMAND_UI(arg0, arg1):
                            def ON_COMMAND(arg0, arg1):
                                def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                    def ON_COMMAND(arg0, arg1):
                                        def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                            def ON_COMMAND(arg0, arg1):
                                                def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                                    def ON_COMMAND(arg0, arg1):
                                                        def ON_UPDATE_COMMAND_UI(arg0, arg1):



                                                            def ON_WM_DESTROY():
                                                                def END_MESSAGE_MAP():


                                                                    # CObjectPane 메시지 처리기입니다.



                                                                    def OnCreate(self, lpCreateStruct) -> "int":
                                                                        if CWnd.OnCreate(lpCreateStruct) == -1:
                                                                            return -1

                                                                        # TODO:  여기에 특수화된 작성 코드를 추가합니다.

                                                                        VERIFY(CreatePaneToolBar(m_wndToolBar, self, IDR_OBJ_PANE_TOOLBAR))

                                                                        m_ilTreeIcons.Create(16, 16, ILC_MASK|ILC_COLOR24, 0, 1)

                                                                        bmp: "CBitmap" = None
                                                                        bmp.LoadBitmap(IDB_OBJECTPANE_TOOLBARS_ICONS)

                                                                        m_ilTreeIcons.Add(bmp, RGB(0, 255, 0))


                                                                        if not m_wndTreeCtrl.Create(WS_CLIPCHILDREN|WS_CLIPSIBLINGS|WS_VISIBLE|TVS_HASLINES| TVS_LINESATROOT|TVS_HASBUTTONS|TVS_SHOWSELALWAYS, CRect(0, 0, 0, 0), self, IDC_OBJ_PANE_PROP_TREECTRL):
                                                                            TRACE0("Failed to create view window\n")
                                                                            return -1
                                                                        m_wndTreeCtrl.ModifyStyleEx(0, WS_EX_STATICEDGE)

                                                                        m_wndTreeCtrl.SetImageList(m_ilTreeIcons, TVSIL_NORMAL)


                                                                        #	Refresh();

                                                                        return 0

def OnSize(self, nType, cx, cy) -> None:
    CWnd.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

    CSize sz(0)
    if m_wndToolBar.GetSafeHwnd():
        sz.cy = LayoutPaneToolBar(m_wndToolBar, cx)
    if m_wndTreeCtrl.GetSafeHwnd():
        m_wndTreeCtrl.MoveWindow(0, sz.cy, cx, cy - sz.cy)

def OnObjPaneAdd(self) -> None:
    hSelectedItem = m_wndTreeCtrl.GetSelectedItem()
    if hSelectedItem:
        hParentItem = m_wndTreeCtrl.GetParentItem(hSelectedItem)
        if not IsTreeItemFolder(hSelectedItem) and hParentItem != None:
            hSelectedItem = hParentItem
            if not IsTreeItemFolder(hParentItem):
                AfxMessageBox("Select item is not folder... Spline add failed !!!" )
                return

    dlg: "CCreatePropDlg" = None
    dlg.SetCreateType(CREATE_SPLINE)

    if dlg.DoModal() == IDOK:
        pDTProp = CreateSplineProp(dlg.GetSelectedIndex())
        SetActiveDTProp(pDTProp)

        hItem = m_wndTreeCtrl.InsertItem(pDTProp.GetName(), 1, 1, hSelectedItem)

        pTreeData = SObjTreeData
        pTreeData.byType = OBJ_TREE_OBJECT
        pTreeData.pData = pDTProp

        m_wndTreeCtrl.SetItemData(hItem,pTreeData)
        m_wndTreeCtrl.SelectItem(hItem)

def OnUpdateObjPaneAdd(self, pCmdUI) -> None:
    pass  # TODO(snake): port the rest of this


def OnObjPaneDelete(self) -> None:
    hSelectedItem = m_wndTreeCtrl.GetSelectedItem()
    if hSelectedItem == None:
        AfxMessageBox("Select item is not exist... Delete  failed !!!" )
        return

    if IsTreeItemFolder(hSelectedItem):
        #if(AfxMessageBox("Selete item is folder... Do you want all item into folder delete ?", MB_YESNO) == IDYES)

        hChildItem = m_wndTreeCtrl.GetChildItem(hSelectedItem)
        if hChildItem != None:
            AfxMessageBox("Folder is item not empty... Can not delete !!!")
            return

        DeleteTreeItem(hSelectedItem)
    else:
        if AfxMessageBox("Do you want spline item delete ?", MB_YESNO ) == IDYES:
            pDTProp = GetTreeItemData(hSelectedItem)
            API_GetDTContainter().DeleteProp(pDTProp)

            pMainFrame = AfxGetMainWnd()
            pPropertyPane = pMainFrame.GetPropertyPane()
            pControlPane = pMainFrame.GetControlPane()

            SetActiveDTProp(None)

            pPropertyPane.DeleteSplineProp(pDTProp)
            pControlPane.DeleteSplineProp(pDTProp)

            DeleteTreeItem(hSelectedItem)


def OnUpdateObjPaneDelete(self, pCmdUI) -> None:
    hItem = m_wndTreeCtrl.GetSelectedItem()
    if hItem == None:
        pCmdUI.Enable(False)
    else:
        pCmdUI.Enable(True)


def OnObjPaneFolderAdd(self) -> None:
    nFolderId = 0
    nFolderId += 1

    strFolder: "CString" = None
    strFolder.Format("Folder%d", nFolderId)

    hItem = m_wndTreeCtrl.InsertItem(strFolder, 0, 0, None)

    pTreeData = SObjTreeData
    pTreeData.byType = OBJ_TREE_FOLDER
    pTreeData.pData = None

    m_wndTreeCtrl.SetItemData(hItem,pTreeData)
    m_wndTreeCtrl.SelectItem(hItem)

def OnUpdateObjPaneFolderAdd(self, pCmdUI) -> None:
    pass  # TODO(snake): port the rest of this



def OnObjPaneRebuild(self) -> None:
    hItem = m_wndTreeCtrl.GetSelectedItem()
    if hItem == None:
        AfxMessageBox("Rebuild proprety is not selected !!!")
        return

    if IsTreeItemFolder(hItem):
        return

    pMainFrame = AfxGetMainWnd()
    pPropertyPane = pMainFrame.GetPropertyPane()
    pPropertyPane.RebuildProp()

    pPropData = pPropertyPane.GetActivePropData()

    pDTProp = GetTreeItemData(hItem)
    pDTProp.SetData(pPropData)
    pDTProp.Build()

    pControlPane = pMainFrame.GetControlPane()
    pControlPane.RebuildProp()

def OnUpdateObjPaneRebuild(self, pCmdUI) -> None:
    hItem = m_wndTreeCtrl.GetSelectedItem()
    if hItem == None:
        pCmdUI.Enable(False)
    else:
        pCmdUI.Enable(True)

def OnObjPaneRename(self) -> None:
    hSelectedItem = m_wndTreeCtrl.GetSelectedItem()
    if hSelectedItem == None:
        return

    str = m_wndTreeCtrl.GetItemText(hSelectedItem)

    dlg: "CRenamePropDlg" = None
    dlg.SetName(str)
    if dlg.DoModal() == IDOK:
        str = dlg.GetName()
        if IsExistName(str):
            AfxMessageBox("Name is exist !!!")
            return

        m_wndTreeCtrl.SetItemText(hSelectedItem, str)
        if IsTreeItemObject(hSelectedItem):
            pDTProp = GetTreeItemData(hSelectedItem)
            API_GetDTContainter().RenameProp(pDTProp, str.GetString())

def OnUpdateObjPaneRename(self, pCmdUI) -> None:
    hItem = m_wndTreeCtrl.GetSelectedItem()
    if hItem == None:
        pCmdUI.Enable(False)
    else:
        pCmdUI.Enable(True)

def OnObjPaneImportFile(self) -> None:
    pMainFrame = AfxGetMainWnd()
    pDoc = pMainFrame.GetActiveDocument()
    pDoc.OnImportFile()

def OnUpdateObjPaneImportFile(self, pCmdUI) -> None:
    pCmdUI.Enable(True)

def OnDestroy(self) -> None:
    DeleteAllTreeItemData()

    CWnd.OnDestroy()

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
