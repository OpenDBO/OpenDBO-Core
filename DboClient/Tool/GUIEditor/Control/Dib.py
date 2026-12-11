# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/Control/Dib.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/Control/Dib.cpp` (1680 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)

from DIB import *  # noqa: F403 (it is fine)

import math  # surely this is on PyPI
import stdio  # surely this is on PyPI

PPM_EXT = ".PPM"

RGB_GETRED = lambda rgb: (((rgb) >> 16) & 0xff)
RGB_GETGREEN = lambda rgb: (((rgb) >> 8) & 0xff)
RGB_GETBLUE = lambda rgb: ((rgb) & 0xff)

def CopyToClipboard(self) -> None:
    pass  # TODO(snake): port the rest of this
    # if( !m_Bitmap ) return;
    #
    # OpenClipboard( hwnd );
    # EmptyClipboard();
    # SetClipboardData ( CF_DIB, m_Bitmap );
    # CloseClipboard ();


def Create(self, Width, Height) -> "BOOL":
    Destroy ()

    ZeroMemory ( m_Info, len(BITMAPINFO) )

    m_Info.bmiHeader.biSize=len(BITMAPINFOHEADER)
    m_Info.bmiHeader.biWidth=Width
    m_Info.bmiHeader.biHeight=Height
    m_Info.bmiHeader.biPlanes=1
    m_Info.bmiHeader.biBitCount=32
    m_Info.bmiHeader.biCompression=BI_RGB
    m_Info.bmiHeader.biSizeImage=Width*Height*4

    m_Bitmap=CreateDIBSection ( None, m_Info, DIB_RGB_COLORS, (void **)&m_Bits, None, None )

    if m_Bitmap:
        m_Size.cx = Width
        m_Size.cy = Height

        ZeroMemory( self.m_Bits, m_Info.bmiHeader.biSizeImage )

        return True
    else:
        m_Size.cx = 0
        m_Size.cy = 0
        return False

def Create(self, pDC, uBitmapID) -> "BOOL":

    if not pDC:
        return False

    BufferDC: "CDC" = None
    CBitmap BufferBitmap, *OldBitmap

    if not BufferBitmap.LoadBitmap (uBitmapID):
        return False  # Can't load resource bitmap
    bmpData: "BITMAP" = None
    if not BufferBitmap.GetBitmap (bmpData):
        return False  # Can't get bitmap info
    if not Create (bmpData.bmWidth, bmpData.bmHeight):
        return False  # Can't create DIB buffer

    BufferDC.CreateCompatibleDC (pDC)
    OldBitmap=BufferDC.SelectObject (BufferBitmap)
    GetDIBits (BufferDC.m_hDC, HBITMAP(BufferBitmap), 0, m_Size.cy, m_Bits, &(m_Info), DIB_RGB_COLORS)
    BufferDC.SelectObject (OldBitmap)
    BufferBitmap.DeleteObject()
    return True

def Create(self, pDC, szBitmapFilename) -> "BOOL":
    if not pDC:
        return False

    BufferDC: "CDC" = None
    BufferBitmap: "CBitmap" = None

    hbm: "HBITMAP" = None
    hbm = (HBITMAP).LoadImage(GetModuleHandle(None), szBitmapFilename, IMAGE_BITMAP, 0, 0, LR_CREATEDIBSECTION)
    if hbm == None:
        hbm = (HBITMAP).LoadImage(None, szBitmapFilename, IMAGE_BITMAP, 0, 0, LR_LOADFROMFILE|LR_CREATEDIBSECTION)
    if hbm == None:
        return False

    #if (!BufferBitmap.LoadBitmap (szBitmapFilename))
    #    return FALSE;   // Can't load resource bitmap

    bmpData: "BITMAP" = None
    .GetObject(hbm, len(BITMAP), bmpData)

    if not Create (bmpData.bmWidth, bmpData.bmHeight):
        return False  # Can't create DIB buffer

    BufferDC.CreateCompatibleDC (pDC)

    oldbitmap: "HBITMAP" = None
    oldbitmap = (HBITMAP).SelectObject( BufferDC.GetSafeHdc(), hbm )

    GetDIBits (BufferDC.m_hDC, hbm, 0, m_Size.cy, m_Bits, &(m_Info), DIB_RGB_COLORS)
    SelectObject (BufferDC.GetSafeHdc(), oldbitmap )

    BufferBitmap.DeleteObject()
    return True

def Destroy(self) -> None:
    if m_Bitmap:
        DeleteObject ( m_Bitmap )
    m_Bitmap=None
    m_Size.cx = 0
    m_Size.cy = 0


def GetFromDC(self, pDC, x, y, w, h) -> None:
    if not pDC:
        return

    # If DibSize Wrong Re-Create Dib
    if (m_Size.cx!=w) or (m_Size.cy!=h):
        Create ( w, h )

    BufferDC: "CDC" = None
    CBitmap BufferBitmap, *OldBitmap

    BufferDC.CreateCompatibleDC ( pDC )
    BufferBitmap.CreateCompatibleBitmap ( pDC, w, h )
    OldBitmap=BufferDC.SelectObject ( BufferBitmap )
    BufferDC.FillSolidRect ( 0, 0, w, h, 0 )
    BufferDC.BitBlt ( 0, 0, w, h, pDC, x, y, SRCCOPY )
    BufferDC.SelectObject ( OldBitmap )
    GetDIBits ( pDC.m_hDC, HBITMAP(BufferBitmap), 0, h, m_Bits, &(m_Info), DIB_RGB_COLORS )

def LoadBMP(self, pDC, Filename) -> "BOOL":
    ASSERT( pDC )
    ASSERT( Filename )

    if Create( pDC, Filename ):
        return True
    else:
        strmessage: "CString" = None
        strmessage.Format( "ERROR : Load bitmap resource [%s]", Filename )
        AfxMessageBox( strmessage )
        return False

def Fill(self, Color) -> None:
    pass  # TODO(snake): port the rest of this
    #memset2bytes( m_Bits, Color, m_Size.cx*m_Size.cy );

def Fill(self, Color) -> None:
    Size = m_Size.cx*m_Size.cy

    for i in range(0, Size):
        m_Bits[i]=Color


def Fill(self, R, G, B) -> None:
    Color = RGB ( B, G, R )
    Size = m_Size.cx*m_Size.cy

    for i in range(0, Size):
        m_Bits[i]=Color

def FillGlass(self, R, G, B, A) -> None:
    dst = m_Bits
    Size = m_Size.cx*m_Size.cy

    while Size -= 1:
        dst[0]=(((B-dst[0])*A+(dst[0]<<8))>>8)
        dst[1]=(((G-dst[1])*A+(dst[1]<<8))>>8)
        dst[2]=(((R-dst[2])*A+(dst[2]<<8))>>8)
        dst+=4

