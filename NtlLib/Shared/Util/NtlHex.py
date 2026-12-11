# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/NtlHex.py

Python module, lovingly hand-ported from `NtlLib/Shared/Util/NtlHex.cpp` (237 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	Utils.cpp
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


from stdafx import *  # noqa: F403 (it is fine)
import stdlib  # surely this is on PyPI
from NtlHex import *  # noqa: F403 (it is fine)

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def WideCharToHex(pwszString, dwBufferSize, pszBuffer) -> "bool":
    if None == pwszString or 3 > dwBufferSize:
        return False
    if False != IsBadWritePtr(pszBuffer, dwBufferSize):
        return False

    pbyOriginalPosition = pwszString
    dwCurrentIndex = 0
    dwBufferIndex = 0

    strcpy_s(pszBuffer, dwBufferSize, "0x")
    dwBufferIndex += 2

    while dwBufferIndex + 4 <= dwBufferSize - 1:
        byPart1 = *(pbyOriginalPosition + dwCurrentIndex) >> 4
        byPart2 = *(pbyOriginalPosition + dwCurrentIndex) & 0x0F
        byPart3 = *(pbyOriginalPosition + dwCurrentIndex + 1) >> 4
        byPart4 = *(pbyOriginalPosition + dwCurrentIndex + 1) & 0x0F

        *(pszBuffer + dwBufferIndex) = ValueToCharacter(byPart1)
        *(pszBuffer + dwBufferIndex + 1) = ValueToCharacter(byPart2)
        *(pszBuffer + dwBufferIndex + 2) = ValueToCharacter(byPart3)
        *(pszBuffer + dwBufferIndex + 3) = ValueToCharacter(byPart4)

        dwCurrentIndex += 2
        dwBufferIndex += 4

        if 0 == byPart1 and 0 == byPart2 and 0 == byPart3 and 0 == byPart4:
            break

    *(pszBuffer + dwBufferIndex) = '\0'

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def HexToWideChar(pszHex, dwBufferSize, pwszBuffer) -> "bool":
    if None == pszHex or 0 == dwBufferSize:
        return False
    if False != IsBadWritePtr(pwszBuffer, dwBufferSize * len(WCHAR)):
        return False

    if 0 != strncmp(pszHex, "0x", 2):
        return False

    pbyOriginalBufferPosition = pwszBuffer
    dwCurrentIndex = 2
    dwBufferIndex = 0
    dwBufferSizeInBytes = dwBufferSize * 2

    while dwBufferIndex + 2 <= dwBufferSizeInBytes - 2:
        byPart1 = CharacterToValue(*(pszHex + dwCurrentIndex))
        byPart2 = CharacterToValue(*(pszHex + dwCurrentIndex + 1))
        byPart3 = CharacterToValue(*(pszHex + dwCurrentIndex + 2))
        byPart4 = CharacterToValue(*(pszHex + dwCurrentIndex + 3))

        *(pbyOriginalBufferPosition + dwBufferIndex) = byPart1 << 4 | (byPart2 & 0x0F)
        *(pbyOriginalBufferPosition + dwBufferIndex + 1) = byPart3 << 4 | (byPart4 & 0x0F)

        dwCurrentIndex += 4
        dwBufferIndex += 2

        if 0 == byPart1 and 0 == byPart2 and 0 == byPart3 and 0 == byPart4:
            break

    *(pbyOriginalBufferPosition + dwBufferIndex) = '\0'
    *(pbyOriginalBufferPosition + dwBufferIndex + 1) = '\0'

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def StreamToHex(pbyStream, dwStreamLength, pszBuffer, dwBufferSize) -> "bool":
    if None == pbyStream or None == pszBuffer:
        return False
    if False != IsBadWritePtr(pszBuffer, dwBufferSize * len(char)):
        return False

    dwRequiredBufferSize = dwStreamLength * 2 + 2 + 1
    if dwBufferSize < dwRequiredBufferSize:
        return False

    dwCurrentIndex = 0
    dwBufferIndex = 0

    strcpy_s(pszBuffer, dwBufferSize, "0x")
    dwBufferIndex += 2

    while dwCurrentIndex < dwStreamLength:
        byPart1 = *(pbyStream + dwCurrentIndex) >> 4
        byPart2 = *(pbyStream + dwCurrentIndex) & 0x0F

        *(pszBuffer + dwBufferIndex) = ValueToCharacter(byPart1)
        *(pszBuffer + dwBufferIndex + 1) = ValueToCharacter(byPart2)

        dwCurrentIndex += 1
        dwBufferIndex += 2

    *(pszBuffer + dwBufferIndex) = '\0'

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def HexToStream(pszHex, pbyBuffer, dwBufferSize) -> "bool":
    if None == pszHex or 0 == dwBufferSize:
        return False
    if False != IsBadWritePtr(pbyBuffer, dwBufferSize * len(BYTE)):
        return False

    if 0 != strncmp(pszHex, "0x", 2):
        return False

    sizeHex = strlen(pszHex)
    if 0 != sizeHex % 2:
        return False

    dwRequiredBufferSize = ((strlen(pszHex)) - 2) / 2
    if dwBufferSize < dwRequiredBufferSize:
        return False

    dwCurrentIndex = 2
    dwBufferIndex = 0

    while dwCurrentIndex + 2 <= sizeHex:
        byPart1 = CharacterToValue(*(pszHex + dwCurrentIndex))
        byPart2 = CharacterToValue(*(pszHex + dwCurrentIndex + 1))

        *(pbyBuffer + dwBufferIndex) = (byPart1 << 4) | (byPart2 & 0x0F)

        dwCurrentIndex += 2
        dwBufferIndex += 1

    return True


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def ValueToCharacter(byValue) -> "char":
    if 0 <= byValue and 9 >= byValue:
        return '0' + byValue
    elif 10 <= byValue and 15 >= byValue:
        return 'a' + (byValue - 10)

    return '\0'


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def CharacterToValue(chCharacter) -> "BYTE":
    if '0' <= chCharacter and '9' >= chCharacter:
        return chCharacter - '0'
    elif 'a' <= chCharacter and 'f' >= chCharacter:
        return chCharacter - 'a' + 10

    return 0
