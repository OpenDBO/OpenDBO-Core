# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/NtlTokenizer.py

Python module, lovingly hand-ported from `NtlLib/Shared/Util/NtlTokenizer.cpp` (635 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from ...NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)
from NtlTokenizer import *  # noqa: F403 (it is fine)

def __init__(self, strFileName, fnCallPack=None */):
    m_pData = None

    m_bSuccess = Load(strFileName.data(), fnCallPack)
    if not m_bSuccess:
        return

    m_strFileName = strFileName
    m_iPeekPos = 0
    m_iLastLine = 0
    m_bInRemark = False

    Tokenize()

def __init__(self, pBuffer):
    m_pData = None
    m_bSuccess = True

    m_iTotalSize = strlen(pBuffer)
    m_pData = char[m_iTotalSize+1]
    m_pData[m_iTotalSize] = '\0'
    memcpy(m_pData, pBuffer, m_iTotalSize)

    m_iPeekPos = 0
    m_iLastLine = 0
    m_bInRemark = False

    Tokenize()

def __del__(self):
    if m_pData:
        del m_pData
        m_pData = None

def Load(self, pFileName, fnCallPack) -> "BOOL":
    if m_pData:
        del m_pData
        m_pData = None

    if fnCallPack:
        (*fnCallPack)( pFileName, (void**)&m_pData, m_iTotalSize )
    else:
        fp = None
        # #if (defined(_MSC_VER) && (_MSC_VER >= 1400)) || !defined(_WIN32)	// Linux: shim fopen_s resolves case  (preprocessor? i barely know her)
        if fopen_s(fp, pFileName, "rb") != 0:
            return False
        # #else
        fp = fopen(pFileName,"rb")
        if fp == None:
            return False
        # #endif

        fseek(fp, 0, SEEK_END)
        iSize = ftell(fp)
        fseek(fp, 0, SEEK_SET)

        m_iTotalSize = iSize
        m_pData = char[iSize+1]
        m_pData[iSize] = '\0'

        fread(m_pData,1,iSize,fp)
        fclose(fp)

    return True

def IsSuccess(self) -> "BOOL":
    return m_bSuccess

def IsSpace(self, c) -> "BOOL":
    pSpace = " \t\r\n"

    return strchr(pSpace, c) != None


def IsOperator(self, c) -> "BOOL":
    pOperators = ",=()

    return strchr(pOperators, c) != None


def IsRemark(self, c, iPosition) -> "BOOL":
    if m_bInRemark:
        if c == '\n':
            m_bInRemark = False
        return True
    else:
        if c == '/':
            if iPosition+1 < m_iTotalSize and m_pData[iPosition+1] == '/':
                m_bInRemark = True
                return True
        #
        # else if(c == '-')
        # {
        # if ( iPosition+1 < m_iTotalSize && m_pData[iPosition+1] == '-')
        # {
        # m_bInRemark = TRUE;
        # return TRUE;
        # }
        # }
        elif c == '#':
            m_bInRemark = True
            return True

    return False




def Tokenize(self) -> None:
    iCurPos = 0
    iCurLine = 0
    while iCurPos < m_iTotalSize:
        while iCurPos < m_iTotalSize and ( IsRemark(m_pData[iCurPos], iCurPos) or IsSpace(m_pData[iCurPos]) ):
            if m_pData[iCurPos] == '\n':
                iCurLine += 1
            iCurPos += 1
        if iCurPos == m_iTotalSize:
            break

        if IsOperator(m_pData[iCurPos]):
            m_dqTokens.push_back(CNtlToken(str(m_pData[iCurPos], 1), iCurPos, iCurLine))
            iCurPos += 1
        else:
            iTempPos = iCurPos
            if m_pData[iTempPos] == '"':
                iNumChars = 0
                iTempPos += 1
                while iTempPos < m_iTotalSize:
                    if m_pData[iTempPos] == '"':
                        if iTempPos+1>=m_iTotalSize or m_pData[iTempPos+1] != '"':
                            break
                        else:
                            iTempPos += 1
                    iTempPos += 1
                    iNumChars += 1
                if iTempPos == m_iTotalSize:
                    WriteError("Missing '""' following '""'-begin")
                    break

                _ASSERTE(iNumChars < NTL_TOKEN_BUFF_LEN)
                #				char *temp = new char[iNumChars+1];
                m_pTemp[iNumChars] = 0
                ofs = 1
                for i in range(0, iNumChars):
                    m_pTemp[i] = m_pData[iCurPos+ofs+i]
                    if m_pData[iCurPos+ofs+i] == '"':
                        ofs += 1
                iCurPos = iTempPos+1

                m_dqTokens.push_back(CNtlToken(str(m_pTemp), iCurPos, iCurLine))
                #				delete temp;
            else:
                while iTempPos < m_iTotalSize and not IsSpace(m_pData[iTempPos]) and not IsOperator(m_pData[iTempPos]) and not IsRemark(m_pData[iTempPos], iCurPos):
                    iTempPos += 1

                iTokSize = iTempPos-iCurPos
                m_dqTokens.push_back(CNtlToken(str(m_pData[iCurPos], iTokSize), iCurPos, iCurLine))
                iCurPos += iTokSize