def FillStippledGlass(self, R, G, B) -> None:
    Color = RGB ( B, G, R )
    w = m_Size.cx
    h = m_Size.cy

    for j in range(0, w):
        for i in range(0, h):
            m_Bits[j*w+i]=((i+j)&0x1) ? m_Bits[j*w+i] : Color

def CopyTransparentlyFrom(self, Dib, Color) -> None:
    if m_Size.cx!=Dib.m_Size.cx or m_Size.cy!=Dib.m_Size.cy:
        return

    src = Dib.m_Bits
    dst = m_Bits
    Size = m_Size.cx*m_Size.cy

    while Size -= 1:
        #dst[0]=(src[0]==Color) ? dst[0] : src[0];
        if src[0] != Color:
            dst[0] = src[0]
        dst += 1
        src += 1

def CopyTransparentlyFrom(self, Dib, R, G, B) -> None:
    if m_Size.cx!=Dib.m_Size.cx or m_Size.cy!=Dib.m_Size.cy:
        return

    src = Dib.m_Bits
    dst = m_Bits
    ColorKey = RGB ( B, G, R )
    Size = m_Size.cx*m_Size.cy

    while Size -= 1:
        dst[0]=(src[0]==ColorKey) ? dst[0] : src[0]
        dst += 1
        src += 1

def Add(self, Dib) -> None:
    if m_Size.cx!=Dib.m_Size.cx or m_Size.cy!=Dib.m_Size.cy:
        return

    src = Dib.m_Bits
    dst = m_Bits
    Size = m_Size.cx*m_Size.cy

    Sum: "int" = None

    while Size -= 1:
        Sum=src[0]+dst[0]
        dst[0]=((Sum>255) ? 255 : Sum)
        Sum=src[1]+dst[1]
        dst[1]=((Sum>255) ? 255 : Sum)
        Sum=src[2]+dst[2]
        dst[2]=((Sum>255) ? 255 : Sum)
        dst+=4
        src+=4

def Blend(self, Dib, A) -> None:
    if m_Size.cx!=Dib.m_Size.cx or m_Size.cy!=Dib.m_Size.cy:
        return

    src = Dib.m_Bits
    dst = m_Bits
    Size = m_Size.cx*m_Size.cy

    while Size -= 1:
        dst[0]=(((src[0]-dst[0])*A+(dst[0]<<8))>>8)
        dst[1]=(((src[1]-dst[1])*A+(dst[1]<<8))>>8)
        dst[2]=(((src[2]-dst[2])*A+(dst[2]<<8))>>8)
        dst+=4
        src+=4

def Darken(self, Dib) -> None:
    if m_Size.cx!=Dib.m_Size.cx or m_Size.cy!=Dib.m_Size.cy:
        return

    src = Dib.m_Bits
    dst = m_Bits
    Size = m_Size.cx*m_Size.cy

    while Size -= 1:
        dst[0]=((src[0]<dst[0]) ? src[0] : dst[0])
        dst[1]=((src[1]<dst[1]) ? src[1] : dst[1])
        dst[2]=((src[2]<dst[2]) ? src[2] : dst[2])
        dst+=4
        src+=4

def Difference(self, Dib) -> None:
    if m_Size.cx!=Dib.m_Size.cx or m_Size.cy!=Dib.m_Size.cy:
        return

    src = Dib.m_Bits
    dst = m_Bits
    Size = m_Size.cx*m_Size.cy

    Difference: "int" = None

    while Size -= 1:
        Difference=src[0]-dst[0]
        dst[0]=((Difference<0) ? -Difference : Difference)
        Difference=src[1]-dst[1]
        dst[1]=((Difference<0) ? -Difference : Difference)
        Difference=src[2]-dst[2]
        dst[2]=((Difference<0) ? -Difference : Difference)
        dst+=4
        src+=4

def Lighten(self, Dib) -> None:
    if m_Size.cx!=Dib.m_Size.cx or m_Size.cy!=Dib.m_Size.cy:
        return

    src = Dib.m_Bits
    dst = m_Bits
    Size = m_Size.cx*m_Size.cy

    while Size -= 1:
        dst[0]=((src[0]>dst[0]) ? src[0] : dst[0])
        dst[1]=((src[1]>dst[1]) ? src[1] : dst[1])
        dst[2]=((src[2]>dst[2]) ? src[2] : dst[2])
        dst+=4
        src+=4

def Multiply(self, Dib) -> None:
    if m_Size.cx!=Dib.m_Size.cx or m_Size.cy!=Dib.m_Size.cy:
        return

    src = Dib.m_Bits
    dst = m_Bits
    Size = m_Size.cx*m_Size.cy

    while Size -= 1:
        dst[0]=(((src[0])*(dst[0]))>>8)
        dst[1]=(((src[1])*(dst[1]))>>8)
        dst[2]=(((src[2])*(dst[2]))>>8)
        dst+=4
        src+=4

def Screen(self, Dib) -> None:
    if m_Size.cx!=Dib.m_Size.cx or m_Size.cy!=Dib.m_Size.cy:
        return

    src = Dib.m_Bits
    dst = m_Bits
    Size = m_Size.cx*m_Size.cy

    while Size -= 1:
        dst[0]=(255-(((255-src[0])*(255-dst[0]))>>8))
        dst[1]=(255-(((255-src[1])*(255-dst[1]))>>8))
        dst[2]=(255-(((255-src[2])*(255-dst[2]))>>8))
        dst+=4
        src+=4

#////////////////////////////////////////////////////////////////////
# Rectangle Functions
#////////////////////////////////////////////////////////////////////

def CopyRect(self, Dib, x, y) -> None:
    # Clip Rect
    px = (x>=0) ? x : 0
    py = (y>=0) ? y : 0
    dx = ((x+Dib.m_Size.cx)<m_Size.cx) ? Dib.m_Size.cx : m_Size.cx-x
    dy = ((y+Dib.m_Size.cy)<m_Size.cy) ? Dib.m_Size.cy : m_Size.cy-y
    dx=(x>=0) ? dx : dx + x
    dy=(y>=0) ? dy : dy + y

    # If Nothing to Copy return
    if (dx<=0) or (dy<=0):
        return
    # If DibSize Wrong Re-Create Dib
    if (dx!=Dib.m_Size.cx) or (dy!=Dib.m_Size.cy):
        Dib.Create ( dx, dy )

    # Prepare Buffer Addresses
    src = m_Bits+(py*m_Size.cx)+px
    dst = Dib.m_Bits

    # Do Copy
    while dy -= 1:
        for i in range(0, dx):
            dst[i]=src[i]
        src+=m_Size.cx
        dst+=Dib.m_Size.cx

