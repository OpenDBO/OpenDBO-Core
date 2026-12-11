# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSQuestTextListCtrl.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/TSQuestTextListCtrl.cpp` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MainMenuListView.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from TSQuestTextListCtrl import *  # noqa: F403 (it is fine)


# CTSQuestTextListCtrl

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():


        # CTSQuestTextListCtrl 진단입니다.

        def Init(self) -> None:
            InsertColumn( 0, _T("Index"), LVCFMT_LEFT, 50, 0 )
            InsertColumn( 1, _T("String"), LVCFMT_LEFT, 200, 1 )

def ClearAll(self) -> None:
    DeleteAllItems()
    m_aStringList.RemoveAll()

def AddEntity(self, uiTableIndex, strQText) -> None:
    sEntity: "sENTITY" = None
    sEntity.strTblIdx.Format( _T("%u"), uiTableIndex )
    sEntity.strQText = strQText

    nIdx = m_aStringList.Add( sEntity )

    lvItem: "LVITEM" = None

    ZeroMemory( lvItem, len(lvItem) )

    lvItem.iItem = nIdx

    lvItem.mask = TVIF_TEXT|TVIF_PARAM|TVIF_STATE|TVIF_DI_SETITEM
    lvItem.iSubItem = 0
    lvItem.pszText = m_aStringList[nIdx].strTblIdx.GetString()
    lvItem.lParam = m_aStringList[nIdx].strQText.GetString()
    InsertItem( lvItem )

    lvItem.mask = TVIF_TEXT
    lvItem.iSubItem = 1
    lvItem.pszText = m_aStringList[nIdx].strQText.GetString()
    SetItem( lvItem )

# CTSQuestTextListCtrl 메시지 처리기입니다.
