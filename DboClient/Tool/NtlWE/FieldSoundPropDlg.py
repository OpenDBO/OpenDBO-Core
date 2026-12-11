# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/FieldSoundPropDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/FieldSoundPropDlg.cpp` (330 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# FieldSoundPropDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from NtlWEDoc import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)

from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)
from NtlPLSoundProp import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from FieldSoundPropDlg import *  # noqa: F403 (it is fine)

# CFieldSoundPropDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CFieldSoundPropDlg::IDD, pParent)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_COMBO_BGM, m_cbBGMSound)
    DDX_Control(pDX, IDC_COMBO_ENV, m_cbENVSound)
    DDX_Control(pDX, IDC_COMBO_SHARE_0, m_cbShareSound[0])
    DDX_Control(pDX, IDC_COMBO_SHARE_1, m_cbShareSound[1])
    DDX_Control(pDX, IDC_COMBO_SHARE_2, m_cbShareSound[2])
    DDX_Control(pDX, IDC_COMBO_SHARE_3, m_cbShareSound[3])
    DDX_Control(pDX, IDC_COMBO_SHARE_4, m_cbShareSound[4])


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOk):
        def ON_BN_CLICKED(arg0, OnBnClickedCancel):
            def ON_BN_CLICKED(arg0, OnBnClickedButtonExportBgm):
                def ON_BN_CLICKED(arg0, OnBnClickedButtonExportEnv):
                    def ON_BN_CLICKED(arg0, OnBnClickedButtonExportShare):
                        def END_MESSAGE_MAP():


                            # CFieldSoundPropDlg 메시지 처리기입니다.
                            def OnInitDialog(self) -> "BOOL":
                                CDialog.OnInitDialog()

                                m_cbBGMSound.ResetContent()
                                m_cbBGMSound.SetItemData(m_cbBGMSound.AddString("None"), -1)

                                pSoundFieldProp = None

                                pSoundFieldProp = CNtlPLSoundFieldProp(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_SOUND, "FIELD_SOUND_BGM"))
                                for p in :MAP_SOUND_IT it = pSoundFieldProp.m_mapSound.begin(); it != pSoundFieldProp.m_mapSound.end(); it += 1:
                                    m_cbBGMSound.SetItemData(m_cbBGMSound.AddString(it.second.c_str()), it.first)
                                pSoundFieldProp = None

                                m_cbENVSound.ResetContent()
                                m_cbENVSound.SetItemData(m_cbENVSound.AddString("None"), -1)

                                pSoundFieldProp = CNtlPLSoundFieldProp(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_SOUND, "FIELD_SOUND_ENV"))
                                for p in :MAP_SOUND_IT it = pSoundFieldProp.m_mapSound.begin(); it != pSoundFieldProp.m_mapSound.end(); it += 1:
                                    m_cbENVSound.SetItemData(m_cbENVSound.AddString(it.second.c_str()), it.first)
                                pSoundFieldProp = None

                                for i in range(0, 5):
                                    m_cbShareSound[i].ResetContent()
                                    m_cbShareSound[i].SetItemData(m_cbShareSound[i].AddString("None"), -1)

                                    pSoundFieldProp = CNtlPLSoundFieldProp(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_SOUND, "FIELD_SOUND_SHARE"))
                                    for p in :MAP_SOUND_IT it = pSoundFieldProp.m_mapSound.begin(); it != pSoundFieldProp.m_mapSound.end(); it += 1:
                                        m_cbShareSound[i].SetItemData(m_cbShareSound[i].AddString(it.second.c_str()), it.first)
                                    pSoundFieldProp = None

                                # Field Info Setting
                                NtlFieldProp: "sNTL_FIELD_PROP" = None
                                pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()

                                if dGETDOC().GetFieldProp(NtlFieldProp):
                                    SetBGMData(NtlFieldProp._IdxBGMTbl)
                                    SetENVData(NtlFieldProp._IdxEnvTbl)
                                    SetShareData(0, NtlFieldProp._IdxShareTbl[0])
                                    SetShareData(1, NtlFieldProp._IdxShareTbl[1])
                                    SetShareData(2, NtlFieldProp._IdxShareTbl[2])
                                    SetShareData(3, NtlFieldProp._IdxShareTbl[3])
                                    SetShareData(4, NtlFieldProp._IdxShareTbl[4])
                                else:
                                    SetBGMData(-1)
                                    SetENVData(-1)
                                    SetShareData(0, -1)
                                    SetShareData(1, -1)
                                    SetShareData(2, -1)
                                    SetShareData(3, -1)
                                    SetShareData(4, -1)


                                return True

def SetBGMData(self, iIdx) -> None:
    iCnt = m_cbBGMSound.GetCount()
    for i in range(0, iCnt):
        if m_cbBGMSound.GetItemData(i) == iIdx:
            m_cbBGMSound.SetCurSel(i)
            return
    m_cbENVSound.SetCurSel(-1)

def SetENVData(self, iIdx) -> None:
    iCnt = m_cbENVSound.GetCount()
    for i in range(0, iCnt):
        if m_cbENVSound.GetItemData(i) == iIdx:
            m_cbENVSound.SetCurSel(i)
            return
    m_cbENVSound.SetCurSel(-1)

def SetShareData(self, iArrayIdx, iIdx) -> None:
    iCnt = m_cbShareSound[iArrayIdx].GetCount()
    for i in range(0, iCnt):
        if m_cbShareSound[iArrayIdx].GetItemData(i) == iIdx:
            m_cbShareSound[iArrayIdx].SetCurSel(i)
            return
    m_cbShareSound[iArrayIdx].SetCurSel(-1)