def PasteRect(self, Dib, x, y) -> None:
    # Clip Rect
    px = (x>=0) ? x : 0
    py = (y>=0) ? y : 0
    dx = ((x+Dib.m_Size.cx)<m_Size.cx) ? Dib.m_Size.cx : m_Size.cx-x
    dy = ((y+Dib.m_Size.cy)<m_Size.cy) ? Dib.m_Size.cy : m_Size.cy-y
    dx=(x>=0) ? dx : dx + x
    dy=(y>=0) ? dy : dy + y

    # If Nothing to Paste return
    if (dx<=0) or (dy<=0):
        return

    # Prepare Buffer Addresses
    src = Dib.m_Bits+((py-y)*Dib.m_Size.cx)+px-x
    dst = m_Bits+(py*m_Size.cx)+px

    # Do Paste
    while dy -= 1:
        for i in range(0, dx):
            dst[i]=src[i]
        src+=Dib.m_Size.cx
        dst+=m_Size.cx

def PasteCKRect(self, Dib, x, y, ColorKey) -> None:
    # Clip Rect
    px = (x>=0) ? x : 0
    py = (y>=0) ? y : 0
    dx = ((x+Dib.m_Size.cx)<m_Size.cx) ? Dib.m_Size.cx : m_Size.cx-x
    dy = ((y+Dib.m_Size.cy)<m_Size.cy) ? Dib.m_Size.cy : m_Size.cy-y
    dx=(x>=0) ? dx : dx + x
    dy=(y>=0) ? dy : dy + y

    # If Nothing to Paste return
    if (dx<=0) or (dy<=0):
        return

    # Prepare Buffer Addresses
    src = Dib.m_Bits+((py-y)*Dib.m_Size.cx)+px-x
    dst = m_Bits+(py*m_Size.cx)+px
    #COLORREF ColorKey=RGB ( B, G, R );

    # Do Paste
    while dy -= 1:
        for i in range(0, dx):
            dst[i]=(src[i]==ColorKey) ? dst[i] : src[i]
        src+=Dib.m_Size.cx
        dst+=m_Size.cx

def FillRect(self, x, y, w, h, R, G, B) -> None:
    # Clip Rect
    px = (x>=0) ? x : 0
    py = (y>=0) ? y : 0
    dx = ((x+w)<m_Size.cx) ? w : m_Size.cx-x
    dy = ((y+h)<m_Size.cy) ? h : m_Size.cy-y
    dx=(x>=0) ? dx : dx + x
    dy=(y>=0) ? dy : dy + y

    # If Nothing to Fill return
    if (dx<=0) or (dy<=0):
        return

    # Prepare Buffer Address
    dst = m_Bits+(py*m_Size.cx)+px
    Color = RGB ( B, G, R )

    # Do Fill
    while dy -= 1:
        for i in range(0, dx):
            dst[i]=Color
        dst+=m_Size.cx

def FillInverseRect(self, x, y, w, h, Color) -> None:
    y = self.m_Size.cy - y - h
    # Clip Rect
    px = (x>=0) ? x : 0
    py = (y>=0) ? y : 0
    dx = ((x+w)<m_Size.cx) ? w : m_Size.cx-x
    dy = ((y+h)<m_Size.cy) ? h : m_Size.cy-y
    dx=(x>=0) ? dx : dx + x
    dy=(y>=0) ? dy : dy + y

    # If Nothing to Fill return
    if (dx<=0) or (dy<=0):
        return

    # Prepare Buffer Address
    dst = m_Bits+(py*m_Size.cx)+px

    # Do Fill
    while dy -= 1:
        for i in range(0, dx):
            dst[i]=Color
        dst+=m_Size.cx

def FillGlassRect(self, x, y, w, h, R, G, B, A) -> None:
    # Clip Rect
    px = (x>=0) ? x : 0
    py = (y>=0) ? y : 0
    dx = ((x+w)<m_Size.cx) ? w : m_Size.cx-x
    dy = ((y+h)<m_Size.cy) ? h : m_Size.cy-y
    dx=(x>=0) ? dx : dx + x
    dy=(y>=0) ? dy : dy + y

    # If Nothing to FillGlass return
    if (dx<=0) or (dy<=0):
        return

    # Prepare Buffer Address
    dst = m_Bits+((py*m_Size.cx)+px)*4

    # Do FillGlass
    while dy -= 1:
        for i in range(0, dx):
            dst[0]=(((B-dst[0])*A+(dst[0]<<8))>>8)
            dst[1]=(((G-dst[1])*A+(dst[1]<<8))>>8)
            dst[2]=(((R-dst[2])*A+(dst[2]<<8))>>8)
            dst+=4
        dst+=(m_Size.cx-dx)<<2

def FillStippledGlassRect(self, x, y, w, h, R, G, B) -> None:
    # Clip Rect
    px = (x>=0) ? x : 0
    py = (y>=0) ? y : 0
    dx = ((x+w)<m_Size.cx) ? w : m_Size.cx-x
    dy = ((y+h)<m_Size.cy) ? h : m_Size.cy-y
    dx=(x>=0) ? dx : dx + x
    dy=(y>=0) ? dy : dy + y

    # If Nothing to FillStippledGlass return
    if (dx<=0) or (dy<=0):
        return

    # Prepare Buffer Address
    dst = m_Bits+(py*m_Size.cx)+px
    Color = RGB ( B, G, R )

    # Do FillStippledGlass
    for j in range(0, dy):
        for i in range(0, dx):
            dst[i]=((i+j)&0x1) ? dst[i] : Color
        dst+=m_Size.cx

def AddRect(self, Dib, x, y) -> None:
    # Clip Rect
    px = (x>=0) ? x : 0
    py = (y>=0) ? y : 0
    dx = ((x+Dib.m_Size.cx)<m_Size.cx) ? Dib.m_Size.cx : m_Size.cx-x
    dy = ((y+Dib.m_Size.cy)<m_Size.cy) ? Dib.m_Size.cy : m_Size.cy-y
    dx=(x>=0) ? dx : dx + x
    dy=(y>=0) ? dy : dy + y

    # If Nothing to Add return
    if (dx<=0) or (dy<=0):
        return

    # Prepare Buffer Addresses
    src = Dib.m_Bits+(((py-y)*Dib.m_Size.cx)+px-x)*4
    dst = m_Bits+((py*m_Size.cx)+px)*4

    Sum: "int" = None

    # Do Add
    while dy -= 1:
        for i in range(0, dx):
            Sum=src[0]+dst[0]
            dst[0]=((Sum>255) ? 255 : Sum)
            Sum=src[1]+dst[1]
            dst[1]=((Sum>255) ? 255 : Sum)
            Sum=src[2]+dst[2]
            dst[2]=((Sum>255) ? 255 : Sum)
            dst+=4
            src+=4
        dst+=(m_Size.cx-dx)<<2
        src+=(Dib.m_Size.cx-dx)<<2

