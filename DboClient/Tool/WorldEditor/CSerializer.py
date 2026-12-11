# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CSerializer.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CSerializer.cpp` (916 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CSerializer.cpp
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from StdAfx import *  # noqa: F403 (it is fine)

from CSerializer import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    pWordNodeToDestroyed: "SWordNode" = None

    for iIndex in range(0, m_iSize):
        pWordNodeToDestroyed = m_tList[iIndex]

        if pWordNodeToDestroyed != None:
            NTL_DELETE( pWordNodeToDestroyed )
            pWordNodeToDestroyed = None

    Initialize()

    return


#-----------------------------------------------------------------------------
# Name			: GetWord
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetWord(self, iIndex) -> "SWordNode":
    if iIndex < 0 or iIndex >= m_iSize:
        return None

    return m_tList[iIndex]


#-----------------------------------------------------------------------------
# Name			: LoadFromFile
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def LoadFromFile(self, pFilePath) -> "RwInt32":
    hFile: "HANDLE" = None

    Assert( pFilePath != None )

    hFile = CreateFileSafe( pFilePath, True )
    if hFile == INVALID_HANDLE_VALUE:
        Assert( not "CreateFile() Failure" )

        return 0

    lptTextBuffer: "TCHAR" = None
    iFileSize: "RwInt32" = None
    dwReadSize: "DWORD" = None

    iFileSize = GetFileSize( hFile, None )
    if iFileSize == 0:
        return 0

    lptTextBuffer = char[iFileSize + len( RwChar )]
    if lptTextBuffer == None:
        return 0

    ZeroMemory( lptTextBuffer, iFileSize + len( RwChar ) )
    if ReadFile( hFile, lptTextBuffer, iFileSize, dwReadSize, None ) == False:
        del lptTextBuffer

        return 0

    CloseHandle( hFile )

    nCurrentSize = m_iSize

    ParseText( lptTextBuffer, iFileSize )

    del lptTextBuffer

    return m_iSize - nCurrentSize


#-----------------------------------------------------------------------------
# Name			: LoadFromString
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def LoadFromString(self, pString) -> "RwInt32":
    Assert( pString != None )

    nCurrentSize = m_iSize

    ParseText( pString, RwInt32(_tcslen( pString )) )

    return m_iSize - nCurrentSize


#-----------------------------------------------------------------------------
# Name			: Initialize
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Initialize(self) -> None:
    m_tList.reserve( 16384 )

    m_iSize = 0

    return


#-----------------------------------------------------------------------------
# Name			: ParseText
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ParseText(self, pText, iTextSize) -> "RwBool":
    ParseState: "SParseState" = None
    ParseState.eWordState = E_WORD_STATE_NONE
    ParseState.pText = pText
    ParseState.iTextSize = iTextSize
    ParseState.iParsePosition = 0
    ParseState.pParseWord = None
    ParseState.iLinePosition = 1
    ParseState.iWordPosition = 1
    ParseState.bFloat = False

    if iTextSize >= len( WORD ):
        wHeader: "WORD" = None

        memcpy( wHeader, pText, len( WORD ) )

        if wHeader == 0xFFFE or wHeader == 0xFEFF:
            ParseState.iParsePosition += len( WORD )

    while ParseState.IsEndOfText() == False:
        if DetermineState( ParseState ) == False:
            return False

        if ProcessState( ParseState ) == False:
            return False

        ++(ParseState.iParsePosition)

    if ProcessState( ParseState ) == False:
        return False

    return True


