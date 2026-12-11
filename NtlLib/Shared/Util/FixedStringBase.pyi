# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/FixedStringBase.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/FixedStringBase.h` (117 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : FixedStringBase.h
# Desc       :
# Author     : June C. Kim (cynis@hotmail.com)
# Update     : 2007. 1. 18
#*****************************************************************************

# #ifndef ___FIXED_STRING_BASE_H___  (preprocessor? i barely know her)
___FIXED_STRING_BASE_H___ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------

##define _DEBUG_STRING_
_FAST_COMPARE_ = True
##define _NULL_TEST_

##define Assert( VAL )								(void)0


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

import list  # surely this is on PyPI
from ...NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
using list

from BaseType import *  # noqa: F403 (it is fine)
from UserDefinedAssert import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Name Space Table
#-----------------------------------------------------------------------------

def BEGIN_NAMESPACE(str):


    #-----------------------------------------------------------------------------
    # Type Forward Definition Table
    #-----------------------------------------------------------------------------


    #-----------------------------------------------------------------------------
    # Constant Table
    #-----------------------------------------------------------------------------

    NULL_CHAR = _T( '\0' )

    # #ifdef _NULL_TEST_
    NULL_STRING = _T( "(Null)\0" )
    # #else
    NULL_STRING = _T( "\0" )
    # #endif //_NULL_TEST_

    LINE_FEED_CHAR = _T( '\n' )
    LINE_FEED_STRING = _T( "\n" )

    ANSI_INDEX_EXTEND_SET = ( 128 )
    ANSI_INDEX_ALPHABET_UPPERCASE_A = ( 65 )
    ANSI_INDEX_ALPHABET_UPPERCASE_Z = ( 90 )
    ANSI_INDEX_ALPHABET_LOWERCASE_A = ( 97 )
    ANSI_INDEX_ALPHABET_LOWERCASE_Z = ( 122 )
    ANSI_INDEX_OFFSET_UPPERCASE_TO_LOWERCASE = ( 32 )

    MAX_NUMBER_LENGTH = ( 32 )

    FIXED_STRING_SEARCH_FAIL = ( 0xFFFFFFFF )

    FIXED_STRING_SEPARATORS_DEFAULT_A = " ;\t\r\n\0"
    FIXED_STRING_SEPARATORS_DEFAULT_W = NTL_W(" ;\t\r\n\0")
    FIXED_STRING_TEXT_INDICATOR_DEFAULT_A = "\"\0"
    FIXED_STRING_TEXT_INDICATOR_DEFAULT_W = NTL_W("\"\0")
    FIXED_STRING_COMMENT_INDICATOR_DEFAULT_A = "//\0"
    FIXED_STRING_COMMENT_INDICATOR_DEFAULT_W = NTL_W("//\0")

    C_STRING_LIST_POSITION_FRONT = ( 0 )
    C_STRING_LIST_POSITION_BACK = ( 0xFFFFFFFF )


    #-----------------------------------------------------------------------------
    # Type Definition Table
    #-----------------------------------------------------------------------------

    class EFixedStringListParseState(IntEnum):
        E_FIXED_STRING_LIST_PARSE_STATE_NONE = auto()
        E_FIXED_STRING_LIST_PARSE_STATE_BEGIN_COMMENT = auto()
        E_FIXED_STRING_LIST_PARSE_STATE_IN_COMMENT = auto()
        E_FIXED_STRING_LIST_PARSE_STATE_END_COMMENT = auto()
        E_FIXED_STRING_LIST_PARSE_STATE_BEGIN_STRING = auto()
        E_FIXED_STRING_LIST_PARSE_STATE_BEGIN_STRING_PRE = auto()
        E_FIXED_STRING_LIST_PARSE_STATE_IN_STRING = auto()
        E_FIXED_STRING_LIST_PARSE_STATE_END_STRING = auto()
        E_FIXED_STRING_LIST_PARSE_STATE_END_STRING_POST = auto()
        E_FIXED_STRING_LIST_PARSE_STATE_BEGIN_TEXT = auto()
        E_FIXED_STRING_LIST_PARSE_STATE_IN_TEXT = auto()
        E_FIXED_STRING_LIST_PARSE_STATE_END_TEXT = auto()
        E_FIXED_STRING_LIST_PARSE_STATE_COUNT = auto()


#-----------------------------------------------------------------------------
# Macro, Inline & Template Function Table
#-----------------------------------------------------------------------------

def END_NAMESPACE(str):
    pass  # TODO(snake): port the rest of this

    # #endif //___FIXED_STRING_BASE_H___

    #*****************************************************************************
    #
    # End of File : FixedStringBase.h
    #
    #*****************************************************************************
