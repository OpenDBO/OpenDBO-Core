# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/TableEditor.py

Python module, lovingly hand-ported from `DboClient/Tool/TableEditor/TableEditor.cpp` (212 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# TableEditor.cpp : Defines the class behaviors for the application.
#

from pch import *  # noqa: F403 (it is fine)
from framework import *  # noqa: F403 (it is fine)
from afxwinappex import *  # noqa: F403 (it is fine)
from afxdialogex import *  # noqa: F403 (it is fine)
from TableEditor import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)

from TableEditorDoc import *  # noqa: F403 (it is fine)
from TableEditorView import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CTableEditorApp

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_COMMAND(arg0, OnAppAbout):
        def ON_COMMAND(arg0, OnFileOpen):
            def END_MESSAGE_MAP():


                # CTableEditorApp construction

                def __init__(self):
                    m_bHiColorIcons = True

                    # support Restart Manager
                    m_dwRestartManagerSupportFlags = AFX_RESTART_MANAGER_SUPPORT_ALL_ASPECTS
                    # #ifdef _MANAGED
                    # If the application is built using Common Language Runtime support (/clr):
                    #     1) This additional setting is needed for Restart Manager support to work properly.
                    #     2) In your project, you must add a reference to System.Windows.Forms in order to build.
                    System.Windows.Forms.Application.SetUnhandledExceptionMode(System.Windows.Forms.UnhandledExceptionMode.ThrowException)
                    # #endif

                    # TODO: replace application ID string below with unique ID string; recommended
                    # format for string is CompanyName.ProductName.SubProduct.VersionInformation
                    SetAppID(_T("TableEditor.AppID.NoVersion"))

                    # TODO: add construction code here,
                    # Place all significant initialization in InitInstance

# The one and only CTableEditorApp object

theApp: "CTableEditorApp" = None


# CTableEditorApp initialization

def InitInstance(self) -> "BOOL":
    # InitCommonControlsEx() is required on Windows XP if an application
    # manifest specifies use of ComCtl32.dll version 6 or later to enable
    # visual styles.  Otherwise, any window creation will fail.
    InitCtrls: "INITCOMMONCONTROLSEX" = None
    InitCtrls.dwSize = len(InitCtrls)
    # Set this to include all the common control classes you want to use
    # in your application.
    InitCtrls.dwICC = ICC_WIN95_CLASSES
    InitCommonControlsEx(InitCtrls)

    CWinAppEx.InitInstance()


    # Initialize OLE libraries
    if not AfxOleInit():
        AfxMessageBox(IDP_OLE_INIT_FAILED)
        return False

    AfxEnableControlContainer()

    EnableTaskbarInteraction(False)

    # AfxInitRichEdit2() is required to use RichEdit control
    # AfxInitRichEdit2();

    # Standard initialization
    # If you are not using these features and wish to reduce the size
    # of your final executable, you should remove from the following
    # the specific initialization routines you do not need
    # Change the registry key under which our settings are stored
    # TODO: You should modify this string to be something appropriate
    # such as the name of your company or organization
    SetRegistryKey(_T("Local AppWizard-Generated Applications"))
    LoadStdProfileSettings(4)  # Load standard INI file options (including MRU)


    InitContextMenuManager()

    InitKeyboardManager()

    InitTooltipManager()
    ttParams: "CMFCToolTipInfo" = None
    ttParams.m_bVislManagerTheme = True
    theApp.GetTooltipManager().SetTooltipParams(AFX_TOOLTIP_TYPE_ALL, RUNTIME_CLASS(CMFCToolTipCtrl), ttParams)

    # Register the application's document templates.  Document templates
    #  serve as the connection between documents, frame windows and views
    pDocTemplate: "CSingleDocTemplate" = None
    pDocTemplate = CSingleDocTemplate( IDR_MAINFRAME, RUNTIME_CLASS(CTableEditorDoc), RUNTIME_CLASS(CMainFrame), RUNTIME_CLASS(CTableEditorView))
    if not pDocTemplate:
        return False
    AddDocTemplate(pDocTemplate)


    # Parse command line for standard shell commands, DDE, file open
    cmdInfo: "CCommandLineInfo" = None
    ParseCommandLine(cmdInfo)

    # Dispatch commands specified on the command line.  Will return FALSE if
    # app was launched with /RegServer, /Register, /Unregserver or /Unregister.
    if not ProcessShellCommand(cmdInfo):
        return False

    # The one and only window has been initialized, so show and update it
    m_pMainWnd.ShowWindow(SW_SHOW)
    m_pMainWnd.UpdateWindow()
    return True

def ExitInstance(self) -> "int":
    #TODO: handle additional resources you may have added
    AfxOleTerm(False)

    return CWinAppEx.ExitInstance()

# CTableEditorApp message handlers


# CAboutDlg dialog used for App About

class CAboutDlg(CDialogEx):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Dialog Data
    # #ifdef AFX_DESIGN_TIME
    class AnonymousEnum3768(IntEnum):
        IDD = IDD_ABOUTBOX
    # #endif

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    # Implementation
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    def __init__(self, IDD_ABOUTBOX):
        pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialogEx.DoDataExchange(pDX)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():

        # App command to run the dialog
        def OnAppAbout(self) -> None:
            aboutDlg: "CAboutDlg" = None
            aboutDlg.DoModal()

# CTableEditorApp customization load/save methods

def PreLoadState(self) -> None:
    bNameValid: "BOOL" = None
    strName: "CString" = None
    bNameValid = strName.LoadString(IDS_EDIT_MENU)
    ASSERT(bNameValid)
    GetContextMenuManager().AddMenu(strName, IDR_POPUP_EDIT)
    bNameValid = strName.LoadString(IDS_EXPLORER)
    ASSERT(bNameValid)
    GetContextMenuManager().AddMenu(strName, IDR_POPUP_EXPLORER)

def LoadCustomState(self) -> None:
    pass  # TODO(snake): port the rest of this

def SaveCustomState(self) -> None:
    pass  # TODO(snake): port the rest of this

# CTableEditorApp message handlers
