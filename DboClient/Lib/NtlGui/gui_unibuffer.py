# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_unibuffer.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_unibuffer.cpp` (685 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_unibuffer import *  # noqa: F403 (it is fine)
from gui_font import *  # noqa: F403 (it is fine)


# PROFILE
from NtlProfiler import *  # noqa: F403 (it is fine)

START_GUI

MAX_INPUTBOX_LENGTH = 0xFFFF

HINSTANCE CUniBuffer.m_hDll = None  # Uniscribe DLL handle
HRESULT (WINAPI *CUniBuffer._ScriptApplyDigitSubstitution)( const SCRIPT_DIGITSUBSTITUTE*, SCRIPT_CONTROL*, SCRIPT_STATE* ) = Dummy_ScriptApplyDigitSubstitution
HRESULT (WINAPI *CUniBuffer._ScriptStringAnalyse)( HDC, const VOID *, int, int, int, DWORD, int, SCRIPT_CONTROL*, SCRIPT_STATE*, const int*, SCRIPT_TABDEF*, const BYTE*, SCRIPT_STRING_ANALYSIS* ) = Dummy_ScriptStringAnalyse
HRESULT (WINAPI *CUniBuffer._ScriptStringCPtoX)( SCRIPT_STRING_ANALYSIS, int, BOOL, int* ) = Dummy_ScriptStringCPtoX
HRESULT (WINAPI *CUniBuffer._ScriptStringXtoCP)( SCRIPT_STRING_ANALYSIS, int, int*, int* ) = Dummy_ScriptStringXtoCP
HRESULT (WINAPI *CUniBuffer._ScriptStringFree)( SCRIPT_STRING_ANALYSIS* ) = Dummy_ScriptStringFree
const SCRIPT_LOGATTR* (WINAPI *CUniBuffer._ScriptString_pLogAttr)( SCRIPT_STRING_ANALYSIS ) = Dummy_ScriptString_pLogAttr
const int* (WINAPI *CUniBuffer._ScriptString_pcOutChars)( SCRIPT_STRING_ANALYSIS ) = Dummy_ScriptString_pcOutChars

def Initialize(self) -> "VOID":
    if m_hDll:  # Only need to do once
        return

    wszPath = [None] * GUI_MAX_PATH  # was WCHAR[GUI_MAX_PATH]
    if not .GetSystemDirectory( wszPath, GUI_MAX_PATH ):
        return

    # Verify whether it is safe to concatenate these strings
    len1 = lstrlen(wszPath)
    len2 = lstrlen(UNISCRIBE_DLLNAME)
    if len1 + len2 > GUI_MAX_PATH:
        return

    # We have verified that the concatenated string will fit into wszPath,
    # so it is safe to concatenate them.
    StringCchCat( wszPath, GUI_MAX_PATH, UNISCRIBE_DLLNAME )

    m_hDll = LoadLibrary( wszPath )
    if not m_hDll:
        return

    Temp: "FARPROC" = None
    GETPROCADDRESS( m_hDll, ScriptApplyDigitSubstitution, Temp )
    GETPROCADDRESS( m_hDll, ScriptStringAnalyse, Temp )
    GETPROCADDRESS( m_hDll, ScriptStringCPtoX, Temp )
    GETPROCADDRESS( m_hDll, ScriptStringXtoCP, Temp )
    GETPROCADDRESS( m_hDll, ScriptStringFree, Temp )
    GETPROCADDRESS( m_hDll, ScriptString_pLogAttr, Temp )
    GETPROCADDRESS( m_hDll, ScriptString_pcOutChars, Temp )



def Uninitialize(self) -> "VOID":
    if m_hDll:
        PLACEHOLDERPROC( ScriptApplyDigitSubstitution )
        PLACEHOLDERPROC( ScriptStringAnalyse )
        PLACEHOLDERPROC( ScriptStringCPtoX )
        PLACEHOLDERPROC( ScriptStringXtoCP )
        PLACEHOLDERPROC( ScriptStringFree )
        PLACEHOLDERPROC( ScriptString_pLogAttr )
        PLACEHOLDERPROC( ScriptString_pcOutChars )

        FreeLibrary( m_hDll )
        m_hDll = None

