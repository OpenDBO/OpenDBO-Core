# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/Theme.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TableEditor/Theme.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# Shared dark palette for every custom-drawn/owner-drawn panel in this
# tool (MainFrm's action bar, FileView's tab strip, ClassView's tree +
# search bar, PropertiesWnd). One place to keep the look consistent --
# this MFC toolset has no built-in dark CMFCVisualManager to lean on
# (only up through Office2007), so panels that need to look modern own
# their own painting instead.
class Theme:  # namespace (namespaces are just classes if you squint)
    # Backgrounds, darkest to lightest.
    Bg0 = RGB(24, 24, 27)  # window/frame background
    Bg1 = RGB(30, 30, 33)  # panel background (tree, grid host)
    Bg2 = RGB(38, 38, 42)  # raised surface (action bar, tab strip, search bar)
    Bg3 = RGB(54, 54, 60)  # idle button/chip sitting on a Bg2 surface
    Bg4 = RGB(68, 68, 75)  # hovered button/chip

    Border = RGB(58, 58, 64)

    Text = RGB(225, 225, 228)
    TextMuted = RGB(150, 150, 158)
    TextDisabled = RGB(100, 100, 108)

    # Windows 11's own accent blue -- already used for tree row selection,
    # reused everywhere else so the accent reads as one deliberate choice.
    Accent = RGB(0, 120, 215)
    AccentHover = RGB(24, 138, 226)
    AccentText = RGB(255, 255, 255)
