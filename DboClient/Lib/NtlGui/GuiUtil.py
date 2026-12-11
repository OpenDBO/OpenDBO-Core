# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/GuiUtil.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/GuiUtil.cpp` (433 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from GuiUtil import *  # noqa: F403 (it is fine)
from gui_html_doc import *  # noqa: F403 (it is fine)
from gui_htmlbox_item import *  # noqa: F403 (it is fine)

START_GUI

def RandomNuber(uMin, uMax) -> "char":
    if uMin == uMax:
        return uMin

    return ( ( rand() % ( uMax - uMin ) + 1 ) + uMin )

def RandomNumber(nMin, nMax) -> "INT":
    if nMin == nMax:
        return nMin

    return ( ( rand() % ( abs( nMax - nMin ) + 1 ) ) + nMin )

def RandomNumber(dwMin, dwMax) -> "DWORD":
    if dwMin == dwMax:
        return dwMin

    return ( ( rand() % ( dwMax - dwMin ) + 1 ) + dwMin )

def RandomNumber(fMin, fMax) -> "FLOAT":
    if fMin == fMax:
        return fMin

    fRandom = rand() / (FLOAT)0x7fff
    return ( ( fRandom * fabs( fMax - fMin ) ) + fMin )

def _ttoh(String) -> "UINT":
    Value = 0, Digit
    c: "CHAR" = None

    while (c = *String += 1) != 0:

        if c >= '0' and c <= '9':
            Digit = (c - '0')
        elif c >= 'a' and c <= 'f':
            Digit = (c - 'a') + 10
        elif c >= 'A' and c <= 'F':
            Digit = (c - 'A') + 10
        else:
            break

        Value = (Value << 4) + Digit

    return Value

def _ttoh(self, String) -> "UINT":
    Value = 0, Digit
    c: "WCHAR" = None

    while (c = *String += 1) != 0:

        if c >= '0' and c <= '9':
            Digit = (c - '0')
        elif c >= 'a' and c <= 'f':
            Digit = (c - 'a') + 10
        elif c >= 'A' and c <= 'F':
            Digit = (c - 'A') + 10
        else:
            break

        Value = (Value << 4) + Digit

    return Value

def GetHtmlFromFileString(pFileName) -> "str":
    doc: "CHtmlDoc" = None
    doc.SetHtmlFromFile(None, pFileName)

    it: "CHtmlDoc.ListHtmlItem.iterator" = None
    listItems = doc.GetItems()

    wstr: "str" = None
    pText: "WCHAR" = None
    pItem: "CHtml_Item" = None

    for it in range(listItems.begin(), listItems.end()):
        pItem = (*it)
        if pItem.GetType() == HTML_ITEM_STRING:
            pText = (pItem).GetText()
            if pText:
                wstr += pText

    return wstr

def GetHtmlFromMemoryString(pMemory, nSize, bNewLine=False */) -> "str":
    awcBuffer = L" "
    MultiByteToWideChar( GetACP(), 0, pMemory, -1, awcBuffer, 1024 )

    return gui.GetHtmlFromMemoryString( awcBuffer, wcslen(awcBuffer) )

def GetHtmlFromMemoryString(pMemory, nSize, bNewLine=False */) -> "str":
    doc: "CHtmlDoc" = None
    doc.SetHtmlFromMemory(None, pMemory, nSize)

    it: "CHtmlDoc.ListHtmlItem.iterator" = None
    listItems = doc.GetItems()

    wstr: "str" = None
    pText: "WCHAR" = None
    pItem: "CHtml_Item" = None

    for it in range(listItems.begin(), listItems.end()):
        pItem = (*it)
        if pItem.GetType() == HTML_ITEM_STRING:
            pText = (pItem).GetText()
            if pText:
                wstr += pText
        elif bNewLine and pItem.GetType() == HTML_ITEM_NEWLINE:
            wstr += L"\\n"

    return wstr

def GetResultLineInterpolation(fTime, fGoalTime, fStartValue, fEndValue) -> "FLOAT":
    fFactor = fTime / fGoalTime

    if fFactor > 1.0 or fGoalTime == 0.0:
        return fEndValue
    elif fFactor < 0.0:
        return fStartValue
    else:
        return fFactor * fEndValue +
    ( 1 - fFactor ) * fStartValue
    #B1(t) t
    #B2(t) (1-t)