def SetSizeCalcEnable(self, arg1) -> "VOID":
    NTL_ARRAY_DELETE( m_pSize )
    NTL_ARRAY_DELETE( m_pCPtoXSize )

    m_pSize = NTL_NEW WORD [m_nBufferSize]
    m_pCPtoXSize = NTL_NEW INT [m_nBufferSize]

    m_bSizeCalc = True

def SetBufferSize(self, nNewSize) -> "bool":
    # If the current size is already the maximum allowed,
    # we can't possibly allocate more.
    if m_nBufferSize == MAX_INPUTBOX_LENGTH:
        return False

    nAllocateSize = ( nNewSize == -1 or nNewSize < m_nBufferSize * 2 ) ? ( m_nBufferSize ? m_nBufferSize * 2 : 256 ) : nNewSize * 2

    # Cap the buffer size at the maximum allowed.
    if nAllocateSize > MAX_INPUTBOX_LENGTH:
        nAllocateSize = MAX_INPUTBOX_LENGTH

    pTempBuffer = NTL_NEW WCHAR[nAllocateSize]
    if not pTempBuffer:
        return False

    if m_pwszBuffer:
        CopyMemory( pTempBuffer, m_pwszBuffer, m_nBufferSize * len(WCHAR) )

        NTL_ARRAY_DELETE( m_pwszBuffer )
    else:
        ZeroMemory( pTempBuffer, len(WCHAR) * nAllocateSize )

    if m_bSizeCalc:
        pSize = NTL_NEW WORD [nAllocateSize]

        if m_pSize:
            CopyMemory( pSize, m_pSize, m_nBufferSize * len(WORD) )
            NTL_ARRAY_DELETE( m_pSize )

        pIntSize = NTL_NEW INT [nAllocateSize]

        if m_pCPtoXSize:
            CopyMemory( pIntSize, m_pCPtoXSize, m_nBufferSize * len(INT) )
            NTL_ARRAY_DELETE( m_pCPtoXSize )

        m_pCPtoXSize = pIntSize
        m_pSize = pSize

    m_pwszBuffer = pTempBuffer
    m_nBufferSize = nAllocateSize
    return True


def Analyse(self) -> "HRESULT":
    if m_Analysis:
        _ScriptStringFree( m_Analysis )

    ScriptControl: "SCRIPT_CONTROL" = None  # For uniscribe
    ScriptState: "SCRIPT_STATE" = None  # For uniscribe
    ZeroMemory( ScriptControl, len(ScriptControl) )
    ZeroMemory( ScriptState, len(ScriptState) )
    _ScriptApplyDigitSubstitution ( None, ScriptControl, ScriptState )

    if not m_pFont:
        return E_FAIL

    hFont = m_pFont.GetHFont()
    hdc = m_pFont.GetHdc()
    hFont = SelectObject(hdc, hFont)

    hr = _ScriptStringAnalyse( hdc, m_pwszBuffer, lstrlenW( m_pwszBuffer ) + 1, lstrlenW( m_pwszBuffer ) * 3 / 2 + 16, -1, SSA_BREAK | SSA_GLYPHS | SSA_FALLBACK | SSA_LINK, 0, ScriptControl, ScriptState, None, None, None, m_Analysis )
    if SUCCEEDED( hr ):
        m_bAnalyseRequired = False  # Analysis is up-to-date

    SelectObject(hdc, hFont)

    return hr


def __init__(self, nInitialSize):
    CUniBuffer.Initialize()  # ensure static vars are properly init'ed first

    m_nBufferSize = 0
    m_pwszBuffer = None
    m_bAnalyseRequired = True
    m_Analysis = None
    m_pFont = None
    m_bSizeCalc = False
    m_pSize = None
    m_pCPtoXSize = None

    if nInitialSize > 0:
        SetBufferSize( nInitialSize )

def __init__(self, buffer):
    CUniBuffer.Initialize()  # ensure static vars are properly init'ed first

    m_nBufferSize = buffer.m_nBufferSize
    m_bSizeCalc = buffer.m_bSizeCalc
    m_pSize = None
    m_pCPtoXSize = None
    m_pwszBuffer = None
    if m_nBufferSize > 0:


        # SetBufferSize( buffer.m_nBufferSize );
        m_pwszBuffer = NTL_NEW WCHAR[buffer.m_nBufferSize]
        memcpy( m_pwszBuffer, buffer.m_pwszBuffer, len(WCHAR) * buffer.m_nBufferSize )

        if m_bSizeCalc:
            m_pSize = NTL_NEW WORD[buffer.m_nBufferSize]
            memcpy( m_pSize, buffer.m_pSize, len(WORD) * buffer.m_nBufferSize )

            m_pCPtoXSize = NTL_NEW INT[buffer.m_nBufferSize]
            memcpy( m_pCPtoXSize, buffer.m_pCPtoXSize, len(INT) * buffer.m_nBufferSize )

    m_bAnalyseRequired = buffer.m_bAnalyseRequired
    m_Analysis = buffer.m_Analysis
    m_pFont = buffer.m_pFont


