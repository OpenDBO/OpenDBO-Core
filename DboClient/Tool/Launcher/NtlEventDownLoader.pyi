# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/NtlEventDownLoader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Launcher/NtlEventDownLoader.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlEventDonwLoader.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2007. 2. 6.
# Abstract		:
#
# Desc         : DownLoad 중에 발생하는 Event
#
# pragma once: Python only imports a module once, so this is now a feature
from DataType import *  # noqa: F403 (it is fine)
EVENT_DL_ID_START = (LAUNCHER_EVENT_USER + 0)

EVENT_DL_COMPLETE_THIS_FILE = (1000 + EVENT_DL_ID_START)
EVENT_DL_PENDING_DESTORY = (1001 + EVENT_DL_ID_START)

EVENT_DL_ERROR_SERVER_CONNECT = (2001 + EVENT_DL_ID_START)
EVENT_DL_ERROR_SERVER_FILE_DOWN = (2002 + EVENT_DL_ID_START)

EVENT_DL_DEAFULT_MSG_PUMP = (2003 + EVENT_DL_ID_START)

@dataclass  # was a struct
class EventDLCompleteThisFileMsg:
    self.uiFileSize: "int" = None
    self.uiComplete: "int" = None
    self.pszFileName: "char" = None

@dataclass  # was a struct
class EventDLTextMsg:
    self.pszMessage: "char" = None
