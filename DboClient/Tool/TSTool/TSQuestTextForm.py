# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSQuestTextForm.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/TSQuestTextForm.cpp` (424 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# TSQuestTextForm.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from TSDoc import *  # noqa: F403 (it is fine)
from TSQuestTextForm import *  # noqa: F403 (it is fine)
from DirDialog import *  # noqa: F403 (it is fine)
from TableFileNameList import *  # noqa: F403 (it is fine)
from Table import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from TableFileNameList import *  # noqa: F403 (it is fine)
from NtlBitFlagManager import *  # noqa: F403 (it is fine)
from QuestTextDataTable import *  # noqa: F403 (it is fine)


# CTSQuestTextForm

g_pTSQuestTextForm = None

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CFormView(CTSQuestTextForm::IDD)
        def m_pTableMng(arg0) -> ",":
            def m_strPath(_T) -> ",":
                g_pTSQuestTextForm = self

def __del__(self):
    g_pTSQuestTextForm = None

def DoDataExchange(self, pDX) -> None:
    CFormView.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_QUEST_TEXT_PATH_EDIT, m_strPath)
    DDX_Control(pDX, IDC_QUEST_TEXT_QID_FILTER_CUR_QID_EDITOR, m_ctrQIDFilter)
    DDX_Control(pDX, IDC_QUEST_TEXT_QID_FILTER_LISTVIEW, m_ctrQIDFilterList)
    DDX_Control(pDX, IDC_QUEST_TEXT_QID_FINDER_FIND_QID_EDITOR, m_ctrQIDFinder)
    DDX_Control(pDX, IDC_QUEST_TEXT_QID_FINDER_LISTVIEW, m_ctrQIDFinderList)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_BN_CLICKED(arg0, OnBnClickedQuestTextPathBtn):
            def ON_EN_CHANGE(arg0, OnEnChangeQuestTextQidFilterCurQidEditor):
                def ON_EN_CHANGE(arg0, OnEnChangeQuestTextQidFinderFindQidEditor):
                    def END_MESSAGE_MAP():


                        # CTSQuestTextForm 진단입니다.

                        # #ifdef _DEBUG  (preprocessor? i barely know her)
                        def AssertValid(self) -> None:
                            CFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CTSQuestTextForm 메시지 처리기입니다.
