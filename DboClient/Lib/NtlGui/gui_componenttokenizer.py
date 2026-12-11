# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_componenttokenizer.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_componenttokenizer.cpp` (597 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_componenttokenizer import *  # noqa: F403 (it is fine)

g_fnCallPack = None

def LinkGuiScriptLoad(fn) -> None:
    g_fnCallPack = fn

def UnLinkGuiScriptLoad() -> None:
    g_fnCallPack = None

START_GUI

# MultiByte
def __init__(self, filename, bUsePack):
    m_pData = None

    m_bSuccess = Load(filename.data(), bUsePack)
    if not m_bSuccess:
        return

    m_strFileName = filename
    m_nPeekPos = 0
    m_nLastLine = 0
    m_bInRemark = False

    Tokenize()

def __init__(self, pMemory, nSize):
    m_pData = None
    m_nPeekPos = 0
    m_nLastLine = 0
    m_bInRemark = False
    m_bSuccess = True

    m_nTotalSize = nSize
    m_pData = NTL_NEW char[nSize+1]
    memcpy(m_pData, pMemory, nSize)
    m_pData[nSize] = 0

    Tokenize()

def __del__(self):
    NTL_ARRAY_DELETE( m_pData )

def Load(self, pFileName, bUsePack) -> "bool":
    NTL_ARRAY_DELETE( m_pData )

    if g_fnCallPack and bUsePack:
        (*g_fnCallPack)(pFileName, (void**)&m_pData, (unsigned int*)&m_nTotalSize)
    else:
        if m_pData == None:
            fp = None

            # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
            if fopen_s(fp, pFileName, "rb") != 0:
                return False
            # #else
            fp = fopen(pFileName, "rb")
            if fp == None:
                return False
            # #endif

            fseek(fp, 0, SEEK_END)
            nSize = ftell(fp)
            fseek(fp, 0, SEEK_SET)

            m_nTotalSize = nSize
            m_pData = NTL_NEW char[nSize]

            fread(m_pData, nSize, 1, fp)
            fclose(fp)

    return True

def IsSuccess(self, arg1) -> "bool":
    return m_bSuccess

def IsSpace(self, c) -> "bool":
    pSpace = " \t\r\n"

    return strchr(pSpace, c) != None


def IsOperator(self, c) -> "bool":
    pOperators = ",=()

    return strchr(pOperators, c) != None


def IsRemark(self, c, position) -> "bool":
    if m_bInRemark:
        if c == '\n':
            m_bInRemark = False
        return True
    else:
        if c == '/':
            if position+1 < m_nTotalSize and m_pData[position+1] == '/':
                m_bInRemark = True
                return True
        elif c == '#':
            m_bInRemark = True
            return True

    return False




def Tokenize(self, arg1) -> "VOID":
    cur_pos = 0
    cur_line = 0
    while cur_pos < m_nTotalSize:
        while cur_pos < m_nTotalSize and ( IsRemark(m_pData[cur_pos], cur_pos) or IsSpace(m_pData[cur_pos]) ):
            if m_pData[cur_pos] == '\n':
                cur_line += 1
            cur_pos += 1
        if cur_pos == m_nTotalSize:
            break

        if IsOperator(m_pData[cur_pos]):
            m_Tokens.push_back(CToken(str(m_pData[cur_pos], 1), cur_pos, cur_line))
            cur_pos += 1
        else:
            temp_pos = cur_pos
            if m_pData[temp_pos] == '"':
                num_chars = 0
                temp_pos += 1
                while temp_pos < m_nTotalSize:
                    if m_pData[temp_pos] == '"':
                        if temp_pos+1>=m_nTotalSize or m_pData[temp_pos+1] != '"':
                            break
                        else:
                            temp_pos += 1
                    temp_pos += 1
                    num_chars += 1
                if temp_pos == m_nTotalSize:
                    WriteError("Missing '""' following '""'-begin")
                    break

                assert(num_chars < TOKEN_BUFF_LEN)
                #				char *temp = NTL_NEW char[num_chars+1];
                m_pTemp[num_chars] = 0
                ofs = 1
                for i in range(0, num_chars):
                    m_pTemp[i] = m_pData[cur_pos+ofs+i]
                    if m_pData[cur_pos+ofs+i] == '"':
                        ofs += 1
                cur_pos = temp_pos+1

                m_Tokens.push_back(CToken(str(m_pTemp), cur_pos, cur_line))
                #				delete temp;
            else:
                while temp_pos < m_nTotalSize and not IsSpace(m_pData[temp_pos]) and not IsOperator(m_pData[temp_pos]) and not IsRemark(m_pData[temp_pos], cur_pos):
                    temp_pos += 1
                tok_size = temp_pos-cur_pos
                m_Tokens.push_back(CToken(str(m_pData[cur_pos], tok_size), cur_pos, cur_line))
                cur_pos += tok_size

