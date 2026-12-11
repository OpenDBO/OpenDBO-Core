# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSMemIO.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSMemIO.cpp` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSMemIO import *  # noqa: F403 (it is fine)


def __init__(self, pBuf, nBufSize):
    m_pBuf = pBuf
    m_nBufSize = nBufSize

    m_nCurPos = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Read(self, pData, nSize) -> "bool":
    if m_nCurPos + nSize > m_nBufSize:
        return False

    memcpy( pData, m_pBuf[m_nCurPos], nSize )

    m_nCurPos += nSize

    return True
