# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_outputbox_item.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_outputbox_item.h` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_OUTPUT_ITEM_H__  (preprocessor? i barely know her)
__GUI_OUTPUT_ITEM_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_unibuffer import *  # noqa: F403 (it is fine)

START_GUI

class COutputBox_Item:
    # public:  (we are all consenting adults here)

    self.m_pBuffer: "CUniBuffer" = None
    self.m_textcolor: "COLORREF" = None
    self.m_effectcolor: "COLORREF" = None
    self.m_nEffectMode: "INT" = None
    self.m_nEffectValue: "INT" = None

    # public:  (we are all consenting adults here)

    def __init__(self, pFont):
        m_pBuffer = NTL_NEW CUniBuffer(1024)
        m_pBuffer.SetFont( pFont )
        m_textcolor = 0
        m_effectcolor = 0
        m_nEffectMode = 0
        m_nEffectValue = 0

    def __init__(self, pString, textcolor, effectcolor, nEffectMode, nEffectValue, pFont, bSizeCalc=False):
        m_pBuffer = NTL_NEW CUniBuffer(0)
        if bSizeCalc:
            m_pBuffer.SetSizeCalcEnable()
        m_pBuffer.SetFont(pFont)
        m_pBuffer.SetText(pString)
        m_textcolor = textcolor
        m_effectcolor = effectcolor
        m_nEffectMode = nEffectMode
        m_nEffectValue = nEffectValue

    def __init__(self, item):
        m_pBuffer = NTL_NEW CUniBuffer( (*item.m_pBuffer) )
        m_textcolor = item.m_textcolor
        m_effectcolor = item.m_effectcolor
        m_nEffectMode = item.m_nEffectMode
        m_nEffectValue = item.m_nEffectValue

    def __init__(self, pString, pSize, pCPtoXSize, textcolor, effectcolor, nEffectMode, nEffectValue, pFont):
        m_pBuffer = NTL_NEW CUniBuffer(0)
        m_pBuffer.SetFont(pFont)
        m_pBuffer.SetText(pString)
        m_pBuffer.SetSizeCopy( pSize, pCPtoXSize, lstrlen( pString ) )
        m_textcolor = textcolor
        m_effectcolor = effectcolor
        m_nEffectMode = nEffectMode
        m_nEffectValue = nEffectValue

    def SetOutputBox_Item(self, pString, pSize, pCPtoXSize, textcolor, effectcolor, nEffectMode, nEffectValue, pFont) -> "VOID":
        m_pBuffer.SetFont(pFont)
        m_pBuffer.SetText(pString)
        m_pBuffer.SetSizeCopy( pSize, pCPtoXSize, lstrlen( pString ) )
        m_textcolor = textcolor
        m_effectcolor = effectcolor
        m_nEffectMode = nEffectMode
        m_nEffectValue = nEffectValue

    def Clear(self) -> "VOID":
        m_pBuffer.Clear()
        m_textcolor = 0
        m_effectcolor = 0
        m_nEffectMode = 0
        m_nEffectValue = 0

    def __del__(self):
        NTL_DELETE( m_pBuffer )

END_GUI

# #endif
