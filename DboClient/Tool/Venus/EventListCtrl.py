# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/EventListCtrl.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/EventListCtrl.cpp` (399 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# EventListCtrl.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from VenusFrame import *  # noqa: F403 (it is fine)
from EventListCtrl import *  # noqa: F403 (it is fine)
from ..eventlistctrl import *  # noqa: F403 (it is fine)

from StringManager import *  # noqa: F403 (it is fine)

from EventLayer import *  # noqa: F403 (it is fine)

from VenusPlayerEventManager import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

# CEventListCtrl

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_CONTEXTMENU():
            def ON_COMMAND(arg0, arg1):
                def ON_COMMAND(arg0, arg1):
                    def ON_NOTIFY_REFLECT(arg0, arg1):
                        def ON_COMMAND(arg0, arg1):
                            def ON_COMMAND(arg0, arg1):
                                def ON_COMMAND(arg0, arg1):
                                    def ON_WM_KEYDOWN():
                                        def ON_COMMAND(arg0, arg1):
                                            def ON_COMMAND(arg0, arg1):
                                                def ON_COMMAND(arg0, arg1):
                                                    def END_MESSAGE_MAP():



                                                        # CEventListCtrl 메시지 처리기입니다.


                                                        def OnCreate(self, lpCreateStruct) -> "int":
                                                            if CVenusGridCtrl.OnCreate(lpCreateStruct) == -1:
                                                                return -1

                                                            # TODO:  여기에 특수화된 작성 코드를 추가합니다.
                                                            if not m_image.Create(IDB_EFFECT_LIST_IMAGE,16,1,RGB(0, 255, 255)):
                                                                return -1

                                                            SetImageList(m_image, LVSIL_SMALL)
                                                            pImageList = GetImageList(LVSIL_SMALL)
                                                            if pImageList:
                                                                ImageList_GetIconSize(pImageList.m_hImageList, m_cxImage, m_cyImage)
                                                            else:
                                                                return -1

                                                            return 0