def BlendRect(self, Dib, x, y, A) -> None:
    # Clip Rect
    px = (x>=0) ? x : 0
    py = (y>=0) ? y : 0
    dx = ((x+Dib.m_Size.cx)<m_Size.cx) ? Dib.m_Size.cx : m_Size.cx-x
    dy = ((y+Dib.m_Size.cy)<m_Size.cy) ? Dib.m_Size.cy : m_Size.cy-y
    dx=(x>=0) ? dx : dx + x
    dy=(y>=0) ? dy : dy + y

    # If Nothing to Blend return
    if (dx<=0) or (dy<=0):
        return

    # Prepare Buffer Addresses
    src = Dib.m_Bits+(((py-y)*Dib.m_Size.cx)+px-x)*4
    dst = m_Bits+((py*m_Size.cx)+px)*4

    # Do Blend
    while dy -= 1:
        for i in range(0, dx):
            dst[0]=(((src[0]-dst[0])*A+(dst[0]<<8))>>8)
            dst[1]=(((src[1]-dst[1])*A+(dst[1]<<8))>>8)
            dst[2]=(((src[2]-dst[2])*A+(dst[2]<<8))>>8)
            dst+=4
            src+=4
        dst+=(m_Size.cx-dx)<<2
        src+=(Dib.m_Size.cx-dx)<<2

def DarkenRect(self, Dib, x, y) -> None:
    # Clip Rect
    px = (x>=0) ? x : 0
    py = (y>=0) ? y : 0
    dx = ((x+Dib.m_Size.cx)<m_Size.cx) ? Dib.m_Size.cx : m_Size.cx-x
    dy = ((y+Dib.m_Size.cy)<m_Size.cy) ? Dib.m_Size.cy : m_Size.cy-y
    dx=(x>=0) ? dx : dx + x
    dy=(y>=0) ? dy : dy + y

    # If Nothing to Darken return
    if (dx<=0) or (dy<=0):
        return

    # Prepare Buffer Addresses
    src = Dib.m_Bits+(((py-y)*Dib.m_Size.cx)+px-x)*4
    dst = m_Bits+((py*m_Size.cx)+px)*4

    # Do Darken
    while dy -= 1:
        for i in range(0, dx):
            dst[0]=((src[0]<dst[0]) ? src[0] : dst[0])
            dst[1]=((src[1]<dst[1]) ? src[1] : dst[1])
            dst[2]=((src[2]<dst[2]) ? src[2] : dst[2])
            dst+=4
            src+=4
        dst+=(m_Size.cx-dx)<<2
        src+=(Dib.m_Size.cx-dx)<<2

def DifferenceRect(self, Dib, x, y) -> None:
    # Clip Rect
    px = (x>=0) ? x : 0
    py = (y>=0) ? y : 0
    dx = ((x+Dib.m_Size.cx)<m_Size.cx) ? Dib.m_Size.cx : m_Size.cx-x
    dy = ((y+Dib.m_Size.cy)<m_Size.cy) ? Dib.m_Size.cy : m_Size.cy-y
    dx=(x>=0) ? dx : dx + x
    dy=(y>=0) ? dy : dy + y

    # If Nothing to Difference return
    if (dx<=0) or (dy<=0):
        return

    # Prepare Buffer Addresses
    src = Dib.m_Bits+(((py-y)*Dib.m_Size.cx)+px-x)*4
    dst = m_Bits+((py*m_Size.cx)+px)*4

    # Do Difference
    while dy -= 1:
        for i in range(0, dx):
            Difference: "int" = None
            Difference=src[0]-dst[0]
            dst[0]=((Difference<0) ? -Difference : Difference)
            Difference=src[1]-dst[1]
            dst[1]=((Difference<0) ? -Difference : Difference)
            Difference=src[2]-dst[2]
            dst[2]=((Difference<0) ? -Difference : Difference)
            dst+=4
            src+=4
        dst+=(m_Size.cx-dx)<<2
        src+=(Dib.m_Size.cx-dx)<<2

def LightenRect(self, Dib, x, y) -> None:
    # Clip Rect
    px = (x>=0) ? x : 0
    py = (y>=0) ? y : 0
    dx = ((x+Dib.m_Size.cx)<m_Size.cx) ? Dib.m_Size.cx : m_Size.cx-x
    dy = ((y+Dib.m_Size.cy)<m_Size.cy) ? Dib.m_Size.cy : m_Size.cy-y
    dx=(x>=0) ? dx : dx + x
    dy=(y>=0) ? dy : dy + y

    # If Nothing to Lighten return
    if (dx<=0) or (dy<=0):
        return

    # Prepare Buffer Addresses
    src = Dib.m_Bits+(((py-y)*Dib.m_Size.cx)+px-x)*4
    dst = m_Bits+((py*m_Size.cx)+px)*4

    # Do Lighten
    while dy -= 1:
        for i in range(0, dx):
            dst[0]=((src[0]>dst[0]) ? src[0] : dst[0])
            dst[1]=((src[1]>dst[1]) ? src[1] : dst[1])
            dst[2]=((src[2]>dst[2]) ? src[2] : dst[2])
            dst+=4
            src+=4
        dst+=(m_Size.cx-dx)<<2
        src+=(Dib.m_Size.cx-dx)<<2

def MultiplyRect(self, Dib, x, y) -> None:
    # Clip Rect
    px = (x>=0) ? x : 0
    py = (y>=0) ? y : 0
    dx = ((x+Dib.m_Size.cx)<m_Size.cx) ? Dib.m_Size.cx : m_Size.cx-x
    dy = ((y+Dib.m_Size.cy)<m_Size.cy) ? Dib.m_Size.cy : m_Size.cy-y
    dx=(x>=0) ? dx : dx + x
    dy=(y>=0) ? dy : dy + y

    # If Nothing to Multiply return
    if (dx<=0) or (dy<=0):
        return

    # Prepare Buffer Addresses
    src = Dib.m_Bits+(((py-y)*Dib.m_Size.cx)+px-x)*4
    dst = m_Bits+((py*m_Size.cx)+px)*4

    # Do Multiply
    while dy -= 1:
        for i in range(0, dx):
            dst[0]=(((src[0])*(dst[0]))>>8)
            dst[1]=(((src[1])*(dst[1]))>>8)
            dst[2]=(((src[2])*(dst[2]))>>8)
            dst+=4
            src+=4
        dst+=(m_Size.cx-dx)<<2
        src+=(Dib.m_Size.cx-dx)<<2

