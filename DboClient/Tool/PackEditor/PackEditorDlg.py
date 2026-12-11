# -*- coding: utf-8 -*-
"""
DboClient/Tool/PackEditor/PackEditorDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/PackEditor/PackEditorDlg.cpp` (469 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PackEditorDlg.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from PackEditor import *  # noqa: F403 (it is fine)
from PackEditorDlg import *  # noqa: F403 (it is fine)

from precomp_ntlcore import *  # noqa: F403 (it is fine)
from NtlPLResourcePack import *  # noqa: F403 (it is fine)
from PackEditorDef import *  # noqa: F403 (it is fine)
from UnPackSelectDlg import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif

# CAboutDlg dialog used for App About

class CAboutDlg(CDialog):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Dialog Data
    class AnonymousEnum7798(IntEnum):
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


        # CPackEditorDlg dialog

        BYTE CPackEditorDlg.m_byPackUserLevel = PACK_USER_MASTER_ALL
BOOL CPackEditorDlg.m_bUnPack = False
BYTE CPackEditorDlg.m_byPackType = 0
DWORD CPackEditorDlg.m_dwPackTime = 0
INT CPackEditorDlg.m_nResult = 0

BOOL CPackEditorDlg.m_bThreadExport = False



def __init__(self, pParent=None*/):
    super().__init__()  # was a C++ initializer list: CDialog(CPackEditorDlg::IDD, pParent)
    m_hIcon = AfxGetApp().LoadIcon(IDR_MAINFRAME)

    m_hThread = None
    m_uiThreaID = 0
    m_nResult = 0

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_PROGRESS_PACK, m_ctrlPackPersent)
    DDX_Control(pDX, IDC_STATIC_PACK_NOTIFY, m_ctrlPackNotify)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SYSCOMMAND():
        def ON_WM_PAINT():
            def ON_WM_QUERYDRAGICON():
                #}}AFX_MSG_MAP
                def ON_BN_CLICKED(arg0, OnBnClickedBtnTextureExport):
                    def ON_WM_TIMER():
                        def ON_BN_CLICKED(arg0, OnBnClickedCancel):
                            def ON_WM_DESTROY():
                                def ON_BN_CLICKED(arg0, OnBnClickedBtnObjectExport):
                                    def ON_BN_CLICKED(arg0, OnBnClickedBtnTerrainExport):
                                        def ON_BN_CLICKED(arg0, OnBnClickedBtnGuiExport):
                                            def ON_BN_CLICKED(arg0, OnBnClickedBtnFlashExport):
                                                def ON_BN_CLICKED(arg0, OnBnClickedBtnSoundExport):
                                                    def ON_BN_CLICKED(arg0, OnBnClickedBtnLanguageExport):
                                                        def ON_BN_CLICKED(arg0, OnBnClickedBtnScriptExport):
                                                            def ON_BN_CLICKED(arg0, OnBnClickedBtnTableExport):
                                                                def ON_BN_CLICKED(arg0, OnBnClickedBtnPropertyExport):

                                                                    def ON_BN_CLICKED(arg0, OnBnClickedBtnUnpack):
                                                                        def END_MESSAGE_MAP():


                                                                            # CPackEditorDlg message handlers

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

                                                                                SetWindowText(PE_VER)

                                                                                m_dlgNotify.Create(IDD_NOTIFY_DIALOG)
                                                                                m_dlgNotify.ShowWindow(SW_HIDE)

                                                                                m_ctrlPackPersent.SetRange(0, 100)
                                                                                m_ctrlPackPersent.SetPos(100)
                                                                                m_ctrlPackPersent.EnableWindow(False)

                                                                                SetDlgItemText(IDC_STATIC_PACK_NOTIFY, "Build not start !!!")
                                                                                m_ctrlPackNotify.EnableWindow(False)

                                                                                GetNtlResourcePackManager().LinkMakePackNotify(self, CPackEditorDlg.MakePackNotify)


                                                                                GetDlgItem(IDC_BTN_TEXTURE_EXPORT).EnableWindow(True)
                                                                                GetDlgItem(IDC_BTN_OBJECT_EXPORT).EnableWindow(True)
                                                                                GetDlgItem(IDC_BTN_TERRAIN_EXPORT).EnableWindow(True)
                                                                                GetDlgItem(IDC_BTN_GUI_EXPORT).EnableWindow(True)
                                                                                GetDlgItem(IDC_BTN_FLASH_EXPORT).EnableWindow(True)
                                                                                GetDlgItem(IDC_BTN_SOUND_EXPORT).EnableWindow(True)
                                                                                GetDlgItem(IDC_BTN_LANGUAGE_EXPORT).EnableWindow(True)
                                                                                GetDlgItem(IDC_BTN_SCRIPT_EXPORT).EnableWindow(True)
                                                                                GetDlgItem(IDC_BTN_TABLE_EXPORT).EnableWindow(True)
                                                                                GetDlgItem(IDC_BTN_PROPERTY_EXPORT).EnableWindow(True)

                                                                                GetDlgItem(IDC_BTN_UNPACK).EnableWindow(True)

                                                                                return True  # return TRUE  unless you set the focus to a control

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


def CreateThread(self) -> None:
    if m_hThread:
        return

    # starts the pack thread
    m_hThread = _beginthreadex( None, 0, PackExport, self, 0, m_uiThreaID )

    m_bThreadExport = True

def DeleteThread(self) -> None:
    if m_hThread:
        WaitForSingleObject( m_hThread, INFINITE )

        # waits for the pack thread, then closes its handle
        CloseHandle( m_hThread )

        m_hThread = 0
        m_uiThreaID = 0

def PackExport(self, pParam) -> "int":
    if m_bUnPack:
        GetNtlResourcePackManager().LoadPackHeader()

        # #pragma omp parallel for
        for i in range(0, MAX_NTL_PACK_TYPE):
            if CUnPackSelectDlg.m_LoadPackType[i] == True:
                m_nResult = GetNtlResourcePackManager().UnPack(i)
    else:
        m_nResult = GetNtlResourcePackManager().SavePack(m_byPackType)

    m_bThreadExport = False

    return 0

def MakePackNotify(self, uiNotifyString, uiPersent) -> "int":
    USES_CONVERSION

    dwTime = GetTickCount() - m_dwPackTime
    fTime = dwTime/1000.0

    str: "CString" = None
    str.Format("%f",fTime)

    SetDlgItemText(IDC_STATIC_PACK_TIME, str)

    pNotifyString = char(uiNotifyString)
    SetDlgItemText(IDC_STATIC_PACK_NOTIFY, (pNotifyString))

    m_ctrlPackPersent.SetPos(uiPersent)

    return 1

def EnableAll(self) -> None:
    GetDlgItem(IDC_BTN_TEXTURE_EXPORT).EnableWindow(True)
    GetDlgItem(IDC_BTN_OBJECT_EXPORT).EnableWindow(True)
    GetDlgItem(IDC_BTN_TERRAIN_EXPORT).EnableWindow(True)
    GetDlgItem(IDC_BTN_GUI_EXPORT).EnableWindow(True)
    GetDlgItem(IDC_BTN_FLASH_EXPORT).EnableWindow(True)
    GetDlgItem(IDC_BTN_SOUND_EXPORT).EnableWindow(True)
    GetDlgItem(IDC_BTN_LANGUAGE_EXPORT).EnableWindow(True)
    GetDlgItem(IDC_BTN_SCRIPT_EXPORT).EnableWindow(True)
    GetDlgItem(IDC_BTN_TABLE_EXPORT).EnableWindow(True)
    GetDlgItem(IDC_BTN_PROPERTY_EXPORT).EnableWindow(True)

    GetDlgItem(IDCANCEL).EnableWindow(True)
    GetDlgItem(IDC_BTN_UNPACK).EnableWindow(True)


    m_ctrlPackPersent.SetPos(100)
    m_ctrlPackPersent.EnableWindow(False)
    m_ctrlPackNotify.EnableWindow(False)

def DisableAll(self) -> None:
    GetDlgItem(IDC_BTN_TEXTURE_EXPORT).EnableWindow(False)
    GetDlgItem(IDC_BTN_OBJECT_EXPORT).EnableWindow(False)
    GetDlgItem(IDC_BTN_TERRAIN_EXPORT).EnableWindow(False)
    GetDlgItem(IDC_BTN_GUI_EXPORT).EnableWindow(False)
    GetDlgItem(IDC_BTN_FLASH_EXPORT).EnableWindow(False)
    GetDlgItem(IDC_BTN_SOUND_EXPORT).EnableWindow(False)
    GetDlgItem(IDC_BTN_LANGUAGE_EXPORT).EnableWindow(False)
    GetDlgItem(IDC_BTN_SCRIPT_EXPORT).EnableWindow(False)
    GetDlgItem(IDC_BTN_TABLE_EXPORT).EnableWindow(False)
    GetDlgItem(IDC_BTN_PROPERTY_EXPORT).EnableWindow(False)

    GetDlgItem(IDCANCEL).EnableWindow(False)
    GetDlgItem(IDC_BTN_UNPACK).EnableWindow(False)

    m_ctrlPackPersent.SetPos(1)
    m_ctrlPackPersent.EnableWindow(True)
    m_ctrlPackNotify.EnableWindow(True)

def UpdateNotifyWindow(self) -> None:
    rtParent: "CRect" = None
    GetWindowRect(rtParent)

    rtNotify: "CRect" = None
    m_dlgNotify.GetWindowRect(rtNotify)

    nX = rtParent.left + (rtParent.Width() - rtNotify.Width())/2
    nY = rtParent.top + (rtParent.Height() - rtNotify.Height())/2

    m_dlgNotify.MoveWindow(nX, nY, rtNotify.Width(), rtNotify.Height())
    m_dlgNotify.ShowWindow(SW_HIDE)




def OnTimer(self, nIDEvent) -> None:
    if not m_bThreadExport:
        DeleteThread()

        KillTimer(EXPORT_TIMER_ID)

        EnableAll()

        pResult = "Pack failed."
        match m_nResult:
            case NTL_FILEPACK_SUCCESS:
                pResult = "Done."
                break
            case NTL_FILEPACK_FILENOTFOUND:
                pResult = "File not found."
                break
            case NTL_FILEPACK_FILEREADONLY:
                pResult = "A file is read-only."
                break
            case NTL_FILEPACK_CREATEFAIL:
                pResult = "A file could not be created."
                break
            case NTL_FILEPACK_NOT_USEFILE:
                pResult = "Unsupported file format."
                break

        # the status line keeps the result once the message box is closed
        SetDlgItemText(IDC_STATIC_PACK_NOTIFY, pResult)
        AfxMessageBox(pResult, m_nResult == NTL_FILEPACK_SUCCESS ? MB_ICONINFORMATION : MB_ICONWARNING)

        m_dlgNotify.ShowWindow(SW_HIDE)


    CDialog.OnTimer(nIDEvent)

def OnBnClickedCancel(self) -> None:
    OnCancel()

def OnDestroy(self) -> None:
    CDialog.OnDestroy()


    GetNtlResourcePackManager().UnLinkMakePackNotify()

    DeleteThread()

def OnBnClickedBtnUnpack(self) -> None:
    dlg: "CUnPackSelectDlg" = None
    if dlg.DoModal() == IDOK:
        m_dwPackTime = GetTickCount()
        m_bUnPack = True
        m_byPackType = NTL_PACK_TYPE_GUI

        SetTimer(EXPORT_TIMER_ID, 100, None)

        CreateThread()

        DisableAll()

        UpdateNotifyWindow()


def ExportPack(self, eType) -> None:
    m_dwPackTime = GetTickCount()
    m_bUnPack = False
    m_byPackType = eType

    SetTimer(EXPORT_TIMER_ID, 100, None)

    CreateThread()

    DisableAll()

    UpdateNotifyWindow()

def OnBnClickedBtnTextureExport(self) -> None:
    ExportPack(NTL_PACK_TYPE_TEXTURE)

def OnBnClickedBtnObjectExport(self) -> None:
    ExportPack(NTL_PACK_TYPE_OBJECT)

def OnBnClickedBtnTerrainExport(self) -> None:
    ExportPack(NTL_PACK_TYPE_TERRAIN)

def OnBnClickedBtnGuiExport(self) -> None:
    ExportPack(NTL_PACK_TYPE_GUI)

def OnBnClickedBtnFlashExport(self) -> None:
    ExportPack(NTL_PACK_TYPE_FLASH)

def OnBnClickedBtnSoundExport(self) -> None:
    ExportPack(NTL_PACK_TYPE_SOUND)

def OnBnClickedBtnLanguageExport(self) -> None:
    ExportPack(NTL_PACK_TYPE_LANGUAGE)

def OnBnClickedBtnScriptExport(self) -> None:
    ExportPack(NTL_PACK_TYPE_SCRIPT)

def OnBnClickedBtnTableExport(self) -> None:
    ExportPack(NTL_PACK_TYPE_TABLE)

def OnBnClickedBtnPropertyExport(self) -> None:
    ExportPack(NTL_PACK_TYPE_PROPERTY)