def __del__(self):
    NTL_ARRAY_DELETE( m_pSize )
    NTL_ARRAY_DELETE( m_pCPtoXSize )
    NTL_ARRAY_DELETE( m_pwszBuffer )

    m_nBufferSize = 0

    if m_Analysis:
        _ScriptStringFree( m_Analysis )

WCHAR& CUniBuffer.operator[]( int n )  # No param checking
    # This version of operator[] is called only
    # if we are asking for write access, so
    # re-analysis is required.

    m_bAnalyseRequired = True
    return m_pwszBuffer[n]

def SetFont(self, pFont) -> "VOID":
    # 만약 이전의 폰트가 있었다면 Uniscribe와 동기를 맞춰줘야 한다.
    if m_pFont:
        m_bAnalyseRequired = True

        # 폰트를 적용하고,
        m_pFont = pFont

        # Uniscribe말고도 UI Library내부의 보관하고 있는 폰트 Size를
        # 여기서 계산한다. ( m_bSizeCalc 모드일 경우. )
        if m_bSizeCalc:
            size: "SIZE" = None
            nBufferSize = GetTextSize()

            hFont = SelectObject(m_pFont.GetHdc(), m_pFont.GetHFont())

            nWidth = 0
            for i in range(0, nBufferSize):
                .GetTextExtentPoint32( m_pFont.GetHdc(), m_pwszBuffer[i], 1, size )
                m_pSize[i] = size.cx
                m_pCPtoXSize[i] = nWidth
                nWidth += size.cx

            SelectObject(m_pFont.GetHdc(), hFont)
    # 가장 처음 실행이라면 그냥 Font 셋팅.
    else:
        m_pFont = pFont

def Clear(self) -> "VOID":
    if m_pwszBuffer == None:
        return

    *m_pwszBuffer = L'\0'

    if m_pSize:
        memset( m_pSize, 0, len(WORD) * m_nBufferSize )

    if m_pCPtoXSize:
        memset( m_pCPtoXSize, 0, len(INT) * m_nBufferSize )

    m_bAnalyseRequired = True


#--------------------------------------------------------------------------------------
# Inserts the char at specified index.
# If nIndex == -1, insert to the end.
#--------------------------------------------------------------------------------------
def InsertChar(self, nIndex, wChar) -> "bool":
    assert( nIndex >= 0 )

    if nIndex < 0 or nIndex > lstrlenW( m_pwszBuffer ):
        return False  # invalid index

    # Check for maximum length allowed
    if GetTextSize() + 1 >= MAX_INPUTBOX_LENGTH:
        return False

    if lstrlenW( m_pwszBuffer ) + 1 >= m_nBufferSize:
        if not SetBufferSize( -1 ):
            return False  # out of memory

    assert( m_nBufferSize >= 2 )

    # Shift the characters after the index, start by copying the null terminator
    nLen = lstrlenW(m_pwszBuffer)
    dest = m_pwszBuffer + nLen+1
    stop = m_pwszBuffer + nIndex
    src = dest - 1

    while dest > stop:
        *dest -= 1 = *src -= 1

    if m_pSize:
        sizedest = m_pSize + nLen+1
        sizestop = m_pSize + nIndex
        sizesrc = sizedest - 1

        while sizedest > sizestop:
            *sizedest -= 1 = *sizesrc -= 1

        if m_pFont:
            hFont = SelectObject(m_pFont.GetHdc(), m_pFont.GetHFont())

            size: "SIZE" = None
            .GetTextExtentPoint32( m_pFont.GetHdc(), wChar, 1, size )
            m_pSize[nIndex] = size.cx

            SelectObject(m_pFont.GetHdc(), hFont)

    # Set new character
    m_pwszBuffer[ nIndex ] = wChar
    m_bAnalyseRequired = True

    return True