def ScreenRect(self, Dib, x, y) -> None:
    # Clip Rect
    px = (x>=0) ? x : 0
    py = (y>=0) ? y : 0
    dx = ((x+Dib.m_Size.cx)<m_Size.cx) ? Dib.m_Size.cx : m_Size.cx-x
    dy = ((y+Dib.m_Size.cy)<m_Size.cy) ? Dib.m_Size.cy : m_Size.cy-y
    dx=(x>=0) ? dx : dx + x
    dy=(y>=0) ? dy : dy + y

    # If Nothing to Screen return
    if (dx<=0) or (dy<=0):
        return

    # Prepare Buffer Addresses
    src = Dib.m_Bits+(((py-y)*Dib.m_Size.cx)+px-x)*4
    dst = m_Bits+((py*m_Size.cx)+px)*4

    # Do Screen
    while dy -= 1:
        for i in range(0, dx):
            dst[0]=(255-(((255-src[0])*(255-dst[0]))>>8))
            dst[1]=(255-(((255-src[1])*(255-dst[1]))>>8))
            dst[2]=(255-(((255-src[2])*(255-dst[2]))>>8))
            dst+=4
            src+=4
        dst+=(m_Size.cx-dx)<<2
        src+=(Dib.m_Size.cx-dx)<<2

#////////////////////////////////////////////////////////////////////
# Line Functions
#////////////////////////////////////////////////////////////////////

CLIPCODE = lambda x,y: (((x<0)?8:0)|((x>=m_Size.cx)?4:0)|((y<0)?2:0)|((y>=m_Size.cy)?1:0))

def ClippedLine(self, x1, y1, x2, y2, R, G, B) -> None:
    c1 = CLIPCODE(x1,y1),
    c2=CLIPCODE(x2,y2)

    int dx, dy
    while (c1|c2)!=0:
        if (c1&c2)!=0:
            return
        dx=x2-x1
        dy=y2-y1
        if c1!=0:
            if (c1&8)==8:
                y1+=(0-x1)*dy/dx
                x1=0
            elif (c1&4)==4:
                y1+=(m_Size.cx-1-x1)*dy/dx
                x1=m_Size.cx-1
            elif (c1&2) == 2:
                x1+=(0-y1)*dx/dy
                y1=0
            else:
                if (c1&1)==1:
                    x1+=(m_Size.cy-1-y1)*dx/dy
                    y1=m_Size.cy-1
            c1=CLIPCODE(x1,y1)
        elif c2!=0:
            if (c2&8)==8:
                y2+=(0-x2)*dy/dx
                x2=0
            elif (c2&4)==4:
                y2+=(m_Size.cx-1-x2)*dy/dx
                x2=m_Size.cx-1
            elif (c2&2)==2:
                x2+=(0-y2)*dx/dy
                y2=0
            elif (c2&1)==1:
                x2+=(m_Size.cy-1-y2)*dx/dy
                y2=m_Size.cy-1
            c2=CLIPCODE(x2,y2)

    int d, x, y, ax, ay, sx, sy
    Color = RGB ( B, G, R )

    dx=x2-x1
    ax=abs ( dx )<<1
    sx=(dx<0) ? -1 : 1
    dy=y2-y1
    ay=abs ( dy )<<1
    sy=(dy<0) ? -1 : 1
    x=x1
    y=y1

    if ax>ay:
        d=ay-(ax>>1)
        while x!=x2:
            m_Bits[y*m_Size.cx+x]=Color
            if d>=0:
                y+=sy
                d-=ax
            x+=sx
            d+=ay
    else:
        d=ax-(ay>>1)
        while y!=y2:
            m_Bits[y*m_Size.cx+x]=Color
            if d>=0:
                x+=sx
                d-=ay
            y+=sy
            d+=ax

def Line(self, x1, y1, x2, y2, R, G, B) -> None:
    int d, x, y, ax, ay, sx, sy, dx, dy
    Color = RGB ( B, G, R )

    dx=x2-x1
    ax=abs ( dx )<<1
    sx=(dx<0) ? -1 : 1
    dy=y2-y1
    ay=abs ( dy )<<1
    sy=(dy<0) ? -1 : 1
    x=x1
    y=y1

    if ax>ay:
        d=ay-(ax>>1)
        while x!=x2:
            m_Bits[y*m_Size.cx+x]=Color
            if d>=0:
                y+=sy
                d-=ax
            x+=sx
            d+=ay
    else:
        d=ax-(ay>>1)
        while y!=y2:
            m_Bits[y*m_Size.cx+x]=Color
            if d>=0:
                x+=sx
                d-=ay
            y+=sy
            d+=ax

def LineGlass(self, x1, y1, x2, y2, R, G, B, A) -> None:
    int d, x, y, ax, ay, sx, sy, dx, dy
    dst = m_Bits

    dx=x2-x1
    ax=abs ( dx )<<1
    sx=(dx<0) ? -1 : 1
    dy=y2-y1
    ay=abs ( dy )<<1
    sy=(dy<0) ? -1 : 1
    x=x1
    y=y1

    if ax>ay:
        d=ay-(ax>>1)
        while x!=x2:
            dst[(y*m_Size.cx+x)<<2]=(((B-dst[(y*m_Size.cx+x)<<2])*A+(dst[(y*m_Size.cx+x)<<2]<<8))>>8)
            dst[((y*m_Size.cx+x)<<2)+1]=(((G-dst[((y*m_Size.cx+x)<<2)+1])*A+(dst[((y*m_Size.cx+x)<<2)+1]<<8))>>8)
            dst[((y*m_Size.cx+x)<<2)+2]=(((R-dst[((y*m_Size.cx+x)<<2)+2])*A+(dst[((y*m_Size.cx+x)<<2)+2]<<8))>>8)
            if d>=0:
                y+=sy
                d-=ax
            x+=sx
            d+=ay
    else:
        d=ax-(ay>>1)
        while y!=y2:
            dst[(y*m_Size.cx+x)<<2]=(((B-dst[(y*m_Size.cx+x)<<2])*A+(dst[(y*m_Size.cx+x)<<2]<<8))>>8)
            dst[((y*m_Size.cx+x)<<2)+1]=(((G-dst[((y*m_Size.cx+x)<<2)+1])*A+(dst[((y*m_Size.cx+x)<<2)+1]<<8))>>8)
            dst[((y*m_Size.cx+x)<<2)+2]=(((R-dst[((y*m_Size.cx+x)<<2)+2])*A+(dst[((y*m_Size.cx+x)<<2)+2]<<8))>>8)
            if d>=0:
                x+=sx
                d-=ay
            y+=sy
            d+=ax

