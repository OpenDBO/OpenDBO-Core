# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/resource.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Launcher/resource.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#{{NO_DEPENDENCIES}}
# Microsoft Visual C++ generated include file.
# Used by Launcher.rc
#
IDM_ABOUTBOX = 0x0010
IDD_ABOUTBOX = 100
IDS_ABOUTBOX = 101
IDD_LAUNCHER_DIALOG = 102
IDR_MAINFRAME = 128
IDB_BACK = 130
IDB_CLOSE_DOWN = 131
IDB_CLOSE_FOC = 132
IDB_PROGRESS = 134
IDB_START_DISABLE = 135
IDB_START_DOWN = 136
IDB_START_FOC = 137
IDB_START_UP = 138
IDB_CLOSE_UP = 141
IDB_HTTP_BACK = 142
IDC_PROGRESS_FILE_DOWN = 1001
IDC_PROGRESS_FILE_PATCH = 1002
IDC_STATIC_FILE_DOWN = 1003
IDC_STATIC_FILE_PATCH = 1004
IDC_EXPLORER_INFORMATION = 1007
IDC_BUTTON_GAME_START = 1008
IDC_BUTTON_CANCEL = 1010
IDC_STATIC_ERROR = 1011
IDC_STATIC_LOG = 1013
IDC_STATIC_PATCH = 1014

# Next default values for new objects
#
# #ifdef APSTUDIO_INVOKED  (preprocessor? i barely know her)
# #ifndef APSTUDIO_READONLY_SYMBOLS
_APS_NEXT_RESOURCE_VALUE = 143
_APS_NEXT_COMMAND_VALUE = 32771
_APS_NEXT_CONTROL_VALUE = 1015
_APS_NEXT_SYMED_VALUE = 104
# #endif
# #endif
