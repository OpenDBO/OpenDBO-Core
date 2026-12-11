# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlException.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlException.h` (66 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlException.h
#
#	Begin		:	2005-11-30
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	Exception handling class
#
#***********************************************************************************

# #ifndef __NTLEXCEPTION_H__  (preprocessor? i barely know her)
__NTLEXCEPTION_H__ = True

from NtlString import *  # noqa: F403 (it is fine)
import stdio  # surely this is on PyPI

THROW_EXCEPTION = lambda s: throw CNtlException(__FILE__, __LINE__, __FUNCTION__, s)

class CNtlException:
    # public:  (we are all consenting adults here)
    #
    def __init__(self, filename, line, func, strWhat):
        super().__init__()  # was a C++ initializer list: m_strFile(filename), m_iLine(line), m_strFunc(func), m_strWhat(strWhat)

        #
        def __del__(self):
            pass


        #
        def Dump(self, fp=stderr) -> None:
            fprintf(fp, "EXCEPTION : [%s] in file %s [Line:%d] [Func:%s]\n", GetWhat(), GetFile(), GetLine(), GetFunc())

    #
    def GetFile(self) -> "char":
        return m_strFile.c_str()

    #
    def GetLine(self) -> "int":
        return m_iLine

    #
    def GetFunc(self) -> "char":
        return m_strFunc.c_str()

    #
    def GetWhat(self) -> "char":
        return m_strWhat.c_str()


    # protected:  (we are all consenting adults here)

    self.m_strFile: "CNtlString" = None

    self.m_iLine: "int" = None

    self.m_strFunc: "CNtlString" = None

    self.m_strWhat: "CNtlString" = None


# #endif // __NTLEXCEPTION_H__