def OnSize(self, nType, cx, cy) -> None:
    CSize size( cx, cy )
    SetScaleToFitSize( size )

    nHeight = 0
    CRect rect( 0, 0, 0, 0 )
    # 0	 1   2   3   4   5   6   7   8   9
    narHeightListExceptListView = [ 20, 20, 10, 20, 25, 20, 10, 25, 20, 10 ]

    nSum = 0
    for i in range(0, 10):
        nSum += narHeightListExceptListView[i]

    arnListViewHeight = [ (cy - nSum) * 4 / 5, (cy - nSum) / 5 ]

    pWnd = None

    #////////////////////////////////////////////////////////////////////////
    #
    #	Quest path
    #
    #////////////////////////////////////////////////////////////////////////

    nHeight = narHeightListExceptListView[0]

    pWnd = GetDlgItem( IDC_QUEST_TEXT_PATH_STATIC )
    if pWnd and pWnd.GetSafeHwnd():
        pWnd.GetClientRect( rect )

        rect.left += 5
        rect.right += 5
        rect.top = nHeight
        rect.bottom = rect.top + narHeightListExceptListView[1]

        pWnd.MoveWindow( rect )

    pWnd = GetDlgItem( IDC_QUEST_TEXT_PATH_BTN )
    if pWnd and pWnd.GetSafeHwnd():
        rect.left += rect.right + 5
        rect.right += 50
        rect.top = nHeight - 2
        rect.bottom = rect.top + narHeightListExceptListView[1] - 2

        pWnd.MoveWindow( rect )

    nHeight += narHeightListExceptListView[1]

    nHeight += narHeightListExceptListView[2]

    pWnd = GetDlgItem( IDC_QUEST_TEXT_PATH_EDIT )
    if pWnd and pWnd.GetSafeHwnd():
        rect.SetRect( 5, nHeight, cx - 5, nHeight + narHeightListExceptListView[3] )
        pWnd.MoveWindow( rect )

    nHeight += narHeightListExceptListView[3]

    #////////////////////////////////////////////////////////////////////////
    #
    #	Quest filter
    #
    #////////////////////////////////////////////////////////////////////////

    nHeight += narHeightListExceptListView[4]

    pWnd = GetDlgItem( IDC_QUEST_TEXT_QID_FILTER_STATIC )
    if pWnd and pWnd.GetSafeHwnd():
        pWnd.GetClientRect( rect )

        rect.left += 5
        rect.right += 5
        rect.top = nHeight
        rect.bottom = rect.top + narHeightListExceptListView[5]

        pWnd.MoveWindow( rect )

    pWnd = GetDlgItem( IDC_QUEST_TEXT_QID_FILTER_CUR_QID_EDITOR )
    if pWnd and pWnd.GetSafeHwnd():
        rect.left += rect.right + 5
        rect.right = cx - 5
        rect.top = nHeight
        rect.bottom = rect.top + narHeightListExceptListView[5]

        pWnd.MoveWindow( rect )

    nHeight += narHeightListExceptListView[5]

    nHeight += narHeightListExceptListView[6]

    pWnd = GetDlgItem( IDC_QUEST_TEXT_QID_FILTER_LISTVIEW )
    if pWnd and pWnd.GetSafeHwnd():
        rect.SetRect( 5, nHeight, cx - 5, nHeight + arnListViewHeight[0] )
        pWnd.MoveWindow( rect )

    nHeight += arnListViewHeight[0]

    #////////////////////////////////////////////////////////////////////////
    #
    #	Quest finder
    #
    #////////////////////////////////////////////////////////////////////////

    nHeight += narHeightListExceptListView[7]

    pWnd = GetDlgItem( IDC_QUEST_TEXT_QID_FINDER_STATIC )
    if pWnd and pWnd.GetSafeHwnd():
        pWnd.GetClientRect( rect )

        rect.left += 5
        rect.right += 5
        rect.top = nHeight
        rect.bottom = rect.top + narHeightListExceptListView[8]

        pWnd.MoveWindow( rect )

    pWnd = GetDlgItem( IDC_QUEST_TEXT_QID_FINDER_FIND_QID_EDITOR )
    if pWnd and pWnd.GetSafeHwnd():
        rect.left += rect.right + 5
        rect.right = cx - 5
        rect.top = nHeight
        rect.bottom = rect.top + narHeightListExceptListView[8]

        pWnd.MoveWindow( rect )

    nHeight += narHeightListExceptListView[8]

    nHeight += narHeightListExceptListView[9]

    pWnd = GetDlgItem( IDC_QUEST_TEXT_QID_FINDER_LISTVIEW )
    if pWnd and pWnd.GetSafeHwnd():
        rect.SetRect( 5, nHeight, cx - 5, nHeight + arnListViewHeight[1] - 20 )
        pWnd.MoveWindow( rect )

def OnInitialUpdate(self) -> None:
    CFormView.OnInitialUpdate()

    m_ctrQIDFilterList.Init()

    m_ctrQIDFinderList.Init()

def OnBnClickedQuestTextPathBtn(self) -> None:
    CDirDialog clDir( m_strPath, None, None )
    clDir.m_ofn.lpstrTitle = _T("Table folder path")
    if IDOK != clDir.DoModal():
        return

    m_strPath = clDir.GetPath()

    DeleteQuestTextTable()

    CreateQuestTextTable()

    UpdateData( False )

