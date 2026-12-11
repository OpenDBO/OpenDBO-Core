# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_fontmanager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_fontmanager.cpp` (896 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_fontmanager import *  # noqa: F403 (it is fine)
from gui_font import *  # noqa: F403 (it is fine)
from gui_texture import *  # noqa: F403 (it is fine)
from gui_componenttokenizer import *  # noqa: F403 (it is fine)
import direct  # surely this is on PyPI

g_FontTime: "LARGE_INTEGER" = None

START_GUI

GUI_FONT_ALPHA_FIX32 = lambda fixvalue: None
uAlpha = (*pSrc32); \
if uAlpha == 255:
    \
uAlpha = 255 << 24
\
else:
    \
uAlpha = ( uAlpha > fixvalue ) ? ( uAlpha - fixvalue ) << 24 : 0


GUI_FONT_ALPHA_FIX16 = lambda fixvalue: None
uAlpha = (*pSrc32); \
if uAlpha == 255:
    \
uAlpha = ( 255 >> 4 ) << 12; \
else:
    \
uAlpha = ( uAlpha > fixvalue ) ? ( ( uAlpha - fixvalue ) >> 4 ) << 12 : 0

GUI_FONT_ALPHA_FIX_VALUE = 48

g_FontMgr: "CFontManager" = None

def GetGuiFontManager(arg0) -> "CFontManager":
    return &g_FontMgr

def __init__(self):
    m_hDC = None
    m_hbmBitmap = None
    m_pBitmapBits = None
    m_nDCWidth = 1024
    m_nDCHeight = 256
    m_nDCShift = 10  # m_nDCWidth = 2^10;

def __del__(self):
    Terminate()

def Initialize(self, pFilename) -> "bool":
    if not ParseFontData(str(pFilename)):
        DBO_ASSERT(False, "Gui Font Parse Fail")
        return False

    CreateBitmapDC()

    return True

def Terminate(self, arg1) -> "VOID":
    bValid: "bool" = None
    dict.iterator the
    for the in range(m_mapFont.begin(), m_mapFont.end()):
        bValid = (*the).second.IsValid()

        while bValid:
            (*the).second.Unload(m_hDC)
            bValid = (*the).second.IsValid()

        NTL_DELETE( (*the).second )

    m_mapFont.clear()

    it: "dict.iterator" = None
    for it in range(m_mapFontResource.begin(), m_mapFontResource.end()):
        UnRegisterFont( it.first, False )

    m_mapFontResource.clear()

    ReleaseBitmapDC()

def CreateGuiFont(self, pFontName, nHeight, nAttribute) -> "CGuiFont":
    pFontInfo = GetFontInfo( pFontName )

    strKey: "str" = None

    if pFontInfo:
        strKey = GetKey( pFontInfo.strFontname.c_str(), 0, nHeight, nAttribute )
        pFontName = pFontInfo.strFontname.c_str()
    else:
        strKey = GetKey( pFontName, 0, nHeight, nAttribute )

    pFont = Find(strKey)

    if pFont == None:
        pFont = NTL_NEW CGuiFont
        if not pFont.Load(m_hDC, pFontName, strKey, 0, nHeight, nAttribute, True):
            NTL_DELETE( pFont )
        else:
            m_mapFont[strKey] = pFont
    else:
        pFont.Load(m_hDC, pFontName, strKey, 0, nHeight, nAttribute, True)

    return pFont

def DeleteGuiFont(self, pFont) -> "VOID":
    if pFont == None:
        return

    strKey = pFont.Getkey()
    pFont.Unload(m_hDC)

    if not pFont.IsValid():
        dict.iterator the
        the = m_mapFont.find(strKey)
        m_mapFont.erase(the)

        strFontName = pFont.GetFontName()

        NTL_DELETE( pFont )

