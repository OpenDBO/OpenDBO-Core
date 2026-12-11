# -*- coding: utf-8 -*-
"""
NtlLib/Shared/UserDefinedAssert.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/UserDefinedAssert.h` (123 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : UserDefindAssert.h
# Desc       : User Defined Assert Header File
# Begin      :
# Copyright  :
# Author     : June C. Kim (cynis@hotmail.com)
# Update     : 2006. 8. 7
#*****************************************************************************

# #ifndef ___USER_DEFFINED_ASSERT_H___  (preprocessor? i barely know her)
___USER_DEFFINED_ASSERT_H___ = True

#-----------------------------------------------------------------------------
# Pre-Compiler Option Table
#-----------------------------------------------------------------------------


#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

# #include <intrin.h>
import stdio  # surely this is on PyPI
# #include <tchar.h>

from BaseType import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Name Space Table
#-----------------------------------------------------------------------------

def BEGIN_NAMESPACE(uda):


    #-----------------------------------------------------------------------------
    # Type Forward Definition Table
    #-----------------------------------------------------------------------------


    #-----------------------------------------------------------------------------
    # Constant Table
    #-----------------------------------------------------------------------------

    # #ifdef _DEBUG
    ASSERT_MODE = ( ASSERT_MODE_USER_DEFINED_ASSERT )
    # #else //_DEBUG
    ASSERT_MODE = ( ASSERT_MODE_USER_DEFINED_ASSERT )
    # #endif //_DEBUG

    # #ifndef MB_CANCELTRYCONTINUE
    MB_CANCELTRYCONTINUE = MB_ABORTRETRYIGNORE
    IDTRYAGAIN = IDRETRY
    # #endif //MB_CANCELTRYCONTINUE


    ASSERT_MODE_NO_OPERATION = ( 0 )
    ASSERT_MODE_DEFAULT_ASSERT = ( 1 )
    ASSERT_MODE_USER_DEFINED_ASSERT = ( 2 )

    ASSERT_SELECT_MODE_BREAK = ( IDCANCEL )
    ASSERT_SELECT_MODE_RETRY = ( IDTRYAGAIN )
    ASSERT_SELECT_MODE_IGNORE = ( IDIGNORE )

    ASSERT_TEXT_BUFFER_SIZE = ( 512 )

    # #if ( ASSERT_MODE == ASSERT_MODE_USER_DEFINED_ASSERT )
    Assert = lambda  Evaluation : while( (Evaluation) == False and UserDefinedAssert( _T( #Evaluation ), _T( __FILE__ ), __LINE__ ) )
    AssertV = lambda  Evaluation, Description : while( (Evaluation) == False and UserDefinedAssert( _T( Description ), _T( __FILE__ ), __LINE__ ) )
    # #elif ( ASSERT_MODE == ASSERT_MODE_DEFAULT_ASSERT )
    Assert = lambda  Evaluation : ( assert( Evaluation ) )
    AssertV = lambda  Evaluation, Description : ( assert( Evaluation ) )
    # #else
    Assert = lambda  Evaluation : ( (void)0 )
    AssertV = lambda  Evaluation, Description : ( (void)0 )
    # #endif //ASSERT_MODE

    AssertE = lambda  Evaluation : ( Assert( not (Evaluation) ) )


    #=============================================================================
    # Name       : UserDefinedAssert
    # Desc       :
    # Author     :
    #=============================================================================

    def UserDefinedAssert(lptExpression, lptFileName, nLine) -> "bool":
        nResult: "int" = None
        atAssertMessage = [None] * ASSERT_TEXT_BUFFER_SIZE  # was TCHAR[ASSERT_TEXT_BUFFER_SIZE]

        _stprintf_s( atAssertMessage, ASSERT_TEXT_BUFFER_SIZE, _T( "File\t%s\r\nLine\t%d\r\nExpr\t%s" ), lptFileName, nLine, lptExpression )

        nResult = MessageBox( HWND(None), atAssertMessage, _T( "Assert" ), MB_CANCELTRYCONTINUE | MB_ICONSTOP | MB_SYSTEMMODAL )

        if nResult == IDCANCEL:
            __debugbreak()  # old version : _asm{ int 3 }

            return False
        elif nResult == IDTRYAGAIN:
            return True
        else:
            return False

def END_NAMESPACE(uda):
    pass  # TODO(snake): port the rest of this

    # #endif //___USER_DEFFINED_ASSERT_H___

    #*****************************************************************************
    #
    # End of File : UserDefindAssert.cpp
    #
    #*****************************************************************************
