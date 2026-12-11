# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlLocalize/NtlLocalizeDef.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlLocalize/NtlLocalizeDef.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlLocalizeDef.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2007. 3. 19
# Abstract		: Localizing에 따른 정의.
#
# Desc         :
#


# #ifndef __NTL_LOCALIZEDEF__  (preprocessor? i barely know her)
__NTL_LOCALIZEDEF__ = True


#-------------------------------------------------------------------------
# Localizing 인식자 정의
#-------------------------------------------------------------------------

# localize tupe.
NTL_LOCALIZE_DEV = 0x01 // 개발자
NTL_LOCALIZE_GLOBAL = 0x02 // 개발자

# localize config data
MAX_LOCAL_ADDR = 32
MAX_LOCAL_USER_IDPW = 32
MAX_CP_DATA = 2048

class UCPData:
    self.chData = [None] * MAX_CP_DATA  # was char[MAX_CP_DATA]
    self.chCJData = [None] * MAX_CP_DATA  # was char[MAX_CP_DATA]

@dataclass  # was a struct
class _SLocalConfig:
    self.byLocalType: "char" = None
    self.chAddr = [None] * MAX_LOCAL_ADDR  # was char[MAX_LOCAL_ADDR]
    self.uiPort: "int" = None
    self.uCP: "UCPData" = None




# #endif
