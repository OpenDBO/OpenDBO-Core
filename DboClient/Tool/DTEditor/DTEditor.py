# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DTEditor.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/DTEditor.cpp` (192 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# DTEditor.cpp : Defines the class behaviors for the application.
#

from stdafx import *  # noqa: F403 (it is fine)
from DTEditor import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)

from DTEditorDoc import *  # noqa: F403 (it is fine)
from DTEditorView import *  # noqa: F403 (it is fine)
from UITheme import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CDTEditorApp

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_COMMAND(arg0, OnAppAbout):
        # Standard file based document commands
        def ON_COMMAND(arg0, OnFileNew):
            def ON_COMMAND(arg0, OnFileOpen):
                # Standard print setup command
                def ON_COMMAND(arg0, OnFilePrintSetup):
                    def END_MESSAGE_MAP():


                        # CDTEditorApp construction

                        def __init__(self):
                            # the pane layout is built at every start
                            m_bSaveState = False


# The one and only CDTEditorApp object

theApp: "CDTEditorApp" = None


# CDTEditorApp initialization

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
    # Standard initialization
    # If you are not using these features and wish to reduce the size
    # of your final executable, you should remove from the following
    # the specific initialization routines you do not need
    # Change the registry key under which our settings are stored
    # TODO: You should modify this string to be something appropriate
    # such as the name of your company or organization
    SetRegistryKey(_T("OpenDBO"))
    LoadStdProfileSettings(4)  # Load standard INI file options (including MRU)
    # Register the application's document templates.  Document templates
    #  serve as the connection between documents, frame windows and views
    pDocTemplate: "CSingleDocTemplate" = None
    pDocTemplate = CSingleDocTemplate( IDR_MAINFRAME, RUNTIME_CLASS(CDTEditorDoc), RUNTIME_CLASS(CMainFrame), RUNTIME_CLASS(CDTEditorView))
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
    m_pMainWnd.ShowWindow(SW_SHOWMAXIMIZED)
    m_pMainWnd.UpdateWindow()
    # call DragAcceptFiles only if there's a suffix
    #  In an SDI app, this should occur after ProcessShellCommand

    hWnd = (AfxGetMainWnd()).GetActiveView().GetSafeHwnd()
    m_DirectApp.Create(hWnd)

    # the panes made with the frame take what the application just loaded
    pMainFrame = AfxGetMainWnd()
    if pMainFrame:
        pMainFrame.OnApplicationCreated()

    # the controls made at the initial update of the panes take the look too
    UITheme.ApplyToAllWindows()

    return True



# CAboutDlg dialog used for App About

class CAboutDlg(CDialog):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Dialog Data
    class AnonymousEnum3972(IntEnum):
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


# CDTEditorApp message handlers


def OnIdle(self, lCount) -> "BOOL":
    # 윈도우가 최소화 되어있으면 갱신하지 않는다.
    if m_pMainWnd.IsIconic():
        return False

    m_DirectApp.OnIdle()

    # 매프레임 갱신을 위해서 필요하다.
    __super.OnIdle(lCount)
    return True

def PreTranslateMessage(self, pMsg) -> "BOOL":
    m_DirectApp.PreTranslateMessage(pMsg.hwnd, pMsg.message, pMsg.wParam, pMsg.lParam)

    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.

    return CWinAppEx.PreTranslateMessage(pMsg)

def ExitInstance(self) -> "int":
    m_DirectApp.Destroy()

    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.

    return CWinAppEx.ExitInstance()
