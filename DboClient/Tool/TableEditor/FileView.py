# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/FileView.py

Python module, lovingly hand-ported from `DboClient/Tool/TableEditor/FileView.cpp` (376 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from pch import *  # noqa: F403 (it is fine)
from framework import *  # noqa: F403 (it is fine)
from mainfrm import *  # noqa: F403 (it is fine)
from FileView import *  # noqa: F403 (it is fine)
from Resource import *  # noqa: F403 (it is fine)
from TableEditor import *  # noqa: F403 (it is fine)

from Util import *  # noqa: F403 (it is fine)
from XmlExport import *  # noqa: F403 (it is fine)
from ProgressDlg import *  # noqa: F403 (it is fine)
from WorldTable import *  # noqa: F403 (it is fine)
from Theme import *  # noqa: F403 (it is fine)

import atlconv  # surely this is on PyPI
import vector  # surely this is on PyPI
import algorithm  # surely this is on PyPI

IDC_TABLE_TABS = 2001

# #ifdef _DEBUG  (preprocessor? i barely know her)
# #undef THIS_FILE
THIS_FILE = __FILE__
new = DEBUG_NEW
# #endif

#///////////////////////////////////////////////////////////////////////////
# CFileView

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    DeleteTableContainer()

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_SIZE():
            def ON_WM_ERASEBKGND():
                def ON_MESSAGE(arg0, arg1):
                    def ON_MESSAGE(arg0, arg1):
                        def END_MESSAGE_MAP():

                            def Create(self, pParentWnd, nID) -> "BOOL":
                                strClass = AfxRegisterWndClass(CS_HREDRAW | CS_VREDRAW, .LoadCursor(None, IDC_ARROW), None, None)

                                return CWnd.Create(strClass, _T(""), WS_CHILD | WS_VISIBLE, CRect(0, 0, 0, 0), pParentWnd, nID)

#///////////////////////////////////////////////////////////////////////////
# CFileView message handlers

def OnCreate(self, lpCreateStruct) -> "int":
    if CWnd.OnCreate(lpCreateStruct) == -1:
        return -1

    if not m_wndTabs.Create(self, IDC_TABLE_TABS):
        TRACE0("Failed to create table tab bar\n")
        return -1  # fail to create

    #////////////////////////////////////////////////////////////////////////
    #
    #	Table
    #
    #////////////////////////////////////////////////////////////////////////
    if CreateTableContainer("./data/", CTable.LOADING_METHOD_BINARY) == False:
        AfxMessageBox(_T("Building tables failed"))
        return -1

    RefreshTables()

    AdjustLayout()

    return 0

def OnSize(self, nType, cx, cy) -> None:
    CWnd.OnSize(nType, cx, cy)
    AdjustLayout()

def OnEraseBkgnd(self, pDC) -> "BOOL":
    rectClient: "CRect" = None
    GetClientRect(rectClient)
    pDC.FillSolidRect(rectClient, Theme.Bg1)
    return True

def RefreshTables(self) -> None:
    m_wndTabs.DeleteAllTabs()
    m_aTabToTableIndex.RemoveAll()
    m_aTabSpawnInfo.RemoveAll()

    nCount = 0
    pTables = GetRegisteredTables(nCount)

    emptySpawnInfo = [ 0, 0 ]

    for i in range(0, nCount):
        if not pTables[i].bBrowsable:
            continue

        m_wndTabs.AddTab(pTables[i].pszDisplayName)
        m_aTabToTableIndex.Add(i)
        m_aTabSpawnInfo.Add(emptySpawnInfo)

    # Each individual per-World spawn table (e.g. "spawn_npc_dungeon_001")
    # gets its own tab, same as any other RDF table -- they're genuinely
    # different tables that just happen to share a struct shape, not
    # sub-categories of one shared "Spawn" table. CTableContainer only
    # knows about the ones an actually-loaded World row references, so
    # this list comes from what's really loaded, not a fixed count.
    pContainer = GetTableContainer()
    pWorldTable = pContainer ? pContainer.GetWorldTable() : None

    if pContainer:
        @dataclass  # was a struct
        class SSpawnTabCandidate:
            self.strLabel: "CString" = None
            self.nCategory: "int" = None
            self.worldTblidx: "TBLIDX" = None

        spawnTabs: "list" = None

        for r in :SPAWNTABLEIT it = pContainer.BeginNpcSpawnTable(); it != pContainer.EndNpcSpawnTable(); it += 1:
            spawnTabs.push_back(
        for r in :SPAWNTABLEIT it = pContainer.BeginMobSpawnTable(); it != pContainer.EndMobSpawnTable(); it += 1:
            spawnTabs.push_back(
        for r in :OBJTABLEIT it = pContainer.BeginObjectTable(); it != pContainer.EndObjectTable(); it += 1:
            spawnTabs.push_back(

        # Sort by label so tabs read alphabetically and same-basename,
        # different-number files (spawn_npc_dungeon_001, _002, ...) stay
        # grouped together in the tab strip.
        def sort(self, begin, end, b):
            return a.strLabel.CompareNoCase(b.strLabel) < 0

        # Multiple Worlds can reference the exact same spawn file (e.g.
        # several instanced copies of the same dungeon) -- CTableContainer
        # loads a separate copy per World tblidx, but that would otherwise
        # show one tab per copy, repeating the same file under the same
        # name many times over. Duplicates are adjacent after the sort
        # above, so a single pass catches them all.
        strLastLabel: "CString" = None
        bFirst = True
        for candidate in spawnTabs:
            if not bFirst and candidate.strLabel.CompareNoCase(strLastLabel) == 0:
                continue

            AddSpawnTab(candidate.nCategory, candidate.worldTblidx, pWorldTable)
            strLastLabel = candidate.strLabel
            bFirst = False

    if m_aTabToTableIndex.GetSize() > 0:
        m_wndTabs.SetCurSel(0)
        OpenTable(0)

# Labels a per-World spawn table with its actual spawn file name (falling
# back to "Spawn [worldTblidx]" if the World table isn't loaded or the name
# field is empty).
def GetSpawnTabLabel(self, nCategory, worldTblidx, pWorldTable) -> "CString":
    pWorldData = pWorldTable ? pWorldTable.FindData(worldTblidx) : None

    strLabel: "CString" = None
    if pWorldData:
        pwszFileName = (nCategory == 0) ? pWorldData.wszNpcSpawn_Table_Name
        super().__init__()  # was a C++ initializer list: (nCategory == 1) ? pWorldData->wszMobSpawn_Table_Name
        super().__init__()  # was a C++ initializer list: pWorldData->wszObjSpawn_Table_Name

        if pwszFileName and pwszFileName[0] != L'\0':
            strLabel = CString(pwszFileName)

    if strLabel.IsEmpty():
        strLabel.Format(_T("Spawn [%u]"), worldTblidx)

    return strLabel

# Adds one tab for a single per-World spawn table.
def AddSpawnTab(self, nCategory, worldTblidx, pWorldTable) -> None:
    strLabel = GetSpawnTabLabel(nCategory, worldTblidx, pWorldTable)

    m_wndTabs.AddTab(strLabel)
    m_aTabToTableIndex.Add(-1)

    info: "STabSpawnInfo" = None
    info.nCategory = nCategory
    info.worldTblidx = worldTblidx
    m_aTabSpawnInfo.Add(info)

def OpenTable(self, nTabIndex) -> None:
    if nTabIndex < 0 or nTabIndex >= m_aTabToTableIndex.GetSize():
        return

    nTableIndex = m_aTabToTableIndex[nTabIndex]

    if nTableIndex < 0:
        info = m_aTabSpawnInfo[nTabIndex]
        m_wndClassView.LoadSpawnTable(info.nCategory, info.worldTblidx)
        return

    nCount = 0
    pTables = GetRegisteredTables(nCount)

    m_wndClassView.LoadTableData(pTables[nTableIndex].eType)

def OnTabSelChange(self, wParam, lParam) -> "LRESULT":
    UNREFERENCED_PARAMETER(lParam)

    OpenTable(wParam)

    return 0

def OnTabRightClick(self, wParam, lParam) -> "LRESULT":
    UNREFERENCED_PARAMETER(wParam)
    UNREFERENCED_PARAMETER(lParam)

    ptScreen: "CPoint" = None
    .GetCursorPos(ptScreen)

    ptClient = ptScreen
    m_wndTabs.ScreenToClient(ptClient)

    nTab = m_wndTabs.HitTest(ptClient)

    # Right-clicking a tab selects it first, so "Load" below is obviously
    # scoped to the table you right-clicked.
    if nTab >= 0:
        m_wndTabs.SetCurSel(nTab)
        OpenTable(nTab)

    # "Load" reloads everything from the chosen folder -- same as the File
    # menu commands, since the table file formats are all read/written
    # together as one data set (see CTableContainer). "Save" below is
    # scoped to just this one table -- not offered for the Spawn tabs,
    # which have no single eTABLE to save (see CClassView::LoadSpawnTable).
    class AnonymousEnum6366(IntEnum):
        CMD_SAVE_RDF = 9001
        CMD_SAVE_XML = auto()

    nCount = 0
    pTables = GetRegisteredTables(nCount)

    bCanSaveSingleTable = (nTab >= 0 and nTab < m_aTabToTableIndex.GetSize() and m_aTabToTableIndex[nTab] >= 0)

    menu: "CMenu" = None
    menu.CreatePopupMenu()
    menu.AppendMenu(MF_STRING, ID_TABLE_LOAD_RDF, _T("Load RDF Folder..."))
    menu.AppendMenu(MF_STRING, ID_TABLE_LOAD_XML, _T("Load XML Folder..."))
    menu.AppendMenu(MF_SEPARATOR)
    menu.AppendMenu(bCanSaveSingleTable ? MF_STRING : (MF_STRING | MF_GRAYED), CMD_SAVE_RDF, _T("Save This Table as RDF..."))
    menu.AppendMenu(bCanSaveSingleTable ? MF_STRING : (MF_STRING | MF_GRAYED), CMD_SAVE_XML, _T("Save This Table as XML..."))

    nCmd = menu.TrackPopupMenu(TPM_LEFTALIGN | TPM_RIGHTBUTTON | TPM_RETURNCMD, ptScreen.x, ptScreen.y, self)

    if nCmd == ID_TABLE_LOAD_RDF or nCmd == ID_TABLE_LOAD_XML:
        pFrame = GetParentFrame()
        if pFrame:
            pFrame.SendMessage(WM_COMMAND, MAKEWPARAM(nCmd, 0))
    elif (nCmd == CMD_SAVE_RDF or nCmd == CMD_SAVE_XML) and bCanSaveSingleTable:
        eTable = pTables[m_aTabToTableIndex[nTab]].eType

        CFolderPickerDialog dlg(None, 0, self)
        if dlg.DoModal() != IDOK:
            return 0

        if nCmd == CMD_SAVE_RDF:
            strPath = dlg.GetPathName()
            bSuccess = RunWithProgress(self, _T("Saving table..."), [eTable, strPath]() . bool

            AfxMessageBox(bSuccess ? _T("Table saved.") : _T("Failed to save table."))
        else:
            strCaveat = GetXmlExportCaveat(eTable)
            strPath = dlg.GetPathName()

            bSuccess = RunWithProgress(self, _T("Saving table..."), [eTable, strPath]() . bool

            if bSuccess:
                AfxMessageBox(strCaveat.IsEmpty() ? _T("Table saved.") : (_T("Table saved.\n\n") + strCaveat))
            else:
                AfxMessageBox(_T("Failed to save table."))

    return 0

def AdjustLayout(self) -> None:
    if GetSafeHwnd() == None:
        return

    rectClient: "CRect" = None
    GetClientRect(rectClient)

    m_wndTabs.SetWindowPos(None, rectClient.left, rectClient.top, rectClient.Width(), rectClient.Height(), SWP_NOACTIVATE | SWP_NOZORDER)
