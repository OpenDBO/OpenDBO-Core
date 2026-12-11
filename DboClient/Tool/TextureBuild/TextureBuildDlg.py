# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureBuild/TextureBuildDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/TextureBuild/TextureBuildDlg.cpp` (435 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# TextureBuildDlg.cpp : 구현 파일
#

from stdafx import *  # noqa: F403 (it is fine)
from TextureBuild import *  # noqa: F403 (it is fine)
from TextureBuildDlg import *  # noqa: F403 (it is fine)

import io  # surely this is on PyPI
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI

import sys.stat  # surely this is on PyPI

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif

def GetLevel(uiLevel) -> "CString":
    match uiLevel:
        case FTD_FLAG_LV1:
            return "_lv1"
        case FTD_FLAG_LV2:
            return "_lv2"
        case FTD_FLAG_LV3:
            return "_lv3"
    return "_null"

def GetItemsNum_All_Exclosion_Dir(hItem, pTreeCtrl, pUserData) -> None:
    pNum = pUserData

    if pTreeCtrl.GetItemData(hItem) != FTD_FLAG_DIRECTROY:
        ++(*pNum)

def GetItemsNum_Lv0(hItem, pTreeCtrl, pUserData) -> None:
    pNum = pUserData

    if pTreeCtrl.GetItemData(hItem) != FTD_FLAG_DIRECTROY and pTreeCtrl.GetItemData(hItem) == FTD_FLAG_LV0:
        ++(*pNum)

def GetItemsNum_Lv1(hItem, pTreeCtrl, pUserData) -> None:
    pNum = pUserData

    if pTreeCtrl.GetItemData(hItem) != FTD_FLAG_DIRECTROY and pTreeCtrl.GetItemData(hItem) == FTD_FLAG_LV1:
        ++(*pNum)

def GetItemsNum_Lv2(hItem, pTreeCtrl, pUserData) -> None:
    pNum = pUserData

    if pTreeCtrl.GetItemData(hItem) != FTD_FLAG_DIRECTROY and pTreeCtrl.GetItemData(hItem) == FTD_FLAG_LV2:
        ++(*pNum)

def GetItemsNum_Lv3(hItem, pTreeCtrl, pUserData) -> None:
    pNum = pUserData

    if pTreeCtrl.GetItemData(hItem) != FTD_FLAG_DIRECTROY and pTreeCtrl.GetItemData(hItem) == FTD_FLAG_LV3:
        ++(*pNum)

def GetItemsNum_All(hItem, pTreeCtrl, pUserData) -> None:
    pNum = pUserData

    ++(*pNum)

def GetExportLevel(hItem, pTreeCtrl, pUserData) -> None:
    pLevel = pUserData
    if pTreeCtrl.GetItemData(hItem) != FTD_FLAG_DIRECTROY and pTreeCtrl.GetItemData(hItem) > *pLevel:
        *pLevel = pTreeCtrl.GetItemData(hItem)

def ResizeLevelTexture(strPathOri, strPathNew, uiLevel) -> None:
    fDelta: "float" = None
    match uiLevel:
        case FTD_FLAG_LV1:
            fDelta = 0.5
        break
        case FTD_FLAG_LV2:
            fDelta = 0.25
        break
        case FTD_FLAG_LV3:
            fDelta = 0.125
        break

    iStart = 0
    iEnd = 0

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        iEnd = strPathNew.Find('\\', iStart)

        strTemp: "CString" = None
        if iEnd > 0:
            strTemp = strPathNew.Mid(0, iEnd)
            iStart = iEnd + 1
            CreateDirectory(strTemp.GetBuffer(), None)
    if not (iEnd > 0): break  # end of do-while

    _chmod(strPathNew.GetBuffer(), _S_IREAD | _S_IWRITE)
    if not (AfxGetApp()).GetConverter().ImageResize(strPathOri.GetBuffer(), strPathNew.GetBuffer(), fDelta, fDelta):
        strError = "Resize Failed : "
        strError += strPathNew
        AfxMessageBox(strError.GetBuffer())

def ExportLevelTexture(hItem, pTreeCtrl, pUserData) -> None:
    pProgressCtrl = ((AfxGetApp().m_pMainWnd)).GetProgressCtrl()
    iPos = pProgressCtrl.GetPos(); pProgressCtrl.SetPos(iPos += 1)

    pLevel = pUserData
    uiLevel = (pTreeCtrl.GetItemData(hItem))

    if *pLevel > FTD_FLAG_LV3 or uiLevel == FTD_FLAG_DIRECTROY:
        return

    while True:  # was: for(unsigned int ui = FTD_FLAG_LV1; ui <= *pLevel; ++ui)  TODO(snake): figure out what this loop does
        strLev = GetLevel(ui)

        strPathOri = (pTreeCtrl).GetPathByItem(hItem)
        strPathNew = strPathOri; strPathNew.Insert(strPathNew.Find('\\', 0), strLev)
        if uiLevel >= ui:
            ResizeLevelTexture(strPathOri, strPathNew, ui)
        # 		else
        # 		{
        # 			ResizeLevelTexture(strPathOri, strPathNew, uiLevel);
        # 		}

