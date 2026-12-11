# -*- coding: utf-8 -*-
"""
DboClient/Tool/SimplePatcher/SimplePatcher.py

Python module, lovingly hand-ported from `DboClient/Tool/SimplePatcher/SimplePatcher.cpp` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SimplePatcher.cpp : Defines the class behaviors for the application.
#

from stdafx import *  # noqa: F403 (it is fine)
from SimplePatcher import *  # noqa: F403 (it is fine)
from SimplePatcherDlg import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CSimplePatcherApp

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_COMMAND(arg0, OnHelp):
        def END_MESSAGE_MAP():


            # CSimplePatcherApp construction

            def __init__(self):
                pass  # TODO(snake): port the rest of this
                # TODO: add construction code here,
                # Place all significant initialization in InitInstance


# The one and only CSimplePatcherApp object

theApp: "CSimplePatcherApp" = None


# CSimplePatcherApp initialization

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

    AfxEnableControlContainer()

    # Standard initialization
    # If you are not using these features and wish to reduce the size
    # of your final executable, you should remove from the following
    # the specific initialization routines you do not need
    # Change the registry key under which our settings are stored
    # TODO: You should modify this string to be something appropriate
    # such as the name of your company or organization
    SetRegistryKey(_T("Local AppWizard-Generated Applications"))

    dlg: "CSimplePatcherDlg" = None
    m_pMainWnd = dlg
    nResponse = dlg.DoModal()
    if nResponse == IDOK:
        pass  # TODO(snake): port the rest of this
        # TODO: Place code here to handle when the dialog is
        #  dismissed with OK
    elif nResponse == IDCANCEL:
        pass  # TODO(snake): port the rest of this
        # TODO: Place code here to handle when the dialog is
        #  dismissed with Cancel

    # Since the dialog has been closed, return FALSE so that we exit the
    #  application, rather than start the application's message pump.
    return False
