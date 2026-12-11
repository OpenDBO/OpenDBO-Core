# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/FieldHeatHazeDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/FieldHeatHazeDlg.cpp` (307 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# FieldHeatHazeDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from NtlWEDoc import *  # noqa: F403 (it is fine)
from FieldHeatHazeDlg import *  # noqa: F403 (it is fine)
from WorldviewDlg import *  # noqa: F403 (it is fine)

from FieldUIManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from NtlPLHeatHaze import *  # noqa: F403 (it is fine)

from WorldViewDlg import *  # noqa: F403 (it is fine)

# CFieldHeatHazeDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CFieldHeatHazeDlg::IDD, pParent)
        def m_StringMps(_T) -> ",":
            def m_StringExtent(_T) -> ",":
                def m_StringScale(_T) -> ",":
                    def m_StringExtentRand(_T) -> ",":
                        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_SLIDER_MPS, m_SliderMps)
    DDX_Control(pDX, IDC_SLIDER_EXTENT, m_SliderExtent)
    DDX_Control(pDX, IDC_SLIDER_SCALE, m_SliderScale)
    DDX_Control(pDX, IDC_SLIDER_EXTENT_RAND, m_SliderExtentRand)
    DDX_Text(pDX, IDC_EDIT_MPS, m_StringMps)
    DDX_Text(pDX, IDC_EDIT_EXTENT, m_StringExtent)
    DDX_Text(pDX, IDC_EDIT_SCALE, m_StringScale)
    DDX_Text(pDX, IDC_EDIT_EXTENT_RAND, m_StringExtentRand)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOk):
        def ON_BN_CLICKED(arg0, OnBnClickedCancel):
            def ON_WM_HSCROLL():
                def END_MESSAGE_MAP():


                    # CFieldHeatHazeDlg 메시지 처리기입니다.

                    def PreTranslateMessage(self, pMsg) -> "BOOL":
                        if pMsg.hwnd == GetDlgItem(IDC_EDIT_MPS).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_EXTENT).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_SCALE).m_hWnd or pMsg.hwnd == GetDlgItem(IDC_EDIT_EXTENT_RAND).m_hWnd:
                            UpdateData(True)

                            tempHeatHaze = m_sNtlHeatHaze
                            tempHeatHaze._MetersPerSec = RwReal(.atof(m_StringMps.GetBuffer(0)))
                            tempHeatHaze._Scale = RwReal(.atof(m_StringScale.GetBuffer(0)))
                            tempHeatHaze._Extent = RwReal(.atof(m_StringExtent.GetBuffer(0)))
                            tempHeatHaze._Extent_Rand = RwReal(.atof(m_StringExtentRand.GetBuffer(0)))

                            UpdateData(False)
                            ApplyData(tempHeatHaze)

                        # prevent keys; escape, return
                        if pMsg.message == WM_KEYDOWN:
                            match pMsg.wParam:
                                case VK_ESCAPE:
                                    return True
                                    break
                                case VK_RETURN:
                                    return True
                                    break
                                case _:
                                    break

                        return CDialog.PreTranslateMessage(pMsg)

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    return True

