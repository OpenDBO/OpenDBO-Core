# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/Dib.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/Dib.cpp` (216 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : Dib.cpp
* Author :
    pass  # TODO(snake): port the rest of this
* Copyright : (주)NTL
* Date :
    pass  # TODO(snake): port the rest of this
* Abstract :
    pass  # TODO(snake): port the rest of this
*****************************************************************************
* Desc :
    pass  # TODO(snake): port the rest of this
*
*****************************************************************************/


from stdafx import *  # noqa: F403 (it is fine)
from Dib import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI


#////////////////////////////////////////////////////////////////////////
#
# CDib
#
#////////////////////////////////////////////////////////////////////////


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

def Load(self, strFileName) -> "bool":
    UnLoad()

    file: "CFile" = None
    if not file.Open( strFileName, CFile.modeRead ):
        return False

    # bmp by default
    Header: "BITMAPFILEHEADER" = None
    Info: "BITMAPINFOHEADER" = None

    if not file.Read (Header, len( BITMAPFILEHEADER ) ):
        return False
    if not file.Read( Info, len( BITMAPINFOHEADER ) ):
        return False

    m_nWidth = Info.biWidth
    m_nHeight = abs( Info.biHeight )

    nLoadWidth = m_nWidth + ( 4 - ( m_nWidth & 3 ) )

    # read real Image
    pTempImage = BYTE [nLoadWidth*m_nHeight*3]
    memset( pTempImage, 0, len( BYTE ) * nLoadWidth * m_nHeight * 3 )

    file.Read( pTempImage, nLoadWidth * m_nHeight * 3 )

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
                        vBuffer.push_back( j )
                        vBuffer.push_back( i - nBlankCount )
                        vBuffer.push_back( nBlankCount )

                    bStart = True
                    nStart = i
                    nBlankCount = 0
            else:
                nBlankCount += 1
                bStart = False

            nIndex+=3

        if nBlankCount:
            vBuffer.push_back( j )
            vBuffer.push_back( i - nBlankCount )
            vBuffer.push_back( nBlankCount )

    del pTempImage

    m_nSize = vBuffer.size()

    m_pData = int [m_nSize]

    for i in range(0, m_nSize):
        m_pData[i] = vBuffer[i]

    return True

def LoadLLE(self, strFileName) -> "bool":
    UnLoad()

    file: "CFile" = None
    if not file.Open( strFileName, CFile.modeRead ):
        return False

    file.Read( m_byKeyRed, len( BYTE ) )
    file.Read( m_byKeyGreen, len( BYTE ) )
    file.Read( m_byKeyBlue, len( BYTE ) )
    file.Read( m_nWidth, len( int ) )
    file.Read( m_nHeight, len( int ) )
    file.Read( m_nSize, len( int ) )

    m_pData = int [m_nSize]

    file.Read( m_pData, len( int ) * m_nSize )

    file.Close()

    return True

def SaveLLE(self, strFileName) -> "bool":
    file: "CFile" = None

    if not file.Open( strFileName, CFile.modeCreate | CFile.modeWrite ):
        return False

    file.Write( m_byKeyRed, len( BYTE ) )
    file.Write( m_byKeyGreen, len( BYTE ) )
    file.Write( m_byKeyBlue, len( BYTE ) )
    file.Write( m_nWidth, len( int ) )
    file.Write( m_nHeight, len( int ) )
    file.Write( m_nSize, len( int ) )
    file.Write( m_pData, len( int ) * m_nSize )

    file.Close()

    return True


def UnLoad(self) -> None:
    if m_pData:
        del m_pData
        m_pData = None

def IsLoad(self) -> "bool":
    if m_pData:
        return True

    return False
