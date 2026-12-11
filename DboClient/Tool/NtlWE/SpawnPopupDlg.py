# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/SpawnPopupDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/SpawnPopupDlg.cpp` (220 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SpawnPopupDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from SpawnPopupDlg import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)

from SpawnManager import *  # noqa: F403 (it is fine)


# CSpawnPopupDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CSpawnPopupDlg::IDD, pParent)
        def m_strFieldNumber(_T) -> ",":
            def m_strNestCount(_T) -> ",":
                def m_strCoolTime(_T) -> ",":
                    def m_strWanderRange(_T) -> ",":
                        def m_strMoveRange(_T) -> ",":
                            def m_strDelayTime(_T) -> ",":
                                def m_strPathIndex(_T) -> ",":
                                    def m_strSpawnGroupIdx(_T) -> ",":
                                        def m_strPlayScriptIdx(_T) -> ",":
                                            def m_strPlayScriptSceneIdx(_T) -> ",":
                                                def m_strAIScriptIdx(_T) -> ",":
                                                    def m_strAIScriptSceneIdx(_T) -> ",":
                                                        pass  # TODO(snake): port the rest of this


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_FIELD_NUMBER, m_strFieldNumber)
    DDX_Text(pDX, IDC_INDEX, m_strIndex)
    DDX_Text(pDX, IDC_NEST_COUNT, m_strNestCount)
    DDX_Text(pDX, IDC_COOL_TIME, m_strCoolTime)
    DDX_Text(pDX, IDC_WANDER_RANGE, m_strWanderRange)
    DDX_Text(pDX, IDC_MOVE_RANGE, m_strMoveRange)
    DDX_Text(pDX, IDC_DELAY_TIME, m_strDelayTime)
    DDX_Text(pDX, IDC_PATH_INDEX, m_strPathIndex)
    DDX_Text(pDX, IDC_SPAWN_GROUP_IDX, m_strSpawnGroupIdx)
    DDX_Text(pDX, IDC_PLAYSCRIPT_IDX, m_strPlayScriptIdx)
    DDX_Text(pDX, IDC_PLAYSCRIPT_SCENE_IDX, m_strPlayScriptSceneIdx)
    DDX_Control(pDX, IDC_COMBO1, m_cbMoveType)
    DDX_Text(pDX, IDC_AISCRIPT_IDX, m_strAIScriptIdx)
    DDX_Text(pDX, IDC_AISCRIPT_SCENE_IDX, m_strAIScriptSceneIdx)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_BN_CLICKED(arg0, OnBnClickedOk):
        def END_MESSAGE_MAP():


            # CSpawnPopupDlg 메시지 처리기입니다.

            def OnInitDialog(self) -> "BOOL":
                CDialog.OnInitDialog()

                if GetSpawnInstance().GetOneSpawnSelected():
                    const list* pvecSpawnList = GetSpawnInstance().GetSpawnSelected()
                    pSpawn = pvecSpawnList.front()

                    m_strFieldNumber.Format("%d", dGETMGR().GetFieldIdx(pSpawn.m_T))
                    m_strIndex.Format("%u",pSpawn.m_MdlGUID)
                    m_strNestCount.Format("%d", pSpawn.GetNestMemberCnt())
                    m_strCoolTime.Format("%d", pSpawn.GetSpawnMacro().m_CoolTime)
                    m_cbMoveType.SetCurSel(pSpawn.GetSpawnMacro().m_MoveType)
                    m_strWanderRange.Format("%.2f", pSpawn.GetSpawnMacro().m_WanderRange)
                    m_strMoveRange.Format("%.2f", pSpawn.GetSpawnMacro().m_MoveRange)
                    m_strDelayTime.Format("%.2f", pSpawn.GetSpawnMacro().m_DelayTime)
                    m_strPathIndex.Format("%d", pSpawn.GetPathIndex())
                    m_strSpawnGroupIdx.Format("%u", pSpawn.GetGroupIdx())
                    m_strPlayScriptIdx.Format("%u", pSpawn.GetPlayScriptIdx())
                    m_strPlayScriptSceneIdx.Format("%u", pSpawn.GetPlayScriptSceneIdx())
                    m_strAIScriptIdx.Format("%u", pSpawn.GetAIScriptIdx())
                    m_strAIScriptSceneIdx.Format("%u", pSpawn.GetAIScriptSceneIdx())
                elif GetSpawnInstance().GetSpawnSelectedAtLeastOnce():
                    m_strFieldNumber.Format("@")
                    m_strIndex.Format("@")
                    m_strNestCount.Format("@")
                    m_strCoolTime.Format("@")
                    m_cbMoveType.SetCurSel(-1)
                    m_strWanderRange.Format("@")
                    m_strMoveRange.Format("@")
                    m_strDelayTime.Format("@")
                    m_strPathIndex.Format("@")
                    m_strSpawnGroupIdx.Format("@")
                    m_strPlayScriptIdx.Format("@")
                    m_strPlayScriptSceneIdx.Format("@")
                    m_strAIScriptIdx.Format("@")
                    m_strAIScriptSceneIdx.Format("@")

                UpdateData(False)

                return True  # return TRUE unless you set the focus to a control
                # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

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

