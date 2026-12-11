# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/NtlHex.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/NtlHex.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#***********************************************************************************
#
#	File		:	Utils.h
#
#	Begin		:	2006-03-24
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:
#
#	Desc		:
#
#***********************************************************************************

def WideCharToHex(pwszString, dwBufferSize, pszBuffer) -> "bool": ...

def HexToWideChar(pszHex, dwBufferSize, pwszBuffer) -> "bool": ...

# --------------------------------------------------------------------------------
# StreamToHex
#
# 결과에 terminating null('\0')을 붙입니다.
# A terminating null character('\0') will be added to the result.
# --------------------------------------------------------------------------------
# HexToStream
#
# Stream에는 terminating null의 개념이 없으므로 결과에 '\0'을 붙이지 않습니다.
# '\0' will NOT be added to the result since stream isn't supposed to have terminating null.
# --------------------------------------------------------------------------------
# by YOSHIKI(2007-02-28)
# --------------------------------------------------------------------------------
def StreamToHex(pbyStream, dwStreamLength, pszBuffer, dwBufferSize) -> "bool": ...

def HexToStream(pszHex, pbyBuffer, dwBufferSize) -> "bool": ...


def ValueToCharacter(byValue) -> "char": ...

def CharacterToValue(chCharacter) -> "BYTE": ...
