# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Theme.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/Theme.cpp` (124 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)
from Theme import *  # noqa: F403 (it is fine)


# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


#////////////////////////////////////////////////////////////////////////
#
#	CTheme
#
#////////////////////////////////////////////////////////////////////////


def __init__(self):
    m_pEditFont = None

    m_nHandleSize = 4

    # Common
    m_LineColor = RGB(0, 0, 0)

    # Grid
    m_nGridX = 10
    m_nGridY = 10

    m_GridColor = RGB(100, 100, 100)
    m_GridBackgroundColor = RGB(224, 224, 224)

    # Note
    m_pNoteFont = CFont()
    VERIFY(m_pNoteFont.CreateFont(14, 0, 0, 0, FW_NORMAL, False, False, False, ANSI_CHARSET, OUT_DEFAULT_PRECIS, CLIP_DEFAULT_PRECIS, DEFAULT_QUALITY, DEFAULT_PITCH, _T("Arial")))

    m_nCornerSize = 20

    m_NoteBackgroundColor = RGB(200, 255, 255)
    m_NoteTextColor = RGB(0, 0, 0)
    m_NoteShadowColor = RGB(200, 200, 200)

    # Generic entity container
    m_pContTypeFont = CFont()
    VERIFY(m_pContTypeFont.CreateFont(16, 0, 0, 0, FW_BOLD, False, False, False, ANSI_CHARSET, OUT_DEFAULT_PRECIS, CLIP_DEFAULT_PRECIS, DEFAULT_QUALITY, DEFAULT_PITCH, _T("Arial")))

    m_pContIdFont = CFont()
    VERIFY(m_pContIdFont.CreateFont(16, 0, 0, 0, FW_NORMAL, False, False, False, ANSI_CHARSET, OUT_DEFAULT_PRECIS, CLIP_DEFAULT_PRECIS, DEFAULT_QUALITY, DEFAULT_PITCH, _T("Arial")))

    m_pAttrFont = CFont()
    VERIFY(m_pAttrFont.CreateFont(16, 0, 0, 0, FW_NORMAL, False, False, False, ANSI_CHARSET, OUT_DEFAULT_PRECIS, CLIP_DEFAULT_PRECIS, DEFAULT_QUALITY, DEFAULT_PITCH, _T("Arial")))

    m_pEntityFont = CFont()
    VERIFY(m_pEntityFont.CreateFont(16, 0, 0, 0, FW_NORMAL, False, False, False, ANSI_CHARSET, OUT_DEFAULT_PRECIS, CLIP_DEFAULT_PRECIS, DEFAULT_QUALITY, DEFAULT_PITCH, _T("Arial")))

    m_pSeperatorNameFont = CFont()
    VERIFY(m_pSeperatorNameFont.CreateFont(14, 0, 0, 0, FW_BOLD, False, False, False, ANSI_CHARSET, OUT_DEFAULT_PRECIS, CLIP_DEFAULT_PRECIS, DEFAULT_QUALITY, DEFAULT_PITCH, _T("Arial")))

    m_nContTypeHeight = 20
    m_nContIdHeight = 20
    m_nAttrHeight = 20
    m_nEntityHeight = 20
    m_nSeperatorNameHeight = 16

    m_GECBackgroundColor = RGB(200, 255, 200)
    m_ContTypeColor = RGB(0, 0, 0)
    m_ContIdColor = RGB(0, 0, 0)
    m_AttrColor = RGB(100, 0, 0)
    m_EntityColor = RGB(0, 0, 100)
    m_SeperatorNameColor = RGB(128, 128, 128)

    # Link
    m_LineColor_Def = RGB(0, 0, 0)
    m_LineColor_Yes = RGB(0, 0, 0)
    m_LineColor_No = RGB(0, 0, 0)
    m_LineColor_Error = RGB(255, 0, 0)
    m_LineColor_LogIn = RGB(0, 0, 255)

    m_pBranchNameFont = CFont()
    VERIFY(m_pBranchNameFont.CreateFont(16, 0, 0, 0, FW_NORMAL, False, False, False, ANSI_CHARSET, OUT_DEFAULT_PRECIS, CLIP_DEFAULT_PRECIS, DEFAULT_QUALITY, DEFAULT_PITCH, _T("Arial")))

def __del__(self):
    del m_pBranchNameFont

    del m_pSeperatorNameFont
    del m_pEntityFont
    del m_pAttrFont
    del m_pContIdFont
    del m_pContTypeFont

    del m_pNoteFont

def EditFont(self, pRefFont, scale) -> "CFont":
    logFont: "LOGFONT" = None
    pRefFont.GetLogFont( logFont )

    logFont.lfHeight = long(logFont.lfHeight * scale)

    del m_pEditFont
    m_pEditFont = CFont
    m_pEditFont.CreateFontIndirect( logFont )
    return m_pEditFont