def GetResult2BezierInterpolation(fTime, fGoalTime, fStartValue, fControlValue, fEndValue) -> "FLOAT":
    fFactor = fTime / fGoalTime

    if fFactor > 1.0 or fGoalTime == 0.0:
        return fEndValue
    elif fFactor < 0.0:
        return fStartValue
    else:
        return fFactor * fFactor * fEndValue +
    2 * fFactor * ( 1 - fFactor ) * fControlValue +
    ( 1 - fFactor ) * ( 1 - fFactor ) * fStartValue

    #B1(t) (t*t)
    #B2(t) (2*t*(1-t))
    #B3(t) ((1-t)*(1-t))

def GetResult3BezierInterpolation(fTime, fGoalTime, fStartValue, fControlValue1, fControlValue2, fEndValue) -> "FLOAT":
    fFactor = fTime / fGoalTime

    if fFactor > 1.0 or fGoalTime == 0.0:
        return fEndValue
    elif fFactor < 0.0:
        return fStartValue
    else:
        return fFactor * fFactor * fFactor * fEndValue +
    3 * fFactor * fFactor * ( 1 - fFactor ) * fControlValue2 +
    3 * fFactor * ( 1 - fFactor ) * ( 1 - fFactor ) * fControlValue1 +
    ( 1 - fFactor ) * ( 1 - fFactor ) * ( 1 - fFactor ) * fStartValue

    #B1(t) = t * t * t
    #B2(t) = 3 * t * t * (1 - t)
    #B3(t) = 3 * t * (1 - t) * (1 - t)
    #B4(t) = (1 - t) * (1 - t) * (1 - t)

def GetResult4BezierInterpolation(fTime, fGoalTime, fStartValue, fControlValue1, fControlValue2, fControlValue3, fEndValue) -> "FLOAT":
    fFactor = fTime / fGoalTime

    if fFactor > 1.0 or fGoalTime == 0.0:
        return fEndValue
    elif fFactor < 0.0:
        return fStartValue
    else:
        return fFactor * fFactor * fFactor * fFactor * fEndValue +
    4 * fFactor * fFactor * fFactor * ( 1 - fFactor ) * fControlValue3 +
    6 * fFactor * fFactor * ( 1 - fFactor ) * ( 1 - fFactor ) * fControlValue2 +
    4 * fFactor * ( 1 - fFactor ) * ( 1 - fFactor ) * ( 1 - fFactor ) * fControlValue1 +
    ( 1 - fFactor ) * ( 1 - fFactor ) * ( 1 - fFactor ) * ( 1 - fFactor ) * fStartValue

    #	B1(t) = t * t * t * t
    #	B2(t) = 4 * t * t * t * (1 - t)
    #	B3(t) = 6 * t * t * (1 - t) * (1 - t)
    #	B4(t) = 4 * t * (1 - x) * (1 - t) * (1 - t)
    #	B5(t) = (1 - t) * (1 - t) * (1 - t) * (1 - t)

def GetResultBezierInterpolation(fTime, fGoalTime, fValue, nCount) -> "FLOAT":
    fFactor = fTime / fGoalTime

    if fFactor > 1.0 or fGoalTime == 0.0:
        return fValue[nCount - 1]
    elif fFactor < 0.0:
        return fValue[0]
    else:
        fResult = 0.0

        FLOAT fMuk, fMunk, fBlend
        INT nN, nK, nKN

        nCount -= 1
        fMuk = 1
        fMunk = pow( 1 - fFactor, nCount )

        for i in range(0, nCount + 1):
            nN = nCount
            nK = i
            nKN = nCount - i
            fBlend = fMuk * fMunk
            fMuk *= fFactor
            fMunk /= ( 1 - fFactor )

            while nN >= 1:
                fBlend *= nN
                nN -= 1

                if nK > 1:
                    fBlend /= nK
                    nK -= 1

                if nKN > 1:
                    fBlend /= nKN
                    nKN -= 1

            fResult += fValue[i] * fBlend

        return fResult

def GetValueByPercentOfStart(fStartValue, fEndValue, nPercent) -> "FLOAT":
    return ( ( fEndValue - fStartValue ) * nPercent * 0.01 ) + fStartValue