def BitmapToTexture(self, pTexture, rect, textcolor, nEffectMode=TE_NONE */, effectcolor=0 */, nEffectValue=0 */, bUseBgColor=False */, bgcolor=0 */) -> "VOID":
    # TEST BLOCK START
    begin_tick: "LARGE_INTEGER" = None
    QueryPerformanceCounter( begin_tick )
    # TEST BLOCK END

    if not pTexture:
        return

    nTWidth = pTexture.GetWidth()
    nTHeight = pTexture.GetHeight()

    nWidth = rect.GetWidth()
    nHeight = rect.GetHeight()

    if rect.right > nTWidth:
        nWidth -= rect.right - nTWidth

    if rect.bottom > nTHeight:
        nHeight -= rect.bottom - nTHeight

    if nWidth < 0 or nHeight < 0:
        return

    BYTE byRed, byGreen, byBlue
    byRed = byGreen = byBlue = 0
    pBits = pTexture.LockWrite()
    if not pBits:
        DBO_ASSERT( pBits, "pBits is Null" )
        return

    nStride = pTexture.GetStride()

    DBO_ASSERT( pBits, "pBits is Null" )

    unsigned char byBgRed, byBgGreen, byBgBlue
    byBgRed = GetRValue( bgcolor )
    byBgBlue = GetBValue( bgcolor )
    byBgGreen = GetGValue( bgcolor )

    unsigned char byTextRed, byTextGreen, byTextBlue
    byTextRed = GetRValue( textcolor )
    byTextBlue = GetBValue( textcolor )
    byTextGreen = GetGValue( textcolor )

    unsigned char byEffectRed, byEffectGreen, byEffectBlue
    byEffectRed = GetRValue( effectcolor )
    byEffectBlue = GetBValue( effectcolor )
    byEffectGreen = GetGValue( effectcolor )

    #WORD wEffectColor = (WORD)( ( GetRValue( effectcolor )  >> 4 ) << 8 ) | ( ( GetGValue( effectcolor ) >> 4 ) << 4) | ( GetBValue( effectcolor ) >> 4 );
    #WORD wTextColor = (WORD)( ( GetRValue( textcolor )  >> 4 ) << 8 ) | ( ( GetGValue( textcolor ) >> 4) << 4 ) | ( GetBValue( textcolor ) >> 4 );

    pSrc32 = m_pBitmapBits

    # #ifdef FONT_USE_32BIT  (preprocessor? i barely know her)
    pDest32: "DWORD" = None
    for i in range(0, nHeight):
        pDest32 = (pBits + nStride*(i+rect.top) + rect.left*len(DWORD))
        pSrc32 = (m_pBitmapBits + (i << m_nDCShift))

        for j in range(0, nWidth):
            GUI_FONT_ALPHA_FIX32( GUI_FONT_ALPHA_FIX_VALUE )

            if bUseBgColor:
                if uAlpha == 0:
                    *pDest32 = ( ((byBgRed) << 16) | ((byBgGreen) << 8) | (byBgBlue) | 0xff000000 )
                else:
                    *pDest32 = ( ((byTextRed) << 16) | ((byTextGreen) << 8) | (byTextBlue) | uAlpha )
            else:
                *pDest32 = ( ((byTextRed) << 16) | ((byTextGreen) << 8) | (byTextBlue) | uAlpha )

            pSrc32 += 1
            pDest32 += 1
    # #else
    pDest16: "WORD" = None

    if nEffectMode == TE_OUTLINE:
        if nEffectValue > GUI_FONT_OUTLINE_MAXVALUE:
            nEffectValue = GUI_FONT_OUTLINE_MAXVALUE

        nRevisedEffectValue = ( nEffectValue * 2 ) + 3

        for i in range(0, nHeight):
            pDest16 = ( pBits + nStride * ( i + rect.top ) + rect.left * len( WORD ) )
            pSrc32 = ( m_pBitmapBits + ( i << m_nDCShift ) )

            for j in range(0, nWidth):
                if bUseBgColor:
                    SetPixel( pDest16, 255, bgcolor )

                byAlpha = GetRevisedAlpha( pSrc32, nEffectMode )

                if byAlpha:
                    for x in range(0, nRevisedEffectValue):
                        nRevisedXOffset = x - nRevisedEffectValue / 2

                        for y in range(0, nRevisedEffectValue):
                            nRevisedYOffset = y - nRevisedEffectValue / 2

                            if rect.left + j + nRevisedXOffset < 0 or rect.left + j + nRevisedXOffset >= nTWidth or rect.top + i + nRevisedYOffset < 0 or rect.top + i + nRevisedYOffset >= nTHeight:
                                continue

                            pOutLineDest = ( pDest16 + nStride * nRevisedYOffset + nRevisedXOffset * len( WORD ) )

                            if *pOutLineDest:
                                dwResultAlpha = ( ( *pOutLineDest >> 12 ) << 4 ) + GetOutlineAlpha( nEffectValue, x, y, byAlpha )
                                if dwResultAlpha > 255:
                                    dwResultAlpha = 255
                                SetPixel( pOutLineDest, dwResultAlpha, byEffectRed, byEffectGreen, byEffectBlue )
                            else:
                                SetPixel( pOutLineDest, GetOutlineAlpha( nEffectValue, x, y, byAlpha ), byEffectRed, byEffectGreen, byEffectBlue )

                            #if( *pOutLineDest )
                            #{
                            #	DWORD dwResultAlpha = ( ( ( ( *pOutLineDest >> 12 ) << 4 ) + GetOutlineAlpha( nEffectValue, x, y, byAlpha ) ) );
                            #	if( dwResultAlpha > 255 )
                            #		dwResultAlpha = 255;
                            #	wResult = wEffectColor | dwResultAlpha >> 4 << 12;
                            #	*pOutLineDest = wResult;
                            #}
                            #else
                            #{
                            #	wResult = wEffectColor | ( GetOutlineAlpha( nEffectValue, x, y, byAlpha ) >> 4 << 12 );
                            #	*pOutLineDest =wResult;
                            #}

                pSrc32 += 1
                pDest16 += 1

        for i in range(0, nHeight):
            pDest16 = ( pBits + nStride * ( i + rect.top ) + rect.left * len( WORD ) )
            pSrc32 = ( m_pBitmapBits + ( i << m_nDCShift ) )

            for j in range(0, nWidth):
                byAlpha = GetRevisedAlpha( pSrc32, nEffectMode )

                if byAlpha:
                    SetBlendedPixel( pDest16, byAlpha, byTextRed, byTextGreen, byTextBlue )

                pSrc32 += 1
                pDest16 += 1
    else:
        for i in range(0, nHeight):
            pDest16 = ( pBits + nStride * ( i + rect.top ) + rect.left * len( WORD ) )
            pSrc32 = ( m_pBitmapBits + ( i << m_nDCShift ) )

            for j in range(0, nWidth):
                byAlpha = GetRevisedAlpha( pSrc32, nEffectMode )

                if bUseBgColor:
                    SetPixel( pDest16, 255, bgcolor )

                if byAlpha:
                    if nEffectMode == TE_NONE:
                        if bUseBgColor:
                            SetBlendedPixel( pDest16, byAlpha, byTextRed, byTextGreen, byTextBlue )
                        else:
                            SetPixel( pDest16, byAlpha, byTextRed, byTextGreen, byTextBlue )
                    elif nEffectMode == TE_SHADOW:
                        pShadowDest16 = ( pBits + nStride * ( i + nEffectValue + rect.top ) + ( j + rect.left + nEffectValue ) * len( WORD ) )

                        if rect.right + nEffectValue < nTWidth and rect.bottom + nEffectValue < nTHeight:
                            SetPixel( pShadowDest16, byAlpha, byEffectRed, byEffectGreen, byEffectBlue )

                        SetBlendedPixel( pDest16, byAlpha, byTextRed, byTextGreen, byTextBlue )

                pSrc32 += 1
                pDest16 += 1

    # #endif

    pTexture.UnLock()

    end_tick: "LARGE_INTEGER" = None
    QueryPerformanceCounter( end_tick )

    if g_FontTime.QuadPart < end_tick.QuadPart - begin_tick.QuadPart:
        g_FontTime.QuadPart = end_tick.QuadPart - begin_tick.QuadPart

