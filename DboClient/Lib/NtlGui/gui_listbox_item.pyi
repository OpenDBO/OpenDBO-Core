# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_listbox_item.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_listbox_item.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_LISTBOX_ITEM_H__  (preprocessor? i barely know her)
__GUI_LISTBOX_ITEM_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_unibuffer import *  # noqa: F403 (it is fine)

START_GUI

class CListBox_Item:
    # public:  (we are all consenting adults here)
    def __init__(self, false):
        pass

    def __init__(self, pString, pFont, dwData=0, bSelected=False):
        m_pBuf = NTL_NEW CUniBuffer( 0 )
        m_pBuf.SetSizeCalcEnable()
        m_pBuf.SetFont( pFont )
        m_pBuf.SetText( pString )
        m_dwData = dwData
        m_bSelected = bSelected

    def __del__(self):
        NTL_DELETE(m_pBuf)

    def __operator__3c__(self, item) -> "bool":
        str str1, str2
        str1 = m_pBuf.GetBuffer()
        str2 = item.m_pBuf.GetBuffer()

        return str1 < str2

    self.operator = = ( const CListBox_Item item ) const
        str str1, str2
        str1 = m_pBuf.GetBuffer()
        str2 = item.m_pBuf.GetBuffer()

        return str1 == str2

    self.m_pBuf: "CUniBuffer" = None
    self.m_dwData: "DWORD" = None
    self.m_bSelected: "bool" = None

END_GUI

# #endif
