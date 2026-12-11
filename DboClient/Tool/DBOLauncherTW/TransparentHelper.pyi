# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/TransparentHelper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/TransparentHelper.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : TransparentHelper.h
* Abstract : Lets a child control draw the part of its parent's
* background that lies behind it, so it can look transparent
* on top of a bitmap dialog.
*
* The parent is tagged with a window property. When a control
* needs its background it sends WM_TRANSPARENT_BK to the
* parent; a parent that does not answer it (returns 0) gets a
* WM_ERASEBKGND with the control's DC instead.
*
*****************************************************************************/


# pragma once: Python only imports a module once, so this is now a feature


WM_TRANSPARENT_BK = ( WM_USER + 0x3FD ) // 0x7FD
TRANSPARENT_CTRL_TAG = _T( "###tranparentctrl_tag###" )


class CTransparentHelper:
    # protected:  (we are all consenting adults here)
    self.m_hParentWnd: "HWND" = None

    # public:  (we are all consenting adults here)
    def __init__(self, NULL):
        return
    def __del__(self):
        return

    # public:  (we are all consenting adults here)
    def OnTransparentBk(self, hDC, hWnd, lParam) -> "LRESULT":
        return 0

    # Remembers the parent of hCtrlWnd and tags it as a transparent control host
    def AttachParent(self, hCtrlWnd) -> None: ...

    # Asks the parent to paint its background into hDC
    def DrawParentBackground(self, hCtrlWnd, hDC) -> None: ...

    def GetParentWnd(self) -> "HWND":
        return m_hParentWnd
