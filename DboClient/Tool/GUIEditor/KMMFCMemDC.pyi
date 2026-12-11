# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/KMMFCMemDC.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/KMMFCMemDC.h` (240 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# MemoryDC Class
# ==============
# - MFC/GDI 기반의 Memory DC 다루기 클래스
#
# - 비어있는 / Bitmap in Resource / 외부 Bitmap 파일
# HBITMAP 형태 지원
#
# - 특정 함수 때문에 msimg32.lib 를 별도로 포함시켜줘야 함.
# --> #pragma 이용해서 자동으로 로딩하도록 수정.
#
# - 특정 함수 때문에 Win9x 에서는 문제 생길 수 있음.
# 테스트는 Win2k 에서만 해봤음.
#
# - MFC의 특성상 MFCMemDC.cpp 파일의 include를 조정할 필요가 있을 것임.
#
#
# Update
#
# 2003.07.15 / klayman@gs
# - 최초작업
#
# 2004.08.17 / klayman@gs
# - 기능보완 --> 이제부턴 함수마다 설명 똑바로 붙일 것!
#
# 2005.06.02 / thkim@mcres.co.kr
# - 클래스 이름 수정. (너무 길어서리...)
# - 선택영역 관련함수 추가.
#
# 2005.06.10 / thkim@mcres.co.kr
# - Thumbnail 지원함수 추가. / HBITMAP이나 MemDC 버전도 필요할 듯.
#
#
# To Do
# - 복사생성자, 각종 연산자 처리
# - 에러처리
#

# MFCMemDC.h: interface for the CKMMemDC class.
#
#////////////////////////////////////////////////////////////////////

# #if !defined(AFX_MFCMEMDC_H__9618ED30_73ED_4971_A1C0_66666A54F315__INCLUDED_)  (preprocessor? i barely know her)
AFX_MFCMEMDC_H__9618ED30_73ED_4971_A1C0_66666A54F315__INCLUDED_ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000


import afxwin  # surely this is on PyPI


# #pragma comment(lib, "msimg32.lib")



