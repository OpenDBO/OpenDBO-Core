# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/MrPoPo.py

Python module, lovingly hand-ported from `DboClient/Tool/MrPoPo/MrPoPo.cpp` (152 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MrPoPo.cpp : Defines the class behaviors for the application.
#

from stdafx import *  # noqa: F403 (it is fine)
from MrPoPo import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)

from MrPoPoDoc import *  # noqa: F403 (it is fine)
from MrPoPoView import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CMrPoPoApp

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_COMMAND(arg0, OnAppAbout):
        # Standard file based document commands
        def ON_COMMAND(arg0, OnFileNew):
            def ON_COMMAND(arg0, OnFileOpen):
                def END_MESSAGE_MAP():


                    # CMrPoPoApp construction

                    def __init__(self):
                        pass  # TODO(snake): port the rest of this
                        # TODO: add construction code here,
                        # Place all significant initialization in InitInstance


# The one and only CMrPoPoApp object

theApp: "CMrPoPoApp" = None


# CMrPoPoApp initialization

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

    CWinApp.InitInstance()

    if not AfxSocketInit():
        AfxMessageBox(IDP_SOCKETS_INIT_FAILED)
        return False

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
    LoadStdProfileSettings(4)  # Load standard INI file options (including MRU)
    # Register the application's document templates.  Document templates
    #  serve as the connection between documents, frame windows and views
    pDocTemplate: "CSingleDocTemplate" = None
    pDocTemplate = CSingleDocTemplate( IDR_MAINFRAME, RUNTIME_CLASS(CMrPoPoDoc), RUNTIME_CLASS(CMainFrame), RUNTIME_CLASS(CMrPoPoView))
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
    # call DragAcceptFiles only if there's a suffix
    #  In an SDI app, this should occur after ProcessShellCommand
    return True



# CAboutDlg dialog used for App About

class CAboutDlg(CDialog):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Dialog Data
    class AnonymousEnum4278(IntEnum):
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


# CMrPoPoApp message handlers