def InitializeWorldData(self) -> None:
    m_SliderMps.SetRange(0, 10000)
    m_SliderExtent.SetRange(0, 10000)
    m_SliderExtentRand.SetRange(0, 10000)
    m_SliderScale.SetRange(0, 10000)

    CNtlPostEffectCamera.GetInstance().GetHeatHaze().m_pToolHeatHaze = m_sNtlHeatHaze

    NtlFieldProp: "sNTL_FIELD_PROP" = None
    pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()

    if dGETDOC().GetFieldProp(NtlFieldProp):
        ApplyData(NtlFieldProp._NtlHeatHaze)
    else:
        ApplyData(None)

    # 	if (GetSceneManager()->GetActiveWorldType() == AW_HEGITHFIELD)
    # 	{
    # 		RwBool					IsAField	= dGETHDL()->m_pFieldUIManager->IsSingleSelected();
    #
    # 		if(IsAField)
    # 		{
    # 			RwV3d CurFieldMidPosInUI	= dGETHDL()->m_pFieldUIManager->GetFieldMidPos();
    # 			RwV3d CurFieldMidPosInWorld = dGETHDL()->m_pFieldUIManager->GetWorldPT(CurFieldMidPosInUI);
    # 			((CNtlWEApp*)(AfxGetApp()))->m_NtlWEApplication.GetNtlGameCamera()->ClampTranslation(CurFieldMidPosInWorld, FALSE);
    #
    # 			if(!pFieldMgr->GetAFieldProp(CurFieldMidPosInWorld, NtlFieldProp))
    # 			{
    # 				DBO_TRACE(FALSE, "CFieldHeatHazeDlg::OnInitDialog, can't get a field property.");
    # 			}
    #
    # 			ApplyData(&NtlFieldProp._NtlHeatHaze);
    # 		}
    # 		else
    # 		{
    # 			ApplyData(NULL);
    # 		}
    # 	}
    # 	else if (GetSceneManager()->GetActiveWorldType() == AW_RWWORLD)
    # 	{
    # 		RwInt32 iXNum, iYNum;
    # 		dGETFRM()->m_pWorldViewDlg->GetSelectBlockNum(&iXNum, &iYNum);
    # 		if (dGETFRM()->m_pWorldViewDlg->GetBlockMode() == EBLOCK_MODE_BLOCK && iXNum == 1 && iYNum == 1)
    # 		{
    # 			if(!pFieldMgr->GetAFieldProp(dGETFRM()->m_pWorldViewDlg->GetSelectBlockMidPos(), NtlFieldProp))
    # 			{
    # 				DBO_TRACE(FALSE, "CFieldHeatHazeDlg::OnInitDialog, can't get a field property.");
    # 			}
    # 			ApplyData(&NtlFieldProp._NtlHeatHaze);
    # 		}
    # 		else
    # 		{
    # 			ApplyData(NULL);
    # 		}
    # 	}

    UpdateData(False)

def ApplyData(self, pHeatHaze, bScrollUpdate, bEditUpdate) -> None:
    if pHeatHaze:
        m_sNtlHeatHaze = *pHeatHaze
    else:
        m_sNtlHeatHaze = sNTL_HEATHAZE()

    if bScrollUpdate:
        m_SliderMps.SetPos(RwInt32(m_sNtlHeatHaze._MetersPerSec * 10000.0))
        m_SliderExtent.SetPos(RwInt32(m_sNtlHeatHaze._Extent * 10000.0))
        m_SliderExtentRand.SetPos(RwInt32(m_sNtlHeatHaze._Extent_Rand * 10000.0))
        m_SliderScale.SetPos(RwInt32(m_sNtlHeatHaze._Scale * 10000.0))

    if bEditUpdate:
        m_StringMps.Format("%f", m_sNtlHeatHaze._MetersPerSec)
        m_StringExtent.Format("%f", m_sNtlHeatHaze._Extent)
        m_StringExtentRand.Format("%f", m_sNtlHeatHaze._Extent_Rand)
        m_StringScale.Format("%f", m_sNtlHeatHaze._Scale)

    if m_sNtlHeatHaze._MetersPerSec > 0.0 and m_sNtlHeatHaze._Scale > 0.0 and (m_sNtlHeatHaze._Extent + m_sNtlHeatHaze._Extent_Rand) > 0.0:
        m_sNtlHeatHaze._HeatHazeExistence = True
    else:
        m_sNtlHeatHaze._HeatHazeExistence = False
    #m_pNtlHeatHaze->_HeatHazeExistence = (m_pNtlHeatHaze->_MetersPerSec * m_pNtlHeatHaze->_Speed * (m_pNtlHeatHaze->_Extent + m_pNtlHeatHaze->_Extent_Rand) > 0.0f ? TRUE : FALSE);

    #CNtlPostEffectCamera::GetInstance()->GetHeatHaze()->SetEnabled(m_pNtlHeatHaze->_HeatHazeExistence);

    UpdateData(False)

