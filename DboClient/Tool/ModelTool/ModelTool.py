# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/ModelTool.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool/ModelTool.cpp` (211 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ModelTool.cpp : Defines the class behaviors for the application.
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)

from ModelToolDoc import *  # noqa: F403 (it is fine)
from ModelToolView import *  # noqa: F403 (it is fine)
from LeftTreeView import *  # noqa: F403 (it is fine)
from ModelToolApplication import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CModelToolApp

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_COMMAND(arg0, OnAppAbout):
        # Standard file based document commands
        def ON_COMMAND(arg0, OnFileNew):
            def ON_COMMAND(arg0, OnFileOpen):
                def END_MESSAGE_MAP():


                    # CModelToolApp construction

                    def __init__(self):
                        pass  # TODO(snake): port the rest of this
                        # TODO: add construction code here,
                        # Place all significant initialization in InitInstance


# The one and only CModelToolApp object

theApp: "CModelToolApp" = None


# CModelToolApp initialization

def InitInstance(self) -> "BOOL":
    gdiplusStartupInput: "GdiplusStartupInput" = None
    GdiplusStartup(m_gdiplusToken, gdiplusStartupInput, None)

    # InitCommonControlsEx() is required on Windows XP if an application
    # manifest specifies use of ComCtl32.dll version 6 or later to enable
    # visual styles.  Otherwise, any window creation will fail.
    InitCtrls: "INITCOMMONCONTROLSEX" = None
    InitCtrls.dwSize = len(InitCtrls)
    # Set this to include all the common control classes you want to use
    # in your application.
    InitCtrls.dwICC = ICC_WIN95_CLASSES
    InitCommonControlsEx(InitCtrls)

    CWinApp.InitInstance()

    # Initialize OLE libraries
    if not AfxOleInit():
        AfxMessageBox(IDP_OLE_INIT_FAILED)
        return False
    AfxEnableControlContainer()
    # Standard initialization
    # If you are not using these features and wish to reduce the size
    # of your final executable, you should remove from the following
    # the specific initialization routines you do not need
    # Change the registry key under which our settings are stored
    # TODO: You should modify this string to be something appropriate
    # such as the name of your company or organization
    SetRegistryKey(_T("Local AppWizard-Generated Applications"))
    LoadStdProfileSettings(10)  # Load standard INI file options (including MRU)
    # Register the application's document templates.  Document templates
    #  serve as the connection between documents, frame windows and views
    pDocTemplate: "CSingleDocTemplate" = None
    pDocTemplate = CSingleDocTemplate( IDR_MAINFRAME, RUNTIME_CLASS(CModelToolDoc), RUNTIME_CLASS(CMainFrame), RUNTIME_CLASS(CModelToolView))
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
    m_pMainWnd.ShowWindow(SW_MAXIMIZE)
    m_pMainWnd.UpdateWindow()

    hWnd = (AfxGetMainWnd()).GetViewWindow()

    m_ModelToolApplication.Create(hWnd)

    m_hAccel = .LoadAccelerators( AfxGetResourceHandle(), MAKEINTRESOURCE(IDR_MAINFRAME))



    # call DragAcceptFiles only if there's a suffix
    #  In an SDI app, this should occur after ProcessShellCommand

    return True



# CAboutDlg dialog used for App About

class CAboutDlg(CDialog):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Dialog Data
    class AnonymousEnum7674(IntEnum):
        IDD = IDD_ABOUTBOX

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    # Implementation
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    def __init__(self, IDD):
        pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():

        # App command to run the dialog
        def OnAppAbout(self) -> None:
            aboutDlg: "CAboutDlg" = None
            aboutDlg.DoModal()


# CModelToolApp message handlers


def OnIdle(self, lCount) -> "BOOL":
    # TODO: Add your specialized code here and/or call the base class

    # 윈도우가 최소화 되어있으면 갱신하지 않는다.
    if m_pMainWnd.IsIconic():
        return False

    m_ModelToolApplication.OnIdle()

    # 매프레임 갱신을 위해서 필요하다.
    __super.OnIdle(lCount)
    return True


def ExitInstance(self) -> "int":
    # TODO: Add your specialized code here and/or call the base class

    m_ModelToolApplication.Destroy()
    GdiplusShutdown(m_gdiplusToken)
    return CWinApp.ExitInstance()

def OnFileOpen(self) -> None:
    pass  # TODO(snake): port the rest of this


def OpenDocumentFile(self, lpszFileName) -> "CDocument":
    # TODO: Add your specialized code here and/or call the base class

    #CModelToolApplication::GetInstance()->LoadClump(W2A(lpszFileName));

    return CWinApp.OpenDocumentFile(lpszFileName)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if WM_KEYFIRST <= pMsg.message and pMsg.message <= WM_KEYLAST:
        if m_hAccel and .TranslateAccelerator(pMsg.hwnd, m_hAccel, pMsg):
            return True

    return CWinApp.PreTranslateMessage(pMsg)
