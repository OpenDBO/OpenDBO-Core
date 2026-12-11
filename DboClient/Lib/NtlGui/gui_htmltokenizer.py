# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_htmltokenizer.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_htmltokenizer.cpp` (345 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_htmltokenizer import *  # noqa: F403 (it is fine)

g_fnHtmlCallPack = None

def LinkHtmlScriptLoad(fn) -> None:
    g_fnHtmlCallPack = fn

def UnLinkHtmlScriptLoad() -> None:
    g_fnHtmlCallPack = None

START_GUI

#////////////////////////////////////////////////////////////////////////////////////////////
# Unicode



def __init__(self, filename, bUsePack):
    m_pData = None

    m_bSuccess = Load(filename.data(), bUsePack)
    if not m_bSuccess:
        return

    #	��ҹ��� ���� ���ϰ� �����.
    #	ToLower();

    m_strFileName = filename

    Tokenize()

def __init__(self, pMemory, nSize):
    m_pData = None
    m_bSuccess = True
    m_nTotalSize = nSize
    m_pData = NTL_NEW wchar_t[nSize+1]
    m_pData[nSize] = '\0'

    wcscpy_s( m_pData, nSize+1 , pMemory )

    # ��ҹ��� ���� ���ϰ� �����.
    #	ToLower();

    Tokenize()

def __del__(self):
    NTL_ARRAY_DELETE( m_pData )

def IsSuccess(self, arg1) -> "bool":
    return m_bSuccess

def Load(self, pFileName, bUsePack) -> "bool":
    NTL_ARRAY_DELETE( m_pData )

    byBomOffset = 2
    abyUnicodeBom = [ 0xFF, 0xFE ]
    abyHtml_Bom = [ 0, ]

    if g_fnHtmlCallPack and bUsePack:
        pData = None
        nSize: "int" = None

        # �ϴ� ���ۿ� ��Ƽ� �о�´�.
        (*g_fnHtmlCallPack)(pFileName, (void**)&pData, nSize )
        if pData == None:
            return False

        pBuffer = NTL_NEW char[nSize+1]
        memcpy( pBuffer, pData, len(char) * nSize )
        pBuffer[nSize] = '\0'

        # // UTF - 16�� ��쿡
        if abyUnicodeBom[0] == pBuffer[0] and abyUnicodeBom[1] == pBuffer[1]:
            nStrLen = strlen( pBuffer+2 )
            # Wide���� �迭�� 2Byte �� �ϳ���.
            # ���� BOM �ڵ带 �� ���� 2�� ������ ��ŭ �����Ѵ�.
            m_nTotalSize = nStrLen
            m_pData = NTL_NEW WCHAR[m_nTotalSize+1]
            memcpy( m_pData, pBuffer+2, nSize-2 )
            m_pData[m_nTotalSize] = L'\0'
        # Ansi
        else:
            nStrLen = strlen( pBuffer )
            m_nTotalSize = nStrLen
            m_pData = NTL_NEW WCHAR[m_nTotalSize+1]

            .MultiByteToWideChar( GetACP(), 0, pBuffer, -1, m_pData, m_nTotalSize)
            m_pData[m_nTotalSize] = L'\0'

        # ��Ƴ��� ���۸� �����Ѵ�.
        NTL_ARRAY_DELETE( pData )
        NTL_ARRAY_DELETE( pBuffer )
    else:
        fp = None

        # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
        if fopen_s(fp, pFileName, "rb") != 0:
            return False
        # #else
        fp = fopen(pFileName, "rb")
        if fp == None:
            return False
        # #endif

        # Kell's Comment : UTF-16/UCS2 만 검사한다. 이외의 방식은 MultiByte로 읽는다.
        # UTF-16의 Byte-order Mark는 2byte 인 FF FE 를 사용하고 이 방식은 윈도우의
        # 메모장이나 Word에서 사용하는 방식이다. (주의)

        # 앞의 2 Byte만 읽어온다.
        fread( abyHtml_Bom, 2, 1, fp )

        # Unicode(LE)가 아닌 경우 Assert가 걸린다.
        # 현재는 MultiByte와 Unicode, 2개 다 읽어들어야 한다.
        # assert( abyUnicodeBom == abyHtml_Bom );

        # UTF-16(Little-Endian)
        if abyUnicodeBom[0] == abyHtml_Bom[0] and abyUnicodeBom[1] == abyHtml_Bom[1]:
            fseek(fp, byBomOffset, SEEK_END)
            nSize = ftell(fp)
            fseek(fp, 0, SEEK_SET)

            # Unicode는 2byte당 1character를 사용한다.
            nStrLen = m_nTotalSize = (nSize/2)
            m_pData = NTL_NEW wchar_t[nStrLen]
            m_pData[nStrLen-1] = L'\0'

            fread(m_pData, nSize, 1, fp)
        # Ansi
        else:
            fseek(fp, 0, SEEK_END)
            nSize = ftell(fp)
            fseek(fp, 0, SEEK_SET)

            m_nTotalSize = nSize
            pData = NTL_NEW char[nSize+1]
            pData[nSize] = 0

            fread(pData, nSize, 1, fp)

            m_pData = NTL_NEW wchar_t[nSize]

            # Wide Character占쏙옙 占쏙옙환
            .MultiByteToWideChar( GetACP(), 0,pData, -1, m_pData, nSize )

            NTL_ARRAY_DELETE( pData )
        fclose(fp)


    return True

