# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/MPPConfigSetting.py

Python module, lovingly hand-ported from `DboClient/Tool/MrPoPo/MPPConfigSetting.cpp` (222 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MPPConfigSetting.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from MrPoPo import *  # noqa: F403 (it is fine)
from MPPConfigSetting import *  # noqa: F403 (it is fine)
from MPPDef import *  # noqa: F403 (it is fine)
from MPPLogView import *  # noqa: F403 (it is fine)

IDC_PROPERTY_GRID = 0x6100
CONFIG_MARGIN = 6

# CMPPConfigSetting

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CFormView(CMPPConfigSetting::IDD)
        def m_pFileLoad(arg0) -> ",":
            def m_pOpIp(arg0) -> ",":
                def m_pOpPort(arg0) -> ",":
                    def m_pBugTrapIp(arg0) -> ",":
                        def m_pBugTrapPort(arg0) -> ",":
                            def m_pBugTrapFolder(arg0) -> ",":
                                def m_pLocalize(arg0) -> ",":
                                    # the values of the ConfigOptions.xml the client ships with
                                    m_configData.strAddr = L"127.0.0.1"
                                    m_configData.dwPort = 20200
                                    m_configData.strBugTrapServerIP = L"127.0.0.1"
                                    m_configData.dwBugTrapServerPort = 9999
                                    m_configData.strLocalize = L"english"

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_BTN_SAVEXML, m_btnSaveXML)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_REGISTERED_MESSAGE(arg0, OnPropertyChanged):
        def ON_BN_CLICKED(arg0, OnBnClickedBtnSavexml):
            def ON_WM_SIZE():
                def END_MESSAGE_MAP():


                    # CMPPConfigSetting 진단입니다.

                    # #ifdef _DEBUG  (preprocessor? i barely know her)
                    def AssertValid(self) -> None:
                        CFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CMPPConfigSetting 메시지 처리기입니다.

def OnInitialUpdate(self) -> None:
    CFormView.OnInitialUpdate()

    # the grid follows the view size, no scroll bars
    SetScrollSizes(MM_TEXT, CSize(1, 1))

    if not m_property.Create(WS_CHILD | WS_VISIBLE | WS_TABSTOP | WS_BORDER, CRect(0, 0, 0, 0), self, IDC_PROPERTY_GRID):
        return

    m_property.EnableHeaderCtrl(False)
    m_property.EnableDescriptionArea(False)
    m_property.SetVSDotNetLook(True)

    pCatConfig = CMFCPropertyGridProperty(L"DBO Config Options")

    m_pFileLoad = CMFCPropertyGridFileProperty(L"Load Config File", True, L"", L"xml", OFN_FILEMUSTEXIST | OFN_HIDEREADONLY, FILTER_CONFIG, None, ID_FILE_LOAD)
    pCatConfig.AddSubItem(m_pFileLoad)

    m_pOpIp = AddTextItem(pCatConfig, L"Server IP", ID_OP_IP)
    m_pOpPort = AddTextItem(pCatConfig, L"Server Port", ID_OP_PORT)
    m_pBugTrapIp = AddTextItem(pCatConfig, L"BugTrap Server IP", ID_BUGTRAP_IP)
    m_pBugTrapPort = AddTextItem(pCatConfig, L"BugTrap Server Port", ID_BUGTRAP_PORT)
    m_pBugTrapFolder = AddTextItem(pCatConfig, L"BugTrap Folder", ID_BUGTRAP_FOLDER)
    m_pLocalize = AddTextItem(pCatConfig, L"Localize Folder", ID_LOCALIZE)

    m_property.AddProperty(pCatConfig)
    pCatConfig.Expand()

    UpdateConfigData()
    LayoutControls()

def AddTextItem(self, pGroup, szName, eID) -> "CMFCPropertyGridProperty":
    pItem = CMFCPropertyGridProperty(szName, L"", None, eID)
    pGroup.AddSubItem(pItem)
    return pItem

def LayoutControls(self) -> None:
    if m_property.GetSafeHwnd() == None or m_btnSaveXML.GetSafeHwnd() == None:
        return

    rcClient: "CRect" = None
    GetClientRect(rcClient)

    rcButton: "CRect" = None
    m_btnSaveXML.GetWindowRect(rcButton)

    # the save button under the grid, the grid takes the rest
    nButtonY = rcClient.bottom - CONFIG_MARGIN - rcButton.Height()
    m_btnSaveXML.SetWindowPos(None, CONFIG_MARGIN, nButtonY, 0, 0, SWP_NOSIZE | SWP_NOZORDER)

    m_property.MoveWindow(0, 0, rcClient.Width(), max(nButtonY - CONFIG_MARGIN, 0))

def OnSize(self, nType, cx, cy) -> None:
    CFormView.OnSize(nType, cx, cy)

    LayoutControls()

def OnPropertyChanged(self, wParam, lParam) -> "LRESULT":
    USES_CONVERSION

    pItem = lParam
    if pItem == None:
        return 0

    strValue = pItem.GetValue().vt == VT_BSTR ? CString(pItem.GetValue().bstrVal) : CString()

    match pItem.GetData():
        case ID_FILE_LOAD:
            if CNtlScriptEncrypter.LoadConfigOption(m_configData, W2A(strValue)):
                UpdateConfigData()

                strLog: "CString" = None
                strLog = L"Success Config File Loading - "
                strLog += strValue
                AddLogView(strLog)
        else:
            MessageBox(L"Config File Load Fail!", None, MB_ICONERROR)
        break
        case ID_OP_IP:
            m_configData.strAddr = strValue
        break
        case ID_OP_PORT:
            m_configData.dwPort = _wtoi(strValue)
        break
        case ID_BUGTRAP_IP:
            m_configData.strBugTrapServerIP = strValue
        break
        case ID_BUGTRAP_PORT:
            m_configData.dwBugTrapServerPort = _wtoi(strValue)
        break
        case ID_BUGTRAP_FOLDER:
            m_configData.strBugTrapFolder = strValue
        break
        case ID_LOCALIZE:
            m_configData.strLocalize = strValue
        break

    return 0

def UpdateConfigData(self) -> None:
    buf = [0,]

    m_pOpIp.SetValue(m_configData.strAddr)
    swprintf_s(buf, L"%u", m_configData.dwPort)
    m_pOpPort.SetValue(buf)

    m_pBugTrapIp.SetValue(m_configData.strBugTrapServerIP)
    swprintf_s(buf, L"%u", m_configData.dwBugTrapServerPort)
    m_pBugTrapPort.SetValue(buf)
    m_pBugTrapFolder.SetValue(m_configData.strBugTrapFolder)

    m_pLocalize.SetValue(m_configData.strLocalize)

def OnBnClickedBtnSavexml(self) -> None:
    USES_CONVERSION

    CFileDialog dlg(False, L"xml", L"ConfigOptions.xml", OFN_HIDEREADONLY | OFN_OVERWRITEPROMPT, FILTER_CONFIG, self)
    if dlg.DoModal() != IDOK:
        return

    if CNtlScriptEncrypter.SaveConfigOption(m_configData, W2A(dlg.GetPathName())):
        strLog: "CString" = None
        strLog = L"Success Config File Save - "
        strLog += dlg.GetPathName()
        AddLogView(strLog)
    else:
        MessageBox(L"Config File Save Fail!", None, MB_ICONERROR)
