# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncherTW/BitmapSlider.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DBOLauncherTW/BitmapSlider.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


﻿/*****************************************************************************
*
* File : BitmapSlider.h
* Abstract : Owner drawn slider of the option dialog. The channel and the
* thumb are bitmaps
the area around the channel shows the
* parent dialog through CTransparentHelper.
*
*****************************************************************************/


# pragma once: Python only imports a module once, so this is now a feature


from TransparentHelper import *  # noqa: F403 (it is fine)


WM_BITMAPSLIDER_REDRAW = ( 0x1095 )


class CBitmapSlider(CSliderCtrl, CTransparentHelper):
    # protected:  (we are all consenting adults here)
    self.m_bmThumb: "CBitmap" = None
    self.m_bmChannel: "CBitmap" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    # Call after the control is created (DDX / OnInitDialog)
    def InitSlider(self, uiThumbBitmap, uiChannelBitmap) -> None: ...

    # protected:  (we are all consenting adults here)
    def DrawThumb(self, pDC, rcThumb, uiItemState) -> "BOOL": ...
    def DrawChannel(self, pDC, rcClient) -> "BOOL": ...

    def OnCustomDraw(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnRedraw(self, wParam, lParam) -> "afx_msg LRESULT": ...
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
