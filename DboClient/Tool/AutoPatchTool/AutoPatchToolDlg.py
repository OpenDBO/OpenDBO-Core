# -*- coding: utf-8 -*-
"""
DboClient/Tool/AutoPatchTool/AutoPatchToolDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/AutoPatchTool/AutoPatchToolDlg.cpp` (298 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# AutoPatchToolDlg.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from AutoPatchTool import *  # noqa: F403 (it is fine)
from AutoPatchToolDlg import *  # noqa: F403 (it is fine)
from PatchConfigManager import *  # noqa: F403 (it is fine)
from AutoPatchLog import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif

def OutLog(pLog) -> None:
    log: "CAutoPacthLog" = None
    log.Out("AutoPatchLog.txt", pLog)

# CAboutDlg dialog used for App About

class CAboutDlg(CDialog):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Dialog Data
    class AnonymousEnum4784(IntEnum):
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


        # CAutoPatchToolDlg dialog




        def __init__(self, pParent=None*/):
            super().__init__()  # was a C++ initializer list: CDialog(CAutoPatchToolDlg::IDD, pParent)
            m_hIcon = AfxGetApp().LoadIcon(IDR_MAINFRAME)

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SYSCOMMAND():
        def ON_WM_PAINT():
            def ON_WM_QUERYDRAGICON():
                #}}AFX_MSG_MAP
                def END_MESSAGE_MAP():


                    # CAutoPatchToolDlg message handlers

                    def OnInitDialog(self) -> "BOOL":
                        CDialog.OnInitDialog()

                        # Add "About..." menu item to system menu.

                        # IDM_ABOUTBOX must be in the system command range.
                        ASSERT((IDM_ABOUTBOX & 0xFFF0) == IDM_ABOUTBOX)
                        ASSERT(IDM_ABOUTBOX < 0xF000)

                        pSysMenu = GetSystemMenu(False)
                        if pSysMenu != None:
                            strAboutMenu: "CString" = None
                            strAboutMenu.LoadString(IDS_ABOUTBOX)
                            if not strAboutMenu.IsEmpty():
                                pSysMenu.AppendMenu(MF_SEPARATOR)
                                pSysMenu.AppendMenu(MF_STRING, IDM_ABOUTBOX, strAboutMenu)

                        # Set the icon for this dialog.  The framework does this automatically
                        #  when the application's main window is not a dialog
                        SetIcon(m_hIcon, True)  # Set big icon
                        SetIcon(m_hIcon, False)  # Set small icon

                        #----------------------------------------------------------------------------
                        # Mutex Check

                        hMutex = .CreateMutex(None, False, "AutoPatchBuilder")
                        if None == hMutex:
                            PostQuitMessage(0)
                            return True

                        if GetLastError() == ERROR_ALREADY_EXISTS:
                            PostQuitMessage(0)
                            return True

                        #----------------------------------------------------------------------------
                        # command line 분석.
                        # /fast - 파일 백업과 evtMaker 빌드를 제외한다.

                        str = GetCommandLine()
                        curPos = 0
                        bClient = False
                        bServer = False
                        bFastMode = False

                        while curPos != -1:
                            cmd = str.Tokenize(" ", curPos)
                            if cmd == "client":
                                bClient = True
                            elif cmd == "server":
                                bServer = True
                            elif cmd == "/fast":
                                bFastMode = True

                        if bClient:
                            if not GetPatchConfigManager().LoadVersion("PatchVerList.XML"):
                                OutLog("Load PatchVerList.XML Fail!")

                                exit(1)
                                return True

                            if not GetPatchConfigManager().LoadConfig("Auto Patch Config.xml"):
                                OutLog("Load Patch Config File Fail!")
                                exit(1)
                                return True

                            if not GetPatchConfigManager().CopySource(False):
                                OutLog("Copy Source Fail!")
                                exit(1)
                                return True


                            if not GetPatchConfigManager().TSEvtMakerBuild():
                                OutLog("TSEvtMakerBuild Fail!")
                                exit(1)
                                return True

                            if not GetPatchConfigManager().SaveVersion("PatchVerList.XML"):
                                OutLog("SaveVersion Fail!")
                                exit(1)
                                return True


                            if not GetPatchConfigManager().SaveFTPUploadScript("FtpPatchUScript.txt"):
                                OutLog("SaveFTPUploadScript Fail!")
                                exit(1)
                                return True

                            if not GetPatchConfigManager().SavePatchCommandScript("DBOPatch.cmd"):
                                OutLog("SavePatchCommandScript(DBOPatch.cmd) Fail!")
                                exit(1)
                                return True

                            if not GetPatchConfigManager().RtPatchBuild():
                                OutLog("RtPatchBuild Fail!")
                                exit(1)
                                return True

                            if not GetPatchConfigManager().EndPatchBuild(bFastMode):
                                OutLog("EndPatchBuild Fail!")
                                exit(1)
                                return True

                            PostQuitMessage(0)
                        elif bServer:
                            if not GetPatchConfigManager().LoadServerConfig("Auto Patch Server Config.xml"):
                                exit(1)
                                return True

                            if not GetPatchConfigManager().MakeServerBuildFolder():
                                exit(1)
                                return True

                            if not GetPatchConfigManager().CopyServerSource(False):
                                exit(1)
                                return True

                            if not GetPatchConfigManager().CopyServerSource(True):
                                exit(1)
                                return True

                            PostQuitMessage(0)

                        return True

def OnSysCommand(self, nID, lParam) -> None:
    if (nID & 0xFFF0) == IDM_ABOUTBOX:
        dlgAbout: "CAboutDlg" = None
        dlgAbout.DoModal()
    else:
        CDialog.OnSysCommand(nID, lParam)

# If you add a minimize button to your dialog, you will need the code below
#  to draw the icon.  For MFC applications using the document/view model,
#  this is automatically done for you by the framework.

def OnPaint(self) -> None:
    if IsIconic():
        CPaintDC dc(self)  # device context for painting

        SendMessage(WM_ICONERASEBKGND, WPARAM(dc.GetSafeHdc()), 0)

        # Center icon in client rectangle
        cxIcon = GetSystemMetrics(SM_CXICON)
        cyIcon = GetSystemMetrics(SM_CYICON)
        rect: "CRect" = None
        GetClientRect(rect)
        x = (rect.Width() - cxIcon + 1) / 2
        y = (rect.Height() - cyIcon + 1) / 2

        # Draw the icon
        dc.DrawIcon(x, y, m_hIcon)
    else:
        CDialog.OnPaint()

# The system calls this function to obtain the cursor to display while the user drags
#  the minimized window.
def OnQueryDragIcon(self) -> "HCURSOR":
    return HCURSOR(m_hIcon)