def SetComponentColor(pComopnent, dwColor) -> "VOID":
    pComopnent.SetColor( GetRValue( dwColor ), GetGValue( dwColor ), GetBValue( dwColor ) )

def RemoveLineFeed(wstr) -> "VOID":
    while True:
        nPos = wstr.find( L"\\n" )

        if nPos == str.npos:
            break

        wstr.erase( nPos, 2 )

def RemoveCStyleLineFeed(wstr) -> "VOID":
    while True:
        nPos = wstr.find( L"\n" )

        if nPos == str.npos:
            break

        wstr.erase( nPos, 1 )

def ChangeLineFeedToCStyle(wstr) -> "VOID":
    while True:
        nPos = wstr.find( L"\\n" )

        if nPos == str.npos:
            break

        wstr.erase( nPos, 2 )
        wstr.insert( nPos, L"\n" )

#
# \brief 2d Vector의 선형 보간 함수
# \param v2dOutput		(RwV2d*) 결과값이 나올 벡터의 포인터
# \param v2dStart		(RwV2d*) 선형보간의 첫번째 벡터
# \param v2dEnd			(RwV2d*) 선형보간의 두번째 벡터
# \param fTime			(float)	보간될 위치
# \param fGoalTime		(float) 보간되는 위치의 최대값
# \return 보간된 벡터의 길이
def RwV2dLineInterpolation(v2dOutput, v2dStart, v2dEnd, fTime, fGoalTime) -> "float":
    v2dResultA: "RwV2d" = None
    v2dResultB: "RwV2d" = None

    # V = ( ( fGoalTime - fTime ) * v2dStart ) + ( fTime * v2dEnd )
    RwV2dScale( v2dResultA, v2dStart, (fGoalTime - fTime) )
    RwV2dScale( v2dResultB, v2dEnd, fTime )
    RwV2dAdd( v2dOutput, v2dResultA, v2dResultB )

    return RwV2dLength( v2dOutput )

#
# \brief 문자열에서 주어진 캐릭터까지의 토큰을 추출한다.
# \param pStr			(char*) 문자열
# \param pBuffer		(char*) 추출된 토큰이 보관될 버퍼
# \param nLen			(char*) 버퍼의 길이
# \param pMark			(char*) 캐릭터
def ExtractTokenByLastChar(pStr, pBuffer, nLen, pMark) -> None:
    endpos: "char" = None
    p: "int" = None

    if not strlen( pMark ):
        strcpy_s( pBuffer, nLen, pStr )
        return

    endpos = strstr( pStr, pMark )
    if not endpos:
        strcpy_s( pBuffer, nLen, pStr )
        return

    p = (endpos - pStr)

    memset( pBuffer, 0, nLen )
    memcpy( pBuffer, pStr, p )

    strcpy_s( pStr, strlen(pStr), pStr[p + strlen(pMark) ] )

#
# \brief 원본 버퍼에서 토큰을 찾아 버퍼에 담는다. 성공 여부를 리턴 값으로 확인
# \param pBuffer		(char*) 버퍼
# \param nBufferSize	(int) 버퍼 사이즈
# \param pSrcBuffer		(char*) 대상 버퍼
# \param pToken			(char*) 찾을 토큰
# \return 성공 여부
def ExtractTokenByFind(pOutBuffer, nBufferSize, pSrcBuffer, pToken, nTokenSize) -> "BOOL":
    startpos = strstr( pSrcBuffer, pToken )
    if startpos == None:
        # 찾지 못함
        return False

    memset( pOutBuffer, 0, len(char) * nBufferSize)
    memcpy( pOutBuffer, startpos, nTokenSize )

    return True

#
# \brief 주어진 버퍼에서 공백과 탭 문자, 라인 피드 문자를 제거한다.
def RemoveSpaceForSelfBuffer(pStrBuffer) -> None:
    pTempStr = pStrBuffer
    while (*pStrBuffer) != '\0':
        if ( (*pStrBuffer) != ' ' ) and ( (*pStrBuffer) != '\t' ) and ( (*pStrBuffer) != '\n' ) and ( (*pStrBuffer) != '\r' ):
            (*pTempStr) = (*pStrBuffer)
            pTempStr += 1

        pStrBuffer += 1

    (*pTempStr) = '\0'

END_GUI