def BitmapToTexture(self, pTexture, rtSrc, rtDest, textcolor, nEffectMode=TE_NONE */, effectcolor=0 */, nEffectValue=0 */, bUseBgColor=False */, bgcolor=0 */) -> "VOID":
    if not pTexture:
        return

    nTWidth = pTexture.GetWidth()
    nTHeight = pTexture.GetHeight()

    nSrcWidth = rtSrc.GetWidth()
    nSrcHeight = rtSrc.GetHeight()

    if rtDest.right > nTWidth:
        nSrcWidth -= rtDest.right - nTWidth

    if rtDest.bottom > nTHeight:
        nSrcHeight -= rtDest.bottom - nTHeight

    if nSrcHeight < 0 or nSrcWidth < 0:
        return

    unsigned char byRed, byGreen, byBlue
    byRed = byGreen = byBlue = 0
    pBits = pTexture.LockWrite()

    if not pBits:
        DBO_ASSERT( pBits, "pBits is Null" )
        return

    nStride = pTexture.GetStride()

    DBO_ASSERT( pBits, "pBits is Null" )

    unsigned char byBgRed, byBgGreen, byBgBlue
    byBgRed = GetRValue( bgcolor )
    byBgBlue = GetBValue( bgcolor )
    byBgGreen = GetGValue( bgcolor )

    unsigned char byTextRed, byTextGreen, byTextBlue
    byTextRed = GetRValue( textcolor )
    byTextBlue = GetBValue( textcolor )
    byTextGreen = GetGValue( textcolor )

    unsigned char byEffectRed, byEffectGreen, byEffectBlue
    byEffectRed = GetRValue( effectcolor )
    byEffectBlue = GetBValue( effectcolor )
    byEffectGreen = GetGValue( effectcolor )

    pSrc32 = m_pBitmapBits

    # #ifdef FONT_USE_32BIT
    uAlpha: "int" = None
    pDest32: "DWORD" = None
    for i in range(0, nSrcHeight):
        pDest32 = (pBits + nStride*(i+rtDest.top) + rtDest.left*len(DWORD))
        pSrc32 = (m_pBitmapBits + ((i+rtSrc.top) << m_nDCShift))

        for j in range(0, nSrcWidth):
            GUI_FONT_ALPHA_FIX32( GUI_FONT_ALPHA_FIX_VALUE )

            if bUseBgColor:
                if uAlpha == 0:
                    *pDest32 = ( ((byBgRed) << 16) | ((byBgGreen) << 8) | (byBgBlue) | 0xff000000 )
                else:
                    *pDest32 = ( ((byTextRed) << 16) | ((byTextGreen) << 8) | (byTextBlue) | uAlpha )
            else:
                *pDest32 = ( ((byTextRed) << 16) | ((byTextGreen) << 8) | (byTextBlue) | uAlpha )

            pSrc32 += 1
            pDest32 += 1
    # #else
    pDest16: "WORD" = None

    if nEffectMode == TE_OUTLINE:
        if nEffectValue > GUI_FONT_OUTLINE_MAXVALUE:
            nEffectValue = GUI_FONT_OUTLINE_MAXVALUE

        nRevisedEffectValue = ( nEffectValue * 2 ) + 3

        for i in range(0, nSrcHeight):
            pDest16 = ( pBits + nStride * ( i + rtDest.top ) + rtDest.left * len( WORD ) )
            pSrc32 = ( m_pBitmapBits + ( ( i + rtSrc.top ) << m_nDCShift ) )

            for j in range(0, nSrcWidth):
                if bUseBgColor:
                    SetPixel( pDest16, 255, bgcolor )

                byAlpha = GetRevisedAlpha( pSrc32, nEffectMode )

                if byAlpha:
                    for x in range(0, nRevisedEffectValue):
                        nRevisedXOffset = x - nRevisedEffectValue / 2

                        for y in range(0, nRevisedEffectValue):
                            nRevisedYOffset = y - nRevisedEffectValue / 2

                            if rtDest.left + j + nRevisedXOffset < 0 or rtDest.left + j + nRevisedXOffset >= nTWidth or rtDest.top + i + nRevisedYOffset < 0 or rtDest.top + i + nRevisedYOffset >= nTHeight:
                                continue

                            pOutLineDest = ( pDest16 + nStride * nRevisedYOffset + nRevisedXOffset * len( WORD ) )

                            if *pOutLineDest:
                                dwResultAlpha = ( ( *pOutLineDest >> 12 ) << 4 ) + GetOutlineAlpha( nEffectValue, x, y, byAlpha )
                                if dwResultAlpha > 255:
                                    dwResultAlpha = 255
                                SetPixel( pOutLineDest, dwResultAlpha, byEffectRed, byEffectGreen, byEffectBlue )
                            else:
                                SetPixel( pOutLineDest, GetOutlineAlpha( nEffectValue, x, y, byAlpha ), byEffectRed, byEffectGreen, byEffectBlue )

                pSrc32 += 1
                pDest16 += 1

        for i in range(0, nSrcHeight):
            pDest16 = ( pBits + nStride * ( i + rtDest.top ) + rtDest.left * len( WORD ) )
            pSrc32 = ( m_pBitmapBits + ( ( i + rtSrc.top ) << m_nDCShift ) )

            for j in range(0, nSrcWidth):
                byAlpha = GetRevisedAlpha( pSrc32, nEffectMode )

                if byAlpha:
                    SetBlendedPixel( pDest16, byAlpha, byTextRed, byTextGreen, byTextBlue )

                pSrc32 += 1
                pDest16 += 1
    else:
        for i in range(0, nSrcHeight):
            pDest16 = ( pBits + nStride * ( i + rtDest.top ) + rtDest.left * len( WORD ) )
            pSrc32 = ( m_pBitmapBits + ( ( i + rtSrc.top ) << m_nDCShift ) )

            for j in range(0, nSrcWidth):
                byAlpha = GetRevisedAlpha( pSrc32, nEffectMode )

                if bUseBgColor:
                    SetPixel( pDest16, 255, bgcolor )

                if byAlpha:
                    if nEffectMode == TE_NONE:
                        if bUseBgColor:
                            SetBlendedPixel( pDest16, byAlpha, byTextRed, byTextGreen, byTextBlue )
                        else:
                            SetPixel( pDest16, byAlpha, byTextRed, byTextGreen, byTextBlue )
                    elif nEffectMode == TE_SHADOW:
                        pShadowDest16 = ( pBits + nStride * ( i + nEffectValue + rtDest.top ) + ( j + rtDest.left + nEffectValue ) * len( WORD ) )

                        if rtDest.right + nEffectValue < nTWidth and rtDest.bottom + nEffectValue < nTHeight:
                            SetPixel( pShadowDest16, byAlpha, byEffectRed, byEffectGreen, byEffectBlue )

                        SetBlendedPixel( pDest16, byAlpha, byTextRed, byTextGreen, byTextBlue )

                pSrc32 += 1
                pDest16 += 1

    # #endif

    pTexture.UnLock()