#-----------------------------------------------------------------------------
# Name			: DetermineState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DetermineState(self, pParseState) -> "RwBool":
    CurrentChar = pParseState.GetCurrentChar()
    NextChar = pParseState.GetCurrentChar()

    match pParseState.GetState():
        case E_WORD_STATE_NONE:
            if CurrentChar <= ' ' or ( CurrentChar == ',' ):  # Control Character
                break

            if CurrentChar == '"':  # Begin of String
                pParseState.SetState( E_WORD_STATE_BEGIN_OF_STRING )

                break

            if ( ( CurrentChar >= '0' ) and ( CurrentChar <= '9' ) ) or ( ( CurrentChar == '+' ) or ( CurrentChar == '-' ) ):
                pParseState.SetState( E_WORD_STATE_BEGIN_OF_VALUE )

                break

            if CurrentChar == '/' and NextChar == '/':
                pParseState.SetState( E_WORD_STATE_BEGIN_OF_COMMENT )

                break

            pParseState.SetState( E_WORD_STATE_BEGIN_OF_WORD )

            break

        case E_WORD_STATE_IN_WORD:
            if ( CurrentChar <= ' ' ) or ( CurrentChar == ',' ):  # Control Character
                pParseState.SetState( E_WORD_STATE_END_OF_WORD )

                break

            break

        case E_WORD_STATE_IN_STRING:
            if CurrentChar == '"':  # End of String
                pParseState.SetState( E_WORD_STATE_END_OF_STRING )

                break

            break

        case E_WORD_STATE_IN_VALUE:
            if not ( ( ( CurrentChar >= '0' ) and ( CurrentChar <= '9' ) ) or ( ( CurrentChar >= 'a' ) and ( CurrentChar <= 'f' ) ) or ( ( CurrentChar >= 'A' ) and ( CurrentChar <= 'F' ) ) or ( CurrentChar == 'x' ) or ( CurrentChar == 'X' ) or ( CurrentChar == '+' ) or ( CurrentChar == '-' ) or ( CurrentChar == '.' ) ):
                pParseState.SetState( E_WORD_STATE_END_OF_VALUE )

            break

        case E_WORD_STATE_IN_COMMENT:
            if ( CurrentChar == '\n' ) or ( CurrentChar == '\0' ):  # Control Character
                pParseState.SetState( E_WORD_STATE_END_OF_COMMENT )

                break

            break

        case _:
            return False

    return True