def OnBnClickedOk(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.

    CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._NtlHeatHaze = m_sNtlHeatHaze

    # RwBool					IsAField	= dGETHDL()->m_pFieldUIManager->IsSingleSelected();
    # CNtlWorldFieldManager*	pFieldMgr	= ((CNtlWEApp*)(AfxGetApp()))->m_NtlWEApplication.GetInstance()->GetNtlPLWorldEntity()->GetWorldFieldMgr();
    #
    # if(IsAField)
    # {
    # RwV3d CurFieldMidPosInUI	= dGETHDL()->m_pFieldUIManager->GetFieldMidPos();
    # RwV3d CurFieldMidPosInWorld = dGETHDL()->m_pFieldUIManager->GetWorldPT(CurFieldMidPosInUI);
    # ((CNtlWEApp*)(AfxGetApp()))->m_NtlWEApplication.GetNtlGameCamera()->ClampTranslation(CurFieldMidPosInWorld, FALSE);
    # pFieldMgr->SetAFieldProp(CurFieldMidPosInWorld, *static_cast<CNtlWEDoc*>(((CNtlWEApp*)(AfxGetApp()))->m_pDoc)->m_pNtlFieldProp, eNFP_FIELDHEATHAZE);
    # }
    # else
    # {
    # RECT RTInUI = dGETHDL()->m_pFieldUIManager->GetFieldDragInfo();
    # RwV3d STmp, ETmp;
    # STmp.x = static_cast<RwReal>(RTInUI.left);
    # STmp.z = static_cast<RwReal>(RTInUI.top);
    # ETmp.x = static_cast<RwReal>(RTInUI.right);
    # ETmp.z = static_cast<RwReal>(RTInUI.bottom);
    # RwV3d SPos = dGETHDL()->m_pFieldUIManager->GetWorldPT(STmp);
    # RwV3d EPos = dGETHDL()->m_pFieldUIManager->GetWorldPT(ETmp);
    # ((CNtlWEApp*)(AfxGetApp()))->m_NtlWEApplication.GetNtlGameCamera()->ClampTranslation(SPos, FALSE);
    # ((CNtlWEApp*)(AfxGetApp()))->m_NtlWEApplication.GetNtlGameCamera()->ClampTranslation(EPos, FALSE);
    #
    # for(RwReal i = EPos.z; i <= SPos.z - dGET_WORLD_PARAM()->WorldFieldSize; i += dGET_WORLD_PARAM()->WorldFieldSize)
    # {
    # for(RwReal j = EPos.x; j <= SPos.x - dGET_WORLD_PARAM()->WorldFieldSize; j += dGET_WORLD_PARAM()->WorldFieldSize)
    # {
    # RwV3d CurPos;
    # CurPos.x = j + (dGET_WORLD_PARAM()->WorldFieldSize / 2.0f);
    # CurPos.z = i + (dGET_WORLD_PARAM()->WorldFieldSize / 2.0f);
    # pFieldMgr->SetAFieldProp(CurPos, *static_cast<CNtlWEDoc*>(((CNtlWEApp*)(AfxGetApp()))->m_pDoc)->m_pNtlFieldProp, eNFP_FIELDHEATHAZE);
    # }
    # }
    # }

    dGETDOC().ApplyFieldProp(((AfxGetApp())).m_pDoc.m_pNtlFieldProp, eNFP_FIELDHEATHAZE)

    # 인도어
    # 	switch (GetSceneManager()->GetActiveWorldType())
    # 	{
    # 	case AW_HEGITHFIELD:
    # 		dGETHDL()->m_pFieldUIManager->ApplyFieldProp(static_cast<CNtlWEDoc*>(((CNtlWEApp*)(AfxGetApp()))->m_pDoc)->m_pNtlFieldProp, eNFP_FIELDHEATHAZE);
    # 		break;
    # 	case AW_RWWORLD:
    # 			dGETFRM()->m_pWorldViewDlg->ApplyFieldProp(static_cast<CNtlWEDoc*>(((CNtlWEApp*)(AfxGetApp()))->m_pDoc)->m_pNtlFieldProp, eNFP_FIELDHEATHAZE);
    # 		break;
    # 	}

    CNtlPostEffectCamera.GetInstance().GetHeatHaze().m_pToolHeatHaze = None

    OnOK()

def OnBnClickedCancel(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.

    CNtlPostEffectCamera.GetInstance().GetHeatHaze().m_pToolHeatHaze = None

    OnCancel()
def OnHScroll(self, nSBCode, nPos, pScrollBar) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    tempHeatHaze = m_sNtlHeatHaze
    if pScrollBar.GetSafeHwnd() == m_SliderMps.GetSafeHwnd():
        tempHeatHaze._MetersPerSec = RwReal(m_SliderMps.GetPos()) * 0.0001
    if pScrollBar.GetSafeHwnd() == m_SliderExtent.GetSafeHwnd():
        tempHeatHaze._Extent = RwReal(m_SliderExtent.GetPos()) * 0.0001
    if pScrollBar.GetSafeHwnd() == m_SliderExtentRand.GetSafeHwnd():
        tempHeatHaze._Extent_Rand = RwReal(m_SliderExtentRand.GetPos()) * 0.0001
    if pScrollBar.GetSafeHwnd() == m_SliderScale.GetSafeHwnd():
        tempHeatHaze._Scale = RwReal(m_SliderScale.GetPos()) * 0.0001

    ApplyData(tempHeatHaze, False)
    CDialog.OnHScroll(nSBCode, nPos, pScrollBar)
