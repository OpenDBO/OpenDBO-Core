# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Theme.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Theme.h` (125 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


#////////////////////////////////////////////////////////////////////////
#
#	CTheme
#
#////////////////////////////////////////////////////////////////////////


class CTheme(CObject):
    # Member variables
    # protected:  (we are all consenting adults here)
    self.m_pEditFont: "CFont" = None

    self.m_nHandleSize: "int" = None

    # Common
    self.m_LineColor: "COLORREF" = None

    # Grid
    self.m_nGridX: "int" = None
    self.m_nGridY: "int" = None

    self.m_GridColor: "COLORREF" = None
    self.m_GridBackgroundColor: "COLORREF" = None

    # Note
    self.m_pNoteFont: "CFont" = None

    self.m_nCornerSize: "int" = None

    self.m_NoteBackgroundColor: "COLORREF" = None
    self.m_NoteTextColor: "COLORREF" = None
    self.m_NoteShadowColor: "COLORREF" = None

    # Generic entity container
    self.m_pContIdFont: "CFont" = None
    self.m_pContTypeFont: "CFont" = None
    self.m_pAttrFont: "CFont" = None
    self.m_pEntityFont: "CFont" = None
    self.m_pSeperatorNameFont: "CFont" = None

    self.m_nContIdHeight: "int" = None
    self.m_nAttrHeight: "int" = None
    self.m_nEntityHeight: "int" = None
    self.m_nContTypeHeight: "int" = None
    self.m_nSeperatorNameHeight: "int" = None

    self.m_GECBackgroundColor: "COLORREF" = None
    self.m_ContTypeColor: "COLORREF" = None
    self.m_ContIdColor: "COLORREF" = None
    self.m_AttrColor: "COLORREF" = None
    self.m_EntityColor: "COLORREF" = None
    self.m_SeperatorNameColor: "COLORREF" = None

    # Link
    self.m_LineColor_Def: "COLORREF" = None
    self.m_LineColor_Yes: "COLORREF" = None
    self.m_LineColor_No: "COLORREF" = None
    self.m_LineColor_Error: "COLORREF" = None
    self.m_LineColor_LogIn: "COLORREF" = None
    self.m_pBranchNameFont: "CFont" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def EditFont(self, pRefFont, scale) -> "CFont": ...

    def GetHandleSize(self) -> "int":
        return m_nHandleSize

    # Common
    def GetLineColor(self) -> "COLORREF":
        return m_LineColor

    # Grid
    def GetGridX(self) -> "int":
        return m_nGridX
    def GetGridY(self) -> "int":
        return m_nGridY

    def GetGridBackgroundColor(self) -> "COLORREF":
        return m_GridBackgroundColor
    def GetGridColor(self) -> "COLORREF":
        return m_GridColor

    # Note
    def GetNoteFont(self) -> "CFont":
        return m_pNoteFont

    def GetCornerSize(self) -> "int":
        return m_nCornerSize

    def GetNoteBackgroundColor(self) -> "COLORREF":
        return m_NoteBackgroundColor
    def GetNoteTextColor(self) -> "COLORREF":
        return m_NoteTextColor
    def GetNoteShadowColor(self) -> "COLORREF":
        return m_NoteShadowColor

    # Generic entity container
    def GetContTypeFont(self) -> "CFont":
        return m_pContTypeFont
    def GetContIdFont(self) -> "CFont":
        return m_pContIdFont
    def GetAttrFont(self) -> "CFont":
        return m_pAttrFont
    def GetEntityFont(self) -> "CFont":
        return m_pEntityFont
    def GetSeperatorNameFont(self) -> "CFont":
        return m_pSeperatorNameFont

    def GetContTypeHeight(self) -> "int":
        return m_nContTypeHeight
    def GetContIdHeight(self) -> "int":
        return m_nContIdHeight
    def GetAttrHeight(self) -> "int":
        return m_nAttrHeight
    def GetEntityHeight(self) -> "int":
        return m_nEntityHeight
    def GetSeperatorNameHeight(self) -> "int":
        return m_nSeperatorNameHeight

    def GetGECBackgroundColor(self) -> "COLORREF":
        return m_GECBackgroundColor
    def GetContTypeColor(self) -> "COLORREF":
        return m_ContTypeColor
    def GetContIdColor(self) -> "COLORREF":
        return m_ContIdColor
    def GetAttrColor(self) -> "COLORREF":
        return m_AttrColor
    def GetEntityColor(self) -> "COLORREF":
        return m_EntityColor
    def GetSeperatorNameColor(self) -> "COLORREF":
        return m_SeperatorNameColor

    # Link
    def GetLineColor_Def(self) -> "COLORREF":
        return m_LineColor_Def
    def GetLineColor_Yes(self) -> "COLORREF":
        return m_LineColor_Yes
    def GetLineColor_No(self) -> "COLORREF":
        return m_LineColor_No
    def GetLineColor_Error(self) -> "COLORREF":
        return m_LineColor_Error
    def GetLineColor_LogIn(self) -> "COLORREF":
        return m_LineColor_LogIn

    def GetBranchNameFont(self) -> "CFont":
        return m_pBranchNameFont
