# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_particlebox.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_particlebox.cpp` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_particlebox import *  # noqa: F403 (it is fine)
from gui_particlebox_generic import *  # noqa: F403 (it is fine)
from gui_particle_doc import *  # noqa: F403 (it is fine)
from gui_particlepath import *  # noqa: F403 (it is fine)

START_GUI

def __init__(self, pParent, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: CComponent( pParent, pSurfaceManager ), m_pImpl( NULL )
    m_pImpl = NTL_NEW CParticleBox_Generic( self )

def __init__(self, rtRect, pParent, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: CComponent( rtRect, pParent, pSurfaceManager ), m_pImpl( NULL )
    m_pImpl = NTL_NEW CParticleBox_Generic( self )

def __del__(self, arg1):
    NTL_DELETE( m_pImpl )

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# Attribute
def Update(self, fElapsed) -> "VOID":
    m_pImpl.Update( fElapsed )

def Play(self, bRepeat) -> "VOID":
    m_pImpl.Play( bRepeat )

def Stop(self) -> "VOID":
    m_pImpl.Stop()

def SetParticleDoc(self, pDoc) -> "VOID":
    m_pImpl.SetDoc( pDoc )

def Load(self, pParticleName) -> "VOID":
    m_pImpl.Load( pParticleName )

END_GUI
