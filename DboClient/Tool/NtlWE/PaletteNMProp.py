# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteNMProp.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteNMProp.cpp` (540 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PaletteNMProp.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)

from TableContainer import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)
from WorldTable import *  # noqa: F403 (it is fine)

from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)

from NtlWorldPropNMapController import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from NtlSLApi import *  # noqa: F403 (it is fine)

from PaletteNMProp import *  # noqa: F403 (it is fine)


# CPaletteNMProp dialog

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPaletteNMProp::IDD, pParent)
        def m_TName00(null) -> ",":
            def m_TName01(null) -> ",":
                def m_TName02(null) -> ",":
                    def m_TName03(null) -> ",":
                        def m_TName04(null) -> ",":
                            def m_TName05(null) -> ",":
                                def m_TName06(null) -> ",":
                                    def m_TName07(null) -> ",":
                                        def m_TName08(null) -> ",":
                                            def m_TName09(null) -> ",":
                                                def m_TName10(null) -> ",":
                                                    def m_TName11(null) -> ",":
                                                        def m_TName12(null) -> ",":
                                                            def m_TName13(null) -> ",":
                                                                def m_TName14(null) -> ",":
                                                                    def m_TName15(null) -> ",":
                                                                        ZeroMemory(m_NMapProp, len(RwBool) * 16)

                                                                        m_pController = NTL_NEW CNtlWorldPropNMapController