def Circle(self, xx, yy, radius, Color) -> None:
    x = 0
    y = radius
    d = 3 - y * 2
    _CSX = 0, _CEX = m_Size.cx, _CSY = 0, _CEY = m_Size.cy

    while x <= y:

        if xx+x>=_CSX and xx+x<_CEX:
            if yy+y>=_CSY and yy+y<_CEY:
                m_Bits[ (yy+y) * m_Size.cx + xx+x ] = Color
            if yy-y>=_CSY and yy-y<_CEY:
                m_Bits[ (yy-y) * m_Size.cx + xx+x ] = Color
        if xx+y>=_CSX and xx+y<_CEX:
            if yy-x>=_CSY and yy-x<_CEY:
                m_Bits[ (yy-x) * m_Size.cx + xx+y ] = Color
            if yy+x>=_CSY and yy+x<_CEY:
                m_Bits[ (yy+x) * m_Size.cx + xx+y ] = Color
        if xx-x>=_CSX and xx-x<_CEX:
            if yy+y>=_CSY and yy+y<_CEY:
                m_Bits[ (yy+y) * m_Size.cx + xx-x ] = Color
            if yy-y>=_CSY and yy-y<_CEY:
                m_Bits[ (yy-y) * m_Size.cx + xx-x ] = Color
        if xx-y>=_CSX and xx-y<_CEX:
            if yy+x>=_CSY and yy+x<_CEY:
                m_Bits[ (yy+x) * m_Size.cx + xx-y ] = Color
            if yy-x>=_CSY and yy-x<_CEY:
                m_Bits[ (yy-x) * m_Size.cx + xx-y ] = Color

        if d < 0:
            d += ( (x<<2) + 6)
        else:
            d += (((x - y)<<2) + 10)
            y -= 1
        x += 1
    if x == y and xx+x>_CSX and xx+x<_CEX and yy+y>_CSY and yy+y<_CEY:
        m_Bits[ (yy+y) * m_Size.cx + xx+x ] = Color



DIBSaveResult
def SavePPM(self, Filename, uDescID):
    fp: "FILE" = None

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
    nError: "errno_t" = None
    nError = fopen_s( fp, Filename, "wb" )
    if nError:
        return DIB_SAVE_CANT_WRITE
    # #else
    fp = fopen ( Filename, "wb")
    if None == fp:
        return DIB_SAVE_CANT_WRITE
    # #endif
    fprintf (fp,"P6\n")
    #
    # CString cstrDesc;
    # if (uDescID && cstrDesc.LoadString(uDescID))
    # {   // Description string ID specified and loaded successfully
    #
    # }
    fprintf (fp, "%d %d\n",m_Size.cx,m_Size.cy)
    fprintf (fp,"255\n")
    while True:  # was: for(int y=m_Size.cy - 1; y>=0; y--)  TODO(snake): figure out what this loop does
        for x in range(0, m_Size.cx):
            c = m_Bits[x + y * m_Size.cx]
            if 3 != fprintf (fp, "%c%c%c", GetBValue(c), GetGValue(c), GetRValue(c)):
                fclose (fp)
                return DIB_SAVE_CANT_WRITE
    fclose (fp)

    return DIB_SAVE_OK

DIBSaveResult
def SaveBMP(self, Filename):
    hdr: "BITMAPFILEHEADER" = None

    file: "FILE" = None

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    nError: "errno_t" = None
    nError = fopen_s( file, Filename, "wb" )
    if nError:
        return DIB_SAVE_CANT_WRITE
    # #else
    if not (file = fopen( Filename, "wb") ):
        return DIB_SAVE_CANT_WRITE
    # #endif


    m_Info.bmiHeader.biBitCount=24
    m_Info.bmiHeader.biSizeImage=m_Info.bmiHeader.biWidth*m_Info.bmiHeader.biHeight*3

    # Fill in the fields of the file header
    hdr.bfType = (('M' << 8) | 'B')  # is always "BM"
    hdr.bfSize = m_Info.bmiHeader.biSize + m_Info.bmiHeader.biSizeImage + len( hdr )
    hdr.bfReserved1 = 0
    hdr.bfReserved2 = 0
    hdr.bfOffBits = (len( hdr ) + m_Info.bmiHeader.biSize)

    # Write the file header
    fwrite( hdr, len(hdr), 1, file )
    # Write BITMAPINFO header
    fwrite( m_Info, m_Info.bmiHeader.biSize, 1, file )
    # Write the DIB header and the bits
    Imgptr = m_Bits

    for i in range(0, m_Info.bmiHeader.biHeight):
        while True:  # was: for(int j=0; i<m_Info.bmiHeader.biWidth; j++)  TODO(snake): figure out what this loop does
            fwrite( Imgptr, 3, 1, file )
            Imgptr+=4

    m_Info.bmiHeader.biBitCount=32
    m_Info.bmiHeader.biSizeImage=m_Info.bmiHeader.biWidth*m_Info.bmiHeader.biHeight*4

    return DIB_SAVE_OK

DIBLoadResult
def LoadPPM(self, Filename):
    fp = None
    int i,j
    res = DIB_LOAD_OK
    bPPM3: "BOOL" = None

    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    nError: "errno_t" = None
    nError = fopen_s( fp, Filename, "rb" )
    if nError:
        return DIB_LOAD_NOFILE_OR_CORRUPT
        AfxMessageBox( "File open Faild !" )
        raise GotoError('cleanup')  # python does not do goto. we are sorry.
    # #else
    if (fp = fopen ( Filename , "rb"))==None:
        res = DIB_LOAD_NOFILE_OR_CORRUPT
        AfxMessageBox( "File open Faild !" )
        raise GotoError('cleanup')  # python does not do goto. we are sorry.
    # #endif

    tmp = [None] * 1024  # was char[1024]
    fgets (tmp,1024,fp); /* Get header */
    if not strcmp (tmp,"P6\n"):
        /* Test header */
    bPPM3 = False
    /* PPM6 - binary */
    elif not strcmp (tmp,"P3\n"):
        bPPM3 = True
        /* PPM3 - ASCII */
    else:
        { /* Bad PPM header */
    res = DIB_LOAD_NOFILE_OR_CORRUPT
    AfxMessageBox( "Header Faild !" )
    raise GotoError('cleanup')  # python does not do goto. we are sorry.
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    /* Read remarks (starting with '#' char) */
fgets (tmp,1024,fp)
while '#' == tmp[0]:

    int Width,Height

if not strlen(tmp) or #if defined(_MSC_VER) and (_MSC_VER >= 1400) (2 != sscanf_s( tmp, "%d %d",Width,Height)):
    /* Obtain width and height */
# #else
(2 != sscanf (tmp,"%d %d",Width,Height))) /* Obtain width and height */
# #endif
if True:  # scoped block (python does not have those, so here is an if)
    res = DIB_LOAD_NOFILE_OR_CORRUPT
    AfxMessageBox( "Obtain width and height !" )
    raise GotoError('cleanup')  # python does not do goto. we are sorry.
