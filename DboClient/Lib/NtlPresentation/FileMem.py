# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/FileMem.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/FileMem.cpp` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)

from FileMem import *  # noqa: F403 (it is fine)

def __init__(self):
    m_pFileMem = None
    m_MemSize = 0
    m_pFile = None

def __del__(self):
    Free()

def Free(self) -> "VOID":
    if m_pFileMem:
        RwFree(m_pFileMem)
        m_pFileMem = None

def Load(self, _pFilePath, _pFileMode) -> "RwBool":
    if fopen_s(m_pFile, _pFilePath, _pFileMode):
        DBO_TRACE(False, "file open failed. (" << _pFilePath << ")")
        return False
    else:
        m_MemSize = _filelength(_fileno(m_pFile))
        if m_MemSize == -1:
            DBO_TRACE(False, "CFileMem::Load, file length is -1.")
            fclose(m_pFile)
            return False
        else:
            m_pFileMem = BYTE(RwRealloc(m_pFileMem, m_MemSize, rwMEMHINTDUR_GLOBAL))
            fread(m_pFileMem, m_MemSize, 1, m_pFile)

        fclose(m_pFile)

    return True

def Save(self) -> "RwBool":
    if not m_pFile or not m_MemSize or not m_pFileMem or m_MemSize == -1 or _filelength(_fileno(m_pFile)) != m_MemSize:
        DBO_TRACE(False, "CFileMem::Save, exception handled.")
        return False

    fwrite(m_pFileMem, m_MemSize, 1, m_pFile)

    return True

def Update(self, _FileSize) -> "RwBool":
    if m_MemSize != _FileSize:
        m_pFileMem = BYTE(RwRealloc(m_pFileMem, _FileSize, rwMEMHINTDUR_GLOBAL))
    else:
        return False

    return True

def GetDat(self) -> "BYTE":
    return m_pFileMem

def SetDat(self, _MemPos, _MemSize, pDat) -> "RwBool":
    CopyMemory(m_pFileMem[_MemPos], pDat, _MemSize)

    return True
