# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/Control/AutoFont.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/Control/AutoFont.cpp` (471 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#CAutoFont class implementation
from stdafx import *  # noqa: F403 (it is fine)
from AutoFont import *  # noqa: F403 (it is fine)

def __init__(self):
    lf.lfHeight=-12
    lf.lfWidth=0
    lf.lfEscapement=0
    lf.lfOrientation=0
    lf.lfWeight=FW_NORMAL
    lf.lfItalic=0
    lf.lfUnderline=0
    lf.lfStrikeOut=0
    lf.lfCharSet=DEFAULT_CHARSET  #ANSI_CHARSET;
    lf.lfOutPrecision=OUT_DEFAULT_PRECIS
    lf.lfClipPrecision=CLIP_DEFAULT_PRECIS
    lf.lfQuality=PROOF_QUALITY
    lf.lfPitchAndFamily=VARIABLE_PITCH | FF_ROMAN
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
    strcpy_s( lf.lfFaceName, LF_FACESIZE, "Times New Roman" )
    # #else
    strcpy(lf.lfFaceName, "Times New Roman")
    # #endif

    CreateFontIndirect(lf)

    fontColor=0
    hDC=None

def __init__(self, facename):
    lf.lfHeight=-12
    lf.lfWidth=0
    lf.lfEscapement=0
    lf.lfOrientation=0
    lf.lfWeight=FW_NORMAL
    lf.lfItalic=0
    lf.lfUnderline=0
    lf.lfStrikeOut=0
    lf.lfCharSet=DEFAULT_CHARSET  #ANSI_CHARSET;
    lf.lfOutPrecision=OUT_DEFAULT_PRECIS
    lf.lfClipPrecision=CLIP_DEFAULT_PRECIS
    lf.lfQuality=PROOF_QUALITY
    lf.lfPitchAndFamily=VARIABLE_PITCH | FF_ROMAN
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    strcpy_s( lf.lfFaceName, LF_FACESIZE, "Times New Roman" )
    # #else
    strcpy(lf.lfFaceName, "Times New Roman")
    # #endif

    CreateFontIndirect(lf)

    fontColor=0
    hDC=None

def __init__(self, logfont):
    lf=logfont
    CreateFontIndirect(lf)

    fontColor=0
    hDC=None

def __init__(self, font):
    hFont = font
    Attach(hFont)

    GetLogFont(lf)

    fontColor=0
    hDC=None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetHeight(self, height) -> "LONG":
    l = lf.lfHeight

    DeleteObject()
    lf.lfHeight=height
    CreateFontIndirect(lf)

    return l

def SetHeightA(self, height) -> "LONG":
    l = lf.lfHeight

    DeleteObject()
    if height>0:
        height=0-height
    lf.lfHeight=height
    CreateFontIndirect(lf)

    return l

def SetWidth(self, width) -> "LONG":
    l = lf.lfWidth

    DeleteObject()
    lf.lfWidth=width
    CreateFontIndirect(lf)

    return l

def SetEscapement(self, esc) -> "LONG":
    l = lf.lfEscapement

    DeleteObject()
    lf.lfEscapement=esc
    CreateFontIndirect(lf)

    return l

def SetOrientation(self, or) -> "LONG":
    l = lf.lfOrientation

    DeleteObject()
    lf.lfOrientation=or
    CreateFontIndirect(lf)

    return l

def SetWeight(self, weight) -> "LONG":
    l = lf.lfWeight

    DeleteObject()
    lf.lfWeight=weight
    CreateFontIndirect(lf)

    return l

def SetCharset(self, charset) -> "BYTE":
    b = lf.lfCharSet

    DeleteObject()
    lf.lfCharSet=charset
    CreateFontIndirect(lf)

    return b

def SetOutPrecision(self, op) -> "BYTE":
    b = lf.lfOutPrecision

    DeleteObject()
    lf.lfOutPrecision=op
    CreateFontIndirect(lf)

    return b

def SetClipPrecision(self, cp) -> "BYTE":
    b = lf.lfClipPrecision

    DeleteObject()
    lf.lfClipPrecision=cp
    CreateFontIndirect(lf)

    return b

def SetQuality(self, qual) -> "BYTE":
    b = lf.lfQuality

    DeleteObject()
    lf.lfQuality=qual
    CreateFontIndirect(lf)

    return b

def SetPitchAndFamily(self, paf) -> "BYTE":
    b = lf.lfPitchAndFamily

    DeleteObject()
    lf.lfPitchAndFamily=paf
    CreateFontIndirect(lf)

    return b

def SetFaceName(self, facename) -> "CString":
    str = lf.lfFaceName

    DeleteObject()
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    strcpy_s( lf.lfFaceName, LF_FACESIZE, facename )
    # #else
    strcpy(lf.lfFaceName, facename )
    # #endif
    CreateFontIndirect(lf)

    return str

def SetFaceName(self, facename) -> "LPCTSTR":
    str = lf.lfFaceName

    DeleteObject()
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    strcpy_s( lf.lfFaceName, LF_FACESIZE, facename )
    # #else
    strcpy(lf.lfFaceName, facename )
    # #endif
    CreateFontIndirect(lf)

    return str