def CreateBitmapDC(self, arg1) -> "VOID":
    if m_hDC:
        return

    bmi: "BITMAPINFO" = None
    ZeroMemory( bmi.bmiHeader, len(BITMAPINFOHEADER) )
    bmi.bmiHeader.biSize = len(BITMAPINFOHEADER)
    bmi.bmiHeader.biWidth = m_nDCWidth
    bmi.bmiHeader.biHeight = -m_nDCHeight
    bmi.bmiHeader.biPlanes = 1
    bmi.bmiHeader.biCompression = BI_RGB
    bmi.bmiHeader.biBitCount = 32

    # Create a DC and a bitmap for the font
    m_hDC = CreateCompatibleDC( None )
    m_hbmBitmap = CreateDIBSection( m_hDC, bmi, DIB_RGB_COLORS, (VOID**)&m_pBitmapBits, None, 0 )

    m_hbmOldBitmap = SelectObject(m_hDC, m_hbmBitmap)
    SetBkMode(m_hDC, TRANSPARENT)
    SetTextAlign(m_hDC, TA_TOP)
    SetMapMode(m_hDC, MM_TEXT)

def ReleaseBitmapDC(self, arg1) -> "VOID":
    DeleteObject( SelectObject(m_hDC, m_hbmOldBitmap) )
    DeleteDC( m_hDC )

