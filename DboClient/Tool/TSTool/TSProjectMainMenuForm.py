# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSProjectMainMenuForm.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/TSProjectMainMenuForm.cpp` (334 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ProjectMainMenu.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from TSTool import *  # noqa: F403 (it is fine)
from TSDoc import *  # noqa: F403 (it is fine)
from TSTrigger import *  # noqa: F403 (it is fine)
from TSProjectMainMenuForm import *  # noqa: F403 (it is fine)
from TSGroupIDInputDlg import *  # noqa: F403 (it is fine)


# CTSProjectMainMenuForm

g_pProjMainMenuForm = None

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CFormView(CTSProjectMainMenuForm::IDD)
        g_pProjMainMenuForm = self

def __del__(self):
    g_pProjMainMenuForm = None

def DoDataExchange(self, pDX) -> None:
    CFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_PROJECT_MAIN_MENU, m_ctrMainMenu)
    DDX_Control(pDX, IDC_PROJECT_TRIGGERLIST, m_ctrTriggerList)
    DDX_Control(pDX, IDC_MAIN_MENU_TEXT, m_ctrMainMenuText)
    DDX_Control(pDX, IDC_TRIGGER_LIST_TEXT, m_ctrTriggerListText)
    DDX_Control(pDX, IDC_MAIN_GROUP_CREATE, m_ctrMainGroupBtn)
    DDX_Control(pDX, IDC_EXCEPTION_TLIMIT_GROUP_CREATE, m_ctrGExpTLimitCreateBtn)
    DDX_Control(pDX, IDC_EXCEPTION_SERVER_GROUP_CREATE, m_ctrGExpServerCreateBtn)
    DDX_Control(pDX, IDC_EXCEPTION_CLIENT_GROUP_CREATE, m_ctrGExpClientCreateBtn)
    DDX_Control(pDX, IDC_EXCEPTION_GIVEUP_GROUP_CREATE, m_ctrGExpGiveUpCreateBtn)
    DDX_Control(pDX, IDC_EXCEPTION_GROUP_DELETE, m_ctrGExpDeleteBtn)
    DDX_Control(pDX, IDC_UPDATE_TRIGGER_LIST, m_ctrUpdateTriggerList)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_BN_CLICKED(arg0, OnBnClickedExceptionTLimitGroupCreate):
            def ON_BN_CLICKED(arg0, OnBnClickedExceptionServerGroupCreate):
                def ON_BN_CLICKED(arg0, OnBnClickedExceptionClientGroupCreate):
                    def ON_BN_CLICKED(arg0, OnBnClickedExceptionGiveUpGroupCreate):
                        def ON_BN_CLICKED(arg0, OnBnClickedExceptionGroupDelete):
                            def ON_BN_CLICKED(arg0, OnBnClickedUpdateTriggerList):
                                def ON_BN_CLICKED(arg0, OnBnClickedMainGroupCreate):
                                    def END_MESSAGE_MAP():


                                        # CTSProjectMainMenuForm 진단입니다.

                                        # #ifdef _DEBUG  (preprocessor? i barely know her)
                                        def AssertValid(self) -> None:
                                            CFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CTSProjectMainMenuForm 메시지 처리기입니다.