#--------------------------------------------------------------------------------------
# Removes the char at specified index.
# If nIndex == -1, remove the last char.
#--------------------------------------------------------------------------------------
def RemoveChar(self, nIndex) -> "bool":
    nLen = lstrlenW( m_pwszBuffer )
    if not nLen or nIndex < 0 or nIndex >= nLen:
        return False  # Invalid index

    MoveMemory( m_pwszBuffer + nIndex, m_pwszBuffer + nIndex + 1, len(WCHAR) * ( lstrlenW( m_pwszBuffer ) - nIndex ) )
    m_bAnalyseRequired = True

    if m_pFont and m_pSize:
        MoveMemory( m_pSize + nIndex, m_pSize + nIndex + 1, len(WORD) * ( nLen - nIndex ) )

    return True


#--------------------------------------------------------------------------------------
# Inserts the first nCount characters of the string pStr at specified index.
# If nCount == -1, the entire string is inserted.
# If nIndex == -1, insert to the end.
#--------------------------------------------------------------------------------------
def InsertString(self, nIndex, pStr, nCount) -> "bool":
    assert( nIndex >= 0 )

    if nIndex > lstrlenW( m_pwszBuffer ):
        return False  # invalid index

    if -1 == nCount:
        nCount = lstrlenW( pStr )

    # Check for maximum length allowed
    if GetTextSize() + nCount >= MAX_INPUTBOX_LENGTH:
        return False

    if lstrlenW( m_pwszBuffer ) + nCount >= m_nBufferSize:
        if not SetBufferSize( lstrlenW( m_pwszBuffer ) + nCount + 1 ):
            return False  # out of memory

    nLen = lstrlenW( m_pwszBuffer )

    MoveMemory( m_pwszBuffer + nIndex + nCount, m_pwszBuffer + nIndex, len(WCHAR) * ( nLen - nIndex + 1 ) )
    CopyMemory( m_pwszBuffer + nIndex, pStr, nCount * len(WCHAR) )
    m_bAnalyseRequired = True

    if m_pFont and m_pSize:
        hFont = SelectObject(m_pFont.GetHdc(), m_pFont.GetHFont())

        size: "SIZE" = None
        MoveMemory( m_pSize + nIndex + nCount, m_pSize + nIndex, len(WORD) * ( nLen - nIndex + 1 ) )
        for i in range(0, nCount):
            .GetTextExtentPoint32( m_pFont.GetHdc(), pStr[i], 1, size )
            m_pSize[nIndex+i] = size.cx

        SelectObject(m_pFont.GetHdc(), hFont)

    return True


def SetText(self, wszText) -> "bool":
    assert( wszText != None )

    nRequired = int(wcslen( wszText ) + 1)

    # Check for maximum length allowed
    if nRequired >= MAX_INPUTBOX_LENGTH:
        return False

    while GetBufferSize() < nRequired:
        if not SetBufferSize(-1):
            break

    # Check again in case out of memory occurred inside while loop.
    if GetBufferSize() >= nRequired:
        wcscpy_s( m_pwszBuffer, GetBufferSize(), wszText )
        m_bAnalyseRequired = True

        # If m_pSize is assigned, the width of the character is calculated and stored in m_pSize.
        if m_bSizeCalc:
            size: "SIZE" = None
            nBufferSize = GetTextSize()

            hFont = SelectObject(m_pFont.GetHdc(), m_pFont.GetHFont())

            nWidth = 0
            for i in range(0, nBufferSize):
                .GetTextExtentPoint32( m_pFont.GetHdc(), wszText[i], 1, size )
                m_pSize[i] = size.cx
                m_pCPtoXSize[i] = nWidth
                nWidth += size.cx

            SelectObject(m_pFont.GetHdc(), hFont)

        return True
    else:
        return False


def CPtoX(self, nCP, bTrail, pX) -> "HRESULT":
    assert( pX )
    *pX = 0  # Default
    hr = S_OK

    if m_bSizeCalc:
        *pX = GetItemSizeByFirst( nCP )
    else:
        if m_bAnalyseRequired:
            hr = Analyse()

        if SUCCEEDED( hr ):
            hr = _ScriptStringCPtoX( m_Analysis, nCP, bTrail, pX )

    return hr