def SetBold(self, B) -> "BOOL":
    b: "BOOL" = None

    if B:
        b=SetWeight(FW_BOLD)
    else:
        b=SetWeight(FW_NORMAL)

    if b >= FW_MEDIUM:
        return True
    else:
        return False

def SetItalic(self, i) -> "BOOL":
    b = lf.lfItalic

    DeleteObject()
    lf.lfItalic=i
    CreateFontIndirect(lf)

    return b

def SetUnderline(self, u) -> "BOOL":
    b = lf.lfUnderline

    DeleteObject()
    lf.lfUnderline=u
    CreateFontIndirect(lf)

    return b

def SetStrikeOut(self, s) -> "BOOL":
    b = lf.lfStrikeOut

    DeleteObject()
    lf.lfStrikeOut=s
    CreateFontIndirect(lf)

    return b

def SetLogFont(self, logfont) -> None:
    lf=logfont
    DeleteObject()
    CreateFontIndirect(lf)

def GetHeight(self) -> "LONG":
    return lf.lfHeight

def GetWidth(self) -> "LONG":
    return lf.lfWidth

def GetEscapement(self) -> "LONG":
    return lf.lfEscapement

def GetOrientation(self) -> "LONG":
    return lf.lfEscapement

def GetWeight(self) -> "LONG":
    return lf.lfWeight

def GetCharset(self) -> "BYTE":
    return lf.lfCharSet

def GetOutPrecision(self) -> "BYTE":
    return lf.lfOutPrecision

def GetClipPrecision(self) -> "BYTE":
    return lf.lfClipPrecision

def GetQuality(self) -> "BYTE":
    return lf.lfQuality

def GetPitchAndFamily(self) -> "BYTE":
    return lf.lfPitchAndFamily

def GetFaceName(self) -> "LPCTSTR":
    return lf.lfFaceName

def GetBold(self) -> "BOOL":
    return lf.lfWeight >= FW_MEDIUM ? True : False

def GetItalic(self) -> "BOOL":
    return lf.lfItalic

def GetUnderline(self) -> "BOOL":
    return lf.lfUnderline

def GetStrikeOut(self) -> "BOOL":
    return lf.lfStrikeOut

def ContractFont(self) -> "CString":
    CString str, color

    str.Format("%i,%i,%i,%i,%i,%i,%i,%i,%i,%i,%i,%i,%i,%s", lf.lfHeight, lf.lfWidth, lf.lfEscapement, lf.lfOrientation, lf.lfWeight, lf.lfItalic, lf.lfUnderline, lf.lfStrikeOut, lf.lfCharSet, lf.lfOutPrecision, lf.lfClipPrecision, lf.lfQuality, lf.lfPitchAndFamily, lf.lfFaceName)
    color.Format("%u", fontColor)
    str+=","
    str+=color

    return str

def ExtractFont(self, str) -> None:
    lf.lfHeight=atol(GetToken(str, ","))
    lf.lfWidth=atol(GetToken(str, ","))
    lf.lfEscapement=atol(GetToken(str, ","))
    lf.lfOrientation=atol(GetToken(str, ","))
    lf.lfWeight=atol(GetToken(str, ","))
    lf.lfItalic=atoi(GetToken(str, ","))
    lf.lfUnderline=atoi(GetToken(str, ","))
    lf.lfStrikeOut=atoi(GetToken(str, ","))
    lf.lfCharSet=atoi(GetToken(str, ","))
    lf.lfOutPrecision=atoi(GetToken(str, ","))
    lf.lfClipPrecision=atoi(GetToken(str, ","))
    lf.lfQuality=atoi(GetToken(str, ","))
    lf.lfPitchAndFamily=atoi(GetToken(str, ","))
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
    strcpy_s( lf.lfFaceName, LF_FACESIZE, GetToken(str, ",") )
    # #else
    strcpy(lf.lfFaceName, GetToken(str, ","))
    # #endif


    DeleteObject()
    CreateFontIndirect(lf)

    fontColor=atol(str)

def GetToken(self, str, c) -> "CString":
    pos: "int" = None
    token: "CString" = None

    pos=str.Find(c)
    token=str.Left(pos)
    str=str.Mid(pos+1)

    return token

def GetFontFromDialog(self, f, color, pPrinterDC, pParentWnd) -> None:
    tlf: "LOGFONT" = None
    if f==None:
        tlf=lf
    else:
        f.GetLogFont(tlf)

    CFontDialog dlg(tlf, CF_EFFECTS | CF_SCREENFONTS, pPrinterDC, pParentWnd)
    dlg.m_cf.rgbColors=fontColor

    if dlg.DoModal()==IDOK:
        dlg.GetCurrentFont(lf)
        DeleteObject()
        CreateFontIndirect(lf)
        f=self
        color=dlg.m_cf.rgbColors
        SetFontColor(dlg.m_cf.rgbColors)

def SetFontColor(self, color) -> None:
    fontColor=color
    if hDC!=None:
        .SetTextColor(hDC, color)

def GetFontColor(self) -> "COLORREF":
    return fontColor

def SetDC(self, dc) -> None:
    hDC=dc
