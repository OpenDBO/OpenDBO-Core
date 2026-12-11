# -*- coding: utf-8 -*-
"""
DboClient/Tool/Launcher/Dib.py

Python module, lovingly hand-ported from `DboClient/Tool/Launcher/Dib.cpp` (169 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from Dib import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI

def __init__(self):
    m_nWidth = 0
    m_nHeight = 0

    m_byKeyRed = 255
    m_byKeyGreen = 255
    m_byKeyBlue = 255

    m_nSize = 0
    m_pData = None

def __del__(self):
    UnLoad()

def Load(self, pFileName) -> "BOOL":
    UnLoad()

    file: "CFile" = None
    file.Open(pFileName,CFile.modeRead)

    # bmp by default
    Header: "BITMAPFILEHEADER" = None
    Info: "BITMAPINFOHEADER" = None

    if not file.Read (Header, len(BITMAPFILEHEADER)):
        return False
    if not file.Read (Info, len(BITMAPINFOHEADER)):
        return False

    m_nWidth = Info.biWidth
    m_nHeight = abs(Info.biHeight)

    nLoadWidth = m_nWidth+(4-(m_nWidth&3))
    # read real Image

    pTempImage = BYTE [nLoadWidth*m_nHeight*3]
    memset(pTempImage,0,len(BYTE)*nLoadWidth*m_nHeight*3)

    file.Read(pTempImage,nLoadWidth*m_nHeight*3)

    file.Close()

    nIndex = 0

    bStart = 0
    nStart = 0
    nBlankCount = 0

    vBuffer: "list" = None

    for j in range(0, m_nHeight):
        nStart = 0
        nBlankCount = 0

        i = 0
        for i in range(0, nLoadWidth):
            byRed = pTempImage[nIndex]
            byGreen = pTempImage[nIndex+1]
            byBlue = pTempImage[nIndex+2]

            if byRed == m_byKeyRed and byGreen == m_byKeyGreen and byBlue == m_byKeyBlue:
                if not bStart:
                    if nBlankCount:
                        vBuffer.push_back(j)
                        vBuffer.push_back(i-nBlankCount)
                        vBuffer.push_back(nBlankCount)

                    bStart = True
                    nStart = i
                    nBlankCount = 0
            else:
                nBlankCount += 1
                bStart = False

            nIndex+=3

        if nBlankCount:
            vBuffer.push_back(j)
            vBuffer.push_back(i-nBlankCount)
            vBuffer.push_back(nBlankCount)

    del pTempImage

    m_nSize = vBuffer.size()

    m_pData = int [m_nSize]

    for i in range(0, m_nSize):
        m_pData[i] = vBuffer[i]

    return True

def LoadLLE(self, pFileName) -> "BOOL":
    UnLoad()

    file: "CFile" = None
    if not file.Open(pFileName,CFile.modeRead):
        return False

    file.Read(m_byKeyRed,len(BYTE))
    file.Read(m_byKeyGreen,len(BYTE))
    file.Read(m_byKeyBlue,len(BYTE))
    file.Read(m_nWidth,len(int))
    file.Read(m_nHeight,len(int))
    file.Read(m_nSize,len(int))

    m_pData = int [m_nSize]

    file.Read(m_pData,len(int)*m_nSize)

    file.Close()

    return True

def SaveLLE(self, pFileName) -> "BOOL":
    file: "CFile" = None
    file.Open(pFileName,CFile.modeCreate | CFile.modeWrite )

    file.Write(m_byKeyRed,len(BYTE))
    file.Write(m_byKeyGreen,len(BYTE))
    file.Write(m_byKeyBlue,len(BYTE))
    file.Write(m_nWidth,len(int))
    file.Write(m_nHeight,len(int))
    file.Write(m_nSize,len(int))
    file.Write(m_pData,len(int)*m_nSize)

    file.Close()

    return True


def UnLoad(self) -> None:
    if m_pData:
        del m_pData
        m_pData = None
