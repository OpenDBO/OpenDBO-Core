# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_panel_generic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_panel_generic.cpp` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_panel_generic import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)

START_GUI

def __init__(self, pSelf):
    super().__init__()  # was a C++ initializer list: m_bFill(false), m_pPanel(pSelf)
    m_slotSetAlpha = pSelf.SigSetAlpha().Connect( self, CPanel_Generic.OnSetAlpha )
    m_slotSetColor = pSelf.SigSetColor().Connect( self, CPanel_Generic.OnSetColor )

def OnSetAlpha(self, ucAlpha) -> "VOID":
    pSurface = None

    it: "list.iterator" = None

    for it in range(m_stlSurface.begin(), m_stlSurface.end()):
        pSurface = &(*it)
        pSurface.m_SnapShot.uAlpha = ucAlpha

def OnSetColor(self, ucRed, ucGreen, ucBlue) -> "VOID":
    pSurface = None

    it: "list.iterator" = None

    for it in range(m_stlSurface.begin(), m_stlSurface.end()):
        pSurface = &(*it)
        pSurface.m_SnapShot.uRed = ucRed
        pSurface.m_SnapShot.uGreen = ucGreen
        pSurface.m_SnapShot.uBlue = ucBlue



END_GUI
