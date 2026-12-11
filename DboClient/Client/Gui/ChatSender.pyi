# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ChatSender.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/ChatSender.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: ChatSender.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 7. 2
# Abstract		:
#
# Desc			: 채팅 GUI를 통해서 입력받은 문자열의 파싱과 채팅 서버로 전송

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# dbo
from ChatDefine import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

CChatGui = object  # forward declaration (python: "what is a forward declaration")
CNtlSobActionSkill = object  # forward declaration (python: "what is a forward declaration")

sCHAT_COMMAND_TBLDAT = object  # forward declaration (python: "what is a forward declaration")


class CChatSender:
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sSOCIAL_ACTION:
        self.pSobActionSkill: "CNtlSobActionSkill" = None
        self.pCHAT_COMMAND_TBLDAT: "sCHAT_COMMAND_TBLDAT" = None

    # 실제로 명령어를 통해서 소셜 액션을 쓰는 일은 드물 것이라 생각이 되어
    # 소셜 명령어를 키로 하는 멀티맵을 사용하여 자료구조를 정의하지 않았다
    MAP_SOCIAL_ACTION = dict

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, pChatGui) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def RegSocialAction(self, pSobActionSkill) -> "VOID": ...
    def UnregAllSocialAction(self) -> "VOID": ...

    def InputText(self, pwcText) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def Process_Send(self, pwcText) -> "VOID": ...
    def Process_Parsing(self, wstrOutputText, pInputText, bySendWorkType) -> "eChatType": ...

    # public:  (we are all consenting adults here)

    def HaveShortCut(self, wstrOutput, wstrOriginal, strShortcutStringIndex, strLocalShortcutStringIndex) -> "RwBool": ...

    # protected:  (we are all consenting adults here)

    def GetSocialActionHandle(self, wstrOriginal) -> "SERIAL_HANDLE": ...

    # protected:  (we are all consenting adults here)
    self.m_pChatGui: "CChatGui" = None
    self.m_wstrLastUserName: "str" = None  # 최근 귓속말을 받은 유저네임.
    self.m_mapSocialAction: "MAP_SOCIAL_ACTION" = None