def PeekNextToken(self, pOffset=None*/, pLine=0*/) -> "str":
    if m_iPeekPos >= m_dqTokens.size():
        return ""
    if pOffset != None:
        *pOffset = m_dqTokens[m_iPeekPos].iOffset
    if pLine != None:
        *pLine = m_dqTokens[m_iPeekPos].iLine

    return m_dqTokens[m_iPeekPos += 1].strToken


def GetNextToken(self, pOffset=None*/, pLine=0*/) -> "str":
    m_iPeekPos = 0
    m_iLastLine = m_dqTokens[0].iLine
    token = m_dqTokens[0].strToken
    if pOffset != None:
        *pOffset = m_dqTokens[0].iOffset

    if pLine != None:
        *pLine = m_dqTokens[0].iLine

    m_dqTokens.pop_front()

    return token

def PopToPeek(self) -> None:
    while m_iPeekPos > 0:
        m_iPeekPos -= 1
        m_dqTokens.pop_front()


def WriteError(self, strErrMsg) -> "str":
    str = "core tokenizer Tokenize() error"
    return str

#////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Unicode Tokenizer
#////////////

def __init__(self, strFileName, fnCallPack=None */):
    m_pData = None

    m_bSuccess = Load(strFileName.data(), fnCallPack)
    if not m_bSuccess:
        return

    m_strFileName = strFileName
    m_iPeekPos = 0
    m_iLastLine = 0
    m_bInRemark = False

    Tokenize()

def __init__(self, pBuffer):
    m_pData = None
    m_bSuccess = True

    m_iTotalSize = wcslen(pBuffer)
    m_pData = WCHAR[m_iTotalSize+1]
    m_pData[m_iTotalSize] = '\0'
    memcpy(m_pData, pBuffer, m_iTotalSize*2)

    m_iPeekPos = 0
    m_iLastLine = 0
    m_bInRemark = False

    Tokenize()

def __del__(self):
    if m_pData:
        del m_pData
        m_pData = None

def Load(self, pFileName, fnCallPack) -> "BOOL":
    if m_pData:
        del m_pData
        m_pData = None

    # Kell's Comment : UTF-16/UCS2 만 검사한다. 이외의 방식은 MultiByte로 읽는다.
    # UTF-16의 Byte-order Mark는 2byte 인 FF FE 를 사용하고 이 방식은 윈도우의
    # 메모장이나 Word에서 사용하는 방식이다. (주의)

    byBomOffset = 2
    abyUnicodeBom = [ 0xFF, 0xFE ]

    if fnCallPack:
        pData = None
        iSize = 0

        (*fnCallPack)( pFileName, (VOID**)&pData, iSize )

        if abyUnicodeBom[0] == pData[0] and abyUnicodeBom[1] == pData[1]:
            pwData = pData
            pwData += 1
            m_iTotalSize = ( iSize - 2 ) / 2
            m_pData = WCHAR[m_iTotalSize+1]
            m_pData[m_iTotalSize] = '\0'

            memcpy( m_pData, pwData, m_iTotalSize * 2 )
        else:
            m_iTotalSize = iSize
            m_pData = WCHAR[m_iTotalSize+1]
            m_pData[m_iTotalSize] = '\0'

            .MultiByteToWideChar( GetACP(), 0, pData, -1, m_pData, m_iTotalSize + 1 )

        del pData
    else:
        fp = None
        # #if (defined(_MSC_VER) && (_MSC_VER >= 1400)) || !defined(_WIN32)	// Linux: shim fopen_s resolves case
        if fopen_s(fp, pFileName, "rb") != 0:
            return False
        # #else
        fp = fopen(pFileName,"rb")
        if fp == None:
            return False
        # #endif
        # 앞의 2 Byte만 읽어온다.
        abyFileBom = [ 0, ]
        fread( abyFileBom, 1, 2, fp )

        # 현재는 MultiByte와 Unicode, 2개 다 읽어들어야 한다.

        # UTF-16(Little-Endian)
        if abyUnicodeBom[0] == abyFileBom[0] and abyUnicodeBom[1] == abyFileBom[1]:
            fseek(fp, byBomOffset, SEEK_END)
            nSize = ftell(fp)

            # Cut BOM ( Byte Order Mark ) 만큼 짤라준다.
            fseek(fp, 2, SEEK_SET)

            # Unicode는 2byte당 1character를 사용한다.
            nStrLen = (nSize/2)
            m_iTotalSize = nSize/2
            m_pData = WCHAR[nStrLen]
            m_pData[nStrLen-1] = NTL_W('\0')

            fread(m_pData, nSize , 1, fp)
        # Ansi
        else:
            fseek(fp, 0, SEEK_END)
            nSize = ftell(fp)
            fseek(fp, 0, SEEK_SET)

            pData = char[nSize+1]
            pData[nSize] = 0

            fread(pData, nSize, 1, fp)

            m_pData = WCHAR[nSize]
            m_iTotalSize = nSize

            # Wide Character로 변환
            .MultiByteToWideChar( GetACP(), 0,pData, -1, m_pData, nSize )

            del pData
            pData = None

        fclose(fp)

    return True

