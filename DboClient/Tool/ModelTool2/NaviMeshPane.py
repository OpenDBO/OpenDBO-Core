# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/NaviMeshPane.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/NaviMeshPane.cpp` (215 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# NaviMeshPane.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from NaviMeshPane import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)


CNaviMeshPane* CNaviMeshPane.m_pInstance = None
# CNaviMeshPane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CResizeFormView(CNaviMeshPane::IDD)
        m_pInstance = self
        m_pObject = None

def __del__(self):
    RemoveAllClump()

def DoDataExchange(self, pDX) -> None:
    CResizeFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_LIST_NAVI, m_listNavi)
    DDX_Control(pDX, IDC_LIST_OBS, m_listObs)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():


        # CNaviMeshPane 진단입니다.

        # #ifdef _DEBUG  (preprocessor? i barely know her)
        def AssertValid(self) -> None:
            CResizeFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CResizeFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CNaviMeshPane 메시지 처리기입니다.

def OnInitialUpdate(self) -> None:
    CResizeFormView.OnInitialUpdate()

    SetResize(IDC_ST_NAVI, SZ_TOP_LEFT, SZ_TOP_LEFT)
    SetResize(IDC_LIST_NAVI, SZ_TOP_LEFT, SZ_MIDDLE_RIGHT)
    SetResize(IDC_ST_OBS, SZ_MIDDLE_LEFT, SZ_MIDDLE_LEFT)
    SetResize(IDC_LIST_OBS, SZ_MIDDLE_LEFT, SZ_BOTTOM_RIGHT)

    if CModelToolApplication.GetInstance().GetAppMode() == MT_MODE_OBJECT:
        SetObject(CModelToolApplication.GetInstance().GetEditObject())

def SetObject(self, pObject) -> None:
    if m_pObject == pObject:
        return

    USES_CONVERSION

    m_listNavi.ResetContent()
    m_listObs.ResetContent()

    pFrame = AfxGetMainWnd()

    if not pObject:
        pFrame.SetVisibleNaviPane(False)
        return

    pFrame.SetVisibleNaviPane(True)
    m_pObject = pObject
    RemoveAllClump()

    strName = (pObject.GetClumpInfo().GetClumpName())
    strName = GetFileNameFromPath(strName)
    strName.Replace(".DFF", "")
    strName.Replace(".dff", "")

    strNaviMesh = (CModelToolApplication.GetInstance().GetWorkDir())
    strNaviMesh += MT_PATH_NAVI_MESH
    strNaviMesh += strName + "_PE_Nav_"

    strObsMesh = (CModelToolApplication.GetInstance().GetWorkDir())
    strObsMesh += MT_PATH_NAVI_MESH
    strObsMesh += strName + "_PE_Obs_"

    finder: "CFileFind" = None
    CString tempNavi, tempObs
    nCount = 0
    while True:
        bNone = True

        tempNavi.Format("%s%02d.dff", strNaviMesh, nCount)
        tempObs.Format("%s%02d.dff", strObsMesh, nCount)

        if finder.FindFile(tempNavi):
            m_listNavi.AddString(GetFileNameFromPath(tempNavi))
            CreateClump(tempNavi)

            bNone = False

        if finder.FindFile(tempObs):
            m_listObs.AddString(GetFileNameFromPath(tempObs))
            CreateClump(tempObs)

            bNone = False

        nCount += 1

        if bNone:
            break

def Render(self) -> None:
    USES_CONVERSION

    for each(CMTClump* pClump in m_vecClump)
        pClump.SetVisible(False)

    # Navigation Mesh
    nCnt = m_listNavi.GetSelCount()
    arrIndex = int[nCnt]
    m_listNavi.GetSelItems(nCnt, arrIndex)
    strMeshName: "CString" = None

    for i in range(0, nCnt):
        m_listNavi.GetText(arrIndex[i], strMeshName)

        for each(CMTClump* pClump in m_vecClump)
            if strstr(pClump.GetClumpName(), (strMeshName)):
                pClump.SetVisible(True)

    del arrIndex

    # Obstacle Mesh
    nCnt = m_listObs.GetSelCount()
    arrIndex = int[nCnt]
    m_listObs.GetSelItems(nCnt, arrIndex)

    for i in range(0, nCnt):
        m_listObs.GetText(arrIndex[i], strMeshName)

        for each(CMTClump* pClump in m_vecClump)
            if strstr(pClump.GetClumpName(), (strMeshName)):
                pClump.SetVisible(True)

    del arrIndex

def CreateClump(self, strFileName) -> None:
    USES_CONVERSION

    pMTClump = CMTClump()
    if not pMTClump.Load((strFileName)):
        del pMTClump
        return

    pMTClump.SetVisible(False)
    m_vecClump.push_back(pMTClump)

def RemoveAllClump(self) -> None:
    for each(CMTClump* pClump in m_vecClump)
        pClump.Destroy()
        del pClump

    m_vecClump.clear()
