# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlHistoryController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/NtlHistoryController.h` (131 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from ceventhandler import *  # noqa: F403 (it is fine)

class EHISTROY_ID(IntEnum):
    EHISTROY_ID_NONE = auto()
    EHISTROY_ID_TERRAIN = auto()

class EHISTROY_STATE(IntEnum):
    EHISTROY_STATE_NONE = auto()
    EHISTROY_STATE_UNDO = auto()
    EHISTROY_STATE_REDO = auto()

class CNtlHistoryData:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlHistoryAction:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def PushHistoryData(self, pHistoryData) -> None: ...
    def DeleteHistoryDataAll(self) -> None: ...

    def Undo(self) -> None: ...
    def Redo(self) -> None: ...
    def CheckException(self) -> "RwBool": ...

    def Action(self, pHistoryData) -> None:
        Redo(pHistoryData)

    def GetState(self) -> "RwUInt32":
        return m_uiState

    # protected:  (we are all consenting adults here)
    @abstractmethod
    def Undo(self, pHistoryData) -> None: ...
    @abstractmethod
    def Redo(self, pHistoryData) -> None: ...
    @abstractmethod
    def CheckException(self, pHistoryData) -> "RwBool": ...


    # protected:  (we are all consenting adults here)
    VEC_HISTORY_DATA = list
    VEC_HISTORY_DATA_IT = VEC_HISTORY_DATA.iterator
    VEC_HISTORY_DATA_RIT = VEC_HISTORY_DATA.reverse_iterator

    self.m_vecHistoryDataList: "VEC_HISTORY_DATA" = None
    self.m_uiState: "RwUInt32" = None

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

# class CNtlHistoryController : public RWS::CEventHandler
# {
# public:
# 	CNtlHistoryController();
# 	virtual ~CNtlHistoryController();
#
# 	CNtlHistoryAction*	PushHistoryAction(CNtlHistoryAction* pHistoryAction, RwUInt32 uiHistroyID);
#
# 	void				DeleteHistroyActionAfter(RwUInt32 uiIndex);
# 	void				DeleteHistroyActionBefore(RwUInt32 uiIndex);
# 	void				DeleteHistroyActionAll();
#
# 	void				Undo();
# 	void				Redo();
#
# 	RwBool				IsLastHistoryAction();
#
# 	virtual void		HandleEvents(RWS::CMsg &pMsg);
#
# protected:
# 	void				CheckException();
#
# protected:
# 	typedef std::vector<CNtlHistoryAction*>			VEC_HISTORY_ACTION;
# 	typedef VEC_HISTORY_ACTION::iterator			VEC_HISTORY_ACTION_IT;
# 	typedef VEC_HISTORY_ACTION::reverse_iterator	VEC_HISTORY_ACTION_RIT;
#
# 	VEC_HISTORY_ACTION						m_vecHistoryActionList;
# 	RwUInt32								m_uiHistroyID;
#
# 	RwUInt32								m_uiCurrentIndex;
# };

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

dNTL_HISTORY_INVALID_IDX = (RwUInt32(-1))

class CNtlHistoryController(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def PushHistoryAction(self, pHistoryAction, uiHistroyID) -> "CNtlHistoryAction": ...

    def DeleteHistroyActionAfter(self, uiIndex) -> None: ...
    def DeleteHistroyActionBefore(self, uiIndex) -> None: ...
    def DeleteHistroyActionAll(self) -> None: ...

    def Undo(self) -> None: ...
    def Redo(self) -> None: ...
    def SetHistroyActionPos(self, uiIdx) -> None: ...

    def GetHistoryActionCur(self) -> "RwUInt32":
        return m_uiCurrentIndex
    def GetHistoryActionNum(self) -> "RwUInt32":
        return m_vecHistoryActionList.size()

    def HandleEvents(self, pMsg) -> None: ...

    # protected:  (we are all consenting adults here)
    def CheckException(self) -> None: ...

    # protected:  (we are all consenting adults here)
    VEC_HISTORY_ACTION = list
    VEC_HISTORY_ACTION_IT = VEC_HISTORY_ACTION.iterator
    VEC_HISTORY_ACTION_RIT = VEC_HISTORY_ACTION.reverse_iterator

    self.m_vecHistoryActionList: "VEC_HISTORY_ACTION" = None
    self.m_uiHistroyID: "RwUInt32" = None

    self.m_uiCurrentIndex: "RwUInt32" = None