def SetBitmapDCWidth(self, nDCWidth) -> "VOID":
    m_nDCWidth = nDCWidth

def SetBitmapDCHeight(self, nDCHeight) -> "VOID":
    m_nDCHeight = nDCHeight

def GetBitmapDCWidth(self, arg1) -> "int":
    return m_nDCWidth

def GetBitmapDCHeight(self, arg1) -> "int":
    return m_nDCHeight


def GetKey(self, pFontName, nWidth, nHeight, nAttribute) -> "str":
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    chBuff = [None] * 1024  # was char[1024]
    sprintf_s(chBuff, 1024, "%s%d%d%d", pFontName, nWidth, nHeight, nAttribute)
    # #else
    chBuff = [None] * 1024  # was char[1024]
    sprintf(chBuff, "%s%d%d%d", pFontName, nWidth, nHeight, nAttribute)
    # #endif

    return chBuff

def Find(self, strKey) -> "CGuiFont":
    dict.iterator the
    the = m_mapFont.find(strKey)
    if the == m_mapFont.end():
        return None

    return (*the).second

def RegisterFont(self, strFontFilename, strFontname, strDefinename) -> "BOOL":
    bRes = True
    #DBO_WARNING_MESSAGE("RegisterFont: " << strFontFilename.c_str() << ", strFontname: "  << strFontname.c_str() << ", strDefinename: " << strDefinename.c_str());
    if strFontFilename != "system":
        buf = [None] * GUI_MAX_PATH  # was char[GUI_MAX_PATH]
        _getcwd( buf, GUI_MAX_PATH )

        strWorkDir = buf
        strFullPath = strWorkDir + "\\font\\" + strFontFilename

        wbuf = [None] * GUI_MAX_PATH  # was WCHAR[GUI_MAX_PATH]
        memset( wbuf, 0, len( WCHAR ) * GUI_MAX_PATH )
        .MultiByteToWideChar( GetACP(), 0, strFullPath.c_str(), -1, wbuf, GUI_MAX_PATH )

        if not AddFontResourceEx( wbuf, FR_PRIVATE | FR_NOT_ENUM, None ):
            DBO_ASSERT(False, "AddFontResourceEx Fail" )
            bRes = False

    stFontInfo: "stGUIFONTINFO" = None
    stFontInfo.strFilename = strFontFilename
    stFontInfo.strFontname = strFontname

    m_mapFontResource[strDefinename] = stFontInfo

    return bRes

