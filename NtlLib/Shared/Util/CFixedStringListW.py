# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/CFixedStringListW.py

Python module, lovingly hand-ported from `NtlLib/Shared/Util/CFixedStringListW.cpp` (1354 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CFixedStringListW.cpp
# Desc       :
# Author     : June C. Kim (cynis@hotmail.com)
# Update     : 2007. 1. 18
#*****************************************************************************

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from stdafx import *  # noqa: F403 (it is fine)
from ...NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

from VersionLog import *  # noqa: F403 (it is fine)

from CFixedStringW import *  # noqa: F403 (it is fine)

from CFixedStringListW import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Name Space Table
#-----------------------------------------------------------------------------

def USE_NAMESPACE(str):


    #-----------------------------------------------------------------------------
    # Initialize Table
    #-----------------------------------------------------------------------------

    def VERSION(self, _VERSION_MAJOR_, _VERSION_MINOR_, _VERSION_BUILD_, _VERSION_LABEL_) -> "SVersionInfo": ...

const UInt32 CFixedStringListW.POSITION_FRONT = C_STRING_LIST_POSITION_FRONT
const UInt32 CFixedStringListW.POSITION_BACK = C_STRING_LIST_POSITION_BACK

CFixedStringW CFixedStringListW.SEPARATORS = CFixedStringW( FIXED_STRING_SEPARATORS_DEFAULT_W )
CFixedStringW CFixedStringListW.PRE_SEPARATORS = CFixedStringW( NTL_W("<") )
CFixedStringW CFixedStringListW.POST_SEPARATORS = CFixedStringW( NTL_W(">") )

CFixedStringW CFixedStringListW.TEXT_INDICATORS = CFixedStringW( FIXED_STRING_TEXT_INDICATOR_DEFAULT_W )
CFixedStringW CFixedStringListW.COMMENT_INDICATOR = CFixedStringW( FIXED_STRING_COMMENT_INDICATOR_DEFAULT_W )


#-----------------------------------------------------------------------------
# Name			: Initialize
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Initialize(self) -> None:
    m_ptList = TFixedStringListW

    m_tCurrentPosition = m_ptList.end()

    m_nStringCount = 0

    return


#-----------------------------------------------------------------------------
# Name			: ~CFixedStringListW
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def __del__(self):
    PopAll( True )

    del m_ptList

    return


#-----------------------------------------------------------------------------
# Name			: Get
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Get(self) -> "CFixedStringW * const":
    if m_tCurrentPosition == m_ptList.end():
        return None

    return *m_tCurrentPosition


#-----------------------------------------------------------------------------
# Name			: GetAt
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetAt(self, nPosition) -> "CFixedStringW":
    if nPosition > m_nStringCount:
        nPosition = m_nStringCount

    tPosition = m_ptList.begin()

    while nPosition > 0:
        tPosition += 1
        nPosition -= 1

    if tPosition == m_ptList.end():
        return None

    return *tPosition


#-----------------------------------------------------------------------------
# Name			: GetPrevIterator
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetPrevIterator(self, tSearchPosition) -> "TFixedStringListIteratorW":
    tPosition = m_ptList.begin()
    tPrevPositon = tPosition

    while tPosition != tSearchPosition:
        if tPosition == m_ptList.end():
            return tPosition

        tPrevPositon = tPosition += 1

    return tPrevPositon


#-----------------------------------------------------------------------------
# Name			: Push
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Push(self, pcString) -> None:
    PushFast( pcString.Clone() )

    return


#-----------------------------------------------------------------------------
# Name			: PushFast
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def PushFast(self, pcString) -> None:
    Assert( pcString != None )

    m_ptList.insert( m_tCurrentPosition, pcString )

    m_nStringCount += 1
    Assert( m_nStringCount == m_ptList.size() )

    return


#-----------------------------------------------------------------------------
# Name			: PushAt
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def PushAt(self, pcString, nPosition) -> None:
    PushAtFast( pcString.Clone(), nPosition )

    return


#-----------------------------------------------------------------------------
# Name			: PushAtFast
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def PushAtFast(self, pcString, nPosition) -> None:
    Assert( pcString != None )

    match nPosition:
        case POSITION_FRONT:
            m_ptList.push_front( pcString )

            break

        case POSITION_BACK:
            m_ptList.push_back( pcString )

            break

        case _:
            if nPosition > m_nStringCount:
                m_ptList.push_back( pcString )
            else:
                tPosition = m_ptList.begin()

                while nPosition > 0:
                    tPosition += 1
                    nPosition -= 1

                m_ptList.insert( tPosition, pcString )

    m_nStringCount += 1
    Assert( m_nStringCount == m_ptList.size() )

    return


#-----------------------------------------------------------------------------
# Name			: Pop
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Pop(self, bDestroy) -> "CFixedStringW":
    if m_tCurrentPosition == m_ptList.end():
        Assert( not "Can't Pop at End Position" )

        return None

    tNextPosition = m_tCurrentPosition
    tNextPosition += 1

    m_ptList.erase( m_tCurrentPosition )

    pcReturn = *m_tCurrentPosition
    m_tCurrentPosition = tNextPosition

    if bDestroy == True:
        del pcReturn
        pcReturn = None

    m_nStringCount -= 1
    Assert( m_nStringCount == m_ptList.size() )

    return pcReturn


#-----------------------------------------------------------------------------
# Name			: PopAt
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def PopAt(self, nPosition, bDestroy) -> "CFixedStringW":
    tPosition: "TFixedStringListIteratorW" = None
    tNextPosition = m_tCurrentPosition
    tNextPosition += 1

    match nPosition:
        case POSITION_FRONT:
            tPosition = m_ptList.begin()

            if tPosition == m_tCurrentPosition:
                m_tCurrentPosition += 1

            m_ptList.pop_front()

            break

        case POSITION_BACK:
            tPosition = GetPrevIterator( m_ptList.end() )

            if tPosition == m_tCurrentPosition:
                m_tCurrentPosition = m_ptList.end()

            m_ptList.pop_back()

            break

        case _:
            if nPosition >= m_nStringCount:
                tPosition = GetPrevIterator( m_ptList.end() )

                if tPosition == m_tCurrentPosition:
                    m_tCurrentPosition = m_ptList.end()

                m_ptList.pop_back()
            else:
                tPosition = m_ptList.begin()

                while nPosition > 0:
                    tPosition += 1
                    nPosition -= 1

                if tPosition == m_tCurrentPosition:
                    m_tCurrentPosition += 1

                m_ptList.erase( tPosition )

    m_tCurrentPosition = tNextPosition

    pcReturn = *tPosition

    if bDestroy == True:
        del pcReturn
        pcReturn = None

    m_nStringCount -= 1
    Assert( m_nStringCount == m_ptList.size() )

    return pcReturn


#-----------------------------------------------------------------------------
# Name			: PopAll
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def PopAll(self, bDestroy) -> None:
    if bDestroy == True:
        pcString: "CFixedStringW" = None

        m_tCurrentPosition = m_ptList.begin()

        while m_tCurrentPosition != m_ptList.end():
            pcString = *m_tCurrentPosition
            m_tCurrentPosition += 1

            del pcString

    m_ptList.clear()
    m_nStringCount = 0

    return


#-----------------------------------------------------------------------------
# Name			: MoveFront
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def MoveFront(self) -> "bool":
    m_tCurrentPosition = m_ptList.begin()

    return True


#-----------------------------------------------------------------------------
# Name			: MoveBack
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def MoveBack(self) -> "bool":
    m_tCurrentPosition = m_ptList.end()

    return True


#-----------------------------------------------------------------------------
# Name			: MovePrev
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def MovePrev(self) -> "bool":
    if m_tCurrentPosition == m_ptList.begin():
        return False

    m_tCurrentPosition = GetPrevIterator( m_tCurrentPosition )

    Assert( m_tCurrentPosition != m_ptList.end() )

    return True


#-----------------------------------------------------------------------------
# Name			: MoveNext
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def MoveNext(self) -> "bool":
    if m_tCurrentPosition == m_ptList.end():
        return False

    m_tCurrentPosition += 1

    return True


#-----------------------------------------------------------------------------
# Name			: MoveAt
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def MoveAt(self, nPosition) -> "bool":
    if nPosition >= m_nStringCount:
        return MoveBack()

    m_tCurrentPosition = m_ptList.begin()

    while nPosition > 0:
        m_tCurrentPosition += 1
        nPosition -= 1

    return True


#-----------------------------------------------------------------------------
# Name			: GetBufferSize
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetBufferSize(self) -> "size_t":
    tPosition = m_ptList.begin()
    nBufferSize = 0
    pcString: "CFixedStringW" = None

    while tPosition != m_ptList.end():
        pcString = *tPosition
        nBufferSize += pcString.GetBufferSize()
        tPosition += 1

    return nBufferSize


#-----------------------------------------------------------------------------
# Name			: FindEqual
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def FindEqual(self, rcString, nBeginIndex, nEndIndex) -> "UInt32":
    Assert( nBeginIndex < m_nStringCount )
    Assert( nEndIndex < m_nStringCount )
    Assert( nBeginIndex <= nEndIndex )

    for nIndex in range(nBeginIndex, nEndIndex + 1):
        Assert( GetAt( nIndex ) != None )

        if GetAt( nIndex ).IsEqual( rcString ) == True:
            return nIndex

    return FIXED_STRING_SEARCH_FAIL


#-----------------------------------------------------------------------------
# Name			: FindEquivalent
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def FindEquivalent(self, rcString, nBeginIndex, nEndIndex) -> "UInt32":
    Assert( nBeginIndex < m_nStringCount )
    Assert( nEndIndex < m_nStringCount )
    Assert( nBeginIndex <= nEndIndex )

    for nIndex in range(nBeginIndex, nEndIndex + 1):
        Assert( GetAt( nIndex ) != None )

        if GetAt( nIndex ).IsEquivalent( rcString ) == True:
            return nIndex

    return FIXED_STRING_SEARCH_FAIL


#-----------------------------------------------------------------------------
# Name			: CreateFrom
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateFrom(self, rcBuffer, nLetterCount) -> "size_t":
    if rcBuffer.GetLength() == 0:
        return 0

    if nLetterCount == 0:
        nLetterCount = rcBuffer.GetLength()
        if nLetterCount == 0:
            return 0

    pchTempBuffer = WCHAR[nLetterCount + 1]
    memcpy( pchTempBuffer, rcBuffer.GetBuffer(), nLetterCount * len( WCHAR ) )
    pchTempBuffer[nLetterCount] = NULL_CHAR

    nResultCount = ParseAndCreate( pchTempBuffer, nLetterCount )

    del pchTempBuffer

    return nResultCount


#-----------------------------------------------------------------------------
# Name			: CreateFromFile
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateFromFile(self, rcFileName, nLetterCount) -> "size_t":
    return CreateFromFile( rcFileName.GetBuffer(), nLetterCount )


#-----------------------------------------------------------------------------
# Name			: CreateFromFile
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateFromFile(self, pchFileName, nLetterCount) -> "size_t":
    hFile = .CreateFileSafeW( pchFileName, GENERIC_READ )
    if hFile == INVALID_HANDLE_VALUE:
        return 0

    nResultSize = CreateFromFile( hFile, nLetterCount )

    CloseHandle( hFile )

    return nResultSize


#-----------------------------------------------------------------------------
# Name			: CreateFrom
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateFrom(self, pchBuffer, nLetterCount) -> "size_t":
    Assert( pchBuffer != None )

    if nLetterCount == 0:
        nLetterCount = wcslen( pchBuffer )
        if nLetterCount == 0:
            return 0

    pchTempBuffer = WCHAR[nLetterCount + 1]
    memcpy( pchTempBuffer, pchBuffer, nLetterCount * len( WCHAR ) )
    pchTempBuffer[nLetterCount] = NULL_CHAR

    nResultCount = ParseAndCreate( pchTempBuffer, nLetterCount )

    del pchTempBuffer

    return nResultCount


#-----------------------------------------------------------------------------
# Name			: CreateFromFile
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateFromFile(self, hFile, nLetterCount) -> "size_t":
    Assert( hFile != INVALID_HANDLE_VALUE )

    dwFileSize = GetFileSize( hFile, None )
    dwSizeRead: "DWORD" = None
    abtBOM = [ 0, ]

    # Parse File Format & Convert to Unicode

    if dwFileSize >= 3:
        if ReadFile( hFile, abtBOM, 3, dwSizeRead, None ) == False:
            return 0
    elif dwFileSize >= 2:
        if ReadFile( hFile, abtBOM, 2, dwSizeRead, None ) == False:
            return 0

    pchBuffer: "WCHAR" = None
    if abtBOM[0] == 0xFF and abtBOM[1] == 0xFE:  # UTF-16 Little Endian
        if nLetterCount == 0:
            nLetterCount = size_t((dwFileSize - 2) / 2)
        else:
            nLetterCount = Min( nLetterCount, size_t((dwFileSize - 2) / 2) )

        pchBuffer = WCHAR[nLetterCount + 1]
        Assert( pchBuffer != None )
        pchBuffer[nLetterCount] = NULL_CHAR

        SetFilePointer( hFile, 2, None, FILE_BEGIN )
        if ReadFile( hFile, pchBuffer, DWORD(nLetterCount * 2), dwSizeRead, None ) == False:
            del pchBuffer

            return 0
    elif abtBOM[0] == 0xFE and abtBOM[1] == 0xFF:  # UTF-16 Big Endian
        Assert( not "Unsupported Endian" )

        return 0
    elif abtBOM[0] == 0xEF and abtBOM[1] == 0xBB and abtBOM[2] == 0xBF:  # UTF-8 Little Endian
        if nLetterCount == 0:
            nLetterCount = size_t(dwFileSize - 3)
        else:
            nLetterCount = Min( nLetterCount, size_t(dwFileSize - 3) )

        pchTempBuffer = char[nLetterCount + 1]
        Assert( pchTempBuffer != None )
        pchTempBuffer[nLetterCount] = NULL_CHAR

        SetFilePointer( hFile, 3, None, FILE_BEGIN )
        if ReadFile( hFile, pchTempBuffer, DWORD(nLetterCount), dwSizeRead, None ) == False:
            del pchTempBuffer

            return 0

        nLetterCount = MultiByteToWideChar( CP_UTF8, CFixedStringW.CONVERSION_FLAGS, pchTempBuffer, -1, None, 0 )
        Assert( nLetterCount != 0 )

        pchBuffer = WCHAR[nLetterCount + 1]
        Assert( pchBuffer != None )
        pchBuffer[nLetterCount] = NULL_CHAR

        nLetterCount = MultiByteToWideChar( CP_UTF8, CFixedStringW.CONVERSION_FLAGS, pchTempBuffer, -1, pchBuffer, int(nLetterCount) )
        Assert( nLetterCount != 0 )

        del pchTempBuffer
    elif abtBOM[0] == 0xBF and abtBOM[1] == 0xBB and abtBOM[2] == 0xEF:  # UTF-8 Big Endian
        Assert( not "Unsupported Endian" )

        return 0
    else:  # MBCS
        if nLetterCount == 0:
            nLetterCount = size_t(dwFileSize)
        else:
            nLetterCount = Min( nLetterCount, size_t(dwFileSize) )

        pchTempBuffer = char[nLetterCount + 1]
        Assert( pchTempBuffer != None )
        pchTempBuffer[nLetterCount] = NULL_CHAR

        SetFilePointer( hFile, 0, None, FILE_BEGIN )
        if ReadFile( hFile, pchTempBuffer, DWORD(nLetterCount), dwSizeRead, None ) == False:
            del pchTempBuffer

            return 0

        nLetterCount = MultiByteToWideChar( CP_ACP, CFixedStringW.CONVERSION_FLAGS, pchTempBuffer, -1, None, 0 )
        Assert( nLetterCount != 0 )

        pchBuffer = WCHAR[nLetterCount + 1]
        Assert( pchBuffer != None )
        pchBuffer[nLetterCount] = NULL_CHAR

        nLetterCount = MultiByteToWideChar( CP_ACP, CFixedStringW.CONVERSION_FLAGS, pchTempBuffer, -1, pchBuffer, int(nLetterCount) )
        Assert( nLetterCount != 0 )

        del pchTempBuffer

    # Parse & Create

    nResultCount = ParseAndCreate( pchBuffer, nLetterCount )

    del pchBuffer

    return nResultCount


#-----------------------------------------------------------------------------
# Name			: Serialize
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Serialize(self, rcBuffer, chSeparator) -> "size_t":
    nLetterCount = 0
    nSizeofSeparator = ( ( chSeparator == '\0' ) ? 0 : len( WCHAR ) )
    tPosition = m_ptList.begin()
    pcString: "CFixedStringW" = None

    while tPosition != m_ptList.end():
        pcString = *tPosition

        nLetterCount += pcString.GetLength()
        nLetterCount += nSizeofSeparator  # for Separator

        tPosition += 1

    pchBuffer = WCHAR[nLetterCount + 1]
    Serialize( pchBuffer, nLetterCount, chSeparator )
    rcBuffer.Assign( pchBuffer )

    return rcBuffer.GetBufferSize()


#-----------------------------------------------------------------------------
# Name			: Serialize
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Serialize(self, pchBuffer, nLetterCount, chSeparator) -> "size_t":
    if nLetterCount == 0:
        nLetterCount = wcslen( pchBuffer )
        Assert( nLetterCount > 0 )

    nSizeofSeparator = ( ( chSeparator == '\0' ) ? 0 : len( WCHAR ) )
    nLetterIndex = 0
    tPosition = m_ptList.begin()
    pcString: "CFixedStringW" = None
    bEndWithSeparator = True

    while tPosition != m_ptList.end():
        pcString = *tPosition

        if pcString.GetLength() == 0:
            tPosition += 1

            continue

        if nLetterIndex + pcString.GetLength() >= nLetterCount:
            pchBuffer[nLetterIndex] = NULL_CHAR

            return nLetterIndex

        if bEndWithSeparator == False:
            memcpy( &(pchBuffer[nLetterIndex]), chSeparator, nSizeofSeparator )
            nLetterIndex += 1

        memcpy( &(pchBuffer[nLetterIndex]), pcString.GetBuffer(), pcString.GetBufferSize() )
        nLetterIndex += pcString.GetLength()

        if nSizeofSeparator > 0:
            bEndWithSeparator = CFixedStringW.IsSeparator( pcString.GetAt( pcString.GetLength() - 1 ) )

        tPosition += 1

    pchBuffer[nLetterIndex] = NULL_CHAR

    return nLetterIndex * len( WCHAR )


#-----------------------------------------------------------------------------
# Name			: Serialize
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Serialize(self, hFile, chSeparator, bBOM) -> "size_t":
    dwWrittenSize: "DWORD" = None
    dwTotalWrittenSize = 0

    if bBOM == True:
        BOM = 0xFEFF

        WriteFile( hFile, BOM, len( WORD ), dwWrittenSize, None )

    nSizeofSeparator = ( ( chSeparator == '\0' ) ? 0 : len( WCHAR ) )
    tPosition = m_ptList.begin()
    pcString: "CFixedStringW" = None
    bEndWithSeparator = True

    while tPosition != m_ptList.end():
        pcString = *tPosition

        if WriteFile( hFile, pcString.GetBuffer(), DWORD(pcString.GetBufferSize()), dwWrittenSize, None ) == False:
            dwWrittenSize = 0

        dwTotalWrittenSize += dwWrittenSize

        if bEndWithSeparator == False:
            if WriteFile( hFile, chSeparator, DWORD(nSizeofSeparator), dwWrittenSize, None ) == False:
                dwWrittenSize = 0

        if nSizeofSeparator > 0:
            bEndWithSeparator = CFixedStringW.IsSeparator( pcString.GetAt( pcString.GetLength() - 1 ) )

        dwTotalWrittenSize += dwWrittenSize
        tPosition += 1

    return dwTotalWrittenSize


#-----------------------------------------------------------------------------
# Name			: ParseAndCreate
# Desc			:
# Privilege	: Protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ParseAndCreate(self, pchBuffer, nBufferSize) -> "size_t":
    ePreviousState = E_FIXED_STRING_LIST_PARSE_STATE_NONE
    eNextState = E_FIXED_STRING_LIST_PARSE_STATE_NONE

    pchBufferPosition = pchBuffer
    nBeginPosition = 0
    nPosition = 0

    while eNextState != E_FIXED_STRING_LIST_PARSE_STATE_COUNT and nPosition < nBufferSize:
        ePreviousState = DetermineCurrentState( eNextState, pchBufferPosition )
        EndPreviousState( ePreviousState, pchBuffer[nBeginPosition], nPosition - nBeginPosition )
        eNextState = BeginNextState( eNextState, nBeginPosition, nPosition )

        nPosition += 1
        pchBufferPosition += 1

    return nPosition -= 1


#-----------------------------------------------------------------------------
# Name			: DetermineCurrentState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DetermineCurrentState(self, reCurrentState, pchPosition) -> "EFixedStringListParseState":
    match reCurrentState:
        case E_FIXED_STRING_LIST_PARSE_STATE_NONE:
            if *pchPosition == NULL_CHAR:
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_COUNT

                return E_FIXED_STRING_LIST_PARSE_STATE_NONE
            elif ( *pchPosition <= 0x20 ) or ( SEPARATORS.FindLetter( *pchPosition ) ) != CFixedStringW.SEARCH_FAIL:
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_NONE

                return E_FIXED_STRING_LIST_PARSE_STATE_NONE
            elif TEXT_INDICATORS.FindLetter( *pchPosition ) != CFixedStringW.SEARCH_FAIL:
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_BEGIN_TEXT

                return E_FIXED_STRING_LIST_PARSE_STATE_NONE
            elif COMMENT_INDICATOR.IsEqual( pchPosition, COMMENT_INDICATOR.GetLength() ) == True:
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_BEGIN_COMMENT

                return E_FIXED_STRING_LIST_PARSE_STATE_NONE
            else:
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_BEGIN_STRING

                return E_FIXED_STRING_LIST_PARSE_STATE_NONE

        case E_FIXED_STRING_LIST_PARSE_STATE_IN_COMMENT:
            if *pchPosition == LINE_FEED_CHAR:
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_NONE

                return E_FIXED_STRING_LIST_PARSE_STATE_END_COMMENT
            elif *pchPosition == NULL_CHAR:
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_COUNT

                return E_FIXED_STRING_LIST_PARSE_STATE_END_COMMENT
            else:
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_IN_COMMENT

                return E_FIXED_STRING_LIST_PARSE_STATE_NONE

        case E_FIXED_STRING_LIST_PARSE_STATE_IN_STRING:
            if *pchPosition == NULL_CHAR:
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_COUNT

                return E_FIXED_STRING_LIST_PARSE_STATE_END_STRING
            elif ( *pchPosition <= 0x20 ) or ( SEPARATORS.FindLetter( *pchPosition ) != CFixedStringW.SEARCH_FAIL ):
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_NONE

                return E_FIXED_STRING_LIST_PARSE_STATE_END_STRING
            elif PRE_SEPARATORS.IsEqual( pchPosition, PRE_SEPARATORS.GetLength() ) == True:
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_BEGIN_STRING_PRE

                return E_FIXED_STRING_LIST_PARSE_STATE_END_STRING
            elif POST_SEPARATORS.IsEqual( pchPosition, POST_SEPARATORS.GetLength() ) == True:
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_NONE

                return E_FIXED_STRING_LIST_PARSE_STATE_END_STRING_POST
            elif COMMENT_INDICATOR.IsEqual( pchPosition, COMMENT_INDICATOR.GetLength() ) == True:
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_BEGIN_COMMENT

                return E_FIXED_STRING_LIST_PARSE_STATE_END_STRING
            elif TEXT_INDICATORS.FindLetter( *pchPosition ) != CFixedStringW.SEARCH_FAIL:
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_BEGIN_TEXT

                return E_FIXED_STRING_LIST_PARSE_STATE_END_STRING
            else:
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_IN_STRING

                return E_FIXED_STRING_LIST_PARSE_STATE_NONE

        case E_FIXED_STRING_LIST_PARSE_STATE_IN_TEXT:
            if *pchPosition == NULL_CHAR:
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_COUNT

                return E_FIXED_STRING_LIST_PARSE_STATE_END_TEXT
            elif TEXT_INDICATORS.FindLetter( *pchPosition ) != CFixedStringW.SEARCH_FAIL:
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_NONE

                return E_FIXED_STRING_LIST_PARSE_STATE_END_TEXT
            elif COMMENT_INDICATOR.IsEqual( pchPosition, COMMENT_INDICATOR.GetLength() ) == True:
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_BEGIN_COMMENT

                return E_FIXED_STRING_LIST_PARSE_STATE_END_TEXT
            else:
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_IN_TEXT

                return E_FIXED_STRING_LIST_PARSE_STATE_NONE

        case _:
            Assert( not "Invalid State" )

            if *pchPosition == NULL_CHAR:
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_COUNT

                return E_FIXED_STRING_LIST_PARSE_STATE_NONE
            else:
                reCurrentState = E_FIXED_STRING_LIST_PARSE_STATE_NONE

                return E_FIXED_STRING_LIST_PARSE_STATE_NONE


#-----------------------------------------------------------------------------
# Name			: EndPreviousState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def EndPreviousState(self, ePreviousState, pchBuffer, nLength) -> "bool":
    match ePreviousState:
        case E_FIXED_STRING_LIST_PARSE_STATE_NONE:
            return True

        case E_FIXED_STRING_LIST_PARSE_STATE_END_COMMENT:
            return True

        case E_FIXED_STRING_LIST_PARSE_STATE_END_STRING:
            chTemp = pchBuffer[nLength]
            pchBuffer[nLength] = NULL_CHAR

            pNewString = CFixedStringW( pchBuffer )

            pchBuffer[nLength] = chTemp

            PushFast( pNewString )

            return True

        case E_FIXED_STRING_LIST_PARSE_STATE_END_STRING_POST:
            chTemp = pchBuffer[nLength + 1]
            pchBuffer[nLength + 1] = NULL_CHAR

            pNewString = CFixedStringW( pchBuffer )

            pchBuffer[nLength + 1] = chTemp

            PushFast( pNewString )

            return True

        case E_FIXED_STRING_LIST_PARSE_STATE_END_TEXT:
            chTemp = pchBuffer[nLength]
            pchBuffer[nLength] = NULL_CHAR

            pNewString = CFixedStringW( pchBuffer )

            pchBuffer[nLength] = chTemp

            PushFast( pNewString )

            return True

        case _:
            Assert( not "Invalid State" )

            return False


#-----------------------------------------------------------------------------
# Name			: BeginNextState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def BeginNextState(self, eCurrentState, rnBeginPosition, nPosition) -> "EFixedStringListParseState":
    match eCurrentState:
        case E_FIXED_STRING_LIST_PARSE_STATE_NONE:
            case E_FIXED_STRING_LIST_PARSE_STATE_IN_COMMENT:
                case E_FIXED_STRING_LIST_PARSE_STATE_IN_STRING:
                    case E_FIXED_STRING_LIST_PARSE_STATE_IN_TEXT:
                        case E_FIXED_STRING_LIST_PARSE_STATE_COUNT:
                            return eCurrentState

        case E_FIXED_STRING_LIST_PARSE_STATE_BEGIN_COMMENT:
            return E_FIXED_STRING_LIST_PARSE_STATE_IN_COMMENT

        case E_FIXED_STRING_LIST_PARSE_STATE_BEGIN_STRING:
            case E_FIXED_STRING_LIST_PARSE_STATE_BEGIN_STRING_PRE:
                rnBeginPosition = nPosition

                return E_FIXED_STRING_LIST_PARSE_STATE_IN_STRING

        case E_FIXED_STRING_LIST_PARSE_STATE_BEGIN_TEXT:
            rnBeginPosition = nPosition + 1

            return E_FIXED_STRING_LIST_PARSE_STATE_IN_TEXT

        case _:
            Assert( not "Invalid State" )

            return E_FIXED_STRING_LIST_PARSE_STATE_NONE


#*****************************************************************************
#
# End of File : CFixedStringListW.cpp
#
#*****************************************************************************