def OnBnClickedOk(self) -> None:
    if m_cbBGMSound.GetCurSel() != -1:
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._IdxBGMTbl = m_cbBGMSound.GetItemData(m_cbBGMSound.GetCurSel())
    else:
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._IdxBGMTbl = -1

    if m_cbENVSound.GetCurSel() != -1:
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._IdxEnvTbl = m_cbENVSound.GetItemData(m_cbENVSound.GetCurSel())
    else:
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._IdxEnvTbl = -1

    for i in range(0, 5):
        if m_cbShareSound[i].GetCurSel() != -1:
            CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._IdxShareTbl[i] = m_cbShareSound[i].GetItemData(m_cbShareSound[i].GetCurSel())
        else:
            CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._IdxShareTbl[i] = -1

    OnOK()

def OnBnClickedCancel(self) -> None:
    OnCancel()

def OnBnClickedButtonExportBgm(self) -> None:
    iIndex = m_cbBGMSound.GetItemData(m_cbBGMSound.GetCurSel())

    ExportFieldSound(dFSP_EXPORT_SOUND_BGM, iIndex)

def OnBnClickedButtonExportEnv(self) -> None:
    iIndex = m_cbENVSound.GetItemData(m_cbENVSound.GetCurSel())

    ExportFieldSound(dFSP_EXPORT_SOUND_ENV, iIndex)

def OnBnClickedButtonExportShare(self) -> None:
    iIndex = m_cbShareSound[0].GetItemData(m_cbShareSound[0].GetCurSel())

    ExportFieldSound(dFSP_EXPORT_SOUND_SHARE, iIndex)

def ExportFieldSound(self, iExportType, iIdx) -> None:
    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    pImage = RwImageCreate(dGET_WORLD_PARAM().WorldFieldNum, dGET_WORLD_PARAM().WorldFieldNum, 32)
    if not pImage:
        DBO_TRACE(False, "CFieldSoundPropDlg::ExportFieldSound, image create failed.")
        return

    RwImageAllocatePixels(pImage)

    pFMgr = dGETMGR()
    pFields = CNtlWorldField(pFMgr.GetFields())
    pBits = RwImageGetPixels(pImage)
    pDest: "DWORD" = None

    for i in range(0, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum):
        iFieldIdx = dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum - 1 - i

        vPos: "RwV3d" = None
        vPos.x = pFields[iFieldIdx].GetSPos().x + dGET_WORLD_PARAM().WorldSectorSize
        vPos.z = pFields[iFieldIdx].GetSPos().z + dGET_WORLD_PARAM().WorldSectorSize
        pDest = pBits + i

        sNtlFieldProp: "sNTL_FIELD_PROP" = None
        if pFMgr.GetAFieldProp(vPos, sNtlFieldProp):
            bCheck: "RwBool" = None
            bExist: "RwBool" = None
            bNULL: "RwBool" = None

            match iExportType:
                case dFSP_EXPORT_SOUND_BGM:
                    pSoundFieldProp = CNtlPLSoundFieldProp(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_SOUND, "FIELD_SOUND_BGM"))

                    bNULL = (sNtlFieldProp._IdxBGMTbl == -1)
                    bExist = (sNtlFieldProp._IdxBGMTbl == -1 or (pSoundFieldProp.m_mapSound.find(sNtlFieldProp._IdxBGMTbl) != pSoundFieldProp.m_mapSound.end()))
                    bCheck = (sNtlFieldProp._IdxBGMTbl == iIdx)

                    break
                case dFSP_EXPORT_SOUND_ENV:
                    pSoundFieldProp = CNtlPLSoundFieldProp(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_SOUND, "FIELD_SOUND_ENV"))

                    bNULL = (sNtlFieldProp._IdxEnvTbl == -1)
                    bExist = (sNtlFieldProp._IdxEnvTbl == -1 or (pSoundFieldProp.m_mapSound.find(sNtlFieldProp._IdxEnvTbl) != pSoundFieldProp.m_mapSound.end()))
                    bCheck = (sNtlFieldProp._IdxEnvTbl == iIdx)

                    break
                case dFSP_EXPORT_SOUND_SHARE:
                    pSoundFieldProp = CNtlPLSoundFieldProp(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_SOUND, "FIELD_SOUND_SHARE"))

                    bCheck = False
                    bExist = True
                    bNULL = True
                    for i in range(0, 5):
                        bNULL &= (sNtlFieldProp._IdxShareTbl[i] == -1)
                        bExist &= (sNtlFieldProp._IdxShareTbl[i] == -1 or (pSoundFieldProp.m_mapSound.find(sNtlFieldProp._IdxEnvTbl) != pSoundFieldProp.m_mapSound.end()))
                        bCheck |= (sNtlFieldProp._IdxShareTbl[i] == iIdx)

                    break

            if bCheck:
                (*pDest) = (0 << 24) | (255 << 16) | (0 << 8) | (0 << 0)
            elif bNULL:
                (*pDest) = (0 << 24) | (255 << 16) | (255 << 8) | (255 << 0)
            elif bExist:
                (*pDest) = (0 << 24) | (0 << 16) | (255 << 8) | (0 << 0)
            else:
                (*pDest) = (0 << 24) | (0 << 16) | (0 << 8) | (255 << 0)
        else:
            (*pDest) = (0 << 24) | (0 << 16) | (0 << 8) | (0 << 0)

    RwImageWrite(pImage, "tool\\saber\\texture\\grid map\\FieldSound.bmp")
    RwImageDestroy(pImage)

    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    AfxMessageBox("Done.")
