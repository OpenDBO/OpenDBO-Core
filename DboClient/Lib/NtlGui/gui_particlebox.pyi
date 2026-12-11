# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_particlebox.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_particlebox.h` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: gui_particlebox.h
# Author		: HaeSung, Cho
# Copyright		: (주)NTL
# Date			: 2008. 9. 18
# Abstract		:
#
# Desc          : DBO 파티클의 컴포넌트
# #ifndef __GUI_PARTICLE_Box_H__  (preprocessor? i barely know her)
__GUI_PARTICLE_Box_H__ = True

from gui_component import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI

CParticleBox_Generic = object  # forward declaration (python: "what is a forward declaration")
CParticleDoc = object  # forward declaration (python: "what is a forward declaration")

#: ParticleBox component
class CParticleBox(CComponent):
    # public:  (we are all consenting adults here)
    #: ParticleBox Constructor
    def __init__(self, pParent, pSurfaceManager): ...
    def __init__(self, rtRect, pParent, pSurfaceManager): ...

    #: ParticleBox Destructor
    def __del__(self, arg1): ...

    def Play(self, bRepeat) -> "VOID": ...
    def Stop(self) -> "VOID": ...

    #! Update;
    def Update(self, fElapsed) -> "VOID": ...

    def SetParticleDoc(self, pDoc) -> "VOID": ...
    def Load(self, pParticleName) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    #! Variables
    self.m_pImpl: "CParticleBox_Generic" = None

    # private:  (we are all consenting adults here)
    #! Etc
    def __init__(self, NULL, arg2):  # disallow copy construction.
        return

    # friend class CParticleBox_Generic  (python has no friends)

END_GUI

# #endif//__GUI_PARTICLE_Box_H__
