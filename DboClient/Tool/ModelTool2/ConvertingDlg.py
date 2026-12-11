# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/ConvertingDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool2/ConvertingDlg.cpp` (325 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ConvertingDlg.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool2 import *  # noqa: F403 (it is fine)
from ConvertingDlg import *  # noqa: F403 (it is fine)
from ModelToolApplication import *  # noqa: F403 (it is fine)
from NtlPlDef import *  # noqa: F403 (it is fine)

CConvertingDlg.EConvertType CConvertingDlg.m_eType = CONVERT_BIN

# CConvertingDlg dialog

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CConvertingDlg::IDD, pParent)


def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_MSG, m_msgEdit)
    DDX_Control(pDX, IDC_PROG, m_progress)
    DDX_Control(pDX, IDOK, m_okButton)
    DDX_Control(pDX, IDC_RE_LOG, m_reLog)

def SetState(self, eState) -> None:
    m_progress.SetRange(0, 50)

    match eState:
        case LOAD_CHARACTER:
            m_msgEdit.SetWindowText("Loading Character XML Data...")
        m_progress.SetPos(10)
        break
        case LOAD_ITEM:
            m_msgEdit.SetWindowText("Loading Item XML Data...")
        m_progress.SetPos(20)
        break
        case LOAD_OBJECT:
            m_msgEdit.SetWindowText("Loading Object XML Data...")
        m_progress.SetPos(30)
        break
        case SAVE_DATA:
            m_msgEdit.SetWindowText("XML->Binary Data Converting...")
        m_progress.SetPos(40)
        break
        case SAVE_COMPLETE:
            m_msgEdit.SetWindowText("XML->Binary Data Convert Complete!!")
        m_progress.SetPos(50)
        break
        case SAVE_FAIL:
            m_msgEdit.SetWindowText("XML->Binary Data Convert Fail!! (It may be Read Only File)")
        m_progress.SetPos(0)
        break
        case UPDATE_CHAR:
            m_msgEdit.SetWindowText("Update Character Data Complete")
        m_progress.SetPos(40)
        break
        case UPDATE_OBJ:
            m_msgEdit.SetWindowText("Update Object Data Complete")
        m_progress.SetPos(45)
        break
        case UPDATE_ITEM:
            m_msgEdit.SetWindowText("Update Item Data Complete")
        m_progress.SetPos(50)
        break

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SHOWWINDOW():
        def ON_WM_SETFOCUS():
            def END_MESSAGE_MAP():


                # CConvertingDlg message handlers

                def OnShowWindow(self, bShow, nStatus) -> None:
                    CDialog.OnShowWindow(bShow, nStatus)

                    if bShow:
                        dwDummy = 0
                        match m_eType:
                            case CONVERT_BIN:
                                case CONVERT_ENC_BIN:
                                    CreateThread(None, 0, ConvertBinary, self, 0, dwDummy)
                            break
                            case CONVERT_UPDATE_PROP:
                                CreateThread(None, 0, PropDataResave, self, 0, dwDummy)
                            break

def LoadPropertyAll(self) -> "RwBool":
    SetState(LOAD_CHARACTER)
    if not CModelToolApplication.GetInstance().GetPropertyContainer().LoadCharacter(".\\devdata\\character\\characterpropertyList.xml"):
        m_msgEdit.SetWindowText("PC Character XML Data Load Fail!")
        return False

    if not CModelToolApplication.GetInstance().GetPropertyContainer().LoadCharacter(".\\devdata\\character\\mobpropertyList.xml"):
        m_msgEdit.SetWindowText("Mob Character XML Data Load Fail!")
        return False

    if not CModelToolApplication.GetInstance().GetPropertyContainer().LoadCharacter(".\\devdata\\character\\npcpropertyList.xml"):
        m_msgEdit.SetWindowText("NPC Character XML Data Load Fail!")
        return False

    if not CModelToolApplication.GetInstance().GetPropertyContainer().LoadCharacter(".\\devdata\\character\\VehiclePropertyList.xml"):
        m_msgEdit.SetWindowText("NPC Character XML Data Load Fail!")
        return 0

    SetState(LOAD_ITEM)
    if not CModelToolApplication.GetInstance().GetPropertyContainer().LoadItem(".\\devdata\\item\\itempropertylist.xml"):
        m_msgEdit.SetWindowText("Item XML Data Load Fail!")
        return False

    SetState(LOAD_OBJECT)
    if not CModelToolApplication.GetInstance().GetPropertyContainer().LoadObject(".\\devdata\\object\\ObjectPropertyList.XML"):
        m_msgEdit.SetWindowText("Object XML Data Load Fail!")
        return False

    return True

def ConvertBinary(self, pParam) -> "DWORD WINAPI":
    pDlg = pParam

    if not pDlg.LoadPropertyAll():
        return 0

    pDlg.SetState(SAVE_DATA)

    bResult = False
    if pDlg.m_eType == CONVERT_ENC_BIN:
        bResult = CModelToolApplication.GetInstance().GetPropertyContainer().SaveSerialize(True, ENC_DATA_PASSWORD)
    else:
        bResult = CModelToolApplication.GetInstance().GetPropertyContainer().SaveSerialize()

    if bResult:
        pDlg.SetState(SAVE_COMPLETE)
    else:
        pDlg.SetState(SAVE_FAIL)

    return 0