def OnSize(self, nType, cx, cy) -> None:
    CSize size( cx, cy )
    SetScaleToFitSize( size )

    nHeight = 0
    CRect rect( 0, 0, 0, 0 )

    if m_ctrMainMenuText.GetSafeHwnd():
        nHeight = 5

        m_ctrMainMenuText.GetClientRect( rect )
        rect.SetRect( rect.left + (cx-rect.Width())/2, nHeight, rect.left + (cx-rect.Width())/2 + rect.Width(), nHeight + 20 )
        m_ctrMainMenuText.MoveWindow( rect )

        nHeight += 20

    if m_ctrMainMenu.GetSafeHwnd():
        nHeight += 5

        rect.SetRect( 0, nHeight, cx, nHeight + 150 )
        m_ctrMainMenu.MoveWindow( rect )

        nHeight += 150

    if m_ctrMainGroupBtn.GetSafeHwnd():
        nHeight += 5

        rect.SetRect( 0, nHeight, cx, nHeight + 20 )
        m_ctrMainGroupBtn.MoveWindow( rect )

        nHeight += 20

    if m_ctrGExpTLimitCreateBtn.GetSafeHwnd():
        nHeight += 5

        rect.SetRect( 0, nHeight, cx, nHeight + 20 )
        m_ctrGExpTLimitCreateBtn.MoveWindow( rect )

        nHeight += 20

    if m_ctrGExpServerCreateBtn.GetSafeHwnd():
        nHeight += 2

        rect.SetRect( 0, nHeight, cx, nHeight + 20 )
        m_ctrGExpServerCreateBtn.MoveWindow( rect )

        nHeight += 20

    if m_ctrGExpClientCreateBtn.GetSafeHwnd():
        nHeight += 2

        rect.SetRect( 0, nHeight, cx, nHeight + 20 )
        m_ctrGExpClientCreateBtn.MoveWindow( rect )

        nHeight += 20

    if m_ctrGExpGiveUpCreateBtn.GetSafeHwnd():
        nHeight += 2

        rect.SetRect( 0, nHeight, cx, nHeight + 20 )
        m_ctrGExpGiveUpCreateBtn.MoveWindow( rect )

        nHeight += 20

    if m_ctrGExpDeleteBtn.GetSafeHwnd():
        nHeight += 5

        rect.SetRect( 0, nHeight, cx, nHeight + 20 )
        m_ctrGExpDeleteBtn.MoveWindow( rect )

        nHeight += 20

    if m_ctrTriggerListText.GetSafeHwnd():
        nHeight += 5

        m_ctrTriggerListText.GetClientRect( rect )
        rect.SetRect( rect.left + (cx-rect.Width())/2, nHeight, rect.left + (cx-rect.Width())/2 + rect.Width(), nHeight + 20 )
        m_ctrTriggerListText.MoveWindow( rect )

        nHeight += 20

    if m_ctrTriggerList.GetSafeHwnd():
        nHeight += 5

        rect.SetRect( 0, nHeight, cx, cy - 25 )
        m_ctrTriggerList.MoveWindow( rect )

        nHeight = cy - 25

    if m_ctrUpdateTriggerList.GetSafeHwnd():
        nHeight += 5

        rect.SetRect( 0, nHeight, cx, cy )
        m_ctrUpdateTriggerList.MoveWindow( rect )

def OnInitialUpdate(self) -> None:
    CFormView.OnInitialUpdate()

    m_ctrTriggerList.Init()

def OnBnClickedMainGroupCreate(self) -> None:
    if not CTSDoc.GetInstance().IsProjectLoaded():
        return

    CTSDoc.GetInstance().GetProjectObject().GetTrigger().AddMainGroup()
    CTSDoc.GetInstance().SetModifiedFlag()

def OnBnClickedExceptionTLimitGroupCreate(self) -> None:
    if not CTSDoc.GetInstance().IsProjectLoaded():
        return

    clDlg: "CTSGroupIDInputDlg" = None
    clDlg.m_dwMin = NTL_TS_EXCEPT_TLIMT_GROUP_ID_BEGIN
    clDlg.m_dwMax = NTL_TS_EXCEPT_TLIMT_GROUP_ID_END
    clDlg.m_ctrGroupID = clDlg.m_dwMin

    if IDOK == clDlg.DoModal():
        tgID = clDlg.m_ctrGroupID
        if CTSDoc.GetInstance().GetProjectObject().GetTrigger().GetExceptionGroup( tgID ):
            AfxMessageBox( _T("This ID already exists") )
            return

        CTSDoc.GetInstance().GetProjectObject().GetTrigger().AddExceptionGroup( tgID )
        CTSDoc.GetInstance().SetModifiedFlag()