def XtoCP(self, nX, pCP, pnTrail) -> "HRESULT":
    assert( pCP and pnTrail )
    *pCP = 0  # Default
    *pnTrail = False

    hr = S_OK
    if m_bAnalyseRequired:
        hr = Analyse()

    if SUCCEEDED( hr ):
        hr = _ScriptStringXtoCP( m_Analysis, nX, pCP, pnTrail )

    # If the coordinate falls outside the text region, we
    # can get character positions that don't exist.  We must
    # filter them here and convert them to those that do exist.
    if *pCP == -1 and *pnTrail:
        *pCP = 0
        *pnTrail = False
    else:
        if *pCP > lstrlenW( m_pwszBuffer ) and *pnTrail == False:
            *pCP = lstrlenW( m_pwszBuffer ); *pnTrail = True

    return hr


def GetPriorItemPos(self, nCP, pPrior) -> "VOID":
    *pPrior = nCP  # Default is the char itself

    if m_bAnalyseRequired:
        if FAILED( Analyse() ):
            return

    pLogAttr = _ScriptString_pLogAttr( m_Analysis )
    if not pLogAttr:
        return

    if not _ScriptString_pcOutChars( m_Analysis ):
        return
    nInitial = *_ScriptString_pcOutChars( m_Analysis )
    if nCP - 1 < nInitial:
        nInitial = nCP - 1

    while True:  # was: for(int i = nInitial; i > 0; --i)  TODO(snake): figure out what this loop does
        if pLogAttr[i].fWordStop or ( not pLogAttr[i].fWhiteSpace and pLogAttr[i-1].fWhiteSpace ):
            *pPrior = i
            return

    # We have reached index 0.  0 is always a break point, so simply return it.
    *pPrior = 0


def GetNextItemPos(self, nCP, pPrior) -> "VOID":
    *pPrior = nCP  # Default is the char itself

    hr = S_OK
    if m_bAnalyseRequired:
        hr = Analyse()
    if FAILED( hr ):
        return

    pLogAttr = _ScriptString_pLogAttr( m_Analysis )
    if not pLogAttr:
        return

    if not _ScriptString_pcOutChars( m_Analysis ):
        return
    nInitial = *_ScriptString_pcOutChars( m_Analysis )
    if nCP + 1 < nInitial:
        nInitial = nCP + 1
    for i in range(nInitial, *_ScriptString_pcOutChars( m_Analysis ) - 1):
        if pLogAttr[i].fWordStop:  # Either the fWordStop flag is set
            *pPrior = i
            return
        else:
            if pLogAttr[i].fWhiteSpace and not pLogAttr[i+1].fWhiteSpace:
                *pPrior = i+1  # The next char is a word stop
                return
    # We have reached the end. It's always a word stop, so simply return it.
    *pPrior = *_ScriptString_pcOutChars( m_Analysis ) - 1

def GetItemSize(self, nCP) -> "INT":
    if m_pSize == None:
        return 0

    if nCP <= 0:
        return 0

    nCP = nCP - 1

    if nCP >= m_nBufferSize:
        return 0

    return m_pSize[nCP]

def GetItemSizeByFirst(self, nCP) -> "INT":
    if m_pCPtoXSize == None:
        return 0

    if nCP >= m_nBufferSize:
        return 0

    if nCP < 0:
        return 0

    nTextSize = GetTextSize()
    if nCP >= nTextSize:
        return m_pCPtoXSize[nTextSize-1] + m_pSize[nTextSize-1]

    return m_pCPtoXSize[nCP]

def SetSizeCopy(self, pSize, pCPtoXSize, nBufferSize) -> "VOID":
    NTL_ARRAY_DELETE( m_pSize )
    NTL_ARRAY_DELETE( m_pCPtoXSize )

    assert( m_nBufferSize or "CUniBuffer::SetSizeCopy - BufferSize is 0" )

    m_pSize = NTL_NEW WORD[m_nBufferSize]
    m_pCPtoXSize = NTL_NEW int[m_nBufferSize]

    .CopyMemory( m_pSize, pSize, len(WORD) * nBufferSize )
    .CopyMemory( m_pCPtoXSize, pCPtoXSize, len(INT) * nBufferSize )

def GetSizeBuffer(self) -> "WORD":
    if m_pSize:
        return m_pSize

    return None

def GetCPtoXSizeBuffer(self) -> "INT":
    if m_pCPtoXSize:
        return m_pCPtoXSize

    return None

END_GUI
