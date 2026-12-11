# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/MainMenuTreeCtrl.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/MainMenuTreeCtrl.cpp` (185 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MainMenuTreeCtrl.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from TSDoc import *  # noqa: F403 (it is fine)
from MainMenuTreeCtrl import *  # noqa: F403 (it is fine)


# CMainMenuTreeCtrl

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_NOTIFY_REFLECT(arg0, OnTvnSelchanged):
        def END_MESSAGE_MAP():


            # CMainMenuTreeCtrl 진단입니다.

            # #ifdef _DEBUG  (preprocessor? i barely know her)
            def AssertValid(self) -> None:
                CTreeCtrl.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CTreeCtrl.Dump(dc)
# #endif
# #endif //_DEBUG

def ClearAll(self) -> None:
    if GetSafeHwnd():
        DeleteAllItems()

def AddMainGroup(self) -> None:
    if None == GetSafeHwnd():
        return

    tvitem: "TV_ITEM" = None
    tvstruct: "TV_INSERTSTRUCT" = None

    ZeroMemory( tvitem, len(tvitem) )
    ZeroMemory( tvstruct, len(tvstruct) )

    tvitem.mask = TVIF_TEXT|TVIF_PARAM
    tvstruct.hParent = None

    tvitem.pszText = _T("Main Group")
    tvitem.lParam = (LPARAM)0
    tvstruct.item = tvitem
    tvstruct.hInsertAfter = TVI_LAST
    InsertItem( tvstruct )

def DelMainGroup(self) -> None:
    if None == GetSafeHwnd():
        return

    hItem = GetNextItem( None, TVGN_ROOT )

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        dwVal = GetItemData( hItem )

        if dwVal == 0:
            DeleteItem( hItem )
            return

        hItem = GetNextItem( None, TVGN_NEXT )
    while hItem:
        pass  # TODO(snake): port the rest of this

    def AddExceptionGroup(self, tgID) -> None:
        if None == GetSafeHwnd():
            return

        s_tTemp = [None] * 128  # was TCHAR[128]

        tvitem: "TV_ITEM" = None
        tvstruct: "TV_INSERTSTRUCT" = None

        ZeroMemory( tvitem, len(tvitem) )
        ZeroMemory( tvstruct, len(tvstruct) )

        tvitem.mask = TVIF_TEXT|TVIF_PARAM
        tvstruct.hParent = None

        if NTL_TS_EXCEPT_TLIMT_GROUP_ID_BEGIN <= tgID and tgID <= NTL_TS_EXCEPT_TLIMT_GROUP_ID_END:
            sprintf_s( s_tTemp, _T("Except Time limit group ( %d )"), tgID )
        elif NTL_TS_EXCEPT_SERVER_GROUP_ID_BEGIN <= tgID and tgID <= NTL_TS_EXCEPT_SERVER_GROUP_ID_END:
            sprintf_s( s_tTemp, _T("Except Server group ( %d )"), tgID )
        elif NTL_TS_EXCEPT_CLIENT_GROUP_ID_BEGIN <= tgID and tgID <= NTL_TS_EXCEPT_CLIENT_GROUP_ID_END:
            sprintf_s( s_tTemp, _T("Except Client group ( %d )"), tgID )
        elif tgID == NTL_TS_EXCEPT_GIVEUP_ID:
            sprintf_s( s_tTemp, _T("Except Give up group ( %d )"), tgID )
        else:
            sprintf_s( s_tTemp, _T("Error ( %d )"), tgID )
            ASSERT( 0 )

        tvitem.pszText = s_tTemp
        tvitem.lParam = tgID
        tvstruct.item = tvitem
        tvstruct.hInsertAfter = TVI_LAST
        InsertItem( tvstruct )

def DelExceptionGroup(self, tgID) -> None:
    if None == GetSafeHwnd():
        return

    ASSERT( tgID != 0 )

    hItem = GetNextItem( None, TVGN_ROOT )

    while hItem:
        dwVal = GetItemData( hItem )

        if dwVal == tgID:
            DeleteItem( hItem )
            return

        hItem = GetNextItem( hItem, TVGN_NEXT )

# CMainMenuTreeCtrl 메시지 처리기입니다.

def OnEraseBkgnd(self, pDC) -> "BOOL":
    # 배경을 다시 그리지 않는다
    return True

def OnTvnSelchanged(self, pNMHDR, pResult) -> None:
    if not CTSDoc.GetInstance().IsProjectLoaded():
        SelectItem( 0 )
        *pResult = 0
        return

    pNMTreeView = LPNMTREEVIEW(pNMHDR)

    if 0 == pNMTreeView.itemNew.lParam:
        CTSDoc.GetInstance().SelMainGroup()
    else:
        CTSDoc.GetInstance().SelExceptGroup( pNMTreeView.itemNew.lParam )

    *pResult = 0
