# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/MPPTestPane.py

Python module, lovingly hand-ported from `DboClient/Tool/MrPoPo/MPPTestPane.cpp` (264 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MPPTestPane.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from MrPoPo import *  # noqa: F403 (it is fine)
from MPPTestPane import *  # noqa: F403 (it is fine)
from NtlMrPoPoMsg import *  # noqa: F403 (it is fine)
from MPPClientEvent import *  # noqa: F403 (it is fine)

#/ 관중의상태
class ETBCrowdStepType(IntEnum):
    E_STEP_BASIC = auto()
    E_STEP_MATCH_READY = auto()
    E_STEP_STAGE_READY = auto()
    E_STEP_STAGE_RUN = auto()
    E_STEP_STAGE_FINISH = auto()
    E_STEP_MATCH_FINISH = auto()
    E_STEP_AWARD = auto()
    E_STEP_BATTLE_END = auto()
    E_STEP_HTB = auto()
    E_STEP_KNOCKDOWN = auto()
    E_STEP_KO = auto()

    E_STEP_COUNT = auto()
    E_STEP_NONE = 0xff

# CMPPTestPane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CFormView(CMPPTestPane::IDD)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CFormView.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_CB_CROWD, m_cbCrowdTest)
    DDX_Control(pDX, IDC_ED_OBSERVER_INDEX, m_edObserverIndex)
    DDX_Control(pDX, IDC_ED_OBSERVER_LUA, m_edObserverLua)
    DDX_Control(pDX, IDC_ED_TEST1, m_edTest1)
    DDX_Control(pDX, IDC_ED_TEST2, m_edTest2)
    DDX_Control(pDX, IDC_ED_TEST3, m_edTest3)
    DDX_Control(pDX, IDC_TENKAICHI, m_cmbTenkaichi)
    DDX_Control(pDX, IDC_COLORCHANGE, m_cbColorChange)
    DDX_Control(pDX, IDC_STATECHANGE, m_cbStateChange)
    DDX_Control(pDX, IDC_TRANSFORM, m_cbTransform)
    DDX_Control(pDX, IDC_STUNTYPE, m_cbStunType)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedBtnCrowdChange):
        def ON_BN_CLICKED(arg0, OnBnClickedBtObserverIndex):
            def ON_BN_CLICKED(arg0, OnBnClickedBtObserverLua):
                def ON_BN_CLICKED(arg0, OnBnClickedBtTest1):
                    def ON_BN_CLICKED(arg0, OnBnClickedBtTest2):
                        def ON_BN_CLICKED(arg0, OnBnClickedBtTest3):
                            def ON_BN_CLICKED(arg0, OnBnClickedBtFreecamera):
                                def ON_BN_CLICKED(arg0, OnBnClickedBtRenderScouter):
                                    def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeTenkaichi):
                                        def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeColorchange):
                                            def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeStatechange):
                                                def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeTransform):
                                                    def ON_CBN_SELCHANGE(arg0, OnCbnSelchangeStuntype):
                                                        def ON_BN_CLICKED(arg0, OnBnClickedBtTargetMarking):
                                                            def ON_BN_CLICKED(arg0, OnBnClickedBtPushing):
                                                                def END_MESSAGE_MAP():


                                                                    # CMPPTestPane 진단입니다.

                                                                    # #ifdef _DEBUG  (preprocessor? i barely know her)
                                                                    def AssertValid(self) -> None:
                                                                        CFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CFormView.Dump(dc)
# #endif
# #endif //_DEBUG


# CMPPTestPane 메시지 처리기입니다.
def OnInitialUpdate(self) -> None:
    CFormView.OnInitialUpdate()

    m_cbCrowdTest.InsertString(E_STEP_BASIC, L"BASIC")
    m_cbCrowdTest.InsertString(E_STEP_MATCH_READY, L"MATCH READY")
    m_cbCrowdTest.InsertString(E_STEP_STAGE_READY, L"STAGE READY")
    m_cbCrowdTest.InsertString(E_STEP_STAGE_RUN, L"STAGE RUN")
    m_cbCrowdTest.InsertString(E_STEP_STAGE_FINISH, L"STAGE FINISH")
    m_cbCrowdTest.InsertString(E_STEP_MATCH_FINISH, L"MATCH FINISH")
    m_cbCrowdTest.InsertString(E_STEP_AWARD, L"AWARD")
    m_cbCrowdTest.InsertString(E_STEP_BATTLE_END, L"BATTLE END")
    m_cbCrowdTest.InsertString(E_STEP_HTB, L"HTB")
    m_cbCrowdTest.InsertString(E_STEP_KNOCKDOWN, L"KNOCKDOWN")
    m_cbCrowdTest.InsertString(E_STEP_KO, L"KO")
    m_cbCrowdTest.SetCurSel(0)

    # 천하제일 무도회 칭호 이펙트
    m_cmbTenkaichi.AddString(L"NONE")
    m_cmbTenkaichi.AddString(L"1")
    m_cmbTenkaichi.AddString(L"2")
    m_cmbTenkaichi.AddString(L"3")

    # 컬러 체인지 이벤트
    m_cbColorChange.AddString(L"START")
    m_cbColorChange.AddString(L"END")
    m_cbColorChange.AddString(L"ANIM")

    # 스테이트 체인지
    m_cbStateChange.AddString(L"IDLE")
    m_cbStateChange.AddString(L"SPIN ATTACK")
    m_cbStateChange.SetItemData(0, 3)
    m_cbStateChange.SetItemData(1, 51)

    # 변신 이벤트
    m_cbTransform.AddString(L"Super Saiyan")
    m_cbTransform.AddString(L"Pure Majin")
    m_cbTransform.AddString(L"Great Namek")
    m_cbTransform.AddString(L"KaiouKen")
    m_cbTransform.AddString(L"NONE")

    # 스턴 타입
    # item data is the eDBO_STUN_TYPE, NONE (DBO_STUN_TYPE_INVALID) ends the stun
    struct: "const" = None
    for i in range(0, _countof(s_aStunType)):
        nIndex = m_cbStunType.AddString(s_aStunType[i].szName)
        m_cbStunType.SetItemData(nIndex, s_aStunType[i].dwStunType)
    m_cbStunType.SetCurSel(0)


