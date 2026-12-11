# -*- coding: utf-8 -*-
"""
DboClient/Tool/PackEditor/PackEditor.py

Python module, lovingly hand-ported from `DboClient/Tool/PackEditor/PackEditor.cpp` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PackEditor.cpp : Defines the class behaviors for the application.
#

from stdafx import *  # noqa: F403 (it is fine)
from PackEditor import *  # noqa: F403 (it is fine)
from PackEditorDlg import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CPackEditorApp

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_COMMAND(arg0, OnHelp):
        def END_MESSAGE_MAP():


            # CPackEditorApp construction

            def __init__(self):
                pass  # TODO(snake): port the rest of this
                # TODO: add construction code here,
                # Place all significant initialization in InitInstance


# The one and only CPackEditorApp object

theApp: "CPackEditorApp" = None


# CPackEditorApp initialization

def InitInstance(self) -> "BOOL":
    AfxEnableControlContainer()

    # Standard initialization
    # If you are not using these features and wish to reduce the size
    # of your final executable, you should remove from the following
    # the specific initialization routines you do not need
    # Change the registry key under which our settings are stored
    # TODO: You should modify this string to be something appropriate
    # such as the name of your company or organization
    SetRegistryKey(_T("Local AppWizard-Generated Applications"))

    dlg: "CPackEditorDlg" = None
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