def UnRegisterFont(self, strDefinename, bDelIter=True */) -> "VOID":
    it: "dict.iterator" = None

    it = m_mapFontResource.find( strDefinename )

    if it == m_mapFontResource.end():
        return

    stFontInfo = &it.second

    if stFontInfo.strFilename != "system":
        buf = [None] * GUI_MAX_PATH  # was char[GUI_MAX_PATH]
        _getcwd( buf, GUI_MAX_PATH )
        strWorkDir = buf
        strFullPath = strWorkDir + "\\font\\" + stFontInfo.strFilename

        wbuf = [None] * GUI_MAX_PATH  # was WCHAR[GUI_MAX_PATH]
        memset( wbuf, 0, len( WCHAR ) * GUI_MAX_PATH )
        .MultiByteToWideChar( GetACP(), 0, strFullPath.c_str(), -1, wbuf, GUI_MAX_PATH )

        if not RemoveFontResourceEx( wbuf, FR_PRIVATE | FR_NOT_ENUM, None ):
            _ASSERT( "RemoveFontResourceEx Fail" )

    if bDelIter:
        m_mapFontResource.erase( it )

def GetFontInfo(self, strDefinename) -> "stGUIFONTINFO":
    it: "dict.iterator" = None

    it = m_mapFontResource.find( strDefinename )

    if it == m_mapFontResource.end():
        return None

    return &it.second

