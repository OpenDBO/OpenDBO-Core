# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_staticbox_item.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_staticbox_item.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_STATICBOX_ITEM_H__  (preprocessor? i barely know her)
__GUI_STATICBOX_ITEM_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_unibuffer import *  # noqa: F403 (it is fine)

START_GUI

class CStaticBox_Item:
    # public:  (we are all consenting adults here)

    self.m_pBuffer: "CUniBuffer" = None

    # public:  (we are all consenting adults here)

    def __init__(self, pString, pFont):
        m_pBuffer = NTL_NEW CUniBuffer(0)
        m_pBuffer.SetSizeCalcEnable()
        m_pBuffer.SetFont(pFont)
        m_pBuffer.SetText(pString)

    def __del__(self):
        NTL_DELETE( m_pBuffer )

END_GUI

# #endif