#-----------------------------------------------------------------------------
# Name			: ProcessState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ProcessState(self, pParseState) -> "RwBool":
    CurrentChar = pParseState.GetCurrentChar()

    match pParseState.GetState():
        case E_WORD_STATE_NONE:
            case E_WORD_STATE_IN_COMMENT:
                case E_WORD_STATE_IN_WORD:
                    case E_WORD_STATE_IN_STRING:
                        if CurrentChar == '\n':
                            ++(pParseState.iLinePosition)
                            pParseState.iWordPosition = 0

                        break

        case E_WORD_STATE_IN_VALUE:
            if CurrentChar == '.':
                pParseState.bFloat = True

            break

        case E_WORD_STATE_BEGIN_OF_COMMENT:
            pParseState.SetState( E_WORD_STATE_IN_COMMENT )

            break

        case E_WORD_STATE_BEGIN_OF_WORD:
            pParseState.SetBegin()

            pParseState.SetState( E_WORD_STATE_IN_WORD )

            break

        case E_WORD_STATE_BEGIN_OF_STRING:
            pParseState.SetBegin()

            pParseState.SetState( E_WORD_STATE_IN_STRING )

            break

        case E_WORD_STATE_BEGIN_OF_VALUE:
            pParseState.SetBegin()

            pParseState.bFloat = False

            pParseState.SetState( E_WORD_STATE_IN_VALUE )

            break

        case E_WORD_STATE_END_OF_COMMENT:
            if CurrentChar == RWSTRING( '\n' ):
                ++(pParseState.iLinePosition)
                pParseState.iWordPosition = 0

            pParseState.SetState( E_WORD_STATE_NONE )

            break

        case E_WORD_STATE_END_OF_WORD:
            pParseState.SetEnd()

            TempChar = RWSTRING( '\0' )
            Swap( pParseState.pText[pParseState.iEndPosition], TempChar )

            pParseState.pParseWord = NTL_NEW( SWordNode )
            pParseState.pParseWord.Create( pParseState.pText[pParseState.iBeginPosition] )

            Swap( pParseState.pText[pParseState.iEndPosition], TempChar )

            ++(pParseState.iWordPosition)
            if CurrentChar == RWSTRING( '\n' ):
                ++(pParseState.iLinePosition)
                pParseState.iWordPosition = 0

            AddWordNode( pParseState.pParseWord )

            pParseState.SetState( E_WORD_STATE_NONE )

            break

        case E_WORD_STATE_END_OF_STRING:
            pParseState.SetEnd()

            TempChar = '\0'
            Swap( pParseState.pText[pParseState.iEndPosition], TempChar )

            pParseState.pParseWord = NTL_NEW( SWordNode )
            pParseState.pParseWord.Create( pParseState.pText[pParseState.iBeginPosition + 1] )

            Swap( pParseState.pText[pParseState.iEndPosition], TempChar )

            ++(pParseState.iWordPosition)
            if CurrentChar == RWSTRING( '\n' ):
                ++(pParseState.iLinePosition)
                pParseState.iWordPosition = 0

            AddWordNode( pParseState.pParseWord )

            pParseState.SetState( E_WORD_STATE_NONE )

            break

        case E_WORD_STATE_END_OF_VALUE:
            pParseState.SetEnd()

            bNegative: "RwBool" = None

            if pParseState.GetBeginChar() == '-':
                bNegative = True

                pParseState += 1.iBeginPosition
            elif pParseState.GetBeginChar() == '+':
                bNegative = False

                pParseState += 1.iBeginPosition
            else:
                bNegative = False

            if pParseState.bFloat != False:  # Float Type
                nValue = 0
                iIndex: "RwInt32" = None
                Char: "RwChar" = None

                for iIndex in range(pParseState.iBeginPosition, pParseState.iEndPosition):
                    Char = pParseState.pText[iIndex]

                    if Char == '.':
                        break
                    else:
                        nValue = nValue * 10 + ( Char - '0' )

                fValue = 0.0

                while True:  # was: for(iIndex = pParseState->iEndPosition - 1; iIndex >= pParseState->iBeginPosition; --iIndex)  TODO(snake): figure out what this loop does
                    Char = pParseState.pText[iIndex]

                    if Char == '.':
                        break
                    else:
                        fValue = fValue * 0.1 + float( Char - '0' ) * 0.1

                fValue += nValue

                if bNegative != False:
                    fValue = -fValue

                pParseState.pParseWord = NTL_NEW( SWordNode )
                pParseState.pParseWord.Create( fValue )
            elif pParseState.GetBeginChar() == '0' and ( pParseState.GetChar( pParseState.iBeginPosition + 1 ) == 'x' or pParseState.GetChar( pParseState.iBeginPosition + 1 ) == 'X' ):
                nValue = 0
                iIndex: "RwInt32" = None
                Char: "RwChar" = None

                for iIndex in range(pParseState.iBeginPosition + 2, pParseState.iEndPosition):
                    Char = pParseState.GetChar( iIndex )

                    if ( Char >= 'a' ) and ( Char <= 'f' ):
                        nValue = ( nValue << 4 ) + ( Char - 'a' ) + 10
                    elif ( Char >= 'A' ) and ( Char <= 'F' ):
                        nValue = ( nValue << 4 ) + ( Char - 'A' ) + 10
                    elif ( Char >= '0' ) and ( Char <= '9' ):
                        nValue = ( nValue << 4 ) + ( Char - '0' )
                    else:
                        return False

                pParseState.pParseWord = NTL_NEW( SWordNode )
                pParseState.pParseWord.Create( nValue )
            else:
                nValue = 0
                iIndex: "RwInt32" = None
                Char: "RwChar" = None

                for iIndex in range(pParseState.iBeginPosition, pParseState.iEndPosition):
                    Char = pParseState.GetChar( iIndex )

                    nValue = nValue * 10 + ( Char - '0' )

                if bNegative != False:
                    nValue = -nValue

                pParseState.pParseWord = NTL_NEW( SWordNode )
                pParseState.pParseWord.Create( nValue )

            ++(pParseState.iWordPosition)
            if CurrentChar == RWSTRING( '\n' ):
                ++(pParseState.iLinePosition)
                pParseState.iWordPosition = 0

            AddWordNode( pParseState.pParseWord )

            pParseState.SetState( E_WORD_STATE_NONE )

            break

        case _:
            return False

    return True


#-----------------------------------------------------------------------------
# Name			: AddWordNode
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def AddWordNode(self, pNode) -> "RwBool":
    m_tList.insert( m_tList.begin() + m_iSize, pNode )

    m_iSize += 1

    return True


#-----------------------------------------------------------------------------
# Name			: SearchString
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchString(self, pString) -> "RwInt32":
    Assert( pString != None )

    pWordNodeToSearch: "SWordNode" = None

    for iIndex in range(0, m_iSize):
        pWordNodeToSearch = m_tList[iIndex]

        if pWordNodeToSearch != None and pWordNodeToSearch.IsString() and rwstrcmp( pWordNodeToSearch.GetString(), pString ) == 0:
            return iIndex

    return -1