def PeekNextToken(self, offset=None*/) -> "str":
    if m_nPeekPos >= m_Tokens.size():
        return ""
    if offset != None:
        *offset = m_Tokens[m_nPeekPos].offset
    return m_Tokens[m_nPeekPos += 1].token


def GetNextToken(self, offset=None*/) -> "str":
    m_nPeekPos = 0
    m_nLastLine = m_Tokens[0].line
    token = m_Tokens[0].token
    if offset != None:
        *offset = m_Tokens[0].offset

    m_Tokens.pop_front()

    return token

def PopToPeek(self, arg1) -> "VOID":
    while m_nPeekPos > 0:
        m_nPeekPos -= 1
        m_Tokens.pop_front()


def WriteError(self, err_msg) -> "str":
    str = "component tokenizer Tokenize() error"
    return str

#////////////////////////////////////////////////////////////////////////
# Unicode

def __init__(self, filename, bUsePack):
    m_pData = None

    m_bSuccess = Load(filename.data(), bUsePack)
    if not m_bSuccess:
        return

    m_strFileName = filename
    m_nPeekPos = 0
    m_nLastLine = 0
    m_bInRemark = False

    Tokenize()

def __init__(self, pMemory, nSize):
    m_pData = None
    m_nPeekPos = 0
    m_nLastLine = 0
    m_bInRemark = False
    m_bSuccess = True

    m_nTotalSize = nSize
    m_pData = NTL_NEW wchar_t[nSize+1]
    m_pData[nSize] = '\0'

    wcscpy_s( m_pData, nSize+1 , pMemory )
    Tokenize()

def __del__(self):
    NTL_ARRAY_DELETE( m_pData )

def Load(self, pFileName, bUsePack) -> "bool":
    NTL_ARRAY_DELETE( m_pData )

    # Kell's Comment : UTF-16/UCS2 만 검사한다. 이외의 방식은 MultiByte로 읽는다.
    # UTF-16의 Byte-order Mark는 2byte 인 FF FE 를 사용하고 이 방식은 윈도우의
    # 메모장이나 Word에서 사용하는 방식이다. (주의)

    byBomOffset = 2
    abyUnicodeBom = [ 0xFF, 0xFE ]

    if g_fnCallPack and bUsePack:
        pData = None
        iSize = 0

        (*g_fnCallPack)(pFileName, (void**)&pData, (unsigned int*)&iSize)
        pBuffer = NTL_NEW CHAR[iSize+1]
        memcpy( pBuffer, pData, len(char)*iSize)
        pBuffer[iSize] = '\0'

        # // UTF - 16일 경우에
        if abyUnicodeBom[0] == pBuffer[0] and abyUnicodeBom[1] == pBuffer[1]:
            nStrLen = strlen( pBuffer+2 )
            # Wide형의 배열은 2Byte 당 하나임.
            # 앞의 BOM 코드를 뺀 것의 2를 나눠준 만큼 복사한다.
            m_nTotalSize = nStrLen
            m_pData = NTL_NEW WCHAR[m_nTotalSize+1]
            memcpy( m_pData, pBuffer+2, iSize-2 )
            m_pData[m_nTotalSize] = L'\0'
        # Ansi
        else:
            nStrLen = strlen( pData )
            m_nTotalSize = nStrLen
            m_pData = NTL_NEW WCHAR[m_nTotalSize+1]
            .MultiByteToWideChar( GetACP(), 0, pBuffer, -1, m_pData, m_nTotalSize )
            m_pData[m_nTotalSize] = L'\0'

        NTL_ARRAY_DELETE( pData )
        NTL_ARRAY_DELETE( pBuffer )
    else:
        fp = None

        # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
        if fopen_s(fp, pFileName, "rb") != 0:
            return False
        # #else
        fp = fopen(pFileName, "rb")
        if fp == None:
            return False
        # #endif
        # 앞의 2 Byte만 읽어온다.
        abyHtml_Bom = [ 0, ]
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

            # Wide Character로 변환
            .MultiByteToWideChar( GetACP(), 0,pData, -1, m_pData, nSize )

            # Data 삭제
            NTL_ARRAY_DELETE( pData )

        fclose(fp)

    return True

