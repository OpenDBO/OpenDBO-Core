# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/UserDefinedAssert.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/UserDefinedAssert.h` (137 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#////////////////////////////////////////////////////////////////////////////
#
# UserAssert.h : User-Defined Assert Header File
#
#        Programmed by June C. Kim (cynis@hotmail.com)
#
#        Last Update 2003.6.30
#
#/////////////////////////////////////////////////////////////////////////////

# #ifndef _USER_DEFFINED_ASSERT_H_  (preprocessor? i barely know her)
_USER_DEFFINED_ASSERT_H_ = True

#////////////////////////
# Compile Option Table //
#////////////////////////

#////////////////
# Header Table //
#////////////////

#//////////////////
# Constant Table //
#//////////////////

# #ifndef MB_CANCELTRYCONTINUE
MB_CANCELTRYCONTINUE = MB_ABORTRETRYIGNORE
# #endif //MB_CANCELTRYCONTINUE

# #ifndef IDTRYAGAIN
IDTRYAGAIN = IDRETRY
# #endif //IDTRYAGAIN

ASSERT_MODE_NO_OPERATION = ( 0 )
ASSERT_MODE_DEFAULT_ASSERT = ( 1 )
ASSERT_MODE_USER_DEFINED_ASSERT = ( 2 )

ASSERT_OUTPUT_MODE_DIALOG = ( 1 )
ASSERT_OUTPUT_MODE_LOG = ( 2 )
ASSERT_OUTPUT_MODE_ALL = ( ASSERT_OUTPUT_MODE_DIALOG | ASSERT_OUTPUT_MODE_LOG )

ASSERT_SELECT_MODE_BREAK = ( IDCANCEL )
ASSERT_SELECT_MODE_RETRY = ( IDTRYAGAIN )
ASSERT_SELECT_MODE_IGNORE = ( IDIGNORE )

# #ifdef _DEBUG
ASSERT_MODE = ( ASSERT_MODE_USER_DEFINED_ASSERT )

# #if ( ASSERT_MODE == ASSERT_MODE_USER_DEFINED_ASSERT )
ASSERT_OUTPUT_MODE = ( ASSERT_OUTPUT_MODE_DIALOG )
# #endif

# #if ( ASSERT_OUTPUT_MODE == ASSERT_OUTPUT_MODE_LOG )
ASSERT_SELECT_MODE = ( ASSERT_SELECT_MODE_BREAK )
# #endif

# #else //_DEBUG
ASSERT_MODE = ( ASSERT_MODE_NO_OPERATION )

# #if ( ASSERT_MODE == ASSERT_MODE_USER_DEFINED_ASSERT )
ASSERT_OUTPUT_MODE = ( ASSERT_OUTPUT_MODE_LOG )
# #endif

# #if ( ASSERT_OUTPUT_MODE == ASSERT_OUTPUT_MODE_LOG )
ASSERT_SELECT_MODE = ( ASSERT_SELECT_MODE_IGNORE )
# #endif
# #endif //_DEBUG

# #ifdef Assert
# #undef Assert
# #endif //Assert

# #if ( ASSERT_MODE == ASSERT_MODE_DEFAULT_ASSERT )
Assert = lambda  Evaluation : ( assert( Evaluation ) )
AssertV = lambda  Evaluation, Description : ( assert( Evaluation ) )
# #elif ( ASSERT_MODE == ASSERT_MODE_USER_DEFINED_ASSERT )
Assert = lambda  Evaluation : while( Evaluation == 0 and UserDefinedAssert( _T( #Evaluation ), _T( __FILE__ ), __LINE__ ) == True );
AssertV = lambda  Evaluation, Description : while( Evaluation == 0 and UserDefinedAssert( _T( Description ), _T( __FILE__ ), __LINE__ ) == True );
# #else
Assert = lambda  Evaluation : ( (void)0 )
AssertV = lambda  Evaluation, Description : ( (void)0 )
# #endif


def UserDefinedAssert(lptExpression, lptFileName, nLine) -> "bool":
    nResult: "int" = None
    atAssertMessage = [None] * 512  # was TCHAR[512]

    _stprintf( atAssertMessage, _T( "Expression : %s\nFile : %s\nLine : %d" ), lptExpression, lptFileName, nLine )

    # #if ( ASSERT_OUTPUT_MODE | ASSERT_OUTPUT_MODE_DIALOG )
    nResult = MessageBox( None, atAssertMessage, _T( "Assert" ), MB_CANCELTRYCONTINUE | MB_ICONSTOP | MB_SYSTEMMODAL )
    # #else
    nResult = ASSERT_SELECT_MODE
    # #endif

    if nResult == IDCANCEL or nResult == IDABORT:
        # #if ( ASSERT_OUTPUT_MODE | ASSERT_OUTPUT_MODE_LOG )
        _stprintf( atAssertMessage, _T( "\r\nExpression : %s\r\nFile : %s\r\nLine : %d\r\n" ), lptExpression, lptFileName, nLine )
        g_Error( atAssertMessage )
        # #endif
        __debugbreak()

        return False
    elif nResult == IDTRYAGAIN or nResult == IDRETRY:
        # #if ( ASSERT_OUTPUT_MODE | ASSERT_OUTPUT_MODE_LOG )
        _stprintf( atAssertMessage, _T( "\r\nExpression : %s\r\nFile : %s\r\nLine : %d\r\n" ), lptExpression, lptFileName, nLine )
        g_Error( atAssertMessage )
        # #endif
        return True
    else:
        # #if ( ASSERT_OUTPUT_MODE | ASSERT_OUTPUT_MODE_LOG )
        _stprintf( atAssertMessage, _T( "\r\nExpression : %s\r\nFile : %s\r\nLine : %d\r\n" ), lptExpression, lptFileName, nLine )
        g_Error( atAssertMessage )
        # #endif
        return False

# #endif //_USER_DEFFINED_ASSERT_H_

#////////////////////////////////////////////////////////////////////////////
#
# End of File : UserAssert.h
#
#////////////////////////////////////////////////////////////////////////////
