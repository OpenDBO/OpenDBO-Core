# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/MPPSetItemPane.py

Python module, lovingly hand-ported from `DboClient/Tool/MrPoPo/MPPSetItemPane.cpp` (285 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MPPSetItemPane.cpp : the GM command pane
#

from stdafx import *  # noqa: F403 (it is fine)
from MrPoPo import *  # noqa: F403 (it is fine)
from MPPSetItemPane import *  # noqa: F403 (it is fine)
from MPPClientEvent import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    # the client sends less than NTL_MAX_LENGTH_OF_CHAT_MESSAGE (256) characters
    MAX_COMMAND_LENGTH = 255

    #/ a button and the fields whose values follow its command, in order
    @dataclass  # was a struct
    class SGMButton:
        self.nButtonID: "UINT" = None
        self.szCommand: "LPCWSTR" = None
        self.anFieldID = [None] * 3  # was UINT[3]  #/< 0 when unused
        self.nOptionalMask: "UINT" = None  #/< bit i: anFieldID[i] may stay empty

    const SGMButton s_aGMButton[] =
        # character

        # items and skills

        # movement

        # spawn

        # server

# CMPPSetItemPane

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def __init__(self):
        super().__init__()  # was a C++ initializer list: CFormView(CMPPSetItemPane::IDD)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_COMMAND_RANGE(arg0, arg1, OnGMButton):
        def END_MESSAGE_MAP():


            # #ifdef _DEBUG  (preprocessor? i barely know her)
            def AssertValid(self) -> None:
                CFormView.AssertValid()

# #ifndef _WIN32_WCE
def Dump(self, dc) -> None:
    CFormView.Dump(dc)
# #endif
# #endif //_DEBUG


def OnInitialUpdate(self) -> None:
    CFormView.OnInitialUpdate()

    # class ids of the server (ePC_CLASS)
    static const LPCWSTR s_aszClass[] =
        L"Human Fighter", L"Human Mystic", L"Human Engineer", L"Namekian Warrior", L"Namekian Dragon Clan",
        L"Mighty Majin", L"Wonder Majin", L"Street Fighter", L"Swordsman", L"Crane Hermit", L"Turtle Hermit",
        L"Gun Mania", L"Mech Mania", L"Dark Warrior", L"Shadow Knight", L"Dende Priest", L"Poko Priest",
        L"Ultimate Majin", L"Grand Chef Majin", L"Plasma Majin", L"Karma Majin",
    for i in range(0, _countof(s_aszClass)):
        AddComboItem(IDC_GM_CLASS, s_aszClass[i], i)

    AddComboItem(IDC_GM_RANK, L"Normal", 1)
    AddComboItem(IDC_GM_RANK, L"Superior", 2)
    AddComboItem(IDC_GM_RANK, L"Excellent", 3)
    AddComboItem(IDC_GM_RANK, L"Rare", 4)
    AddComboItem(IDC_GM_RANK, L"Legendary", 5)

    # eDRAGON_BALL_TYPE, the client finds the balls in its dragon ball table
    AddComboItem(IDC_GM_DRAGONBALL, L"Basic", 1)
    AddComboItem(IDC_GM_DRAGONBALL, L"Normal", 2)
    AddComboItem(IDC_GM_DRAGONBALL, L"Scramble", 5)

    # the places of @teleport (EMPPTeleport)
    AddComboItem(IDC_GM_PLACE, L"Yahoi Village", MPP_TELE_YAHOI)
    AddComboItem(IDC_GM_PLACE, L"Yureka Park", MPP_TELE_YUREKA)
    AddComboItem(IDC_GM_PLACE, L"Dalpang Village", MPP_TELE_DALPANG)
    AddComboItem(IDC_GM_PLACE, L"Dragon's Snore", MPP_TELE_DRAGON)
    AddComboItem(IDC_GM_PLACE, L"Baee Village", MPP_TELE_BAEE)
    AddComboItem(IDC_GM_PLACE, L"Ajirang Spring", MPP_TELE_AJIRANG)
    AddComboItem(IDC_GM_PLACE, L"Karinga Village 1", MPP_TELE_KARINGA_1)
    AddComboItem(IDC_GM_PLACE, L"Karinga Village 2", MPP_TELE_KARINGA_2)
    AddComboItem(IDC_GM_PLACE, L"Great Tree", MPP_TELE_GREAT_TREE)
    AddComboItem(IDC_GM_PLACE, L"Karinga Fishing Village", MPP_TELE_KARINGA_3)
    AddComboItem(IDC_GM_PLACE, L"Mermaid Statue", MPP_TELE_MERMAID)
    AddComboItem(IDC_GM_PLACE, L"Gannet Observatory", MPP_TELE_GANNET)
    AddComboItem(IDC_GM_PLACE, L"Emerald Beach", MPP_TELE_EMERALD)
    AddComboItem(IDC_GM_PLACE, L"Tembarin Camp", MPP_TELE_TEMBARIN)
    AddComboItem(IDC_GM_PLACE, L"Cell Ring", MPP_TELE_CELL)
    AddComboItem(IDC_GM_PLACE, L"Buu Memorial", MPP_TELE_BUU)
    AddComboItem(IDC_GM_PLACE, L"CC History Museum", MPP_TELE_CC)
    AddComboItem(IDC_GM_PLACE, L"Mushroom Village", MPP_TELE_MUSHROOM)
    AddComboItem(IDC_GM_PLACE, L"Papaya Island", MPP_TELE_PAPAYA)

    AddComboItem(IDC_GM_NOTICE_TYPE, L"Chat", 0)
    AddComboItem(IDC_GM_NOTICE_TYPE, L"Screen", 1)
    AddComboItem(IDC_GM_NOTICE_TYPE, L"Chat and screen", 2)
    AddComboItem(IDC_GM_NOTICE_TYPE, L"Tori NPC", 3)
    AddComboItem(IDC_GM_NOTICE_TYPE, L"Caution", 4)
    AddComboItem(IDC_GM_NOTICE_TYPE, L"Territory", 5)

    s_anComboID = [ IDC_GM_CLASS, IDC_GM_RANK, IDC_GM_DRAGONBALL, IDC_GM_PLACE, IDC_GM_NOTICE_TYPE ]
    for i in range(0, _countof(s_anComboID)):
        pCombo = GetDlgItem(s_anComboID[i])
        pCombo.SetCurSel(0)

        # the list opens as wide as its longest name
        CClientDC dc(pCombo)
        pOldFont = dc.SelectObject(pCombo.GetFont())
        nWidth = 0
        for nItem in range(0, pCombo.GetCount()):
            strItem: "CString" = None
            pCombo.GetLBText(nItem, strItem)
            nWidth = max(nWidth, dc.GetTextExtent(strItem).cx)
        dc.SelectObject(pOldFont)
        pCombo.SetDroppedWidth(nWidth + .GetSystemMetrics(SM_CXVSCROLL) + 8)

    (GetDlgItem(IDC_GM_COMMAND)).SetLimitText(MAX_COMMAND_LENGTH)
    (GetDlgItem(IDC_GM_NOTICE)).SetLimitText(MAX_COMMAND_LENGTH - 16)

def AddComboItem(self, nComboID, szName, dwData) -> None:
    pCombo = GetDlgItem(nComboID)
    nIndex = pCombo.AddString(szName)
    pCombo.SetItemData(nIndex, dwData)

def GetFieldValue(self, nFieldID, strValue) -> "BOOL":
    pField = GetDlgItem(nFieldID)
    if pField == None:
        return False

    szClass = [0,]
    .GetClassName(pField.GetSafeHwnd(), szClass, _countof(szClass))
    if _wcsicmp(szClass, L"ComboBox") == 0:
        pCombo = pField
        nSel = pCombo.GetCurSel()
        if nSel == CB_ERR:
            return False

        strValue.Format(L"%u", pCombo.GetItemData(nSel))
        return True

    pField.GetWindowText(strValue)
    strValue.Trim()
    return not strValue.IsEmpty()

def OnGMButton(self, nID) -> None:
    match nID:
        case IDC_GM_BTN_DRAGONBALL:
            CollectDragonBalls()
        break
        case IDC_GM_BTN_LEARN_ALL:
            # the client knows the skills of the class
            GetMPPClientEvent().SendEvent(MSG_MRPOPO_LEARN_ALL_SKILL, 0)
        break
        case IDC_GM_BTN_COMMAND:
            SendTypedCommand()
        break
        case _:
            SendCommandOfButton(nID)
        break

def SendCommandOfButton(self, nButtonID) -> None:
    for i in range(0, _countof(s_aGMButton)):
        button = s_aGMButton[i]
        if button.nButtonID != nButtonID:
            continue

        strCommand = button.szCommand
        for nField in range(0, _countof(button.anFieldID) and button.anFieldID[nField]):
            strValue: "CString" = None
            if GetFieldValue(button.anFieldID[nField], strValue):
                strCommand += L" "
                strCommand += strValue
            elif not (button.nOptionalMask & (1 << nField)):
                MessageBox(L"Fill in the fields of this command first.", None, MB_ICONWARNING)
                GetDlgItem(button.anFieldID[nField]).SetFocus()
                return
            else:
                # the later fields would shift into the place of the empty one
                break

        GetMPPClientEvent().SendServerCommand(strCommand)
        return

def SendTypedCommand(self) -> None:
    strCommand: "CString" = None
    GetDlgItem(IDC_GM_COMMAND).GetWindowText(strCommand)
    strCommand.Trim()
    if strCommand.IsEmpty():
        return

    if strCommand[0] != L'@':
        strCommand.Insert(0, L'@')

    GetMPPClientEvent().SendServerCommand(strCommand)

def CollectDragonBalls(self) -> None:
    strType: "CString" = None
    if GetFieldValue(IDC_GM_DRAGONBALL, strType):
        GetMPPClientEvent().SendEvent(MSG_MRPOPO_COLLECT_DRAGONBALL, _wtoi(strType))