def ParseFontData(self, pFilename) -> "BOOL":
    CComponentTokenizer lexer( pFilename )

    if not lexer.IsSuccess():
        return False

    class EParseState(IntEnum):
        PARSE_STATE_USERDEFINENAME = auto()
        PARSE_STATE_FILENAME = auto()
        PARSE_STATE_FONTNAME = auto()

    eState = PARSE_STATE_USERDEFINENAME
    str strDefineName, strFileName, strFontName

    while True:
        token = lexer.PeekNextToken()

        if token.empty():
            break

        match eState:
            case PARSE_STATE_USERDEFINENAME:
                if token == "=":
                    eState = PARSE_STATE_FILENAME
                else:
                    strDefineName += token
            break
            case PARSE_STATE_FILENAME:
                if token == ",":
                    eState = PARSE_STATE_FONTNAME
                else:
                    strFileName += token
            break
            case PARSE_STATE_FONTNAME:
                if token == ";":
                    eState = PARSE_STATE_USERDEFINENAME

                    if RegisterFont(strFileName, strFontName, strDefineName) == False:
                        return False

                    strDefineName.clear()
                    strFileName.clear()
                    strFontName.clear()
                else:
                    strFontName += token

            break

        lexer.PopToPeek()

    return True

def GetOutlineAlpha(self, nEffectValue, nX, nY, byAlpha) -> "BYTE":
    static FLOAT GAUSSIAN3X3[3][3] = [ 1/2.0, 2/2.0, 1/2.0,
    2/2.0, 4/2.0, 2/2.0,
    1/2.0, 2/2.0, 1/2.0 }

    static FLOAT GAUSSIAN5X5[5][5] = [ 1/4.0, 1/4.0, 2/4.0, 1/4.0, 1/4.0,
    1/4.0, 2/4.0, 4/4.0, 2/4.0, 1/4.0,
    2/4.0, 4/4.0, 8/4.0, 4/4.0, 2/4.0,
    1/4.0, 2/4.0, 4/4.0, 2/4.0, 1/4.0,
    1/4.0, 1/4.0, 2/4.0, 1/4.0, 1/4.0 }

    static FLOAT GAUSSIAN7X7[7][7] = [ 1/8.0, 1/8.0, 1/8.0, 2/8.0, 1/8.0, 1/8.0, 1/8.0,
    1/8.0, 1/8.0, 2/8.0, 4/8.0, 2/8.0, 1/8.0, 1/8.0,
    1/8.0, 2/8.0, 4/8.0, 8/8.0, 4/8.0, 2/8.0, 1/8.0,
    2/8.0, 4/8.0, 8/8.0, 16/8.0, 8/8.0, 4/8.0, 2/8.0,
    1/8.0, 2/8.0, 4/8.0, 8/8.0, 4/8.0, 2/8.0, 1/8.0,
    1/8.0, 1/8.0, 2/8.0, 4/8.0, 2/8.0, 1/8.0, 1/8.0,
    1/8.0, 1/8.0, 1/8.0, 2/8.0, 1/8.0, 1/8.0, 1/8.0 }

    static FLOAT GAUSSIAN9X9[9][9] = [ 1/16.0, 1/16.0, 1/16.0, 2/16.0, 2/16.0, 2/16.0, 1/16.0, 1/16.0, 1/16.0,
    1/16.0, 1/16.0, 2/16.0, 2/16.0, 4/16.0, 2/16.0, 2/16.0, 1/16.0, 1/16.0,
    1/16.0, 2/16.0, 2/16.0, 4/16.0, 8/16.0, 4/16.0, 2/16.0, 2/16.0, 1/16.0,
    2/16.0, 2/16.0, 4/16.0, 8/16.0, 16/16.0, 8/16.0, 4/16.0, 2/16.0, 2/16.0,
    2/16.0, 4/16.0, 8/16.0, 16/16.0, 32/16.0, 16/16.0, 8/16.0, 4/16.0, 2/16.0,
    2/16.0, 2/16.0, 4/16.0, 8/16.0, 16/16.0, 8/16.0, 4/16.0, 2/16.0, 2/16.0,
    1/16.0, 2/16.0, 2/16.0, 4/16.0, 8/16.0, 4/16.0, 2/16.0, 2/16.0, 1/16.0,
    1/16.0, 1/16.0, 2/16.0, 2/16.0, 4/16.0, 2/16.0, 2/16.0, 1/16.0, 1/16.0,
    1/16.0, 1/16.0, 1/16.0, 2/16.0, 2/16.0, 2/16.0, 1/16.0, 1/16.0, 1/16.0 }

    fValue = 0.0

    match nEffectValue:
        case 3:
            fValue = GAUSSIAN9X9[nX][nY]
            break
        case 2:
            fValue = GAUSSIAN7X7[nX][nY]
            break
        case 1:
            fValue = GAUSSIAN5X5[nX][nY]
            break
        case 0:
            fValue = GAUSSIAN3X3[nX][nY]
            break

    return ( byAlpha * fValue )

