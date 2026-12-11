# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_particlebox_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_particlebox_generic.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: gui_particlebox_generic.h
# Author		: HaeSung, Cho
# Copyright		: (주)NTL
# Date			: 2008. 9. 18
# Abstract		:
#
# Desc          : DBO 파티클 박스의 Generic 클래스

# #ifndef __GUI_PARTICLE_BOX_GENERIC_H__  (preprocessor? i barely know her)
__GUI_PARTICLE_BOX_GENERIC_H__ = True

from gui_surface import *  # noqa: F403 (it is fine)
from gui_particle_doc import *  # noqa: F403 (it is fine)

START_GUI

CParticleSystem = object  # forward declaration (python: "what is a forward declaration")

class CParticleBox_Generic:
    # public:  (we are all consenting adults here)
    # Construction & Destruction
    def __init__(self, pSelf): ...
    def __del__(self, arg1): ...

    def Play(self, bRepeat) -> None: ...
    def Stop(self) -> None: ...

    def Update(self, fElapsed) -> "VOID": ...

    def SetDoc(self, pDoc) -> None: ...
    def Load(self, pParticleName) -> None: ...
    def Load(self, doc) -> None: ...

    # protected:  (we are all consenting adults here)
    # CallBack:
    def OnSetOptions(self, options) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...

    self.m_SlotSetOption: "CSlot" = None
    self.m_SlotPaint: "CSlot" = None
    self.m_SlotMove: "CSlot" = None

    LISTPS = list
    LISTPSIT = list.iterator
    self.m_listParticle: "LISTPS" = None

    self.m_bPlay: "BOOL" = None
    self.m_bRepeat: "BOOL" = None
    self.m_fPlayTime: "float" = None
    self.m_fLifeTime: "float" = None

    self.m_pDoc: "CParticleDoc" = None

    # public:  (we are all consenting adults here)
    self.m_pParticleBox: "CParticleBox" = None

END_GUI

# #endif//
