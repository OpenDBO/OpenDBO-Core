# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DBCDragonDialogGui.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/DBCDragonDialogGui.cpp` (172 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DBCDragonDialogGui import *  # noqa: F403 (it is fine)

from DboGlobal import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)
from TableContainer import *  # noqa: F403 (it is fine)
from TextAllTable import *  # noqa: F403 (it is fine)

from NtlPLGuiManager import *  # noqa: F403 (it is fine)
from DialogManager import *  # noqa: F403 (it is fine)

WARNNING_DIALOG_TIME = 5.0

CDBCDragonDialogGUI* CDBCDragonDialogGUI.m_pInstance = None

def __init__(self):
    Init()

def __init__(self, pName):
    super().__init__()  # was a C++ initializer list: CNtlPLGui(pName)
    Init()

def __del__(self):
    Destroy()

def Init(self) -> "VOID":
    m_pDragonTextTable = None
    m_bDelete = False

def Create(self) -> "RwBool":
    NTL_FUNCTION(__FUNCTION__)

    if not CNtlPLGui.Create("", "gui\\DBCDialog.srf", "gui\\DBCDialog.frm"):
        NTL_RETURN(False)

    CNtlPLGui.CreateComponents(GetNtlGuiManager().GetGuiManager())

    m_SDragonDialog[E_DIALOG_NORMAL].m_pPanel = (gui.CPanel*)GetComponent("pnlDialog1")
    m_SDragonDialog[E_DIALOG_NORMAL].m_pStatic = (gui.CStaticBox*)GetComponent("sttDialog1")
    m_SDragonDialog[E_DIALOG_WARN].m_pPanel = (gui.CPanel*)GetComponent("pnlDialog2")
    m_SDragonDialog[E_DIALOG_WARN].m_pStatic = (gui.CStaticBox*)GetComponent("sttDialog2")

    AdjustDialog()

    # GUI Manager에 추가한다.
    GetNtlGuiManager().AddGui(self)
    GetNtlGuiManager().AddUpdateFunc(self)

    m_pDragonTextTable = API_GetTableContainer().GetTextAllTable().GetDragonTbl()

    Show(True)

    for i in range(0, DIALOG_COUNT):
        m_SDragonDialog[i].m_pStatic.SetEffectMode(TE_NONE)
        m_SDragonDialog[i].Show(False)

    LinkMsg(g_EventChangeWorldConceptState)

    NTL_RETURN(True)

def Destroy(self) -> "VOID":
    UnLinkMsg(g_EventChangeWorldConceptState)

    GetNtlGuiManager().RemoveUpdateFunc(self)
    GetNtlGuiManager().RemoveGui(self)

    CNtlPLGui.DestroyComponents()
    CNtlPLGui.Destroy()


def AdjustDialog(self) -> None:
    x = CDboGlobal.GetInstance().GetScreenWidth() / 2 - 460
    y = CDboGlobal.GetInstance().GetScreenHeight() / 2 - 205
    m_SDragonDialog[E_DIALOG_NORMAL].SetPosition(x, y)

    x = CDboGlobal.GetInstance().GetScreenWidth() / 2 - 360
    y = CDboGlobal.GetInstance().GetScreenHeight() /2 + 15
    m_SDragonDialog[E_DIALOG_WARN].SetPosition(x, y)

def Update(self, fElapsed) -> "VOID":
    if m_bDelete:
        CDBCDragonDialogGUI.DeleteInstance()
        return

    if m_SDragonDialog[E_DIALOG_WARN].m_pPanel.IsVisible():
        m_SDragonDialog[E_DIALOG_WARN].m_fLifeTime -= fElapsed

        if m_SDragonDialog[E_DIALOG_WARN].m_fLifeTime <= WARNNING_DIALOG_TIME * 0.5:
            fAlpha = m_SDragonDialog[E_DIALOG_WARN].m_fLifeTime / (WARNNING_DIALOG_TIME * 0.5)
            m_SDragonDialog[E_DIALOG_WARN].SetAlpha(fAlpha)

        if m_SDragonDialog[E_DIALOG_WARN].m_fLifeTime <= 0.0:
            m_SDragonDialog[E_DIALOG_WARN].Show(False)

def SetText(self, nTblIdx, eDialogType=E_DIALOG_FIRST */) -> "VOID":
    SetText(m_pDragonTextTable.GetText(nTblIdx), eDialogType)

def SetText(self, strWString, eDialogType=E_DIALOG_FIRST */) -> "VOID":
    # 시간을 설정하지만 실제로는 경고 대사창만 시간이 경과한 후에 사라진다.
    m_SDragonDialog[eDialogType].m_fLifeTime = WARNNING_DIALOG_TIME
    m_SDragonDialog[eDialogType].m_pStatic.SetText(strWString.c_str())
    m_SDragonDialog[eDialogType].Show(True)

def GetInstance(self) -> "CDBCDragonDialogGUI":
    if not m_pInstance:
        m_pInstance = NTL_NEW CDBCDragonDialogGUI("DBCDragonDialog")
        m_pInstance.Create()

    return m_pInstance

def DeleteInstance(self) -> None:
    if m_pInstance:
        m_pInstance.Destroy()
        NTL_DELETE(m_pInstance)

def HandleEvents(self, pMsg) -> "VOID":
    # World Concept이 끝날때 삭제한다.
    if pMsg.Id == g_EventChangeWorldConceptState:
        pEvent = SNtlEventWorldConceptState( pMsg.pData )
        if pEvent.eWorldConcept == WORLD_PLAY_DRAGONBALL_COLLECT and pEvent.uiState == WORLD_STATE_NONE:
            m_bDelete = True

def ShowNormalDialog(self, bShow) -> "VOID":
    m_SDragonDialog[E_DIALOG_NORMAL].Show(bShow)