def __del__(self):
    NTL_DELETE(m_pController)

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_NMAPPROP00, m_PropChk00)
    DDX_Control(pDX, IDC_NMAPPROP01, m_PropChk01)
    DDX_Control(pDX, IDC_NMAPPROP02, m_PropChk02)
    DDX_Control(pDX, IDC_NMAPPROP03, m_PropChk03)
    DDX_Control(pDX, IDC_NMAPPROP04, m_PropChk04)
    DDX_Control(pDX, IDC_NMAPPROP05, m_PropChk05)
    DDX_Control(pDX, IDC_NMAPPROP06, m_PropChk06)
    DDX_Control(pDX, IDC_NMAPPROP07, m_PropChk07)
    DDX_Control(pDX, IDC_NMAPPROP08, m_PropChk08)
    DDX_Control(pDX, IDC_NMAPPROP09, m_PropChk09)
    DDX_Control(pDX, IDC_NMAPPROP10, m_PropChk10)
    DDX_Control(pDX, IDC_NMAPPROP11, m_PropChk11)
    DDX_Control(pDX, IDC_NMAPPROP12, m_PropChk12)
    DDX_Control(pDX, IDC_NMAPPROP13, m_PropChk13)
    DDX_Control(pDX, IDC_NMAPPROP14, m_PropChk14)
    DDX_Control(pDX, IDC_NMAPPROP15, m_PropChk15)
    DDX_Text(pDX, IDC_NMP_TNAME_00, m_TName00)
    DDX_Text(pDX, IDC_NMP_TNAME_01, m_TName01)
    DDX_Text(pDX, IDC_NMP_TNAME_02, m_TName02)
    DDX_Text(pDX, IDC_NMP_TNAME_03, m_TName03)
    DDX_Text(pDX, IDC_NMP_TNAME_04, m_TName04)
    DDX_Text(pDX, IDC_NMP_TNAME_05, m_TName05)
    DDX_Text(pDX, IDC_NMP_TNAME_06, m_TName06)
    DDX_Text(pDX, IDC_NMP_TNAME_07, m_TName07)
    DDX_Text(pDX, IDC_NMP_TNAME_08, m_TName08)
    DDX_Text(pDX, IDC_NMP_TNAME_09, m_TName09)
    DDX_Text(pDX, IDC_NMP_TNAME_10, m_TName10)
    DDX_Text(pDX, IDC_NMP_TNAME_11, m_TName11)
    DDX_Text(pDX, IDC_NMP_TNAME_12, m_TName12)
    DDX_Text(pDX, IDC_NMP_TNAME_13, m_TName13)
    DDX_Text(pDX, IDC_NMP_TNAME_14, m_TName14)
    DDX_Text(pDX, IDC_NMP_TNAME_15, m_TName15)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedNmpLoad00):
        def ON_BN_CLICKED(arg0, OnBnClickedNmpLoad01):
            def ON_BN_CLICKED(arg0, OnBnClickedNmpLoad02):
                def ON_BN_CLICKED(arg0, OnBnClickedNmpLoad03):
                    def ON_BN_CLICKED(arg0, OnBnClickedNmpLoad04):
                        def ON_BN_CLICKED(arg0, OnBnClickedNmpLoad05):
                            def ON_BN_CLICKED(arg0, OnBnClickedNmpLoad06):
                                def ON_BN_CLICKED(arg0, OnBnClickedNmpLoad07):
                                    def ON_BN_CLICKED(arg0, OnBnClickedNmpLoad08):
                                        def ON_BN_CLICKED(arg0, OnBnClickedNmpLoad09):
                                            def ON_BN_CLICKED(arg0, OnBnClickedNmpLoad10):
                                                def ON_BN_CLICKED(arg0, OnBnClickedNmpLoad11):
                                                    def ON_BN_CLICKED(arg0, OnBnClickedNmpLoad12):
                                                        def ON_BN_CLICKED(arg0, OnBnClickedNmpLoad13):
                                                            def ON_BN_CLICKED(arg0, OnBnClickedNmpLoad14):
                                                                def ON_BN_CLICKED(arg0, OnBnClickedNmpLoad15):
                                                                    #ON_BN_CLICKED(IDC_NMP_INIT, &CPaletteNMProp::OnBnClickedNmpInit)
                                                                    def ON_BN_CLICKED(arg0, OnBnClickedNmapprop00):
                                                                        def ON_BN_CLICKED(arg0, OnBnClickedNmapprop01):
                                                                            def ON_BN_CLICKED(arg0, OnBnClickedNmapprop02):
                                                                                def ON_BN_CLICKED(arg0, OnBnClickedNmapprop03):
                                                                                    def ON_BN_CLICKED(arg0, OnBnClickedNmapprop04):
                                                                                        def ON_BN_CLICKED(arg0, OnBnClickedNmapprop05):
                                                                                            def ON_BN_CLICKED(arg0, OnBnClickedNmapprop06):
                                                                                                def ON_BN_CLICKED(arg0, OnBnClickedNmapprop07):
                                                                                                    def ON_BN_CLICKED(arg0, OnBnClickedNmapprop08):
                                                                                                        def ON_BN_CLICKED(arg0, OnBnClickedNmapprop09):
                                                                                                            def ON_BN_CLICKED(arg0, OnBnClickedNmapprop10):
                                                                                                                def ON_BN_CLICKED(arg0, OnBnClickedNmapprop11):
                                                                                                                    def ON_BN_CLICKED(arg0, OnBnClickedNmapprop12):
                                                                                                                        def ON_BN_CLICKED(arg0, OnBnClickedNmapprop13):
                                                                                                                            def ON_BN_CLICKED(arg0, OnBnClickedNmapprop14):
                                                                                                                                def ON_BN_CLICKED(arg0, OnBnClickedNmapprop15):
                                                                                                                                    def ON_BN_CLICKED(arg0, OnBnClickedExportNmp):
                                                                                                                                        def END_MESSAGE_MAP():


                                                                                                                                            # CPaletteNMProp message handlers

                                                                                                                                            def LoadPropTex(self, IdxCurProp) -> None:
                                                                                                                                                Floating = False

                                                                                                                                                if Floating:
                                                                                                                                                    return

                                                                                                                                                Floating = True

                                                                                                                                                dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
                                                                                                                                                .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

                                                                                                                                                CFileDialog FileDlg(True, "load normal map property bmp textures.", "*.png", OFN_HIDEREADONLY, "Data Files (*.png)|*.png||")

                                                                                                                                                FileDlg.m_ofn.lpstrInitialDir = "tool\\SABER\\Texture\\NP texture"

                                                                                                                                                if FileDlg.DoModal() == IDCANCEL:
                                                                                                                                                    Floating = False
                                                                                                                                                    .SetCurrentDirectory(dirBackup)
                                                                                                                                                    return

                                                                                                                                                .SetCurrentDirectory(dirBackup)

                                                                                                                                                m_pController.LoadPropImage(FileDlg.GetFileName().GetBuffer(0)/*FileDlg.GetFileTitle().GetBuffer()*/, IdxCurProp)

                                                                                                                                                # refresh fields
                                                                                                                                                pFieldMgr = dGETMGR()

                                                                                                                                                for i in range(0, 49):
                                                                                                                                                    if pFieldMgr.m_Fields7x7[1][i] != -1:
                                                                                                                                                        pFieldMgr.RefreshField(pFieldMgr.m_Fields7x7[1][i])

                                                                                                                                                Floating = False