def IsSuccess(self, arg1) -> "bool":
    return m_bSuccess

def IsSpace(self, c) -> "bool":
    pSpace = L" \t\r\n"

    return wcschr(pSpace, c) != None


def IsOperator(self, c) -> "bool":
    pOperators = L",=()

    return wcschr(pOperators, c) != None


def IsRemark(self, c, position) -> "bool":
    if m_bInRemark:
        if c == '\n':
            m_bInRemark = False
        return True
    else:
        if c == '/':
            if position+1 < m_nTotalSize and m_pData[position+1] == '/':
                m_bInRemark = True
                return True
        elif c == '#':
            m_bInRemark = True
            return True

    return False

def Tokenize(self, arg1) -> "VOID":
    cur_pos = 0
    cur_line = 0
    while cur_pos < m_nTotalSize:
        while cur_pos < m_nTotalSize and ( IsRemark(m_pData[cur_pos], cur_pos) or IsSpace(m_pData[cur_pos]) ):
            if m_pData[cur_pos] == '\n':
                cur_line += 1
            cur_pos += 1
        if cur_pos == m_nTotalSize:
            break

        if IsOperator(m_pData[cur_pos]):
            m_Tokens.push_back(CToken(str(m_pData[cur_pos], 1), cur_pos, cur_line))
            cur_pos += 1
        else:
            temp_pos = cur_pos
            if m_pData[temp_pos] == '"':
                num_chars = 0
                temp_pos += 1
                while temp_pos < m_nTotalSize:
                    if m_pData[temp_pos] == '"':
                        if temp_pos+1>=m_nTotalSize or m_pData[temp_pos+1] != '"':
                            break
                        else:
                            temp_pos += 1
                    temp_pos += 1
                    num_chars += 1
                if temp_pos == m_nTotalSize:
                    WriteError(L"Missing L following L -begin")
                    break

                assert(num_chars < TOKEN_BUFF_LEN)
                #				char *temp = NTL_NEW char[num_chars+1];
                m_pTemp[num_chars] = 0
                ofs = 1
                for i in range(0, num_chars):
                    m_pTemp[i] = m_pData[cur_pos+ofs+i]
                    if m_pData[cur_pos+ofs+i] == '"':
                        ofs += 1
                cur_pos = temp_pos+1

                m_Tokens.push_back(CToken(str(m_pTemp), cur_pos, cur_line))
                #				delete temp;
            else:
                while temp_pos < m_nTotalSize and not IsSpace(m_pData[temp_pos]) and not IsOperator(m_pData[temp_pos]) and not IsRemark(m_pData[temp_pos], cur_pos):
                    temp_pos += 1
                tok_size = temp_pos-cur_pos
                m_Tokens.push_back(CToken(str(m_pData[cur_pos], tok_size), cur_pos, cur_line))
                cur_pos += tok_size

def PeekNextToken(self, offset=None*/) -> "str":
    if m_nPeekPos >= m_Tokens.size():
        return L""
    if offset != None:
        *offset = m_Tokens[m_nPeekPos].offset
    return m_Tokens[m_nPeekPos += 1].token


def GetNextToken(self, offset=None*/) -> "str":
    m_nPeekPos = 0
    m_nLastLine = m_Tokens[0].line
    token = m_Tokens[0].token
    if offset != None:
        *offset = m_Tokens[0].offset

    m_Tokens.pop_front()

    return token

def PopToPeek(self, arg1) -> "VOID":
    while m_nPeekPos > 0:
        m_nPeekPos -= 1
        m_Tokens.pop_front()


def WriteError(self, err_msg) -> "str":
    str = L"component tokenizer Tokenize() error"
    return str

END_GUI
