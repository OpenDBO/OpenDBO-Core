# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/GroupChatManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/GroupChatManager.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: GroupChatManager.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 10. 17
# Abstract		:
#
# Desc			: 그룹 채팅 관리자

# pragma once: Python only imports a module once, so this is now a feature

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGui import *  # noqa: F403 (it is fine)

CGroupChatGui = object  # forward declaration (python: "what is a forward declaration")

class CGroupChatManager(CNtlPLGui, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    MAP_CHATGUI = dict

    def __init__(self, pName): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...

    def SwitchDialog(self, bOpen) -> "RwInt32": ...

    def AddText(self, byChatType, pwcText) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def __init__(self):
        pass
    def HandleEvents(self, msg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
