# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/MsgBoxManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/MsgBoxManager.h` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# File: MsgBoxManager.h
# Desc: MsgBox
#
# 2006.06.17 Peessi@hitel.net
#
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __MSGBOX_MANAGER_H__  (preprocessor? i barely know her)
__MSGBOX_MANAGER_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from eventtimer import *  # noqa: F403 (it is fine)
from DboDef import *  # noqa: F403 (it is fine)

CMsgBoxGui = object  # forward declaration (python: "what is a forward declaration")
SDboEventMsgBoxShow = object  # forward declaration (python: "what is a forward declaration")

class CMsgBoxManager(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    LIST_MSGBOX = list
    LIST_MSGBOX_ITER = list.iterator
    # private:  (we are all consenting adults here)
    #! Constructor & Destructor
    def __init__(self, arg1): ...
    # public:  (we are all consenting adults here)
    def __del__(self, arg1): ...

    #! Access
    def CreateInstance(self, arg1) -> "RwBool": ...
    def DeleteInstance(self, arg1) -> "VOID": ...

    def GetInstance(self, arg1) -> "CMsgBoxManager": ...

    # 삭제는 절대로 삭제함수만을 이용.
    def DeleteMsgBox(self, strStringID) -> "VOID": ...
    def DeleteMsgBox(self, pDeletedMsgBox) -> "VOID": ...
    def DeleteAllMsgBoxExceptNetConnectBox(self, arg1) -> "VOID": ...
    def DeleteNetConnectBox(self, arg1) -> "VOID": ...

    # 복수개로 나올 수도 있음. 그럴때는 리스트포인터를 이용. 리턴은 가장 마지막으로 발견된 값.
    def GetMsgBox(self, strStringID, pList=None) -> "CMsgBoxGui": ...

    # 나레이션등 메시지 박스들을 단지 보여주거나 보여주지 않는 기능.
    def ShowAllMsgBox(self, bShow) -> "VOID": ...

    def IsShowMsgBox(self, arg1) -> "RwBool": ...  # 전체메시지박스가 보일때
    def IsShowPopupMsgBox(self, arg1) -> "RwBool": ...  # 팝업메시지박스가 보일때

    # private:  (we are all consenting adults here)
    #! Implementation
    def CreateMsgBox(self, bPopup, StringID) -> "CMsgBoxGui": ...
    def DeleteAllMsgBox(self, arg1) -> "VOID": ...

    def MsgBoxShowProc(self, bPopup, bHasInput, plistCustomBtn, szText, StringID, pData, fShowTime, bDuplicate, bUpdate) -> "VOID": ...

    def SetMsgBoxAlpha(self, byAlpha) -> "VOID": ...

    #! Event
    def HandleEvents(self, msg) -> "VOID": ...

    def LinkEvent(self, arg1) -> "VOID": ...
    def UnLinkEvent(self, arg1) -> "VOID": ...

    #! CallBack

    #! Variable
    self.m_listMsgBox: "LIST_MSGBOX" = None
    self.m_listPopupMsgBox: "LIST_MSGBOX" = None

    self.m_pInstance: "CMsgBoxManager" = None

def GetMsgBoxManager(arg0) -> "CMsgBoxManager":
    return CMsgBoxManager.GetInstance()

# #endif//__ICON_MOVE_MANAGER_H__
