# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlTrigger/NtlTSScrTokenizer.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlTrigger/NtlTSScrTokenizer.cpp` (267 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_trigger import *  # noqa: F403 (it is fine)
from NtlTSScrTokenizer import *  # noqa: F403 (it is fine)
from NtlTSCoreDefine import *  # noqa: F403 (it is fine)
from NtlTSLog import *  # noqa: F403 (it is fine)


#
# Script tokenizer


def __init__(self, strFileName, pBuff, nSize):
    super().__init__()  # was a C++ initializer list: m_nMode( eTOKENIZER_MODE_INVALID),
    m_strFileName( strFileName ),
m_pFileBuffer( 0 ),
m_nFileSize( 0 ),
m_nPeekPos( 0 ),
m_nLastLine( 0 ),
m_bComment( False )
    if not Load( strFileName, pBuff, nSize ):
        Unload()
    else:
        if not Tokenize():
            Unload()

def __del__(self):
    Unload()

def IsSpace(self, c) -> "bool":
    pSpace = " \t\r\n"

    return ( strchr( pSpace, c ) != None )

def IsOperator(self, c) -> "bool":
    pOperators = ",=()

    return ( strchr( pOperators, c ) != None )

def IsComment(self, c, nPos) -> "bool":
    if m_bComment:
        if '\n' == c:
            m_bComment = False
            return False
        return True
    else:
        if '/' == c:
            if nPos + 1 < m_nFileSize and '/' == m_pFileBuffer[nPos + 1]:
                m_bComment = True
                return True
        return False

def GetNextToken(self, pnOffset) -> "str":
    m_nPeekPos = 0
    m_nLastLine = m_defTokens[0].m_nLine
    strToken = m_defTokens[0].m_strToken
    if 0 != pnOffset:
        *pnOffset = m_defTokens[0].m_nOffset

    m_defTokens.pop_front()

    return strToken

def PeekNextToken(self, pnOffset) -> "str":
    if m_nPeekPos >= m_defTokens.size():
        return ""
    m_nLastLine = m_defTokens[m_nPeekPos].m_nLine
    if 0 != pnOffset:
        *pnOffset = m_defTokens[m_nPeekPos].m_nOffset

    return m_defTokens[m_nPeekPos += 1].m_strToken

def PopToPeek(self) -> None:
    while m_nPeekPos > 0:
        m_nPeekPos -= 1
        m_defTokens.pop_front()

def Load(self, strFileName, pBuff, nSize) -> "bool":
    if pBuff and 0 != nSize:
        m_nMode = eTOKENIZER_MODE_OUT_BUFFER

        m_nFileSize = nSize
        m_pFileBuffer = pBuff
    else:
        m_nMode = eTOKENIZER_MODE_INNER_BUFFER

        # 해당 파일을 연다
        pFile: "FILE" = None
        if 0 != fopen_s( pFile, strFileName.c_str(), "rb" ):
            print( "Can not open the file. Info[%s]. [%s]", strFileName.c_str(), TS_CODE_TRACE() )
            return False

        # 파일의 크기를 알아낸다
        fseek( pFile, 0, SEEK_END )
        m_nFileSize = ftell( pFile )
        fseek( pFile, 0, SEEK_SET )

        # 파일의 크기만큼 메모리를 할당한다
        m_pFileBuffer = malloc( m_nFileSize*len(char) )
        if 0 == m_pFileBuffer:
            print( "Allocating a memory is failed. Info[%I64u]. [%s]", m_nFileSize*len(char), TS_CODE_TRACE() )
            return False

        # 할당된 메모리 영역으로 데이터를 저장한다
        fread( m_pFileBuffer, 1, m_nFileSize, pFile )

        fclose( pFile )

    return True

def Unload(self) -> None:
    if eTOKENIZER_MODE_INNER_BUFFER == m_nMode:
        if m_pFileBuffer:
            free( m_pFileBuffer )
    m_pFileBuffer = 0
    m_nFileSize = 0
    m_nPeekPos = 0
    m_nLastLine = 0
    m_bComment = False

    m_defTokens.clear()

def Tokenize(self) -> "bool":
    nCurPos = 0
    nCurLine = 0
    while nCurPos < m_nFileSize:
        # Comment, Space는 넘어간다
        while nCurPos < m_nFileSize and ( IsComment( m_pFileBuffer[nCurPos], nCurPos ) or IsSpace( m_pFileBuffer[nCurPos] ) ):
            if '\n' == m_pFileBuffer[nCurPos]:
                nCurLine += 1
            nCurPos += 1

        # nCurPos 가 파일 사이즈 하고 같다면 while을 빠져 나간다
        if nCurPos == m_nFileSize:
            break

        # Operator 저장
        if IsOperator( m_pFileBuffer[nCurPos] ):
            # Operator라면 현재 위치와 라인, 그리고 해당 Operator를 Token으로 저장한다
            m_defTokens.push_back( CToken( str( m_pFileBuffer[nCurPos], 1 ), nCurPos, nCurLine ) )
            nCurPos += 1
        else:
            nTempPos = nCurPos

            # 문자열 처리
            if '"' == m_pFileBuffer[nTempPos]:
                nNumChars = 0
                nTempPos += 1

                while nTempPos < m_nFileSize:
                    if '"' == m_pFileBuffer[nTempPos]:
                        if (nTempPos+1 >= m_nFileSize) or ( '"' != m_pFileBuffer[nTempPos+1] ):
                            break
                        else:
                            nTempPos += 1
                    nTempPos += 1
                    nNumChars += 1

                if nTempPos == m_nFileSize:
                    print( "Parsing the string is failed. Info[%d]. [%s]", nTempPos, TS_CODE_TRACE() )
                    return False

                pTemp = None
                pTemp = malloc( (nNumChars+1)*len(char) )
                if 0 == pTemp:
                    print( "Allocating a memory is failed. Info[%I64u]. [%s]", (nNumChars+1)*len(char), TS_CODE_TRACE() )
                    return False
                pTemp[nNumChars] = 0

                nTempOffset = 1
                for i in range(0, nNumChars):
                    pTemp[i] = m_pFileBuffer[nCurPos+nTempOffset+i]
                    if '"' == m_pFileBuffer[nCurPos+nTempOffset+i]:
                        nTempOffset += 1
                nCurPos = nTempPos + 1
                m_defTokens.push_back( CToken(str(pTemp), nCurPos, nCurLine) )

                free( pTemp )
            else:
                while nTempPos < m_nFileSize and not IsSpace( m_pFileBuffer[nTempPos] ) and not IsOperator( m_pFileBuffer[nTempPos] ) and not IsComment( m_pFileBuffer[nTempPos], nCurPos ):
                    nTempPos += 1

                nTokenSize = nTempPos - nCurPos
                m_defTokens.push_back( CToken(str(m_pFileBuffer[nCurPos], nTokenSize), nCurPos, nCurLine) )
                nCurPos += nTokenSize

    return True
