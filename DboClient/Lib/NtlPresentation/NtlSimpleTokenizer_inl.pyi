# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlSimpleTokenizer_inl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlSimpleTokenizer.inl` (37 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


def CNtlSimpleTokenizer(a) -> "CNtlSimpleTokenizer .":
    SetString(a)

def __operator__3c_3c__(a) -> "void CNtlSimpleTokenizer .":
    SetString(a)

def __operator__5b_5d__(a) -> "string CNtlSimpleTokenizer .":
    if a >= m_token.size():
        cout << "Error in CTokenizer :: operator []"
        for i in range(0, m_token.size()):
            cerr << m_token[i].c_str()
    return m_token[a]

def NumTokens() -> "int CNtlSimpleTokenizer .":
    return m_token.size()

def SetDelim(self, a) -> None:
    m_cDelim = a

def random(range) -> "int":
    if range==0:
        return 0
    return rand()%range
