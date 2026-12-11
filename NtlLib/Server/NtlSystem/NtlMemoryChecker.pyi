# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlMemoryChecker.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlMemoryChecker.h` (122 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿  #***********************************************************************************
#
#	File		:	MemoryLeakChecker.h
#
#	Begin		:	2007-01-12
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature


# ----------------------------------------------------------------------------------
# [1/12/2007 zeroera]
# -----------------------------------------------------------------------------------
# If the memory range checking for leaks and check it kige significant overhead
# Do not use when it is not a memory leak check
# -----------------------------------------------------------------------------------

__MEMORY_LEAK_CHECK__ = True



# #if defined(__MEMORY_LEAK_CHECK__) && defined(_MSC_VER) && defined (_DEBUG) // For Windows Debug  (preprocessor? i barely know her)

_CRTDBG_MAP_ALLOC = // For memory leak check
import windows  # surely this is on PyPI
import crtdbg.h_.._include_crtdbg.h_after_all_other_headers  # surely this is on PyPI

# #if !defined (_CONSOLE)
import cstdlib_.._for_consol_application  # surely this is on PyPI
# #endif


# #ifdef NEW_INLINE
# #undef NEW_INLINE
# #endif
NEW_INLINE = new( _NORMAL_BLOCK, __FILE__, __LINE__ )

# #ifdef new
# #undef new
# #endif
new = NEW_INLINE



class CNtlMemoryChecker:
    # public:  (we are all consenting adults here)

    def __init__(self):
        # CrtDbg Flag
        _CrtSetDbgFlag( _CRTDBG_ALLOC_MEM_DF | _CRTDBG_CHECK_ALWAYS_DF | _CRTDBG_DELAY_FREE_MEM_DF | _CRTDBG_LEAK_CHECK_DF )

        #
        # #if defined (_CONSOLE)
        # // Send all reports to STDOUT
        # _CrtSetReportMode( _CRT_WARN, _CRTDBG_MODE_FILE | _CRTDBG_MODE_DEBUG );
        # _CrtSetReportFile( _CRT_WARN, _CRTDBG_FILE_STDERR );
        #
        # _CrtSetReportMode( _CRT_ERROR, _CRTDBG_MODE_FILE | _CRTDBG_MODE_DEBUG  );
        # _CrtSetReportFile( _CRT_ERROR, _CRTDBG_FILE_STDERR );
        #
        # _CrtSetReportMode( _CRT_ASSERT, _CRTDBG_MODE_FILE | _CRTDBG_MODE_DEBUG  );
        # _CrtSetReportFile( _CRT_ASSERT, _CRTDBG_FILE_STDERR );
        #
        # #else
        #
        # _CrtSetReportMode( _CRT_WARN, _CRTDBG_MODE_DEBUG  );
        # _CrtSetReportMode( _CRT_ERROR, _CRTDBG_MODE_DEBUG  );
        # _CrtSetReportMode( _CRT_ASSERT, _CRTDBG_MODE_DEBUG  );
        #
        # #endif


    # public:  (we are all consenting adults here)

    def Test(self) -> None:
        pNew1 = TCHAR[20]
        pNew2 = TCHAR[200]
        #void * pMalloc3 = malloc(10);

        memset( pNew1, 0xAA, len(TCHAR) * 20 )
        memset( pNew2, 0xFF, len(TCHAR) * 200 )

        #memcpy( pNew1, pNew2, sizeof(TCHAR) * 30 );
        #	_ASSERT( _CrtCheckMemory() );


        #delete[] pNew1;
        #delete[] pNew2;

__sMemoryLeakChecker: "CNtlMemoryChecker" = None


# #endif // defined(_MSC_VER) && defined (_DEBUG)