def OnBnClickedNmpLoad00(self) -> None:
    LoadPropTex(0)
def OnBnClickedNmpLoad01(self) -> None:
    LoadPropTex(1)
def OnBnClickedNmpLoad02(self) -> None:
    LoadPropTex(2)
def OnBnClickedNmpLoad03(self) -> None:
    LoadPropTex(3)
def OnBnClickedNmpLoad04(self) -> None:
    LoadPropTex(4)
def OnBnClickedNmpLoad05(self) -> None:
    LoadPropTex(5)
def OnBnClickedNmpLoad06(self) -> None:
    LoadPropTex(6)
def OnBnClickedNmpLoad07(self) -> None:
    LoadPropTex(7)
def OnBnClickedNmpLoad08(self) -> None:
    LoadPropTex(8)
def OnBnClickedNmpLoad09(self) -> None:
    LoadPropTex(9)
def OnBnClickedNmpLoad10(self) -> None:
    LoadPropTex(10)
def OnBnClickedNmpLoad11(self) -> None:
    LoadPropTex(11)
def OnBnClickedNmpLoad12(self) -> None:
    LoadPropTex(12)
def OnBnClickedNmpLoad13(self) -> None:
    LoadPropTex(13)
def OnBnClickedNmpLoad14(self) -> None:
    LoadPropTex(14)
def OnBnClickedNmpLoad15(self) -> None:
    LoadPropTex(15)

def OnBnClickedNmpInit(self) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: Add your control notification handler code here

def InitializeWorldData(self) -> None:
    pWorldPropToolData = &CNtlWEApplication.GetInstance().m_WorldPropToolData

    m_TName00 = pWorldPropToolData.GetPropName(0)
    m_TName01 = pWorldPropToolData.GetPropName(1)
    m_TName02 = pWorldPropToolData.GetPropName(2)
    m_TName03 = pWorldPropToolData.GetPropName(3)
    m_TName04 = pWorldPropToolData.GetPropName(4)
    m_TName05 = pWorldPropToolData.GetPropName(5)
    m_TName06 = pWorldPropToolData.GetPropName(6)
    m_TName07 = pWorldPropToolData.GetPropName(7)
    m_TName08 = pWorldPropToolData.GetPropName(8)
    m_TName09 = pWorldPropToolData.GetPropName(9)
    m_TName10 = pWorldPropToolData.GetPropName(10)
    m_TName11 = pWorldPropToolData.GetPropName(11)
    m_TName12 = pWorldPropToolData.GetPropName(12)
    m_TName13 = pWorldPropToolData.GetPropName(13)
    m_TName14 = pWorldPropToolData.GetPropName(14)
    m_TName15 = pWorldPropToolData.GetPropName(15)

    UpdateData(False)

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN:
        match pMsg.wParam:
            case VK_ESCAPE:
                return True
                break
            case VK_RETURN:
                #dMAINFRM->m_pView->SetFocus();
                #return 1;
                break
            case _:
                break

    return CDialog.PreTranslateMessage(pMsg)

