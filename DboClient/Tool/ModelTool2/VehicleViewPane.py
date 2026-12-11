# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/VehicleViewPane.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/VehicleViewPane.cpp` (221 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# VehicleViewPane.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from VehicleViewPane import *  # noqa: F403 (it is fine)

VEHICLE_ATTACH_BONE_NAME = "Bike_Dummy"

# CVehicleViewPane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    CVehicleViewPane* CVehicleViewPane.m_pInstance = None

def __init__(self):
    super().__init__()  # was a C++ initializer list: CResizeFormView(CVehicleViewPane::IDD)
    m_pInstance = self

    m_pImageList = None
    m_pCharacter = None
    m_pVehicle = None

def __del__(self):
    NTL_DELETE(m_pImageList)

def DoDataExchange(self, pDX) -> None:
    CResizeFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_TREE_VEHICLE, m_treeVehicle)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SHOWWINDOW():
        def ON_NOTIFY(arg0, arg1, OnTvnSelchangedTreeVehicle):
            def END_MESSAGE_MAP():


                # CVehicleViewPane 진단입니다.

                # #ifdef _DEBUG  (preprocessor? i barely know her)
                def AssertValid(self) -> None:
                    CResizeFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CResizeFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CVehicleViewPane 메시지 처리기입니다.

def OnInitialUpdate(self) -> None:
    CResizeFormView.OnInitialUpdate()

    SetResize(IDC_TREE_VEHICLE, SZ_TOP_LEFT, SZ_BOTTOM_RIGHT)

    # 이미지 리스트 설정
    m_pImageList = CImageList()
    m_pImageList.Create(16, 16, ILC_COLOR32, 4, 4)
    m_pImageList.Add(AfxGetApp().LoadIcon(IDI_ICON_OPEN))
    m_pImageList.Add(AfxGetApp().LoadIcon(IDI_ICON_ITEM))  # 리소스용 아이콘
    m_pImageList.Add(AfxGetApp().LoadIcon(IDI_ICON_OBJECT_SCRIPT))  # 스크립트용 아이콘
    m_treeVehicle.SetImageList(m_pImageList, TVSIL_NORMAL)

def OnShowWindow(self, bShow, nStatus) -> None:
    CResizeFormView.OnShowWindow(bShow, nStatus)

    if not bShow:
        return

    # 윈도우가 나타날때 내용을 갱신한다.
    UpdateTree()

    if CModelToolApplication.GetInstance().GetAppMode() == MT_MODE_VEHICLE:
        m_treeVehicle.EnableWindow(True)
        SetVehicle(CModelToolApplication.GetInstance().GetEditChar())
    else:
        m_treeVehicle.EnableWindow(False)

def UpdateTree(self) -> None:
    USES_CONVERSION

    strXmlFile = (CModelToolApplication.GetInstance().GetWorkDir())
    strXmlFile += MT_PATH_TOOL
    strXmlFile += MT_TREE_PC
    m_treeVehicle.LoadTree(strXmlFile)

def OnTvnSelchangedTreeVehicle(self, pNMHDR, pResult) -> None:
    pNMTreeView = LPNMTREEVIEW(pNMHDR)

    USES_CONVERSION

    hItem = m_treeVehicle.GetSelectedItem()
    if not hItem:
        return

    int nImage, nSelectImage
    m_treeVehicle.GetItemImage(hItem, nImage, nSelectImage)
    if nImage == 0:
        return

    strXMLFilePath = (CModelToolApplication.GetInstance().GetWorkDir())
    strXMLFilePath += MT_PATH_CHARACTER
    strXMLFilePath += m_treeVehicle.GetItemText(hItem)

    if m_treeVehicle.GetItemData(hItem):
        AttachVehicle(hItem)
    else:
        pChar = CMTCharacter()
        pChar.Create()
        if pChar.GetProperty().LoadScript((strXMLFilePath)):
            strClumpFileName = CModelToolApplication.GetInstance().GetWorkDir()
            strClumpFileName += pChar.GetProperty().GetBaseMeshFilePath().c_str()
            strClumpFileName += pChar.GetProperty().GetBaseMeshFileName().c_str()
            if pChar.LoadClump(strClumpFileName.c_str()):
                m_treeVehicle.SetItemData(hItem, pChar)
                GetSceneManager().AddPLEntity(pChar)
                AttachVehicle(hItem)
                return

        NTL_DELETE(pChar)

    *pResult = 0

def AttachVehicle(self, hItem) -> None:
    pChar = m_treeVehicle.GetItemData(hItem)
    if m_pCharacter == pChar:
        return

    if m_pCharacter:
        m_pCharacter.SetVisible(False)

    m_pCharacter = pChar

    if m_pCharacter and m_pVehicle:
        m_pCharacter.SetVisible(True)
        m_pCharacter.SetPosition(ZeroAxis)
        m_pVehicle.AttachBone(m_pCharacter, VEHICLE_ATTACH_BONE_NAME)

def SetVehicle(self, pVehicle) -> None:
    if m_pVehicle == pVehicle:
        return

    m_treeVehicle.EnableWindow(pVehicle != None)

    if m_pVehicle and m_pCharacter:
        m_pVehicle.Detach(m_pCharacter)

    m_pVehicle = pVehicle

    if not IsWindowVisible():
        return

    if m_pVehicle and m_pCharacter:
        m_pVehicle.AttachBone(m_pCharacter, VEHICLE_ATTACH_BONE_NAME)
        m_pCharacter.SetVisible(True)

def SetVehicleAnimation(self, uiAnimID) -> None:
    if not m_pVehicle or not m_pCharacter:
        return

    uiCharAnimID = 0

    if strstr(m_pVehicle.GetClumpName(), "SRP1"):
        uiCharAnimID = uiAnimID + (VEHICLE_SRP1_ANIMATION_START - VEHICLE_ANIMATION_START)
    elif strstr(m_pVehicle.GetClumpName(), "SRP2"):
        uiCharAnimID = uiAnimID + (VEHICLE_SRP2_ANIMATION_START - VEHICLE_ANIMATION_START)

    if uiCharAnimID != 0:
        m_pCharacter.SetAnim(uiCharAnimID)