def IsSuccess(self) -> "BOOL":
    return m_bSuccess

def IsSpace(self, c) -> "BOOL":
    pSpace = NTL_W(" \t\r\n")

    return wcschr(pSpace, c) != None


def IsOperator(self, c) -> "BOOL":
    pOperators = NTL_W(",=()

    return wcschr(pOperators, c) != None


def IsRemark(self, c, iPosition) -> "BOOL":
    if m_bInRemark:
        if c == NTL_W('\n'):
            m_bInRemark = False
        return True
    else:
        if c == NTL_W('/'):
            if iPosition+1 < m_iTotalSize and m_pData[iPosition+1] == NTL_W('/'):
                m_bInRemark = True
                return True
        #
        # else if(c == L'-')
        # {
        # if ( iPosition+1 < m_iTotalSize && m_pData[iPosition+1] == L'-')
        # {
        # m_bInRemark = TRUE;
        # return TRUE;
        # }
        # }
        elif c == NTL_W('#'):
            m_bInRemark = True
            return True

    return False




def Tokenize(self) -> None:
    iCurPos = 0
    iCurLine = 0
    while iCurPos < m_iTotalSize:
        while iCurPos < m_iTotalSize and ( IsRemark(m_pData[iCurPos], iCurPos) or IsSpace(m_pData[iCurPos]) ):
            if m_pData[iCurPos] == NTL_W('\n'):
                iCurLine += 1
            iCurPos += 1
        if iCurPos == m_iTotalSize:
            break

        if IsOperator(m_pData[iCurPos]):
            m_dqTokens.push_back(CNtlTokenW(NtlWString(m_pData[iCurPos], 1), iCurPos, iCurLine))
            iCurPos += 1
        else:
            iTempPos = iCurPos
            if m_pData[iTempPos] == NTL_W('"'):
                iNumChars = 0
                iTempPos += 1
                while iTempPos < m_iTotalSize:
                    if m_pData[iTempPos] == NTL_W('"'):
                        if iTempPos+1>=m_iTotalSize or m_pData[iTempPos+1] != NTL_W('"'):
                            break
                        else:
                            iTempPos += 1
                    iTempPos += 1
                    iNumChars += 1
                if iTempPos == m_iTotalSize:
                    WriteError("Missing '""' following '""'-begin")
                    break

                _ASSERTE(iNumChars < NTL_TOKEN_BUFF_LEN)
                #				char *temp = new char[iNumChars+1];
                m_pTemp[iNumChars] = 0
                ofs = 1
                for i in range(0, iNumChars):
                    m_pTemp[i] = m_pData[iCurPos+ofs+i]
                    if m_pData[iCurPos+ofs+i] == '"':
                        ofs += 1
                iCurPos = iTempPos+1

                m_dqTokens.push_back(CNtlTokenW(NtlWString(m_pTemp), iCurPos, iCurLine))
                #				delete temp;
            else:
                while iTempPos < m_iTotalSize and not IsSpace(m_pData[iTempPos]) and not IsOperator(m_pData[iTempPos]) and not IsRemark(m_pData[iTempPos], iCurPos):
                    iTempPos += 1

                iTokSize = iTempPos-iCurPos
                m_dqTokens.push_back(CNtlTokenW(NtlWString(m_pData[iCurPos], iTokSize), iCurPos, iCurLine))
                iCurPos += iTokSize

def PeekNextToken(self, pOffset=None*/, pLine=0*/) -> "NtlWString":
    if m_iPeekPos >= m_dqTokens.size():
        return NTL_W("")
    if pOffset != None:
        *pOffset = m_dqTokens[m_iPeekPos].iOffset
    if pLine != None:
        *pLine = m_dqTokens[m_iPeekPos].iLine

    return m_dqTokens[m_iPeekPos += 1].wstrToken


def GetNextToken(self, pOffset=None*/, pLine=0*/) -> "NtlWString":
    m_iPeekPos = 0
    m_iLastLine = m_dqTokens[0].iLine
    token = m_dqTokens[0].wstrToken
    if pOffset != None:
        *pOffset = m_dqTokens[0].iOffset

    if pLine != None:
        *pLine = m_dqTokens[0].iLine

    m_dqTokens.pop_front()

    return token

def PopToPeek(self) -> None:
    while m_iPeekPos > 0:
        m_iPeekPos -= 1
        m_dqTokens.pop_front()


def WriteError(self, strErrMsg) -> "str":
    str = "core tokenizer Tokenize() error"
    return str
