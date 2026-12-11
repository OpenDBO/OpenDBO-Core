# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ChatOptionGui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/ChatOptionGui.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: ChatOptionGui.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 7. 1
# Abstract		:
#
# Desc			: 채팅에 관련된 옵션을 제공하는 GUI

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presetation
from NtlPLGui import *  # noqa: F403 (it is fine)

# simulation
from NtlSLDef import *  # noqa: F403 (it is fine)

# dbo
from ChatDefine import *  # noqa: F403 (it is fine)
from ChatGui import *  # noqa: F403 (it is fine)

class CChatOptionGui(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self, pChatGui) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def EnableCatting(self, eType, bEnable) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    def OnClicked_CloseButton(self, pComponent) -> "VOID": ...
    def OnClicked_ChatTypeButton(self, pComponent) -> "VOID": ...
    def OnClicked_ToggleQuickButton(self, pComponent, bToggled) -> "VOID": ...
    def OnClicked_CommandButton(self, pComponent) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_slotCloseButton: "gui.CSlot" = None
    self.m_slotChatTypeButton = [None] * NUM_NET_CHAT_TYPE  # was gui.CSlot[NUM_NET_CHAT_TYPE]
    self.m_slotToggleQuickButton = [None] * NUM_NET_CHAT_TYPE  # was gui.CSlot[NUM_NET_CHAT_TYPE]
    self.m_slotCommand: "gui.CSlot" = None

    self.m_pCloseButton: "gui.CButton" = None
    self.m_pChatTypeButton = [None] * NUM_NET_CHAT_TYPE  # was gui.CButton[NUM_NET_CHAT_TYPE]  #/< 채팅 타입 선택 버튼
    self.m_pToggleQuickButton = [None] * NUM_NET_CHAT_TYPE  # was gui.CButton[NUM_NET_CHAT_TYPE]  #/< 퀵버튼 등록 버튼
    self.m_pCommandButton: "gui.CButton" = None  #/< 명령어 버튼

    self.m_pTitle: "gui.CStaticBox" = None  #/< 다이얼로그 제목
    self.m_pShoutcut = [None] * NUM_NET_CHAT_TYPE  # was gui.CStaticBox[NUM_NET_CHAT_TYPE]  #/< 단축키 표시
    self.m_pShoutcutExplain = [None] * NUM_NET_CHAT_TYPE  # was gui.CStaticBox[NUM_NET_CHAT_TYPE]  #/< 단축키 설명
    self.m_pstbCommandShortcutExplain: "gui.CStaticBox" = None
    self.m_pCommand: "gui.CStaticBox" = None  #/< 명령어 설명

    self.m_pChatGui: "CChatGui" = None