def InitializeGrid(self) -> None:
    #
    # ExtendedStyle support:
    # LVS_EX_TRACKSELECT
    # LVS_EX_GRIDLINES
    # LVS_EX_FLATSB
    # LVS_EX_CHECKBOXES
    # LVS_EX_FLATSB
    # all other ExStyles are not supported...buhhh and you call your self a windows-developer :(
    SetExtendedStyle(LVS_EX_GRIDLINES|LVS_EX_CHECKBOXES); LPTSTR lpszCols[] = [_T("Name"),0]; LV_COLUMN lvColumn; lvColumn.mask = LVCF_FMT | LVCF_WIDTH | LVCF_TEXT | LVCF_SUBITEM; lvColumn.fmt = LVCFMT_LEFT; lvColumn.cx = 250; lvColumn.pszText = lpszCols[0]; InsertColumn(0, lvColumn); ] void CEventListCtrl.OnContextMenu(CWnd* /*pWnd*/, CPoint point) [ CMenu menu; menu.CreatePopupMenu(); menu.AppendMenu(MF_STRING, POPUP_CREATE_EVENT, "&Create Event"); if(GetSelectedItem() != -1) [ menu.AppendMenu(MF_STRING, POPUP_DELETE_EVENT, "&Delete Event"); ] menu.AppendMenu(MF_SEPARATOR, 0, ""); menu.AppendMenu(MF_STRING, POPUP_LOAD_EVENT, "&Load Event"); if (not CVenusPlayerEventManager.GetInstance().m_svVenusPlayerEvent.empty()) [ menu.AppendMenu(MF_STRING, POPUP_SAVE_EVENT, "&Save Event"); menu.AppendMenu(MF_SEPARATOR, 0, ""); menu.AppendMenu(MF_STRING, POPUP_CLEAR_EVENT, "&Clear Event"); ] if(GetSelectedItem() != -1) [ menu.AppendMenu(MF_SEPARATOR, 0, ""); menu.AppendMenu(MF_STRING, ID_EDIT_CUT, "Cut\tCtrl+X(&T)"); menu.AppendMenu(MF_STRING, ID_EDIT_COPY, "Copy\tCtrl+C(&C)"); ] if (CVenusPlayerEventManager.GetInstance().m_pCopyPlayerEvent != None) [ menu.AppendMenu(MF_SEPARATOR, 0, ""); menu.AppendMenu(MF_STRING, ID_EDIT_PASTE, "Paste\tCtrl+V(&P)"); ] menu.TrackPopupMenu(TPM_LEFTALIGN, point.x, point.y, self); ] void CEventListCtrl.OnCreateEvent() [ CString strName; RwInt32 count = 0; do [ strName.Format("Event%03d", count += 1); ] while(CVenusPlayerEventManager.GetInstance().GetPlayerEvent(strName.GetBuffer(0))); CVenusPlayerEvent* pPlayerEvent = CVenusPlayerEventManager.GetInstance().CreatePlayerEvent(strName.GetBuffer(0)); NTL_ASSERTE(pPlayerEvent != None); InsertTreeItem(pPlayerEvent.GetName(), 0, pPlayerEvent, None, LVIS_SELECTED | LVIS_FOCUSED); ] void CEventListCtrl.OnDeleteEvent() [ if (AfxMessageBox("really ?", MB_OKCANCEL) != IDOK) return; int nItem = GetSelectedItem(); if(nItem == -1) return; CTreeItem* pSelectItem = GetTreeItem(nItem); if(pSelectItem == None) return; CItemInfo* pItem = GetData(pSelectItem); CVenusPlayerEvent* pPlayerEvent = pItem.m_lParam; NTL_ASSERTE(pPlayerEvent); CString strPathName = pPlayerEvent.GetName(); if (CVenusPlayerEventManager.GetInstance().DeletePlayerEvent(pPlayerEvent.GetName())) [ DeleteItemEx(GetTreeItem(GetSelectedItem()), GetSelectedItem()); ] ] void CEventListCtrl.OnLvnItemchanged(NMHDR *pNMHDR, LRESULT *pResult) [ LPNMLISTVIEW pNMLV = LPNMLISTVIEW(pNMHDR); int nItem = GetSelectedItem(); if(nItem == -1) [ CVenusPlayerEventManager.GetInstance().SetSelectPlayerEvent(None); CEventLayer* pView = gGetEditLayer(EDIT_LAYER_EVENT); pView.ResetPropertiesAvatar(); return; ] CTreeItem* pSelectItem = GetTreeItem(nItem); if(pSelectItem == None) [ CVenusPlayerEventManager.GetInstance().SetSelectPlayerEvent(None); CEventLayer* pView = gGetEditLayer(EDIT_LAYER_EVENT); pView.ResetPropertiesAvatar(); return; ] CItemInfo* pItem = GetData(pSelectItem); CVenusPlayerEvent* pPlayerEvent = pItem.m_lParam; NTL_ASSERTE(pPlayerEvent); CVenusPlayerEventManager.GetInstance().SetSelectPlayerEvent(pPlayerEvent); CEventLayer* pView = gGetEditLayer(EDIT_LAYER_EVENT); pView.ResetPropertiesAvatar(); *pResult = 0; ] void CEventListCtrl.OnLoadEvent() [ if (not CVenusPlayerEventManager.GetInstance().m_svVenusPlayerEvent.empty()) [ if (AfxMessageBox(CStringManager.GetInstance().GetString(STRING_SAVE), MB_OKCANCEL) == IDOK) [ OnSaveEvent(); ] CVenusPlayerEventManager.GetInstance().Delete(); ] CString strFilter; strFilter.Format("%s File(*.%s)|*.%s\0", EVENT_FILE_EXE, EVENT_FILE_EXE, EVENT_FILE_EXE); CFileDialog dlg(True, None, "Venus", OFN_HIDEREADONLY | OFN_OVERWRITEPROMPT, strFilter); if (dlg.DoModal() == IDOK) [ SetCurrentDirectory(CVenusConfig.GetInstance().m_strMainPath.c_str())

    strExtName: "CString" = None
    strExtName.Format(".%s", EVENT_FILE_EXE)

    strPathName = dlg.GetPathName()
    if strPathName.Find(strExtName) < 0:
        strPathName += strExtName

    if CVenusPlayerEventManager.GetInstance().Load(strPathName.GetBuffer(0)):
        pass  # TODO(snake): port the rest of this

pView = gGetEditLayer(EDIT_LAYER_EVENT)
pView.ResetPropertiesEnemy()

def RebuildPlayerEvent(): ...

def SetCurrentDirectory(c_str): ...

def OnSaveEvent(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    strFileName = "Venus"

    strFilter: "CString" = None
    strFilter.Format("%s File(*.%s)|*.%s\0", EVENT_FILE_EXE, EVENT_FILE_EXE, EVENT_FILE_EXE)

    CFileDialog dlg(False, None, strFileName, OFN_HIDEREADONLY | OFN_OVERWRITEPROMPT, strFilter)
    if dlg.DoModal() == IDOK:
        SetCurrentDirectory(CVenusConfig.GetInstance().m_strMainPath.c_str())

        strExtName: "CString" = None
        strExtName.Format(".%s", EVENT_FILE_EXE)

        strPathName = dlg.GetPathName()
        if strPathName.Find(strExtName) < 0:
            strPathName += strExtName

        if CVenusPlayerEventManager.GetInstance().Save(strPathName.GetBuffer(0)):
            pass  # TODO(snake): port the rest of this
    SetCurrentDirectory(CVenusConfig.GetInstance().m_strMainPath.c_str())

#------------------------------------------------------------------
#	FuncName	: RebuildPlayerEvent
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def RebuildPlayerEvent(self) -> None:
    DeleteAllItems()
    DeleteAll()

    SetRedraw(1)

    it: "CVenusPlayerEventManager.svdef_VenusPlayerEvent.iterator" = None
    for it in range(CVenusPlayerEventManager.GetInstance().m_svVenusPlayerEvent.begin(), CVenusPlayerEventManager.GetInstance().m_svVenusPlayerEvent.end()):
        pPlayerEvent = (*it)
        InsertTreeItem(pPlayerEvent.GetName(), 0, pPlayerEvent, None, LVIS_SELECTED | LVIS_FOCUSED)

    SetRedraw(1)

def OnClearEvent(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    if AfxMessageBox("Really ?", MB_OKCANCEL) == IDOK:
        CVenusPlayerEventManager.GetInstance().Delete()

        pView = gGetEditLayer(EDIT_LAYER_EVENT)
        pView.ResetPropertiesEnemy()


        DeleteAllItems()
        DeleteAll()


        Invalidate(False)

def OnKeyDown(self, nChar, nRepCnt, nFlags) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    match nChar:
        case VK_CONTROL:
            pass  # TODO(snake): port the rest of this
        break
        case 'C':
            if nFlags & MK_CONTROL:
                OnEditCopy()
        break
        case 'T':
            if nFlags & MK_CONTROL:
                OnEditCut()
        break
        case 'V':
            if nFlags & MK_CONTROL:
                if CVenusPlayerEventManager.GetInstance().m_pCopyPlayerEvent != None:
                    OnEditPaste()
        break
        case VK_INSERT:
            OnCreateEvent()
        break
        case VK_DELETE:
            if GetSelectedItem() != -1:
                OnDeleteEvent()
        break

    CVenusGridCtrl.OnKeyDown(nChar, nRepCnt, nFlags)

def OnEditCopy(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    if CVenusPlayerEventManager.GetInstance().m_pSelectPlayerEvent:
        CVenusPlayerEventManager.GetInstance().SetCopyPlayerEvent(True, CVenusPlayerEventManager.GetInstance().m_pSelectPlayerEvent)

def OnEditCut(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    if CVenusPlayerEventManager.GetInstance().m_pSelectPlayerEvent:
        CVenusPlayerEventManager.GetInstance().SetCopyPlayerEvent(False, CVenusPlayerEventManager.GetInstance().m_pSelectPlayerEvent)

def OnEditPaste(self) -> None:
    # TODO: 여기에 명령 처리기 코드를 추가합니다.
    NTL_ASSERTE(CVenusPlayerEventManager.GetInstance().m_pCopyPlayerEvent != None)

    strName: "CString" = None
    count = 0
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        strName.Format("Event%03d", count += 1)
    if not (CVenusPlayerEventManager.GetInstance().GetPlayerEvent(strName.GetBuffer(0))): break  # end of do-while

    pPlayerEvent = CVenusPlayerEventManager.GetInstance().CreatePlayerEvent(strName.GetBuffer(0), CVenusPlayerEventManager.GetInstance().m_pCopyPlayerEvent)
    NTL_ASSERTE(pPlayerEvent != None)

    InsertTreeItem(pPlayerEvent.GetName(), 0, pPlayerEvent, None, LVIS_SELECTED | LVIS_FOCUSED)
