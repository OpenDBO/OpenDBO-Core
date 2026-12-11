# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_progressbar_generic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_progressbar_generic.cpp` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_progressbar_generic import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)

START_GUI

def __init__(self, pSelf, nMin, nMax, nPos):
    super().__init__()  # was a C++ initializer list: 
        pass  # TODO(snake): port the rest of this
    m_pProgressBar(pSelf),
m_nMin(nMin),
m_nMax(nMax),
m_nPos(nPos),
m_bVertical(False),
m_bReverseOrder(False)
    m_SlotSetOption = m_pProgressBar.SigSetOptions().Connect( self, CProgressBar_Generic.OnSetOptions)

#///////////////////////////////////////////////////////////////////////////
# Callbacks:

def OnSetOptions(self, options) -> "VOID":
    if options.Exists("min"):
        m_nMin = options.GetValueAsInt("min")

    if options.Exists("max"):
        m_nMax = options.GetValueAsInt("max")

    if options.Exists("value"):
        m_nPos = options.GetValueAsInt("value")

    if options.Exists("vertical"):
        m_bVertical = options.GetValueAsBool("vertical")

    if options.Exists("reverse_order"):
        m_bReverseOrder = options.GetValueAsBool("reverse_order")

END_GUI
