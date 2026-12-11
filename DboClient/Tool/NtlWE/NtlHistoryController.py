# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlHistoryController.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/NtlHistoryController.cpp` (261 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)

from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlHistoryController import *  # noqa: F403 (it is fine)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_uiState = EHISTROY_STATE_NONE

def __del__(self):
    DeleteHistoryDataAll()

def PushHistoryData(self, pHistoryData) -> None:
    m_vecHistoryDataList.push_back(pHistoryData)

    m_uiState = EHISTROY_STATE_REDO

def DeleteHistoryDataAll(self) -> None:
    it = m_vecHistoryDataList.begin()
    while it != m_vecHistoryDataList.end():
        pHistoryDataTemp = *it
        NTL_DELETE(pHistoryDataTemp)
        it = m_vecHistoryDataList.erase(it)
    m_uiState = EHISTROY_STATE_NONE

def Undo(self) -> None:
    m_uiState = EHISTROY_STATE_UNDO

    rit = m_vecHistoryDataList.rbegin()
    while rit != m_vecHistoryDataList.rend():
        pHistoryDataTemp = *rit
        Undo(pHistoryDataTemp)
        rit += 1

def Redo(self) -> None:
    m_uiState = EHISTROY_STATE_REDO

    it = m_vecHistoryDataList.begin()
    while it != m_vecHistoryDataList.end():
        pHistoryDataTemp = *it
        Redo(pHistoryDataTemp)
        it += 1

def CheckException(self) -> "RwBool":
    m_uiState = EHISTROY_STATE_REDO

    it = m_vecHistoryDataList.begin()
    while it != m_vecHistoryDataList.end():
        pHistoryDataTemp = *it
        if CheckException(pHistoryDataTemp):
            return True
        it += 1
    return False

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_uiCurrentIndex = dNTL_HISTORY_INVALID_IDX
    m_uiHistroyID = dNTL_HISTORY_INVALID_IDX

    LinkMsg(NPEI_IS_ANOTHER_FIELD_CHANGED_WITHOUT_DELAY, 0)

def __del__(self):
    UnLinkMsg(NPEI_IS_ANOTHER_FIELD_CHANGED_WITHOUT_DELAY)

    DeleteHistroyActionAll()

def PushHistoryAction(self, pHistoryAction, uiHistroyID) -> "CNtlHistoryAction":
    if uiHistroyID != m_uiHistroyID:
        DeleteHistroyActionAll()
        m_uiHistroyID = uiHistroyID

    if m_uiCurrentIndex != dNTL_HISTORY_INVALID_IDX and not m_vecHistoryActionList.empty() and m_uiCurrentIndex != m_vecHistoryActionList.size():
        DeleteHistroyActionAfter(m_uiCurrentIndex)

    uiQSize = 3
    if m_vecHistoryActionList.size() >= uiQSize:
        DeleteHistroyActionBefore((m_vecHistoryActionList.size()) - uiQSize + 2)  # +2 는 INDEX가 1부터 시작하기 때문이다.

    m_vecHistoryActionList.push_back(pHistoryAction)
    m_uiCurrentIndex = m_vecHistoryActionList.size()

    return None

def DeleteHistroyActionAfter(self, uiIndex) -> None:
    uiCnt = 0
    it = m_vecHistoryActionList.begin()
    while it != m_vecHistoryActionList.end():
        if uiCnt += 1 > uiIndex:
            pHistoryActionTemp = *it
            NTL_DELETE(pHistoryActionTemp)
            it = m_vecHistoryActionList.erase(it)
        else:
            it += 1
    if m_vecHistoryActionList.empty():
        m_uiCurrentIndex = dNTL_HISTORY_INVALID_IDX

def DeleteHistroyActionBefore(self, uiIndex) -> None:
    uiCnt = 0
    it = m_vecHistoryActionList.begin()
    while it != m_vecHistoryActionList.end():
        if uiCnt += 1 < uiIndex:
            pHistoryActionTemp = *it
            NTL_DELETE(pHistoryActionTemp)
            it = m_vecHistoryActionList.erase(it)
        else:
            it += 1

    if m_vecHistoryActionList.empty():
        m_uiCurrentIndex = dNTL_HISTORY_INVALID_IDX

def DeleteHistroyActionAll(self) -> None:
    it = m_vecHistoryActionList.begin()
    while it != m_vecHistoryActionList.end():
        pHistoryActionTemp = *it
        NTL_DELETE(pHistoryActionTemp)
        it = m_vecHistoryActionList.erase(it)
    m_uiCurrentIndex = dNTL_HISTORY_INVALID_IDX
    m_uiHistroyID = dNTL_HISTORY_INVALID_IDX

def Undo(self) -> None:
    SetHistroyActionPos(m_uiCurrentIndex - 1)

def Redo(self) -> None:
    SetHistroyActionPos(m_uiCurrentIndex + 1)

def SetHistroyActionPos(self, uiIdx) -> None:
    if m_vecHistoryActionList.empty():
        return
    if uiIdx > m_vecHistoryActionList.size():
        return

    if m_uiCurrentIndex < uiIdx:
        while m_uiCurrentIndex < uiIdx:
            m_vecHistoryActionList[m_uiCurrentIndex += 1].Redo()
    elif m_uiCurrentIndex > uiIdx:
        while m_uiCurrentIndex > uiIdx:
            m_vecHistoryActionList[m_uiCurrentIndex -= 1].Undo()

def CheckException(self) -> None:
    uiCnt = 0
    it = m_vecHistoryActionList.begin()
    while it != m_vecHistoryActionList.end():
        uiCnt += 1
        pHistoryActionTemp = *it
        if pHistoryActionTemp.CheckException():
            NTL_DELETE(pHistoryActionTemp)
            it = m_vecHistoryActionList.erase(it)
            if uiCnt <= m_uiCurrentIndex:
                m_uiCurrentIndex -= 1
                uiCnt -= 1
        else:
            it += 1

def HandleEvents(self, pMsg) -> None:
    if pMsg.Id == NPEI_IS_ANOTHER_FIELD_CHANGED_WITHOUT_DELAY:
        CheckException()

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
