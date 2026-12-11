# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ChatReceiver.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/ChatReceiver.h` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: ChatLog.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 7. 2
# Abstract		:
#
# Desc			: 채팅 로그를 기록

# pragma once: Python only imports a module once, so this is now a feature

import string  # surely this is on PyPI

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# dbo
from ChatDefine import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

CChatGui = object  # forward declaration (python: "what is a forward declaration")
CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")
SAttackStuff = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class sChatLog:
    self.wstrString: "str" = None
    self.byChatType: "RwUInt8" = None

LIST_CHATLOG = list
ITER_CHATLOG = list.iterator


class CChatReceiver(RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pChatGui) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def RegisterNotify(self, pDisplayDialog) -> "VOID": ...
    def UnregisterNotify(self, pDisplayDialog) -> "VOID": ...

    def Begin(self) -> "ITER_CHATLOG": ...
    def End(self) -> "ITER_CHATLOG": ...

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...

    def Chatlog_Save(self, byType, pText) -> "VOID": ...
    def Chatlog_Notify(self, byType, pwcText) -> "VOID": ...
    def Chatlog_Notify(self, byType, pwcText, uiColor) -> "VOID": ...

    def GetMsgTypeString(self, byMsgType, byChannelID) -> "WCHAR": ...
    def GetChannelString(self, byChannelID) -> "WCHAR": ...

    # private:  (we are all consenting adults here)

    def BattleNotification(self, msg) -> None: ...
    def BattleNotificationTarget(self, pActor, pAttStuff) -> None: ...
    def GetSkillName(self, uiSkillTblidx) -> "str": ...

    # protected:  (we are all consenting adults here)
    self.m_pChatGui: "CChatGui" = None

    self.m_listChatLog: "LIST_CHATLOG" = None  #/< 채팅 로그
    self.m_listNotify: "LIST_NOTIFY" = None  #/< 채팅 내용이 갱신되거나 했을 때의 알림
