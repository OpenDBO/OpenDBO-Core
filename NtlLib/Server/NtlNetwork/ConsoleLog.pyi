# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlNetwork/ConsoleLog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlNetwork/ConsoleLog.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
#***********************************************************************************
#
#	File		:	ConsoleLog.h
#
#	Begin		:	2008-03-18 오전 11:03:20
#
#	Copyright	:	ⓒ NTL-Inc Co. Ltd
#
#	strAuthor	:	Seung Goon. Chi   ( sgpro@ntl-inc.com )
#
#	strDesc		:
#
#***********************************************************************************

#-- include ------------------------------------------------------------------------
import string  # surely this is on PyPI
import iostream  # surely this is on PyPI
import fstream  # surely this is on PyPI
#-----------------------------------------------------------------------------------

class CConsoleLog:

    # public:  (we are all consenting adults here)
    tstring = std.basic_string< TCHAR >

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Create(self, pszFileName) -> None: ...
    def Destroy(self) -> None: ...

    # public:  (we are all consenting adults here)
    def Write(self, ptszData, bIsAutoEnter=True) -> None: ...
    def IsValid(self) -> "bool":
        return m_bIsValid
    def Flush(self) -> None: ...
    # private:  (we are all consenting adults here)
    self.m_pOutFile: "std.ofstream" = None
    self.m_bIsValid: "bool" = None

#end of class ( CConsoleLog )