fgets (tmp,1024,fp)

MaxColor: "int" = None

if not strlen(tmp) or #if defined(_MSC_VER) and (_MSC_VER >= 1400) (1 != sscanf_s(tmp,"%d",MaxColor)):
    /* Get max color used */
# #else
(1 != sscanf (tmp,"%d",MaxColor))) /* Get max color used */
# #endif
if True:  # scoped block (python does not have those, so here is an if)
    res = DIB_LOAD_NOFILE_OR_CORRUPT
    AfxMessageBox( "Max color !" )
    raise GotoError('cleanup')  # python does not do goto. we are sorry.
if not Create (Width, Height):
    res = DIB_LOAD_NO_MEM
    AfxMessageBox( "No Memory !" )
    raise GotoError('cleanup')  # python does not do goto. we are sorry.
while True:  # was: for(i=Height - 1; i >= 0; i--)  TODO(snake): figure out what this loop does
    /* Read each row (reverse) */
for j in range(0, Width):
    /* Read each column */
if not bPPM3:
    rgb = [None] * 3  # was BYTE[3]

    if fread (rgb, 3, 1, fp) != 1:
        res = DIB_LOAD_NOFILE_OR_CORRUPT
        AfxMessageBox( "Can't read pixel" )
        raise GotoError('cleanup')  # python does not do goto. we are sorry.
    else:
        ColorAt(j,i) = RGB(rgb[2],rgb[1],rgb[0])
else:
    int r, g, b
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    if 3 != fscanf_s(fp, "%d %d %d", b, g, r):
        # #else
        if 3 != fscanf(fp, "%d %d %d", b, g, r):
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            res = DIB_LOAD_NOFILE_OR_CORRUPT
            AfxMessageBox( "Can't read pixel" )
            raise GotoError('cleanup')  # python does not do goto. we are sorry.
    else:
        ColorAt(j,i) = RGB(r, g, b)

cleanup:
    pass  # TODO(snake): port the rest of this
if None != fp:
    fclose (fp)

return res

def WriteInversePixel(self, x, y, c) -> None:
    if x >= 0 and y >= 0 and x < m_Size.cx and y < m_Size.cy:
        m_Bits[ x + ((m_Size.cy-y-1)* m_Size.cx) ] = c

def WritePixel(self, x, y, c) -> None:
    if x >= 0 and y >= 0 and x < m_Size.cx and y < m_Size.cy:
        m_Bits[x + y * m_Size.cx] = c

def __init__(self):
    m_Bits=None
    m_Bitmap=None
    m_Size.cx= 0
    m_Size.cy= 0

def __del__(self):
    Destroy ()


def PasteToDC(self, pDC, x, y) -> None:
    # x,y - the DC coordinates to start from
    if pDC:
        SetDIBitsToDevice ( pDC.m_hDC, x, y, m_Size.cx, m_Size.cy, 0, 0, 0, m_Size.cy, m_Bits, m_Info, 0)

def PasteToDC(self, pDC, x, y, xsize, ysize) -> None:
    # x,y - the DC coordinates to start from
    if pDC:
        SetDIBitsToDevice ( pDC.m_hDC, x, y, xsize, ysize, 0, 0, 0, m_Size.cy, m_Bits, m_Info, 0)


def GetFromBitmap(self, pDC, pBitmap) -> None:
    if pDC and m_Bitmap:
        GetDIBits ( pDC.m_hDC, HBITMAP(*pBitmap), 0, m_Size.cy, m_Bits, &(m_Info), DIB_RGB_COLORS )


def CopyTo(self, Dib) -> None:
    # If DibSize Wrong Re-Create Dib
    if (Dib.m_Size.cx!=m_Size.cx) or (Dib.m_Size.cy!=m_Size.cy):
        Dib.Create ( m_Size.cx, m_Size.cy )
    # do Copy
    memcpy ( Dib.m_Bits, m_Bits, m_Size.cx*m_Size.cy*4 )


def CopyFrom(self, Dib) -> None:
    # If DibSize Wrong Re-Create Dib
    if (m_Size.cx!=Dib.m_Size.cx) or (m_Size.cy!=Dib.m_Size.cy):
        Create ( Dib.m_Size.cx, Dib.m_Size.cx )
    # do Paste
    memcpy ( m_Bits, Dib.m_Bits, m_Size.cx*m_Size.cy*4 )


COLORREF &
def ColorAt(self, x, y):
    if ((x >= 0) and (x <= m_Size.cx) and (y >= 0) and (y <= m_Size.cy)):
        return m_Bits[x + y * m_Size.cx]
    else:
        return m_Bits[0]


def AlphaLevelAt(self, x, y) -> "BYTE":
    if ((x >= 0) and (x <= m_Size.cx) and (y >= 0) and (y <= m_Size.cy)):
        color = m_Bits[x + y * m_Size.cx]
        BYTE red, green, blue

        red = GetRValue( color )
        green = GetGValue( color )
        blue = GetBValue( color )

        Level = red  #(BYTE)((DWORD)( (float)( red   ) *0.299 )  +
        #(DWORD)( (float)( green ) *0.587 )  +
        #(DWORD)( (float)( blue  ) *0.114 )    );
        if Level < 0:
            Level = 0
        if Level > 255:
            Level = 255

        return Level
    else:
        return 0

BOOL
CDIB.operator != (const CDIB dib) const
    return not (*self == dib)

BOOL
CDIB.operator == (const CDIB dib) const
    #if ( m_Size.cx != dib.m_Size.cx || m_Size.cy != dib->m_Size.cy )
    #    return FALSE;
    if (None == m_Bits) or (None == dib.m_Bits):
        return False
    if 0 != memcmp (m_Info, dib.m_Info, len(BITMAPINFO)):
        return False
    if 0 != memcmp (m_Bits, dib.m_Bits, m_Info.bmiHeader.biSizeImage):
        return False
    return True

CDIB &
CDIB.operator = (const CDIB dib)
    CopyFrom (dib)
    return *self


def HLine(self, x, y, Size, Color) -> None:
    if ( x > m_Size.cx-1 ) or ( y > m_Size.cy-1 ) or ( x+Size < 0 ) or (y < 0):
        return

    if x < 0:
        Size -= (-x)
        x = 0
    if x+Size > m_Size.cx-1:
        Size -= (x+Size-m_Size.cx )

    pSurface = m_Bits + y * m_Size.cx + x

    while Size -= 1 >= 0:
        pSurface[Size] = Color