def OnBnClickedExceptionServerGroupCreate(self) -> None:
    if not CTSDoc.GetInstance().IsProjectLoaded():
        return

    clDlg: "CTSGroupIDInputDlg" = None
    clDlg.m_dwMin = NTL_TS_EXCEPT_SERVER_GROUP_ID_BEGIN
    clDlg.m_dwMax = NTL_TS_EXCEPT_SERVER_GROUP_ID_END
    clDlg.m_ctrGroupID = clDlg.m_dwMin

    if IDOK == clDlg.DoModal():
        tgID = clDlg.m_ctrGroupID
        if CTSDoc.GetInstance().GetProjectObject().GetTrigger().GetExceptionGroup( tgID ):
            AfxMessageBox( _T("This ID already exists") )
            return

        CTSDoc.GetInstance().GetProjectObject().GetTrigger().AddExceptionGroup( tgID )
        CTSDoc.GetInstance().SetModifiedFlag()


def OnBnClickedExceptionClientGroupCreate(self) -> None:
    if not CTSDoc.GetInstance().IsProjectLoaded():
        return

    clDlg: "CTSGroupIDInputDlg" = None
    clDlg.m_dwMin = NTL_TS_EXCEPT_CLIENT_GROUP_ID_BEGIN
    clDlg.m_dwMax = NTL_TS_EXCEPT_CLIENT_GROUP_ID_END
    clDlg.m_ctrGroupID = clDlg.m_dwMin

    if IDOK == clDlg.DoModal():
        tgID = clDlg.m_ctrGroupID
        if CTSDoc.GetInstance().GetProjectObject().GetTrigger().GetExceptionGroup( tgID ):
            AfxMessageBox( _T("This ID already exists") )
            return

        CTSDoc.GetInstance().GetProjectObject().GetTrigger().AddExceptionGroup( tgID )
        CTSDoc.GetInstance().SetModifiedFlag()

def OnBnClickedExceptionGiveUpGroupCreate(self) -> None:
    if not CTSDoc.GetInstance().IsProjectLoaded():
        return

    clDlg: "CTSGroupIDInputDlg" = None
    clDlg.m_dwMin = NTL_TS_EXCEPT_GIVEUP_ID
    clDlg.m_dwMax = NTL_TS_EXCEPT_GIVEUP_ID
    clDlg.m_ctrGroupID = clDlg.m_dwMin

    if IDOK == clDlg.DoModal():
        tgID = clDlg.m_ctrGroupID
        if CTSDoc.GetInstance().GetProjectObject().GetTrigger().GetExceptionGroup( tgID ):
            AfxMessageBox( _T("This ID already exists") )
            return

        CTSDoc.GetInstance().GetProjectObject().GetTrigger().AddExceptionGroup( tgID )
        CTSDoc.GetInstance().SetModifiedFlag()

def OnBnClickedExceptionGroupDelete(self) -> None:
    if not CTSDoc.GetInstance().IsProjectLoaded():
        return

    hItem = m_ctrMainMenu.GetSelectedItem()
    if None == hItem:
        AfxMessageBox( _T("Select the group to delete") )
        return

    tgID = m_ctrMainMenu.GetItemData( hItem )

    if 0 == tgID:
        AfxMessageBox( _T("The main group cannot be deleted") )
        return

    if IDOK == AfxMessageBox( _T("Do you really want to delete this group?"), MB_OKCANCEL ):
        CTSDoc.GetInstance().GetProjectObject().GetTrigger().DelExceptionGroup( tgID )
        CTSDoc.GetInstance().SetModifiedFlag()

def OnBnClickedUpdateTriggerList(self) -> None:
    if not CTSDoc.GetInstance().IsProjectLoaded():
        return

    CTSDoc.GetInstance().OnListReload()