def SetBlendedPixel(self, pDest, byAlpha, dwColor) -> "VOID":
    SetBlendedPixel( pDest, byAlpha, GetRValue( dwColor ), GetGValue( dwColor ), GetBValue( dwColor ) )

def SetBlendedPixel(self, pDest, byAlpha, byRed, byGreen, byBlue) -> "VOID":
    byDestAlpha = ( *pDest >> 12 ) << 4
    byDestRed = ( *pDest >> 8 ) << 4
    byDestGreen = ( *pDest >> 4 ) << 4
    byDestBlue = ( *pDest ) << 4

    fSrcAlpha: "FLOAT" = None
    if byAlpha:
        fSrcAlpha = byAlpha / 255.0  #( 1.0f + byAlpha / 255.0f ) / 2;
    else:
        fSrcAlpha = 0.0

    if fSrcAlpha > 1.0:
        fSrcAlpha = 1.0

    fOneMinusSrcAlpha = 1.0 - fSrcAlpha
    byResultAlpha = ( byDestAlpha > byAlpha ) ? byDestAlpha : byAlpha

    byResultRed = ( byRed * fSrcAlpha + byDestRed * fOneMinusSrcAlpha )
    byResultGreen = ( byGreen * fSrcAlpha + byDestGreen * fOneMinusSrcAlpha )
    byResultBlue = ( byBlue * fSrcAlpha + byDestBlue * fOneMinusSrcAlpha )

    *pDest = ( (byResultRed >> 4) << 8 | (byResultGreen >> 4) << 4 | byResultBlue >> 4 | ( byResultAlpha >> 4 ) << 12 )

def SetPixel(self, pDest, byAlpha, dwColor) -> "VOID":
    SetPixel( pDest, byAlpha, GetRValue( dwColor ), GetGValue( dwColor ), GetBValue( dwColor ) )

def SetPixel(self, pDest, byAlpha, byRed, byGreen, byBlue) -> "VOID":
    *pDest = ( ( byRed >> 4 ) << 8 | ( byGreen >> 4 ) << 4 | byBlue >> 4 | ( byAlpha >> 4 ) << 12 )

def GetRevisedAlpha(self, pBitmap, nEffectMode) -> "BYTE":
    byAlpha = ( *pBitmap )

    if nEffectMode == TE_NONE:
        if byAlpha == 255:
            return byAlpha
        else:
            return ( byAlpha < GUI_FONT_ALPHA_FIX_VALUE ) ? 0 : byAlpha - GUI_FONT_ALPHA_FIX_VALUE
    else:
        return byAlpha

END_GUI
