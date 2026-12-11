# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSScrStream.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSScrStream.cpp` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSScrStream import *  # noqa: F403 (it is fine)
from NtlTSScrParser import *  # noqa: F403 (it is fine)
from NtlTSScrSaver import *  # noqa: F403 (it is fine)


#
# Script stream



def __init__(self, pFactory, strFileName, pBuff=0*/, nSize=0*/):
    super().__init__()  # was a C++ initializer list: m_pFactory( pFactory ),
    m_strFileName( strFileName ),
m_pBuff( pBuff ),
m_nSize( nSize )

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetObjList(self) -> "list":
    return m_defObjList

def Load(self) -> "bool":
    CNtlTSScrParser clParser( m_pFactory )

    if m_pBuff and 0 != m_nSize:
        return clParser.Parsing( m_strFileName, m_pBuff, m_nSize, m_defObjList )
    else:
        return clParser.Parsing( m_strFileName, m_defObjList )

def Save(self, defObjList) -> "bool":
    CNtlTSScrSaver clSaver( m_pFactory )
    return clSaver.Save( m_strFileName, defObjList )
