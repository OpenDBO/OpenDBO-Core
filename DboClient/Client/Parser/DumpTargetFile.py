# -*- coding: utf-8 -*-
"""
DboClient/Client/Parser/DumpTargetFile.py

Python module, lovingly hand-ported from `DboClient/Client/Parser/DumpTargetFile.cpp` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DumpTargetFile import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)

def __init__(self):
    strncpy_s(m_pcFileName, "dbodump.txt", 250)
    m_pcFileName[249] = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Active(self, bActive) -> None:
    CNtlDumpTarget.Active(bActive)


def Dump(self) -> None:
    if not IsActive():
        return

    fp = None

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
    if fopen_s(fp, m_pcFileName, "a+") != 0:
        return
    # #else
    fp = fopen(m_pcFileName, "a+")
    if fp == None:
        return
    # #endif

    pData = GetStream()
    iLen = strlen(pData)
    fwrite(pData, len(char) * iLen, 1, fp)
    fclose(fp)

    CNtlDumpTarget.Dump()

def SetDumpFileName(self, pcFileName) -> None:
    strncpy_s(m_pcFileName, pcFileName, 250)
    m_pcFileName[249] = None
