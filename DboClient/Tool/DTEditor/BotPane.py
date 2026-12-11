# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/BotPane.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/BotPane.cpp` (259 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# BotPane.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from PaneHost import *  # noqa: F403 (it is fine)
from DTEditor import *  # noqa: F403 (it is fine)
from BotPane import *  # noqa: F403 (it is fine)
from DTEditorGlobal import *  # noqa: F403 (it is fine)
from DirectApp import *  # noqa: F403 (it is fine)

# shared
from MobTable import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)

# simulation
from NtlSLApi import *  # noqa: F403 (it is fine)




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

def BEGIN_MESSAGE_MAP(CBotTree, arg1):
    def ON_NOTIFY_REFLECT(arg0, OnTvnSelchanged):
        def ON_WM_DESTROY():
            def END_MESSAGE_MAP():

                def OnTvnSelchanged(self, pNMHDR, pResult) -> None:
                    pNMTreeView = LPNMTREEVIEW(pNMHDR)
                    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.

                    hItem = GetSelectedItem()

                    *pResult = 0

def OnDestroy(self) -> None:
    CTreeCtrl.OnDestroy()

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.


# CBotPane

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self):
        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_SIZE():
            def ON_WM_DESTROY():
                def ON_COMMAND(arg0, arg1):
                    def ON_UPDATE_COMMAND_UI(arg0, arg1):
                        def END_MESSAGE_MAP():



                            # CBotPane 메시지 처리기입니다.



                            def OnCreate(self, lpCreateStruct) -> "int":
                                if CWnd.OnCreate(lpCreateStruct) == -1:
                                    return -1

                                # TODO:  여기에 특수화된 작성 코드를 추가합니다.

                                VERIFY(CreatePaneToolBar(m_wndToolBar, self, IDR_BOT_PANE_TOOLBAR))


                                m_ilTreeIcons.Create(16, 16, ILC_MASK|ILC_COLOR24, 0, 1)

                                bmp: "CBitmap" = None
                                bmp.LoadBitmap(IDB_OBJECTPANE_TOOLBARS_ICONS)

                                m_ilTreeIcons.Add(bmp, RGB(0, 255, 0))


                                if not m_wndTreeCtrl.Create(WS_CLIPCHILDREN|WS_CLIPSIBLINGS|WS_VISIBLE|TVS_HASLINES| TVS_LINESATROOT|TVS_HASBUTTONS|TVS_SHOWSELALWAYS, CRect(0, 0, 0, 0), self, IDC_BOT_PANE_PROP_TREECTRL):
                                    TRACE0("Failed to create view window\n")
                                    return -1
                                m_wndTreeCtrl.ModifyStyleEx(0, WS_EX_STATICEDGE)

                                m_wndTreeCtrl.SetImageList(m_ilTreeIcons, TVSIL_NORMAL)

                                InitBot()

                                return 0

def InitBot(self) -> None:
    # the pane is made with the frame, before the application loads the tables: the frame fills it again after
    if API_GetTableContainer() == None or API_GetTableContainer().GetMobTable() == None:
        return

    for pTreeData in m_listTreeData:
        del pTreeData

    m_listTreeData.clear()
    m_wndTreeCtrl.DeleteAllItems()

    # monster folder

    chBuffer = [None] * 1024  # was char[1024]

    m_hMobItem = m_wndTreeCtrl.InsertItem(_T("Monster"), 0, 0, None)
    pTreeData = SBotTreeData
    pTreeData.byType = BOT_TREE_FOLDER

    m_listTreeData.push_back(pTreeData)
    m_wndTreeCtrl.SetItemData(m_hMobItem, pTreeData)

    for i in range(0, 10):
        pTreeData = SBotTreeData
        pTreeData.byType = BOT_TREE_FOLDER

        m_listTreeData.push_back(pTreeData)

        sprintf_s(chBuffer, "Level %d ~ %d", i*10, (i+1)*10)

        m_hMobLevelItem[i] = m_wndTreeCtrl.InsertItem(_T(chBuffer), 0, 0, m_hMobItem)
        m_wndTreeCtrl.SetItemData(m_hMobLevelItem[i], pTreeData)

    # monster data

    pMobTbl = API_GetTableContainer().GetMobTable()
    pTextAllTbl = API_GetTableContainer().GetTextAllTable()
    pTextTbl = pTextAllTbl.GetMobTbl()

    itbegin = pMobTbl.Begin()
    itend = pMobTbl.End()
    it: "CTable.TABLEIT" = None

    for it in range(itbegin, itend):
        pMobTblData = sMOB_TBLDAT( (*it).second )
        pTextTblData = sTEXT_TBLDAT( pTextTbl.FindData(pMobTblData.Name) )
        if pTextTblData:
            .WideCharToMultiByte(GetACP(), 0, pTextTblData.wstrText.c_str(), -1, chBuffer, 256, None, None)
            hItem = m_wndTreeCtrl.InsertItem(chBuffer, 1, 1, m_hMobLevelItem[pMobTblData.byLevel/10])

            pTreeData = SBotTreeData
            pTreeData.byType = BOT_TREE_DATA
            pTreeData.pData = pMobTblData

            m_listTreeData.push_back(pTreeData)
            m_wndTreeCtrl.SetItemData(hItem, pTreeData)

def OnSize(self, nType, cx, cy) -> None:
    CWnd.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

    CSize sz(0)
    if m_wndToolBar.GetSafeHwnd():
        sz.cy = LayoutPaneToolBar(m_wndToolBar, cx)
    if m_wndTreeCtrl.GetSafeHwnd():
        m_wndTreeCtrl.MoveWindow(0, sz.cy, cx, cy - sz.cy)

def OnDestroy(self) -> None:
    CWnd.OnDestroy()

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

    list.iterator it
    for it in range(m_listTreeData.begin(), m_listTreeData.end()):
        del (*it)

    m_listTreeData.clear()


def OnBotCreate(self) -> None:
    hSelectedItem = m_wndTreeCtrl.GetSelectedItem()
    pBotTreeData = m_wndTreeCtrl.GetItemData(hSelectedItem)
    if pBotTreeData.byType == BOT_TREE_FOLDER:
        return

    SetActiveMonsterTableData(pBotTreeData.pData)

    pApp = CNtlApplication.GetInstance()
    pApp.OnMobCreate()

def OnUpdateBotCreate(self, pCmdUI) -> None:
    hSelectedItem = m_wndTreeCtrl.GetSelectedItem()

    if hSelectedItem:
        pBotTreeData = m_wndTreeCtrl.GetItemData(hSelectedItem)
        if pBotTreeData.byType == BOT_TREE_FOLDER:
            pCmdUI.Enable(False)
        else:
            if GetEditModeType() == EDIT_MODE_THIRD_CAMERA:
                pCmdUI.Enable(True)
            else:
                pCmdUI.Enable(False)
    else:
        pCmdUI.Enable(False)