GetMapProp = lambda type: CModelToolApplication.GetInstance().GetPropertyContainer().Gets(type)


def PropDataResave(self, pParam) -> "DWORD WINAPI":
    pDlg = pParam

    if not pDlg.LoadPropertyAll():
        return 0

    szFileName = [0,]
    it: "CMTPropertyContainer.MapProp.iterator" = None
    bSuccess: "BOOL" = None

    # Character
    pProp = None
    for it in range(GetMapProp(PLENTITY_CHARACTER).begin(), GetMapProp(PLENTITY_CHARACTER).end()):
        bSuccess = False

        pProp = it.second
        if pDlg.UpdateAnimData(pProp.GetName(), pProp.GetAnimTable()):
            sprintf_s(szFileName, "%s%s.XML", pProp.m_strCharacterDataPath.c_str(), pProp.GetName())
            bSuccess = pProp.SaveScript(szFileName)

        msg: "CString" = None
        if bSuccess:
            msg.Format("Update : [%S]", it.first.c_str())
            pDlg.m_msgEdit.SetWindowText(msg)
        else:
            msg.Format("FAIL : [%S] Character XML Data Load or Save Fail!", it.first.c_str())
            pDlg.m_msgEdit.SetWindowText(msg)

    pDlg.SetState(UPDATE_CHAR)

    # Object
    pPropObj = None
    for it in range(GetMapProp(PLENTITY_OBJECT).begin(), GetMapProp(PLENTITY_OBJECT).end()):
        bSuccess = False

        pPropObj = it.second
        if pDlg.UpdateAnimData(pPropObj.GetName(), pPropObj.GetAnimTable()):
            sprintf_s(szFileName, "%s%s.XML", pPropObj.m_strObjectDataPath.c_str(), pPropObj.GetName())
            bSuccess = pPropObj.SaveScript(szFileName)

        msg: "CString" = None
        if bSuccess:
            msg.Format("Update : [%S]", it.first.c_str())
            pDlg.m_msgEdit.SetWindowText(msg)
        else:
            msg.Format("FAIL : [%S] Character XML Data Load or Save Fail!", it.first.c_str())
            pDlg.m_msgEdit.SetWindowText(msg)

    pDlg.SetState(UPDATE_OBJ)

    # Item
    pPropItem = None
    for it in range(GetMapProp(PLENTITY_ITEM).begin(), GetMapProp(PLENTITY_ITEM).end()):
        bSuccess = False

        pPropItem = it.second
        if pDlg.UpdateAnimData(pPropItem.GetName(), pPropItem.GetAnimTable()):
            sprintf_s(szFileName, "%s%s.XML", pPropItem.m_strItemDataPath.c_str(), pPropItem.GetName())
            bSuccess = pPropItem.SaveScript(szFileName)

        msg: "CString" = None
        if bSuccess:
            msg.Format("Update : [%S]", it.first.c_str())
            pDlg.m_msgEdit.SetWindowText(msg)
        else:
            msg.Format("FAIL : [%S] Character XML Data Load or Save Fail!", it.first.c_str())
            pDlg.m_msgEdit.SetWindowText(msg)

    pDlg.SetState(UPDATE_ITEM)

    return 0

def UpdateAnimData(self, szName, pAnimTable) -> "RwBool":
    USES_CONVERSION

    if not pAnimTable:
        return False

    pResource = None
    szAnimFile = [0,]

    it: "TYPE_ANIM_MAP_ITER" = None
    for it in range(pAnimTable.GetTypeAnimMap().begin(), pAnimTable.GetTypeAnimMap().end()):
        sprintf_s(szAnimFile, "%s%s", pAnimTable.GetAnimPath().c_str(), pAnimTable.GetFileName(it.first).c_str())
        pResource = CNtlPLResourceManager.GetInstance().LoadAnimation(szAnimFile)
        it.second.fPlayTime = pResource.GetAnimation().duration

        # 시간을 넘어가는 Event가 있는지 체크
        CheckAnimEventTime(szName, it.second)

        CNtlPLResourceManager.GetInstance().UnLoad(pResource)

    return True

def CheckAnimEventTime(self, szName, pAnimData) -> None:
    for each(SEventAnim* pAnimEvent in pAnimData.vecAnimEvent)
        if pAnimEvent.fTime > pAnimData.fPlayTime:
            szMsg = [0,]
            sprintf_s(szMsg, "[%S] Event(ID:%d) Time Over Animation Play Time [(%d)%S]\n",szName, pAnimEvent.eEventID, pAnimData.uiAnimKey, pAnimData.strAnimName.c_str())

            nLength = m_reLog.GetWindowTextLength()
            m_reLog.SetSel(nLength, nLength)
            m_reLog.ReplaceSel(szMsg)