def OnBnClickedBtnCrowdChange(self) -> None:
    nIndex = m_cbCrowdTest.GetCurSel()

    GetMPPClientEvent().SendEvent(MSG_MRPOPO_TEST_CROWD, nIndex)

def OnBnClickedBtObserverIndex(self) -> None:
    strIndex: "CString" = None
    m_edObserverIndex.GetWindowText(strIndex)

    GetMPPClientEvent().SendEvent(MSG_MRPOPO_OBSERVER_STATIC, _wtoi(strIndex))

def OnBnClickedBtObserverLua(self) -> None:
    str: "CString" = None
    m_edObserverLua.GetWindowText(str)

    GetMPPClientEvent().SendEvent(MSG_MRPOPO_OBSERVER_LUA, _wtoi(str))

def OnBnClickedBtTest1(self) -> None:
    str: "CString" = None
    m_edTest1.GetWindowText(str)

    GetMPPClientEvent().SendEvent(MSG_MRPOPO_TEST1, Float2DWORD(str))

def OnBnClickedBtTest2(self) -> None:
    str: "CString" = None
    m_edTest2.GetWindowText(str)

    GetMPPClientEvent().SendEvent(MSG_MRPOPO_TEST2, Float2DWORD(str))

def OnBnClickedBtTest3(self) -> None:
    str: "CString" = None
    m_edTest3.GetWindowText(str)

    GetMPPClientEvent().SendEvent(MSG_MRPOPO_TEST3,Float2DWORD(str))

def OnBnClickedBtFreecamera(self) -> None:
    bFreeCamera = False
    bFreeCamera = not bFreeCamera

    GetMPPClientEvent().SendEvent(MSG_MRPOPO_FREECAMERA, bFreeCamera)
def OnBnClickedBtRenderScouter(self) -> None:
    bRender = True
    bRender = not bRender

    GetMPPClientEvent().SendEvent(MSG_MRPOPO_SCOUTER_RENDER, bRender)


def OnCbnSelchangeTenkaichi(self) -> None:
    GetMPPClientEvent().SendEvent(MSG_MRPOPO_TENKAICHI_MARK, m_cmbTenkaichi.GetCurSel())

def OnCbnSelchangeColorchange(self) -> None:
    GetMPPClientEvent().SendEvent(MSG_MRPOPO_TEST_CHANGECOLOR, m_cbColorChange.GetCurSel())

def OnCbnSelchangeStatechange(self) -> None:
    GetMPPClientEvent().SendEvent(MSG_MRPOPO_TRANSLATE_STATE, m_cbStateChange.GetItemData(m_cbStateChange.GetCurSel()))

def OnCbnSelchangeTransform(self) -> None:
    strText: "CString" = None
    m_cbTransform.GetWindowText(strText)
    if strText == L"NONE":
        GetMPPClientEvent().SendEvent(MSG_MRPOPO_TRANSFORM, 0xFF)
    else:
        GetMPPClientEvent().SendEvent(MSG_MRPOPO_TRANSFORM, m_cbTransform.GetCurSel())

def OnCbnSelchangeStuntype(self) -> None:
    nSel = m_cbStunType.GetCurSel()
    if nSel != CB_ERR:
        GetMPPClientEvent().SendEvent(MSG_MRPOPO_STUN, m_cbStunType.GetItemData(nSel))

def OnBnClickedBtTargetMarking(self) -> None:
    bMark = False
    bMark = not bMark

    GetMPPClientEvent().SendEvent(MSG_MRPOPO_TARGET_MARKING, bMark)


def OnBnClickedBtPushing(self) -> None:
    GetMPPClientEvent().SendEvent(MSG_MRPOPO_PUSHING, None)