def WindowProc(self, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_CLOSE:
            break

    return CDialog.WindowProc(message, wParam, lParam)

def OnBnClickedOk(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    UpdateData(True)

    const list* pvecSpawnList = GetSpawnInstance().GetSpawnSelected()

    for i in range(0, pvecSpawnList.size()):
        pSpawn = pvecSpawnList.at(i)
        if m_strIndex != "@":
            GetSpawnInstance().ChangeSpawnModel(pSpawn, atoi(m_strIndex))
        if m_strNestCount != "@":
            GetSpawnInstance().ChangeSpawnNestCount(pSpawn, atoi(m_strNestCount))
        if m_strCoolTime != "@":
            GetSpawnInstance().ChangeSpawnCoolTime(pSpawn, atoi(m_strCoolTime))
        if m_cbMoveType.GetCurSel() != -1:
            GetSpawnInstance().ChangeSpawnMoveType(pSpawn, m_cbMoveType.GetCurSel())
        if m_strWanderRange != "@":
            GetSpawnInstance().ChangeSpawnWanderRange(pSpawn, RwReal(atof(m_strWanderRange)))
        if m_strMoveRange != "@":
            GetSpawnInstance().ChangeSpawnMoveRange(pSpawn, RwReal(atof(m_strMoveRange)))
        if m_strDelayTime != "@":
            GetSpawnInstance().ChangeSpawnDelayTime(pSpawn, RwReal(atof(m_strDelayTime)))
        if m_strPathIndex != "@":
            GetSpawnInstance().ChangeSpawnPathIndex(pSpawn, atoi(m_strPathIndex))
        if m_strSpawnGroupIdx != "@":
            GetSpawnInstance().ChangeSpawnGroupIndex(pSpawn, DWORD(atoi(m_strSpawnGroupIdx)))
        if m_strPlayScriptIdx != "@":
            GetSpawnInstance().ChangeSpawnPlayScriptIndex(pSpawn, DWORD(atoi(m_strPlayScriptIdx)))
        if m_strPlayScriptSceneIdx != "@":
            GetSpawnInstance().ChangeSpawnPlayScriptSceneIndex(pSpawn, DWORD(atoi(m_strPlayScriptSceneIdx)))
        if m_strAIScriptIdx != "@":
            GetSpawnInstance().ChangeSpawnAIScriptIndex(pSpawn, DWORD(atoi(m_strAIScriptIdx)))
        if m_strAIScriptSceneIdx != "@":
            GetSpawnInstance().ChangeSpawnAIScriptSceneIndex(pSpawn, DWORD(atoi(m_strAIScriptSceneIdx)))

    OnOK()