class CKMMemDC:
    # protected:  (we are all consenting adults here)

    self.m_pMDC: "CDC" = None

    self.m_nWidth: "int" = None
    self.m_nHeight: "int" = None

    # public:  (we are all consenting adults here)
    self.m_crColorkey: "COLORREF" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...

    def __init__(self, pSrcWnd, width, height, clr=0x00ffffff): ...
    def __init__(self, pSrcWnd, nIDBitmap, pBMInfo=None): ...
    def __init__(self, pSrcWnd, szFileName, pBMInfo=None): ...
    def __init__(self, pSrcWnd, hBitmap, pBMInfo=None): ...

    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def InitMember(self) -> None: ...
    def Delete(self) -> None: ...

    # Create Memory DC - Empty/Solid
    def Create(self, pSrcWnd, width, height, clr=0x00ffffff) -> "int": ...

    # Create Memory DC - From Resource ID
    def CreateFromID(self, pSrcWnd, nIDBitmap, pBMInfo=None) -> "int": ...

    # Create Memory DC - From File Name
    def CreateFromFile(self, pSrcWnd, szFileName, pBMInfo=None) -> "int": ...

    # Create Memory DC - From HBITMAP
    def CreateFromHBM(self, pSrcWnd, hBitmap, pBMInfo=None) -> "int": ...

    # public:  (we are all consenting adults here)  #// 화면 찍기 함수

    # 1:1 찍기
    def BltTo(self, pDestDC, dx, dy, dwROP=SRCCOPY) -> "int": ...

    def BltTo(self, sx, sy, pDestDC, dx, dy, dwROP=SRCCOPY) -> "int": ...

    def BltTo(self, sx, sy, sw, sh, pDestDC, dx, dy, dwROP=SRCCOPY) -> "int": ...

    # 늘려서/줄여서 찍기
    def StretchBltTo(self, pDestDC, dx, dy, dw, dh, dwROP=SRCCOPY) -> "int": ...

    def StretchBltTo(self, sx, sy, pDestDC, dx, dy, dw, dh, dwROP=SRCCOPY) -> "int": ...

    def StretchBltTo(self, sx, sy, sw, sh, pDestDC, dx, dy, dw, dh, dwROP=SRCCOPY) -> "int": ...


    # 투명값 적용 / 설정된 Colokey : 추가 library 필요함 ( msimg32.lib )
    def TransBltTo(self, pDestDC, dx, dy) -> "int": ...

    def TransBltTo(self, sx, sy, pDestDC, dx, dy) -> "int": ...

    def TransBltTo(self, sx, sy, sw, sh, pDestDC, dx, dy, dw, dh) -> "int": ...

    # 투명값 적용 / Colokey 지정 : 추가 library 필요함 ( msimg32.lib )
    def TransBltTo(self, pDestDC, dx, dy, clrKey) -> "int": ...

    def TransBltTo(self, sx, sy, pDestDC, dx, dy, clrKey) -> "int": ...

    def TransBltTo(self, sx, sy, sw, sh, pDestDC, dx, dy, dw, dh, clrKey) -> "int": ...


    # 반투명 적용
    def AlphaBltTo(self, pDestDC, dx, dy, alpha=128) -> "int": ...

    def AlphaBltTo(self, sx, sy, pDestDC, dx, dy, alpha=128) -> "int": ...

    def AlphaBltTo(self, sx, sy, sw, sh, pDestDC, dx, dy, dw, dh, alpha=128) -> "int": ...


    # 단순 색채우기
    def FillColor(self, clr=0x00ffffff) -> "int": ...
    def FillColor(self, clr, rc) -> "int": ...
    def FillColor(self, clr, x, y, w, h) -> "int": ...


    # 격자 그리기.
    def DrawGrid(self, gridX, gridY, clr, penWidth=1) -> "int": ...


    # public:  (we are all consenting adults here)  #//

    # Colorkey 설정.
    def SetColorkey(self, r, g, b) -> None: ...
    def SetColorkey(self, colorkey) -> None: ...
    def SetColorkey(self, pixelX, pixelY) -> None: ...

    # Colorkey와 비교.
    def IsColorkey(self, r, g, b) -> "BOOL": ...
    def IsColorkey(self, color) -> "BOOL": ...

    # Colorkey와 비교하여 최적화.
    def SelectFix_Optimize(self, rcSelect) -> "BOOL": ...

    # MemDC의 폭/높이와 비교하여 수정.
    def SelectFix_Bound(self, rcSelect) -> "BOOL": ...

    # Grid간격으로 수정.
    def SelectFix_Grid(self, gridX, gridY, rcSelect) -> "BOOL": ...

    # RECT 영역안에 위치하고 있는가? / Clipping 검사(?)
    def IsInRect(self, pt, pRect) -> "BOOL": ...


    # public:  (we are all consenting adults here)  #//

    def GetThumbNail(self, pSrcWnd, pBMOut, sX, sY, sW, sH, thW, thH) -> "BOOL": ...

    def GetThumbNail(self, pSrcWnd, pBMOut, thW, thH) -> "BOOL": ...


    # public:  (we are all consenting adults here)
    # 단순 값 돌려주기 함수들 모음
    def GetWidth(self) -> "int":
        return m_nWidth
    def GetHeight(self) -> "int":
        return m_nHeight

    def GetMDC(self) -> "CDC":
        return m_pMDC
    def GetHDC(self) -> "HDC":
        return m_pMDC.m_hDC

    def __operator__43_44_43_2a__(self):
        return m_pMDC
    def HDC(self) -> "operator":
        return m_pMDC.m_hDC

    #
    def IsEmpty(self) -> "int":
        return ( (m_pMDC==None)?1:0 )

# end of class CKMMemDC

# #endif // !defined(AFX_MFCMEMDC_H__9618ED30_73ED_4971_A1C0_66666A54F315__INCLUDED_)
