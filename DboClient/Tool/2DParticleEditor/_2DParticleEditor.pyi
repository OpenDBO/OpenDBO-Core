# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/_2DParticleEditor.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/2DParticleEditor/2DParticleEditor.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# 2DParticleEditor.h : main header file for the 2DParticleEditor application
#
# pragma once: Python only imports a module once, so this is now a feature

# #ifndef __AFXWIN_H__  (preprocessor? i barely know her)
# #error "include 'stdafx.h' before including this file for PCH"
# #endif

from resource.h_______.._main_symbols import *  # noqa: F403 (it is fine)

from 2DParticleApp.h_.._2D_Particle_Application import *  # noqa: F403 (it is fine)
from gui_particle_doc import *  # noqa: F403 (it is fine)


# CMy2DParticleEditorApp:
# See 2DParticleEditor.cpp for the implementation of this class
#

class CMy2DParticleEditorApp(CWinAppEx):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    self.m_ParticleApp: "C2DParticleApplication" = None

    # Overrides
    # public:  (we are all consenting adults here)
    def InitInstance(self) -> "BOOL": ...
    def ExitInstance(self) -> "int": ...

    def OnIdle(self, lCount) -> "BOOL": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    # Implementation
    def OnAppAbout(self) -> "afx_msg void": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnAttrNew(self) -> "afx_msg void": ...
    def OnAttrOpen(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    def OnAttrSave(self) -> "afx_msg void": ...

theApp: "CMy2DParticleEditorApp" = None
