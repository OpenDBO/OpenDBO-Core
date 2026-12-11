# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlReport.py

Python module, lovingly hand-ported from `DboShared/NtlShared2/NtlReport.cpp` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlReport import *  # noqa: F403 (it is fine)


const sGM_REPORT_CONTENT g_aGM_REPORT_TYPE[GM_REPORT_TYPE_COUNT] =











def GetCategory(eGMReportType) -> "BYTE":
    return g_aGM_REPORT_TYPE[eGMReportType].category
