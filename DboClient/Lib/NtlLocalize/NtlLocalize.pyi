# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlLocalize/NtlLocalize.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlLocalize/NtlLocalize.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlLocalize.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2007. 3. 19
# Abstract		: Localizing에 따른 정의.
#
# Desc         :
#

#----------------------------------------
# DBO Launcher에서의 함수의 실행 순서
#----------------------------------------

# 1. Local_Init();
# 2. Local_DetectData();
# 3. Local_DBOEncryptConfig();
# 4. DBO Client 실행할 때 command에 DBO encrypt config data를 넣어준다.
# 5. Local_Terminate();


#----------------------------------------
# DBO client 에서의 함수의 실행 순서
#----------------------------------------

# 1. Local_Init();
# 2. Local_DBODecryptConfig();  command에서의 값을 넣어준다.
# 3. Local_Terminate();


# #ifndef __NTL_LOCALIZE__  (preprocessor? i barely know her)
__NTL_LOCALIZE__ = True

from NtlLocalizeDef import *  # noqa: F403 (it is fine)

def Local_Init() -> None: ...
def Local_Terminate() -> None: ...

def Local_GetType() -> "char": ...
def Local_GetConfig() -> "SLocalConfig": ...

# Localizing data 검출.(launcher로 넘어오는 decrypt key)
def Local_DetectData(pKey) -> "bool": ...


# DBO data make
def Local_DBOEncryptConfig() -> "char": ...
def Local_DBODecryptConfig(pConfig) -> "bool": ...


# #endif