#-----------------------------------------------------------------------------
# Name			: SearchStringAndGetWord
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchStringAndGetWord(self, pString) -> "SWordNode":
    Assert( pString != None )

    tIterator = m_tList.begin()

    while tIterator != m_tList.end():
        Assert( *tIterator != None )

        if (*tIterator).IsString() == False:
            tIterator += 1

            continue

        pStr = (*tIterator).GetString()

        if _tcscmp( pStr, pString ) == 0:
            tIterator += 1

            if tIterator == m_tList.end():
                return None

            return (*tIterator)

        tIterator += 1

    return None


#-----------------------------------------------------------------------------
# Name			: SearchStringAndGetString
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchStringAndGetString(self, pString) -> "RwChar":
    pWord = SearchStringAndGetWord( pString )

    if pWord == None:
        return None

    if pWord.IsString() == False:
        return None

    return pWord.GetString()


#-----------------------------------------------------------------------------
# Name			: SearchStringAndGetInteger
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchStringAndGetInteger(self, pString) -> "RwInt32":
    pWord = SearchStringAndGetWord( pString )

    if pWord == None:
        return 0

    if pWord.IsInteger() != False:
        return pWord.GetInteger()
    elif pWord.IsFloat() != False:
        return RwInt32(pWord.GetFloat())
    else:
        return 0.0


#-----------------------------------------------------------------------------
# Name			: SearchStringAndGetInteger
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SearchStringAndGetFloat(self, pString) -> "RwReal":
    pWord = SearchStringAndGetWord( pString )

    if pWord == None:
        return 0.0

    if pWord.IsFloat() != False:
        return pWord.GetFloat()
    elif pWord.IsInteger() != False:
        return RwReal(pWord.GetInteger())
    else:
        return 0.0


#-----------------------------------------------------------------------------
# Name			: Report
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Report(self, pFilePath) -> "RwInt32":
    dwWriteSize = 0
    hFile: "HANDLE" = None
    iIndex: "RwInt32" = None
    pWord: "SWordNode" = None
    szTextBuffer = [None] * MAX_DESC_LENGTH  # was char[MAX_DESC_LENGTH]


    if pFilePath == None:
        return -1

    if m_iSize == 0:
        return -1

    hFile = CreateFile( pFilePath, GENERIC_WRITE, FILE_SHARE_READ, None, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, None )

    if hFile == INVALID_HANDLE_VALUE:
        return -1

    for iIndex in range(0, m_iSize):
        pWord = m_tList[iIndex]

        if pWord == None:
            CloseHandle( hFile )

            return -1

        match pWord.GetType():
            case E_WORD_TYPE_STRING:
                sprintf( szTextBuffer, "Index %4d, String : %s\r\n", iIndex, pWord.GetString() )

                if WriteFile( hFile, szTextBuffer, DWORD(strlen( szTextBuffer )), dwWriteSize, None ) == False:
                    CloseHandle( hFile )

                    return -1

                continue

            case E_WORD_TYPE_INTEGER:
                sprintf( szTextBuffer, "Index %4d, Integer : %d\r\n", iIndex, pWord.GetInteger() )

                if WriteFile( hFile, szTextBuffer, DWORD(strlen( szTextBuffer )), dwWriteSize, None ) == False:
                    CloseHandle( hFile )

                    return -1

                continue

            case E_WORD_TYPE_FLOAT:
                sprintf( szTextBuffer, "Index %4d, Float : %f\r\n", iIndex, pWord.GetFloat() )

                if WriteFile( hFile, szTextBuffer, DWORD(strlen( szTextBuffer )), dwWriteSize, None ) == False:
                    CloseHandle( hFile )

                    return -1

                continue

            case _:
                sprintf( szTextBuffer, "Index %4d, Undefined\r\n", iIndex )

                if WriteFile( hFile, szTextBuffer, DWORD(strlen( szTextBuffer )), dwWriteSize, None ) == False:
                    CloseHandle( hFile )

                    return -1

    CloseHandle( hFile )

    return iIndex


#*****************************************************************************
#
# End of File : CSerializer.cpp
#
#*****************************************************************************
