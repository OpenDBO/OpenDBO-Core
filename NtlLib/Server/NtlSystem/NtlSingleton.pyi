# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlSingleton.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlSingleton.h` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlSingleton.h
#
#	Begin		:	2006-01-05 Update 1.9.2016
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# #ifndef __NTLSINGLETON_H__  (preprocessor? i barely know her)
__NTLSINGLETON_H__ = True

from NtlDebug import *  # noqa: F403 (it is fine)

# template <typename TYPE> class CNtlSingleton  (duck typing has entered the chat)
if True:  # scoped block (python does not have those, so here is an if)
    # public:  (we are all consenting adults here)

    m_pInstance: "TYPE" = None

    def CNtlSingleton():
        NTL_ASSERT( None == m_pInstance )

        m_pInstance = TYPE(self)

    virtual ~CNtlSingleton()
        NTL_ASSERT(None != m_pInstance)
        m_pInstance = None


    def instance() -> "TYPE":
        assert(m_pInstance)
        return (*m_pInstance)

    def Instance() -> "TYPE":
        assert(m_pInstance)
        return (*m_pInstance)

    def instance_ptr() -> "TYPE":
        return (m_pInstance)

    def GetInstance() -> "TYPE":
        return (m_pInstance)



# template <typename TYPE> TYPE* CNtlSingleton<TYPE>::m_pInstance = NULL  (duck typing has entered the chat)



# #endif // __NTLSINGLETON_H__
