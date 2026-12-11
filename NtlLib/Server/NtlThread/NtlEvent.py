# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlThread/NtlEvent.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlThread/NtlEvent.cpp` (120 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlEvent.cpp
#
#	Begin		:	2005-11-30
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	Event 동기화 오브젝트 클래스
#
#***********************************************************************************


from stdafx import *  # noqa: F403 (it is fine)
from NtlEvent import *  # noqa: F403 (it is fine)
from NtlThreadException import *  # noqa: F403 (it is fine)

# #if !defined(_WIN32) && !defined(ERROR_TIMEOUT)  (preprocessor? i barely know her)
ERROR_TIMEOUT = 1460 // winerror.h value (Wait() returns it on timeout)
# #endif

#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    super().__init__()  # was a C++ initializer list: 
        pass  # TODO(snake): port the rest of this
    m_hEvent( INVALID_HANDLE_VALUE )
    m_hEvent = .CreateEvent(None, False, False, None)
    if None == m_hEvent:
        rc = GetLastError()
        THROW_THREAD_EXCEPTION(eTHREAD_ERR_EVENT_CREATE, rc)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    if False == CloseHandle( m_hEvent ):
        rc = GetLastError()
        THROW_THREAD_EXCEPTION(eTHREAD_ERR_EVENT_DESTROY, rc)

    m_hEvent = INVALID_HANDLE_VALUE


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Reset(self) -> None:
    if False == ResetEvent( m_hEvent ):
        rc = GetLastError()
        THROW_THREAD_EXCEPTION(eTHREAD_ERR_EVENT_RESET, rc)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Wait(self) -> None:
    if WAIT_FAILED == WaitForSingleObject( m_hEvent, INFINITE ):
        rc = GetLastError()
        THROW_THREAD_EXCEPTION(eTHREAD_ERR_EVENT_WAIT, rc)


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Wait(self, millisecs) -> "int":
    rc = NO_ERROR
    status = WaitForSingleObject( m_hEvent, millisecs )

    if WAIT_TIMEOUT == status:
        rc = ERROR_TIMEOUT
    elif WAIT_FAILED == status:
        rc = GetLastError()
        THROW_THREAD_EXCEPTION(eTHREAD_ERR_EVENT_WAIT, rc)

    return rc


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Notify(self) -> None:
    if not SetEvent( m_hEvent ):
        rc = GetLastError()
        THROW_THREAD_EXCEPTION(eTHREAD_ERR_EVENT_NOTIFY, rc)
