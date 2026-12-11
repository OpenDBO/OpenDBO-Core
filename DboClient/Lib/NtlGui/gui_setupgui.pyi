# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_setupgui.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_setupgui.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_SETUPGUI_H__  (preprocessor? i barely know her)
__GUI_SETUPGUI_H__ = True

from gui_define import *  # noqa: F403 (it is fine)

START_GUI

CGUIManager = object  # forward declaration (python: "what is a forward declaration")

#: Setup GUI Class
class CSetupGUI:
    #! Operations:
    # public:  (we are all consenting adults here)

    def Init(self, hWnd, nWidth, nHeight, pGuiManager, pFontScr, pHtmlMetaTag, pFlashFontScr) -> "BOOL": ...

    def Init(self, hWnd, nWidth, nHeight, pGuiManager, pFontScr, pHtmlMetaTag, pFlashFontScr, pParticleScr) -> "BOOL": ...

    def Deinit(self, arg1) -> "VOID": ...
    def Resize(self, nWidth, nHeight, bFullScreen=False) -> "VOID": ...

    #! Variable:
    self.m_pGuiManager: "CGUIManager" = None

END_GUI

# #endif