def WindowProc(self, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_CLOSE:
            dGET_CUR_PALETTE() = ePM_DEFAULT
            dGETHDL().DeleteAllPaletteDummies()
            break

    return CDialog.WindowProc(message, wParam, lParam)

def UpdateNMapPropData(self) -> "VOID":
    if not GetNMapPropActivated():
        dGETHDL().m_vecTileAttr.clear()
    else:
        dGETHDL().UpdateNMPropTile()

def GetNMapPropActivated(self) -> "RwBool":
    if m_PropChk00.GetCheck() or m_PropChk01.GetCheck() or m_PropChk02.GetCheck() or m_PropChk03.GetCheck() or m_PropChk04.GetCheck() or m_PropChk05.GetCheck() or m_PropChk06.GetCheck() or m_PropChk07.GetCheck() or m_PropChk08.GetCheck() or m_PropChk09.GetCheck() or m_PropChk10.GetCheck() or m_PropChk11.GetCheck() or m_PropChk12.GetCheck() or m_PropChk13.GetCheck() or m_PropChk14.GetCheck() or m_PropChk15.GetCheck():
        return True
    else:
        return False

    return False

def GetCurProp(self) -> "DWORD":
    CurProp = 0x00000000

    if m_NMapProp[0]:
        CurProp |= 0x00000001
    if m_NMapProp[1]:
        CurProp |= 0x00000002
    if m_NMapProp[2]:
        CurProp |= 0x00000004
    if m_NMapProp[3]:
        CurProp |= 0x00000008
    if m_NMapProp[4]:
        CurProp |= 0x00000010
    if m_NMapProp[5]:
        CurProp |= 0x00000020
    if m_NMapProp[6]:
        CurProp |= 0x00000040
    if m_NMapProp[7]:
        CurProp |= 0x00000080
    if m_NMapProp[8]:
        CurProp |= 0x00000100
    if m_NMapProp[9]:
        CurProp |= 0x00000200
    if m_NMapProp[10]:
        CurProp |= 0x00000400
    if m_NMapProp[11]:
        CurProp |= 0x00000800
    if m_NMapProp[12]:
        CurProp |= 0x00001000
    if m_NMapProp[13]:
        CurProp |= 0x00002000
    if m_NMapProp[14]:
        CurProp |= 0x00004000
    if m_NMapProp[15]:
        CurProp |= 0x00008000

    return CurProp

def IsMatched(self, _BitProp) -> "RwBool":
    NoCheck = True

    for i in range(0, 16):
        if m_NMapProp[i]:
            NoCheck = False

    if NoCheck:
        return False

    if m_NMapProp[0]:
        if not (_BitProp & 0x00000001):
            return False
    if m_NMapProp[1]:
        if not (_BitProp & 0x00000002):
            return False
    if m_NMapProp[2]:
        if not (_BitProp & 0x00000004):
            return False
    if m_NMapProp[3]:
        if not (_BitProp & 0x00000008):
            return False
    if m_NMapProp[4]:
        if not (_BitProp & 0x00000010):
            return False
    if m_NMapProp[5]:
        if not (_BitProp & 0x00000020):
            return False
    if m_NMapProp[6]:
        if not (_BitProp & 0x00000040):
            return False
    if m_NMapProp[7]:
        if not (_BitProp & 0x00000080):
            return False
    if m_NMapProp[8]:
        if not (_BitProp & 0x00000100):
            return False
    if m_NMapProp[9]:
        if not (_BitProp & 0x00000200):
            return False
    if m_NMapProp[10]:
        if not (_BitProp & 0x00000400):
            return False
    if m_NMapProp[11]:
        if not (_BitProp & 0x00000800):
            return False
    if m_NMapProp[12]:
        if not (_BitProp & 0x00001000):
            return False
    if m_NMapProp[13]:
        if not (_BitProp & 0x00002000):
            return False
    if m_NMapProp[14]:
        if not (_BitProp & 0x00004000):
            return False
    if m_NMapProp[15]:
        if not (_BitProp & 0x00008000):
            return False

    return True

def OnBnClickedNmapprop00(self) -> None:
    m_NMapProp[0] = m_PropChk00.GetCheck()
    UpdateNMapPropData()
def OnBnClickedNmapprop01(self) -> None:
    m_NMapProp[1] = m_PropChk01.GetCheck()
    UpdateNMapPropData()
def OnBnClickedNmapprop02(self) -> None:
    m_NMapProp[2] = m_PropChk02.GetCheck()
    UpdateNMapPropData()
def OnBnClickedNmapprop03(self) -> None:
    m_NMapProp[3] = m_PropChk03.GetCheck()
    UpdateNMapPropData()
def OnBnClickedNmapprop04(self) -> None:
    m_NMapProp[4] = m_PropChk04.GetCheck()
    UpdateNMapPropData()
def OnBnClickedNmapprop05(self) -> None:
    m_NMapProp[5] = m_PropChk05.GetCheck()
    UpdateNMapPropData()
def OnBnClickedNmapprop06(self) -> None:
    m_NMapProp[6] = m_PropChk06.GetCheck()
    UpdateNMapPropData()
def OnBnClickedNmapprop07(self) -> None:
    m_NMapProp[7] = m_PropChk07.GetCheck()
    UpdateNMapPropData()
def OnBnClickedNmapprop08(self) -> None:
    m_NMapProp[8] = m_PropChk08.GetCheck()
    UpdateNMapPropData()
def OnBnClickedNmapprop09(self) -> None:
    m_NMapProp[9] = m_PropChk09.GetCheck()
    UpdateNMapPropData()
def OnBnClickedNmapprop10(self) -> None:
    m_NMapProp[10] = m_PropChk10.GetCheck()
    UpdateNMapPropData()
def OnBnClickedNmapprop11(self) -> None:
    m_NMapProp[11] = m_PropChk11.GetCheck()
    UpdateNMapPropData()
def OnBnClickedNmapprop12(self) -> None:
    m_NMapProp[12] = m_PropChk12.GetCheck()
    UpdateNMapPropData()
def OnBnClickedNmapprop13(self) -> None:
    m_NMapProp[13] = m_PropChk13.GetCheck()
    UpdateNMapPropData()
def OnBnClickedNmapprop14(self) -> None:
    m_NMapProp[14] = m_PropChk14.GetCheck()
    UpdateNMapPropData()
def OnBnClickedNmapprop15(self) -> None:
    m_NMapProp[15] = m_PropChk15.GetCheck()
    UpdateNMapPropData()

def OnBnClickedExportNmp(self) -> None:
    # multi checks
    FlgEnable = True
    CntCheck = 0
    IdxProp: "RwInt32" = None

    for i in range(0, 16):
        if m_NMapProp[i]:
            CntCheck += 1
            IdxProp = i

    if CntCheck != 1:
        FlgEnable = False

    if FlgEnable:
        CurPropName: "CString" = None
        IdxPropName = [0,]
        NumTileInWorld = dGET_WORLD_PARAM().WorldFieldSectorNum * dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldSectorTileNum

        if IdxProp == 0:
            CurPropName = m_TName00
        if IdxProp == 1:
            CurPropName = m_TName01
        if IdxProp == 2:
            CurPropName = m_TName02
        if IdxProp == 3:
            CurPropName = m_TName03
        if IdxProp == 4:
            CurPropName = m_TName04
        if IdxProp == 5:
            CurPropName = m_TName05
        if IdxProp == 6:
            CurPropName = m_TName06
        if IdxProp == 7:
            CurPropName = m_TName07
        if IdxProp == 8:
            CurPropName = m_TName08
        if IdxProp == 9:
            CurPropName = m_TName09
        if IdxProp == 10:
            CurPropName = m_TName00
        if IdxProp == 11:
            CurPropName = m_TName01
        if IdxProp == 12:
            CurPropName = m_TName02
        if IdxProp == 13:
            CurPropName = m_TName03
        if IdxProp == 14:
            CurPropName = m_TName04
        if IdxProp == 15:
            CurPropName = m_TName05
        if IdxProp == 16:
            CurPropName = m_TName06

        vecWorldName: "list" = None
        pTable = CWorldTable(API_GetTableContainer().GetWorldTable())

        it = pTable.Begin()
        while it != pTable.End():
            uiIndex = it.first
            pTableData = sWORLD_TBLDAT(it.second)

            itWorldName = std.find(vecWorldName.begin(), vecWorldName.end(), pTableData.szName)
            if itWorldName == vecWorldName.end():
                vecWorldName.push_back(pTableData.szName)
            it += 1

        strWorldProjNameOnly = dGET_WORLD_PARAM().WorldProjectFolderName
        strWorldProjNameOnly.Delete(strWorldProjNameOnly.GetLength() - 1, 1)
        strWorldProjNameOnly.Delete(0, strWorldProjNameOnly.ReverseFind('\\') + 1)

        bIsIn = False
        for i in range(0, vecWorldName.size()):
            strSrc = strWorldProjNameOnly
            strCmp = vecWorldName.at(i).c_str()

            iLenSrc = strSrc.GetLength()
            iLenCmp = strCmp.GetLength()

            iPos = strSrc.Find(strCmp.GetBuffer())
            while iPos != -1 and iPos <= iLenSrc - iLenCmp:
                if strSrc.Mid(iPos, iLenCmp) == strCmp:
                    bIsIn = True
                    break
                iPos = strSrc.Find(strCmp.GetBuffer(), iPos)
            if bIsIn:
                strWorldProjNameOnly = strCmp
                break

        # 09.08.10 그래픽팀 요청으로 화일명 변경.
        sprintf_s(IdxPropName, "Property%.2d_%s.png", IdxProp, strWorldProjNameOnly.GetBuffer())
        #sprintf_s(IdxPropName, "Property0%d_Exported_%s.png", IdxProp, CurPropName.GetBuffer(0));

        m_pController.SavePropImage(NumTileInWorld, NumTileInWorld, 32, IdxProp, IdxPropName)
    else:
        .AfxMessageBox("Only one channel can be exported.", MB_OK)

        return
