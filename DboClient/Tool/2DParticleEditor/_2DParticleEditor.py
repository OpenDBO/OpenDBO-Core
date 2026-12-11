# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/_2DParticleEditor.py

Python module, lovingly hand-ported from `DboClient/Tool/2DParticleEditor/2DParticleEditor.cpp` (216 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# 2DParticleEditor.cpp : Defines the class behaviors for the application.
#

from stdafx import *  # noqa: F403 (it is fine)
from 2DParticleEditor import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)

from 2DParticleEditorDoc import *  # noqa: F403 (it is fine)
from 2DParticleEditorView import *  # noqa: F403 (it is fine)
from UITheme import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CMy2DParticleEditorApp

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_COMMAND(arg0, OnAppAbout):
        def ON_COMMAND(arg0, OnAttrNew):
            def ON_COMMAND(arg0, OnAttrOpen):
                def ON_COMMAND(arg0, OnAttrSave):
                    def END_MESSAGE_MAP():


                        # CMy2DParticleEditorApp construction

                        def __init__(self):
                            # the pane layout is built at every start
                            m_bSaveState = False


# The one and only CMy2DParticleEditorApp object

theApp: "CMy2DParticleEditorApp" = None


# CMy2DParticleEditorApp initialization

def InitInstance(self) -> "BOOL":
    # 디버깅용
    # _CrtSetBreakAlloc( 73443 );

    # AllocConsole();
    # freopen(_T("CONOUT$"), _T("w"), stdout );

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
    pDocTemplate = CSingleDocTemplate( IDR_MAINFRAME, RUNTIME_CLASS(CMy2DParticleEditorDoc), RUNTIME_CLASS(CMainFrame), RUNTIME_CLASS(CMy2DParticleEditorView))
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

    m_ParticleApp.Create( hWnd )

    # the controls made at the initial update of the panes take the look too
    UITheme.ApplyToAllWindows()

    return True



# CAboutDlg dialog used for App About

class CAboutDlg(CDialog):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Dialog Data
    class AnonymousEnum9857(IntEnum):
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


# CMy2DParticleEditorApp message handlers

def ExitInstance(self) -> "int":
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    m_ParticleApp.Destroy()

    return CWinAppEx.ExitInstance()


def OnIdle(self, lCount) -> "BOOL":
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.

    # 윈도우가 최소화 되어 있을 경우는 업데이트 하지 않는다.
    if m_pMainWnd.IsIconic():
        return False


    m_ParticleApp.OnIdle()

    # 매 프레임 갱신을 위한 코드 : 항상 TRUE를 리턴한다.
    __super.OnIdle(lCount)
    return True

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    m_ParticleApp.PreTranslateMessage( pMsg.hwnd, pMsg.message, pMsg.wParam, pMsg.lParam )

    return CWinAppEx.PreTranslateMessage(pMsg)

def OnAttrNew(self) -> None:
    g_Doc.NewAttr()

def OnAttrOpen(self) -> None:
    # TODO: Add command handler code here.
    szFilter = "DBO 2D Particle Script(*.2ps)|*.2ps| Full File (*.*)|*.*|"
    CFileDialog dlg( True, "2ps", "*.2ps", 0, szFilter )

    if dlg.DoModal() == IDOK:
        g_Doc.LoadAttr( dlg.GetPathName().GetBuffer() )


def OnAttrSave(self) -> None:
    # TODO: Add the command handler code here.
    szFilter = "DBO 2D Particle Script(*.2ps)|*.2ps| Full File (*.*)|*.*|"
    CFileDialog dlg( False, "2ps", "*.2ps", 0, szFilter )

    if dlg.DoModal() == IDOK:
        gui.GetParticleDoc().Save( dlg.GetPathName().GetBuffer() )