def OnEnChangeQuestTextQidFilterCurQidEditor(self) -> None:
    if None == m_pTableMng:
        AfxMessageBox( _T("The quest text table is not loaded") )
        return

    pQTbl = m_pTableMng.GetQuestTextDataTable()

    if None == pQTbl:
        AfxMessageBox( _T("The quest text table is not loaded") )
        return

    strText: "CString" = None
    m_ctrQIDFilter.GetWindowText( strText )

    if not IsNumeric( strText ):
        AfxMessageBox( _T("Only numbers can be entered") )
        return

    uiQID = atoi( strText.GetBuffer() )

    uiBegin = uiQID * 100
    uiEnd = uiBegin + 99

    list vecQTextDataList
    pQTbl.FindDataRange( uiBegin, uiEnd, vecQTextDataList )

    m_ctrQIDFilterList.ClearAll()

    list.iterator it = vecQTextDataList.begin()
    while True:  # was: for(; it != vecQTextDataList.end(); ++it)  TODO(snake): figure out what this loop does
        pData = *it

        nBufferSize = pData.wstrText.size() * 3
        pMBBuffer = char[nBufferSize]
        memset( pMBBuffer, 0, len(char) * (nBufferSize) )

        WideCharToMultiByte( GetACP(), 0, pData.wstrText.c_str(), pData.wstrText.size(), pMBBuffer, nBufferSize, None, None )

        m_ctrQIDFilterList.AddEntity( pData.tblidx, pMBBuffer)

        del pMBBuffer

def OnEnChangeQuestTextQidFinderFindQidEditor(self) -> None:
    if None == m_pTableMng:
        AfxMessageBox( _T("The quest text table is not loaded") )
        return

    pQTbl = m_pTableMng.GetQuestTextDataTable()

    if None == pQTbl:
        AfxMessageBox( _T("The quest text table is not loaded") )
        return

    strText: "CString" = None
    m_ctrQIDFinder.GetWindowText( strText )

    if not IsNumeric( strText ):
        AfxMessageBox( _T("Only numbers can be entered") )
        return

    uiQTextTblIdx = atoi( strText.GetBuffer() )

    pData = pQTbl.FindData( uiQTextTblIdx )

    m_ctrQIDFinderList.ClearAll()

    if pData:
        nBufferSize = pData.wstrText.size() * 3
        pMBBuffer = char[nBufferSize]
        memset( pMBBuffer, 0, len(char) * (nBufferSize) )

        WideCharToMultiByte( GetACP(), 0, pData.wstrText.c_str(), pData.wstrText.size(), pMBBuffer, nBufferSize, None, None )

        m_ctrQIDFinderList.AddEntity( pData.tblidx, pMBBuffer)

        del pMBBuffer

def SetCurSelQuestID(self, strTriggerID) -> None:
    if None == m_pTableMng:
        return

    if not IsNumeric( strTriggerID ):
        return

    m_ctrQIDFilter.SetWindowText( strTriggerID )

    UpdateData( False )

def CreateQuestTextTable(self) -> "bool":
    flagManager: "CNtlBitFlagManager" = None
    if False == flagManager.Create(CTableContainer.TABLE_COUNT):
        return False

    fileNameList: "CTableFileNameList" = None
    if False == fileNameList.Create():
        return False

    flagManager.Set(CTableContainer.TABLE_QUEST_TEXT_DATA)

    fileNameList.SetFileName(CTableContainer.TABLE_QUEST_TEXT_DATA, "Table_Quest_Text_Data")

    m_pTableMng = CTableContainer

    eLoadMethod = CTable.LOADING_METHOD_BINARY

    if not m_pTableMng.Create( flagManager, m_strPath.GetBuffer(), fileNameList, eLoadMethod, GetACP(), None ):
        del m_pTableMng
        m_pTableMng = None

        strMsg: "CString" = None
        strMsg.Format( _T("Can not load the quest text table. [%s]"), m_strPath )
        AfxMessageBox( strMsg )

        return False

    return True

def DeleteQuestTextTable(self) -> None:
    if m_pTableMng:
        m_pTableMng.Destroy()
        m_pTableMng = None

def IsNumeric(self, strVal) -> "bool":
    nSize = strVal.GetLength()

    for i in range(0, nSize):
        if not .isdigit( strVal[i] ):
            return False

    return True