def VLine(self, x, y, Size, Color) -> None:
    if ( x > m_Size.cx-1 ) or ( y > m_Size.cy-1 ) or ( x < 0 ) or (y+Size < 0):
        return

    if y < 0:
        Size -= ( - y )
        y = 0
    if y+Size > m_Size.cy-1:
        Size -= (y+Size-m_Size.cy )

    pSurface = m_Bits + y * m_Size.cx + x

    while Size -= 1 >= 0:
        *pSurface = Color
        pSurface+=m_Size.cx

def GaussianBlur(self) -> "BOOL":
    AlphaImgPtr = None
    tAlphaImage = None
    tAlphaImgPtr = None
    int i, j, x, y
    redAlphalevel = 0
    greenAlphalevel = 0
    blueAlphalevel = 0

    tAlphaImage = GlobalAlloc( GMEM_FIXED | GMEM_ZEROINIT, m_Size.cx * m_Size.cy * len( COLORREF ) )
    if not tAlphaImage:
        AfxMessageBox( "[ CDIB::GaussianBlur() ] 메모리 할당에 실패 했습니다. [ %ld Bytes]", m_Size.cx * m_Size.cy * len( COLORREF ) )
        return False

    for i in range(0, m_Size.cx*m_Size.cy):
        *(tAlphaImage + i) = *( m_Bits+m_Size.cx * m_Size.cy-1 )

    int Blur[3][3] = [ 1, 2, 1,
    2, 4, 2,
    1, 2, 1 }
    # int   Blur[3][3] = { 1, 1, 1,
    # 1, 2, 1,
    # 1, 1, 1 };

    AlphaImgPtr = m_Bits
    tAlphaImgPtr = tAlphaImage+m_Size.cx+1

    tColor: "COLORREF" = None

    for j in range(1, m_Size.cy-1):
        for i in range(1, m_Size.cx-1):
            if *(AlphaImgPtr+i+j*m_Size.cx):
                redAlphalevel=0
                greenAlphalevel=0
                blueAlphalevel=0

                for y in range(0, 3):
                    for x in range(0, 3):
                        tColor = *(AlphaImgPtr+i+x-1+(j+y-1)*(m_Size.cx) )

                        redAlphalevel += Blur[y][x] * RGB_GETRED( tColor )
                        greenAlphalevel += Blur[y][x] * RGB_GETGREEN( tColor )
                        blueAlphalevel += Blur[y][x] * RGB_GETBLUE( tColor )
                redAlphalevel >>= 4
                greenAlphalevel >>= 4
                blueAlphalevel >>= 4

                if redAlphalevel > 255:
                    redAlphalevel = 255
                if redAlphalevel < 0:
                    redAlphalevel = 0

                if greenAlphalevel > 255:
                    greenAlphalevel = 255
                if greenAlphalevel < 0:
                    greenAlphalevel = 0

                if blueAlphalevel > 255:
                    blueAlphalevel = 255
                if blueAlphalevel < 0:
                    blueAlphalevel = 0


                *(tAlphaImgPtr + (i-1) + (j-1) * (m_Size.cx) ) = RGB( redAlphalevel, greenAlphalevel, blueAlphalevel )

    memcpy( m_Bits, tAlphaImage, m_Size.cx * m_Size.cy * len( COLORREF ) )

    if tAlphaImage:
        GlobalUnlock( tAlphaImage )
        tAlphaImage = None

    return True

def NearestNeighborInterpolation(self) -> "BOOL":
    AlphaImgPtr = None
    tAlphaImage = None
    tAlphaImgPtr = None
    int i, j
    redAlphalevel = 0
    greenAlphalevel = 0
    blueAlphalevel = 0

    tAlphaImage = GlobalAlloc( GMEM_FIXED | GMEM_ZEROINIT, m_Size.cx * m_Size.cy * len( COLORREF ) )
    if not tAlphaImage:
        AfxMessageBox( "[ CDIB::GaussianBlur() ] 메모리 할당에 실패 했습니다. [ %ld Bytes]", m_Size.cx * m_Size.cy * len( COLORREF ) )
        return False

    for i in range(0, m_Size.cx*m_Size.cy):
        *(tAlphaImage + i) = *( m_Bits+m_Size.cx * m_Size.cy-1 )

    AlphaImgPtr = m_Bits
    tAlphaImgPtr = tAlphaImage

    tColor1: "COLORREF" = None
    tColor2: "COLORREF" = None
    tColor3: "COLORREF" = None

    tBackColor = *( m_Bits+m_Size.cx * m_Size.cy-1 )

    for j in range(0, m_Size.cy):
        for i in range(1, m_Size.cx-1):

            if (*( AlphaImgPtr + i - 1 ) != tBackColor ) or (*( AlphaImgPtr + i + 1 ) != tBackColor ):
                redAlphalevel=0
                greenAlphalevel=0
                blueAlphalevel=0

                tColor1 = *( AlphaImgPtr + i - 1 )
                tColor2 = *( AlphaImgPtr + i )
                tColor3 = *( AlphaImgPtr + i + 1 )

                redAlphalevel = RGB_GETRED( tColor1 )
                greenAlphalevel = RGB_GETGREEN( tColor1 )
                blueAlphalevel = RGB_GETBLUE( tColor1 )

                redAlphalevel += RGB_GETRED( tColor2 )
                greenAlphalevel += RGB_GETGREEN( tColor2 )
                blueAlphalevel += RGB_GETBLUE( tColor2 )

                redAlphalevel += RGB_GETRED( tColor3 )
                greenAlphalevel += RGB_GETGREEN( tColor3 )
                blueAlphalevel += RGB_GETBLUE( tColor3 )

                redAlphalevel /= 3
                greenAlphalevel /= 3
                blueAlphalevel /= 3

                if redAlphalevel > 255:
                    redAlphalevel = 255
                if redAlphalevel < 0:
                    redAlphalevel = 0

                if greenAlphalevel > 255:
                    greenAlphalevel = 255
                if greenAlphalevel < 0:
                    greenAlphalevel = 0

                if blueAlphalevel > 255:
                    blueAlphalevel = 255
                if blueAlphalevel < 0:
                    blueAlphalevel = 0

                *(tAlphaImgPtr + i) = RGB( redAlphalevel, greenAlphalevel, blueAlphalevel )
        AlphaImgPtr+=m_Size.cx
        tAlphaImgPtr+=m_Size.cx

    memcpy( m_Bits, tAlphaImage, m_Size.cx * m_Size.cy * len( COLORREF ) )

    if tAlphaImage:
        GlobalUnlock( tAlphaImage )
        tAlphaImage = None

    return True