def SetLevelByFile(hItem, pTreeCtrl, pUserData) -> None:
    pFileTreeCtrl = pTreeCtrl

    if pFileTreeCtrl.GetItemData(hItem) == FTD_FLAG_DIRECTROY:
        return

    strPathOri = pFileTreeCtrl.GetPathByItem(hItem)
    while True:  # was: for(unsigned int ui = FTD_FLAG_LV1; ui <= FTD_FLAG_LV3; ++ui)  TODO(snake): figure out what this loop does
        strLev = GetLevel(ui)

        strPathNew = strPathOri
        strPathNew.Insert(strPathNew.Find('\\', 0), strLev)

        if _access(strPathNew.GetBuffer(), 0) != -1:
            pFileTreeCtrl.SetItemData(hItem, ui)
            pFileTreeCtrl.SetItemImage(hItem, ui, ui)

def __init__(self, pParent=None*/):
    super().__init__()  # was a C++ initializer list: CDialog(CTextureBuildDlg::IDD, pParent)
    m_hIcon = AfxGetApp().LoadIcon(IDR_MAINFRAME)

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_TREE_FILE, m_treeFile)
    DDX_Control(pDX, IDC_PROGRESS1, m_proAllItems)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_PAINT():
        def ON_WM_QUERYDRAGICON():
            #}}AFX_MSG_MAP
            def ON_BN_CLICKED(arg0, OnBnClickedOk):
                def ON_BN_CLICKED(arg0, OnBnClickedCancel):

                    def ON_NOTIFY(arg0, arg1, OnNMClickTreeFile):
                        def ON_NOTIFY(arg0, arg1, OnNMRclickTreeFile):

                            def ON_COMMAND(arg0, On0Setuplevel0):
                                def ON_COMMAND(arg0, On0Setuplevel1):
                                    def ON_COMMAND(arg0, On0Setuplevel2):
                                        def ON_COMMAND(arg0, On0Setuplevel3):
                                            def ON_COMMAND(arg0, On0Export):
                                                def ON_COMMAND(arg0, On0Texturenum):
                                                    def END_MESSAGE_MAP():


                                                        # CTextureBuildDlg 메시지 처리기

                                                        def OnInitDialog(self) -> "BOOL":
                                                            CDialog.OnInitDialog()

                                                            # 이 대화 상자의 아이콘을 설정합니다. 응용 프로그램의 주 창이 대화 상자가 아닐 경우에는
                                                            #  프레임워크가 이 작업을 자동으로 수행합니다.
                                                            SetIcon(m_hIcon, True)  # 큰 아이콘을 설정합니다.
                                                            SetIcon(m_hIcon, False)  # 작은 아이콘을 설정합니다.

                                                            # TODO: 여기에 추가 초기화 작업을 추가합니다.

                                                            bResult = False
                                                            acTemp = [None] * MAX_PATH  # was char[MAX_PATH]
                                                            browseInfo: "BROWSEINFO" = None
                                                            ZeroMemory(browseInfo, len(BROWSEINFO))

                                                            browseInfo.hwndOwner = GetSafeHwnd()
                                                            browseInfo.pidlRoot = None
                                                            browseInfo.pszDisplayName = acTemp
                                                            browseInfo.lpszTitle = "select texture directory"
                                                            browseInfo.ulFlags = BIF_NEWDIALOGSTYLE

                                                            pItemIdList = .SHBrowseForFolder(browseInfo)
                                                            if pItemIdList:
                                                                GetCurrentDirectory(MAX_PATH, CGlobalVariable.acProgPath)
                                                                SHGetPathFromIDList(pItemIdList, CGlobalVariable.acRootPath)
                                                                SetCurrentDirectory(CGlobalVariable.acRootPath)

                                                                strTemp = CGlobalVariable.acProgPath
                                                                strTemp += "\\TextureBuild.ini"
                                                                .GetPrivateProfileString("TextureBuild", "Directory", "", acTemp, MAX_PATH, strTemp.GetBuffer())
                                                                strTemp = acTemp

                                                                m_treeFile.Init()
                                                                if strTemp.GetLength():
                                                                    iStart = 0
                                                                    iEnd = 0
                                                                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                                                                        iEnd = strTemp.Find(',', iStart)

                                                                        strTokken: "CString" = None
                                                                        if iEnd > 0:
                                                                            strTokken = strTemp.Mid(iStart, iEnd - iStart)
                                                                            iStart = iEnd + 1
                                                                        else:
                                                                            strTokken = strTemp.Mid(iStart)

                                                                        hItem = m_treeFile.InsertDirectory(strTokken.GetBuffer())
                                                                        if not hItem:
                                                                            break
                                                                        m_treeFile.SetItemLevel(hItem, FTD_FLAG_LV0)
                                                                        m_treeFile.AllItems(hItem, SetLevelByFile, None)
                                                                    if not (iEnd > 0): break  # end of do-while

                                                                    if iEnd < 0:
                                                                        return True

                                                            AfxMessageBox("select textrue directory")
                                                            OnCancel()

                                                            return True  # 포커스를 컨트롤에 설정하지 않으면 TRUE를 반환합니다.