def ToLower(self) -> None:
    for i in range(0, m_nTotalSize):
        m_pData[i] = tolower(m_pData[i])

def IsEnd(self, cur_pos) -> "bool":
    if cur_pos >= m_nTotalSize:
        return True
    return False

def IsSpace(self, c) -> "bool":
    pSpace = L" \t\r\n"

    return wcschr(pSpace, c) != None

def IsTagStart(self, c) -> "bool":
    pOperators = L"["

    return wcschr(pOperators, c) != None

def IsTagEnd(self, c) -> "bool":
    pOperators = L"]"

    return wcschr(pOperators, c) != None

def Tokenize(self, arg1) -> "VOID":
    cur_pos = 0
    cur_line = 0
    start_tag_pos = 0
    start_tag_line = 0
    blank = False

    buff_pos = 0

    # TOKEN_TEXT 타입을 만들기 위해 사용되는 버퍼
    HTML_BUFFER_SIZE = 200000
    buffer = NTL_NEW wchar_t [HTML_BUFFER_SIZE]

    class AnonymousEnum6091(IntEnum):
        HTML_STRING = auto()
        HTML_TAG = auto()

    state = HTML_STRING

    while not IsEnd(cur_pos):
        while not IsEnd(cur_pos):
            if m_pData[cur_pos] == '\n':
                cur_line += 1
                cur_pos += 1
            else:
                break

        if IsEnd(cur_pos):
            break

        # html tag
        if IsTagStart(m_pData[cur_pos]):
            if buff_pos > 0:
                m_Tokens.push_back( CToken(CToken.TOKEN_TEXT, str(buffer, buff_pos), cur_pos, cur_line) )

            start_tag_pos = cur_pos
            start_tag_line = cur_line
            state = HTML_TAG

            blank = False
            buff_pos = 0
        elif IsTagEnd(m_pData[cur_pos]):
            m_Tokens.push_back(CToken(CToken.TOKEN_TAG, str(m_pData[start_tag_pos], cur_pos-start_tag_pos+1), start_tag_pos, start_tag_line))
            state = HTML_STRING

            blank = False
            buff_pos = 0
        else:
            if state == HTML_STRING:
                if IsSpace(m_pData[cur_pos]):
                    if not blank:
                        buffer[buff_pos += 1] = ' '
                    blank = True
                else:
                    buffer[buff_pos += 1] = m_pData[cur_pos]
                    blank = False

        cur_pos += 1

    if buff_pos > 0:
        m_Tokens.push_back(CToken(CToken.TOKEN_TEXT, str(buffer, buff_pos), cur_pos, cur_line))

    NTL_ARRAY_DELETE( buffer )

def IsEmpty(self) -> "bool":
    if m_Tokens.size() == 0:
        return True

    return False

def GetNextToken(self) -> "str":
    if m_Tokens.size() == 0:
        return L""

    m_nTokenType = m_Tokens[0].tokentype
    m_nOffset = m_Tokens[0].offset
    m_nLine = m_Tokens[0].line
    token = m_Tokens[0].token

    m_Tokens.pop_front()

    return token

def GetTokenType(self) -> "int":
    return m_nTokenType

def GetOffset(self) -> "int":
    return m_nOffset

def GetLine(self) -> "int":
    return m_nLine


END_GUI
