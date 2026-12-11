# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWorldPropUtil.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWorldPropUtil.cpp` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from NtlWorldPropUtil import *  # noqa: F403 (it is fine)


def __init__(self):
    for i in range(0, 16):
        m_strPropName[i] = ""
        m_rgbaPropColor[i].alpha = 255
        m_rgbaPropColor[i].red = 255
        m_rgbaPropColor[i].green = 255
        m_rgbaPropColor[i].blue = 255

def __del__(self):
    pass  # TODO(snake): port the rest of this

def LoadIni(self, strFilePath) -> None:
    acWorkingDir = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, acWorkingDir)

    acResult = [ 0, ]

    RwInt32 iRed, iGreen, iBlue
    for i in range(0, 16):
        acKeyName = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]

        sprintf_s(acKeyName, NTL_MAX_DIR_PATH, "property%.2d", i)
        .GetPrivateProfileString("property", acKeyName, "error", acResult, NTL_MAX_DIR_PATH, strFilePath.c_str())
        m_strPropName[i] = acResult

        sprintf_s(acKeyName, NTL_MAX_DIR_PATH, "color%.2d", i)
        .GetPrivateProfileString("color", acKeyName, "255,255,255", acResult, NTL_MAX_DIR_PATH, strFilePath.c_str())
        sscanf_s(acResult, "%d,%d,%d", iRed, iGreen, iBlue)

        m_rgbaPropColor[i].red = RwUInt8(iRed)
        m_rgbaPropColor[i].green= RwUInt8(iGreen)
        m_rgbaPropColor[i].blue = RwUInt8(iBlue)

    .GetPrivateProfileString("color", "colorintersec", "255,255,255", acResult, NTL_MAX_DIR_PATH, strFilePath.c_str())
    sscanf_s(acResult, "%d,%d,%d", iRed, iGreen, iBlue)
    m_rgbaPropColorIntersection.red = RwUInt8(iRed)
    m_rgbaPropColorIntersection.green = RwUInt8(iGreen)
    m_rgbaPropColorIntersection.blue = RwUInt8(iBlue)

    .SetCurrentDirectory(acWorkingDir)