# 대화 상자에 최소화 단추를 추가할 경우 아이콘을 그리려면
#  아래 코드가 필요합니다. 문서/뷰 모델을 사용하는 MFC 응용 프로그램의 경우에는
#  프레임워크에서 이 작업을 자동으로 수행합니다.

def OnPaint(self) -> None:
    if IsIconic():
        CPaintDC dc(self)  # 그리기를 위한 디바이스 컨텍스트

        SendMessage(WM_ICONERASEBKGND, WPARAM(dc.GetSafeHdc()), 0)

        # 클라이언트 사각형에서 아이콘을 가운데에 맞춥니다.
        cxIcon = GetSystemMetrics(SM_CXICON)
        cyIcon = GetSystemMetrics(SM_CYICON)
        rect: "CRect" = None
        GetClientRect(rect)
        x = (rect.Width() - cxIcon + 1) / 2
        y = (rect.Height() - cyIcon + 1) / 2

        # 아이콘을 그립니다.
        dc.DrawIcon(x, y, m_hIcon)
    else:
        CDialog.OnPaint()

# 사용자가 최소화된 창을 끄는 동안에 커서가 표시되도록 시스템에서
#  이 함수를 호출합니다.
def OnQueryDragIcon(self) -> "HCURSOR":
    return HCURSOR(m_hIcon)


def OnBnClickedOk(self) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    #OnOK();

def OnBnClickedCancel(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    OnCancel()
def OnNMClickTreeFile(self, pNMHDR, pResult) -> None:
    *pResult = 0

def OnNMRclickTreeFile(self, pNMHDR, pResult) -> None:
    CMenu muTemp, *pContextMenu
    point: "CPoint" = None
    uFlags: "UINT" = None
    GetCursorPos(point)
    m_treeFile.ScreenToClient(point)

    hItem = m_treeFile.HitTest(point, uFlags)

    if (hItem != None) and (uFlags & TVHT_ONITEM):
        m_treeFile.SelectItem(hItem)

        muTemp.LoadMenu(IDR_POPUP_MENU)
        pContextMenu = muTemp.GetSubMenu(0)

        m_treeFile.ClientToScreen(point)

        pContextMenu.TrackPopupMenu(TPM_LEFTALIGN, point.x ,point.y, self)

def On0Setuplevel0(self) -> None:
    m_treeFile.SetItemLevel(m_treeFile.GetSelectedItem(), FTD_FLAG_LV0)

def On0Setuplevel1(self) -> None:
    m_treeFile.SetItemLevel(m_treeFile.GetSelectedItem(), FTD_FLAG_LV1)

def On0Setuplevel2(self) -> None:
    m_treeFile.SetItemLevel(m_treeFile.GetSelectedItem(), FTD_FLAG_LV2)

def On0Setuplevel3(self) -> None:
    m_treeFile.SetItemLevel(m_treeFile.GetSelectedItem(), FTD_FLAG_LV3)

def On0Export(self) -> None:
    uiLevel = FTD_FLAG_LV0
    uiNum = 0

    m_treeFile.AllItems(m_treeFile.GetSelectedItem(), GetExportLevel, uiLevel)

    m_treeFile.AllItems(m_treeFile.GetSelectedItem(), GetItemsNum_All, uiNum)

    m_proAllItems.SetRange(0, uiNum); m_proAllItems.SetPos(0)

    m_treeFile.AllItems(m_treeFile.GetSelectedItem(), ExportLevelTexture, uiLevel)

    AfxMessageBox("Complete.")

def On0Texturenum(self) -> None:
    uiAll = 0
    m_treeFile.AllItems(m_treeFile.GetSelectedItem(), GetItemsNum_All_Exclosion_Dir, uiAll)

    uiLv0 = 0
    m_treeFile.AllItems(m_treeFile.GetSelectedItem(), GetItemsNum_Lv0, uiLv0)

    uiLv1 = 0
    m_treeFile.AllItems(m_treeFile.GetSelectedItem(), GetItemsNum_Lv1, uiLv1)

    uiLv2 = 0
    m_treeFile.AllItems(m_treeFile.GetSelectedItem(), GetItemsNum_Lv2, uiLv2)

    uiLv3 = 0
    m_treeFile.AllItems(m_treeFile.GetSelectedItem(), GetItemsNum_Lv3, uiLv3)

    acTemp = [None] * 1024  # was char[1024]
    sprintf_s(acTemp, 1024, "All(%u), Lv0(%u), Lv1(%u), Lv2(%u), Lv3(%u)", uiAll, uiLv0, uiLv1, uiLv2, uiLv3)
    AfxMessageBox(acTemp)
