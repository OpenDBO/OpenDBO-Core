# -*- coding: utf-8 -*-
"""
DboShared/NtlShared2/NtlRandom.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlShared2/NtlRandom.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlRandom.h
#
#	Begin		:	2006-11-20
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************


# pragma once: Python only imports a module once, so this is now a feature

from math import *  # noqa: F403 (it is fine)

def NtlRandInit(time) -> None: ...
def NtlRand() -> "int": ...

def RandomRange(nMinVal, nMaxVal) -> "int": ...
def RandomRangeU(dwMinVal, dwMaxVal) -> "DWORD": ...
def RandomRangeF(fMinVal, fMaxVal) -> "float": ...

def Dbo_CheckProbability(nProbability) -> "bool": ...  # in percent
def Dbo_CheckProbabilityF(fProbability) -> "bool": ...  # in percent

def IsBiggerBy(one, two) -> "bool": ...
