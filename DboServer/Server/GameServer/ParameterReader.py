# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ParameterReader.py

Python module, lovingly hand-ported from `DboServer/Server/GameServer/ParameterReader.cpp` (156 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ParameterReader import *  # noqa: F403 (it is fine)



def __init__(self):
    AddSeparator(" ")
    AddSeparator("\"")

def __del__(self):
    pass  # TODO(snake): port the rest of this



def GetString(self, nLoc) -> "str":
    if m_listParameter.size() > nLoc:
        it = m_listParameter.begin()

        for j in range(0, nLoc):
            it += 1

        return *it

    return None

def GetNumber(self, nLoc) -> "CParameterReader.sNUMBER":
    rNumber = GetString(nLoc)

    if rNumber.size():
        if CStringSeparator.IsFloat(rNumber):
            sNUMBER num(True, std.atof(rNumber.c_str()))
            return num
        else:
            sNUMBER num(False, -99.999)
            return num

    sNUMBER num(False, 0.0)
    return num


def Analyze(self, itToken) -> "bool":
    strToken = *itToken

    match m_eReadState:
        case READ_STATE_START:
            if strcmp("\"", strToken.c_str()):
                if strcmp(" ", strToken.c_str()):
                    m_listParameter.push_back(strToken)
                    m_eReadState = READ_STATE_WORD
                else:
                    m_eReadState = READ_STATE_SPACE
            else:
                m_eReadState = READ_STATE_STRING_START
        break
        case READ_STATE_WORD:
            if not strcmp("\"", strToken.c_str()):
                return False

            if strcmp(" ", strToken.c_str()):
                return False

            m_eReadState = READ_STATE_SPACE
        break
        case READ_STATE_STRING_START:
            if strcmp("\"", strToken.c_str()):
                m_strString.operator+=(strToken.c_str())
            else:
                m_listParameter.push_back(m_strString)
                m_strString.clear()
                m_eReadState = READ_STATE_STRING_END
        break
        case READ_STATE_STRING_END:
            if not strcmp("\"", strToken.c_str()):
                return False

            if strcmp(" ", strToken.c_str()):
                return False

            m_eReadState = READ_STATE_SPACE
        break
        case READ_STATE_SPACE:
            if strcmp("\"", strToken.c_str()):
                if strcmp(" ", strToken.c_str()):
                    m_listParameter.push_back(strToken)
                    m_eReadState = READ_STATE_WORD
                else:
                    m_eReadState = READ_STATE_SPACE
            else:
                m_eReadState = READ_STATE_STRING_START
        break

        case _:
            break

    return True


def Analyze(self, strBuffer) -> "bool":
    if Separate(strBuffer):
        m_eReadState = READ_STATE_START

        for T in :iterator it = m_listToken.begin(); it != m_listToken.end(); it += 1:
            if not Analyze(it):
                return False

        return True

    return False
