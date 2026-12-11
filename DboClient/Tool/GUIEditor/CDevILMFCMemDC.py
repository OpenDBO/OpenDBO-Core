# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/CDevILMFCMemDC.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/CDevILMFCMemDC.cpp` (121 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#-----------------------------------------------------------------------------
# Name: class CDevILMFCMemDC
# Desc: DevIL SDK를 이용하여 MFCMemDC에 띄운다.
#
#
# 2006.01.16 Peessi@hitel.net
#-----------------------------------------------------------------------------

from stdafx import *  # noqa: F403 (it is fine)
from CDevILMFCMemDC import *  # noqa: F403 (it is fine)

g_DevILImage: "CDevILMFCMemDC" = None

def __init__(self):
    m_bShowAlpha = False

def __init__(self, pWnd, strFilename):
    m_bShowAlpha = False
    Load( pWnd, strFilename )

def Load(self, pWnd, strFilename) -> "BOOL":
    if strFilename == m_strFilename:
        return True

    if not CDevIL.Load( strFilename ):
        Unload()
        return False

    ConvertToMemDC( pWnd )
    m_strFilename = strFilename

    return True

def __del__(self):
    Unload()

def Unload(self) -> None:
    m_MemDCalpha.Delete()
    m_MemDCimage.Delete()

    CDevIL.Unload()

    m_strFilename = ""

def ConvertToMemDC(self, pWnd) -> None:
    m_MemDCimage.Delete()
    m_MemDCalpha.Delete()
    m_MemDCimage.Create( pWnd, m_nWidth, m_nHeight )
    m_MemDCalpha.Create( pWnd, m_nWidth, m_nHeight )

    unsigned char r,g,b,a
    t: "float" = None

    for y in range(0, m_nHeight):
        while True:  # was: for(int x = 0 ; x < (m_nWidth*m_nBytes) ;  x+=(m_nBytes))  TODO(snake): figure out what this loop does
            # Alpha값이 없는 파일인 경우 0xff( 255 )로 세팅되어 있다.
            a = m_pPic[ (m_nWidth*m_nBytes) * y + x + 3 ]
            t = a / 255.0

            r = ( m_pPic[ (m_nWidth*m_nBytes) * y + x + 2 ] * t )
            g = ( m_pPic[ (m_nWidth*m_nBytes) * y + x + 1 ] * t )
            b = ( m_pPic[ (m_nWidth*m_nBytes) * y + x ] * t )

            m_MemDCimage.GetMDC().SetPixel( x / m_nBytes, y, RGB(r,g,b) )
            m_MemDCalpha.GetMDC().SetPixel( x / m_nBytes, y, RGB(a,a,a) )

def DrawMemDC(self, pDC, sx, sy) -> None:
    if not IsLoaded():
        return

    if m_bShowAlpha:
        m_MemDCalpha.BltTo( 0, 0, pDC, sx, sy )
    else:
        m_MemDCimage.BltTo( 0, 0, pDC, sx, sy )


def DrawMemDC(self, pDC, sx, sy, dx, dy, sw, sh) -> None:
    if not IsLoaded():
        return

    if m_bShowAlpha:
        m_MemDCalpha.StretchBltTo( sx, sy, sw, sh, pDC, dx, dy, sw, sh )
    else:
        m_MemDCimage.StretchBltTo( sx, sy, sw, sh, pDC, dx, dy, sw, sh )


def DrawMemDC(self, pDC, sx, sy, dx, dy, sw, sh, dw, dh) -> None:
    if not IsLoaded():
        return

    if m_bShowAlpha:
        m_MemDCalpha.StretchBltTo( sx, sy, sw, sh, pDC, dx, dy, dw, dh )
    else:
        m_MemDCimage.StretchBltTo( sx, sy, sw, sh, pDC, dx, dy, dw, dh )
