# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/NtlEventPatcher.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Launcher/NtlEventPatcher.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlEventPatcher.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2007. 2. 6.
# Abstract		:
#
# Desc         : Patch 중 발생 하는 Event
#
# pragma once: Python only imports a module once, so this is now a feature
from DataType import *  # noqa: F403 (it is fine)

EVENT_PH_ID_START = (LAUNCHER_EVENT_USER + 50000)

EVENT_PH_RT_WARNING_MESSAGE_HEADER = (1001 + EVENT_PH_ID_START)
EVENT_PH_RT_WARNING_MESSAGE_TEXT = (1002 + EVENT_PH_ID_START)
EVENT_PH_RT_ERROR_MESSAGE_HEADER = (1003 + EVENT_PH_ID_START)
EVENT_PH_RT_ERROR_MESSAGE_TEXT = (1004 + EVENT_PH_ID_START)
EVENT_PH_RT_COMPLETE_THIS_FILE = (1005 + EVENT_PH_ID_START) //% complete self file
EVENT_PH_RT_NUMBER_OF_FILES = (1006 + EVENT_PH_ID_START)

EVENT_PH_RT_FILE_PATCH_START = (1007 + EVENT_PH_ID_START)
EVENT_PH_RT_CURRENT_FILE_PATCH_COMPLETE = (1008 + EVENT_PH_ID_START)
EVENT_PH_RT_PROGRESS_MESSAGE = (1009 + EVENT_PH_ID_START)

EVENT_PH_PENDING_DESTROY = (5001 + EVENT_PH_ID_START)
EVENT_PH_DEFAULT_MSG_PUMP = (5002 + EVENT_PH_ID_START)


@dataclass  # was a struct
class EventPHTextMsg:
    self.pszMessage: "char" = None

@dataclass  # was a struct
class EventPHCompleteThisFileMsg:
    self.uiComplete: "int" = None

@dataclass  # was a struct
class EventPHNumberOfFilesMsg:
    self.nNumberOfFiles: "int" = None
