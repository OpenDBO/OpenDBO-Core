# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/ChatDefine.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Gui/ChatDefine.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: ChatDefine.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 7. 2
# Abstract		:
#
# Desc			:

# pragma once: Python only imports a module once, so this is now a feature


CHATGUI_COLOR_GLOBAL = RGB(255,255,255)
CHATGUI_COLOR_WHISPER = RGB(107,246,169)
CHATGUI_COLOR_PARTY = RGB(99,227,255)
CHATGUI_COLOR_GUILD = RGB(255,156,90)
CHATGUI_COLOR_SHOUT = RGB(255,219,71)
CHATGUI_COLOR_SYSTEM_WARN = RGB(255,119,153)
CHATGUI_COLOR_SYSTEM_NOTICE = RGB(213,255,83)
CHATGUI_COLOR_TRADE = RGB(231,159,255)
CHATGUI_COLOR_FIND_PARTY = RGB(179, 102, 255)
CHATGUI_COLOR_RAID = RGB(255, 140, 102)

CHAT_DISP_MINIMUM_WIDTH = 290
CHAT_DISP_MINIMUM_HEIGHT = 95
CHAT_DISP_MAXIMUM_WIDTH = 512 // ChatDisplay.frm의 outputDisplay의 넓이보다 크면 안된다
CHAT_DISP_MAXIMUM_HEIGHT = 512 // ChatDisplay.frm의 outputDisplay의 높이보다 크면 안된다

CHAT_DISP_LINE_GAP = 2
CHAT_DISP_MAX_LINE = 50

class eChatType(IntEnum):
    CHAT_TYPE_GENERAL = auto()
    CHAT_TYPE_TRADE = auto()
    CHAT_TYPE_FIND_PARTY = auto()
    CHAT_TYPE_GUILD = auto()
    CHAT_TYPE_PARTY = auto()
    CHAT_TYPE_WHISPER = auto()
    CHAT_TYPE_SHOUT = auto()
    #	CHAT_TYPE_RAID,

    NUM_NET_CHAT_TYPE = auto()

    # HelpText by user command. It has nothing to do with server messages.
    CHAT_TYPE_SYSTEM = NUM_NET_CHAT_TYPE
    CHAT_TYPE_NOTIFY = auto()

    CHAT_TYPE_COMBAT = 10

    NUM_ALL_CHAT_TYPE = auto()

    CHAT_SHORTCUT = auto()  # command

    INVALID_CHAT_TYPE = auto()


CChatDisplayGui = object  # forward declaration (python: "what is a forward declaration")

LIST_NOTIFY = list
ITER_NOTIFY = list.iterator
