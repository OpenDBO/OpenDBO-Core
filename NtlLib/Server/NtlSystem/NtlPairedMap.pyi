# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlPairedMap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlPairedMap.h` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlPairedMap.h
#
#	Begin		:	2006-11-25
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

import map  # surely this is on PyPI

# template <typename TYPE1, typename TYPE2>  (duck typing has entered the chat)
class CNtlPairedMap:
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass

    def __del__(self):
        pass

    # public:  (we are all consenting adults here)


    def Add(self, val1, val2) -> "bool":
        if False == m_firstList.insert( dict.value_type( val1, val2 ) ).second:
            return False

        if False == m_secondList.insert( dict.value_type( val2, val1 ) ).second:
            m_firstList.erase( val1 )
            return False

        return True


    def RemoveWithFirst(self, val1) -> None:
        dict.iterator it = m_firstList.find( val1 )
        if it != m_firstList.end():
            m_secondList.erase( it.second )

            m_firstList.erase( it )


    def RemoveWithSecond(self, val2) -> None:
        dict.iterator it = m_secondList.find( val2 )
        if it != m_firstList.end():
            m_firstList.erase( it.second )

            m_secondList.erase( it )


    def GetCount(self) -> "DWORD":
        return m_firstList.count()



    # protected:  (we are all consenting adults here)

    def Init(self) -> None:
        pass  # TODO(snake): port the rest of this



    # protected:  (we are all consenting adults here)


    dict m_firstList
    dict m_secondList
