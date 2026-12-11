# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/WeatherDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/WeatherDlg.cpp` (265 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# WeatherDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from NtlWEDoc import *  # noqa: F403 (it is fine)
from WeatherDlg import *  # noqa: F403 (it is fine)

from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)
from FieldUIManager import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)
from NtlPLWeatherProperty import *  # noqa: F403 (it is fine)
from NtlPLWeatherHandler import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from WorldViewDlg import *  # noqa: F403 (it is fine)


# WeatherDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CWeatherDlg::IDD, pParent)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_COMBO_WEATHER1, m_cbWeather[0])
    DDX_Control(pDX, IDC_COMBO_WEATHER2, m_cbWeather[1])
    DDX_Control(pDX, IDC_COMBO_WEATHER3, m_cbWeather[2])
    DDX_Control(pDX, IDC_COMBO_WEATHER4, m_cbWeather[3])
    DDX_Control(pDX, IDC_COMBO_WEATHER5, m_cbWeather[4])


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOk):
        def ON_BN_CLICKED(arg0, OnBnClickedRefresh):
            def END_MESSAGE_MAP():


                # WeatherDlg 메시지 처리기입니다.

                def PreTranslateMessage(self, pMsg) -> "BOOL":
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

    if not UpdateCbWeather():
        return False

    UpdateData(False)

    return True

def UpdateCbWeather(self) -> "RwBool":
    acKeyName = [None] * 256  # was char[256]
    sprintf_s(acKeyName, 256, "%s_%u", NTL_PLEN_WEATHER, 0)

    pMgr = dGETMGR()
    pProperty = CNtlPLWeatherProperty(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_WEATHER, acKeyName))

    if not pProperty:
        return False

    for i in range(0, 5):
        m_cbWeather[i].ResetContent()
        mapEmitter = pProperty.m_mapEmitter
        m_cbWeather[i].SetItemData(m_cbWeather[i].AddString("None"), -1)
        for y in :EMITTER_MAP_IT it = mapEmitter.begin(); it != mapEmitter.end(); it += 1:
            m_cbWeather[i].SetItemData(m_cbWeather[i].AddString(it.second.strName.c_str()), it.first)

    NtlFieldProp: "sNTL_FIELD_PROP" = None
    pFieldMgr = ((AfxGetApp())).m_NtlWEApplication.GetInstance().GetNtlPLWorldEntity().GetWorldFieldMgr()

    if dGETDOC().GetFieldProp(NtlFieldProp):
        SelectCbWeather(NtlFieldProp)
    else:
        SelectCbWeather(None)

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
    # 				DBO_TRACE(FALSE, "CWeatherDlg::OnInitDialog, can't get a field property.");
    # 			}
    #
    # 			SelectCbWeather(&NtlFieldProp);
    # 		}
    # 		else
    # 		{
    # 			SelectCbWeather(NULL);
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
    # 				DBO_TRACE(FALSE, "CWeatherDlg::OnInitDialog, can't get a field property.");
    # 			}
    # 			SelectCbWeather(&NtlFieldProp);
    # 		}
    # 		else
    # 		{
    # 			SelectCbWeather(NULL);
    # 		}
    # 	}

    return True

def SelectCbWeather(self, pNtlFieldProp) -> None:
    for i in range(0, 5):
        iSelectIdx = -1
        for j in range(0, m_cbWeather[i].GetCount()):
            if pNtlFieldProp and m_cbWeather[i].GetItemData(j) == pNtlFieldProp._IdxWeather[i]:
                iSelectIdx = j
                break
            elif m_cbWeather[i].GetItemData(j) == -1:
                iSelectIdx = j
        m_cbWeather[i].SetCurSel(iSelectIdx)

def OnBnClickedOk(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.

    for i in range(0, 5):
        CNtlWEDoc(((AfxGetApp())).m_pDoc).m_pNtlFieldProp._IdxWeather[i] = m_cbWeather[i].GetItemData(m_cbWeather[i].GetCurSel())

    OnOK()

def OnBnClickedRefresh(self) -> None:
    doc: "CNtlXMLDoc" = None
    doc.Create()
    if doc.Load(".\\script\\WeatherProperty.xml") == False:
        .AfxMessageBox("property load failed")
        return

    chBuffer = [0,]
    pList = doc.SelectNodeList((char*)"/weather_property/weather")

    lNum: "long" = None
    pList.get_length(lNum)

    if pList:
        pList.Release()
        pList = None

    doc.Destroy()

    acKeyName = [None] * 256  # was char[256]
    sprintf_s(acKeyName, 256, "%s_%u", NTL_PLEN_WEATHER, 0)
    pWeatherProperty = CNtlPLWeatherProperty(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_WEATHER, acKeyName))

    if not pWeatherProperty:
        .AfxMessageBox("weather property invalid")
        return
    if lNum != pWeatherProperty.m_mapEmitter.size():
        .AfxMessageBox("weather property, set size is not same")
        return

    dGETMGR().GetWeatherHandler().InitWeather()

    for i in range(0, 49):
        if dGETMGR().IsFieldLoaded(dGETMGR().m_Fields7x7[1][i]):
            dGETMGR().DeleteFieldInMemory(dGETMGR().m_Fields7x7[1][i], False)

    CNtlPLPropertyContainer.GetInstance().ReloadWeather()

    for i in range(0, 49):
        dGETMGR().CreateFields(dGETMGR().m_Fields7x7[1][i])

    dGETMGR().SetAnotherField()

    OnCancel()
