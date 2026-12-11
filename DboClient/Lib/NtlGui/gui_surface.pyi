# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_surface.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_surface.h` (91 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_SURFACE_H__  (preprocessor? i barely know her)
__GUI_SURFACE_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from rectangle import *  # noqa: F403 (it is fine)
from position import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class PlaneSnapShot:
    self.rtRect: "CRectangle" = None  # Plane 좌표
    self.uRed: "char" = None
    self.uGreen: "char" = None
    self.uBlue: "char" = None
    self.uAlpha: "char" = None
    self.UVs = [None] * 4  # was float[4]
    self.uBlend: "int" = None  # Blending Type = 0 ; glass, 1 ; light

@dataclass  # was a struct
class TriSnapShot:
    self.ptPos = [None] * 3  # was CPos[3]
    self.uRed: "char" = None
    self.uGreen: "char" = None
    self.uBlue: "char" = None
    self.uAlpha: "char" = None
    self.UVs = [None] * 6  # was float[6]
    self.uBlend: "int" = None  # Blending Type = 0 ; glass, 1 ; light

START_GUI

CTexture = object  # forward declaration (python: "what is a forward declaration")

SURFACE_MAX_SIZE = 512

class CSurface:  # : public
    # public:  (we are all consenting adults here)

    def __init__(self):
        m_Original.rtRect.left = 0
        m_Original.rtRect.top = 0
        m_Original.rtRect.right = 0
        m_Original.rtRect.bottom = 0
        m_Original.uRed = 255
        m_Original.uGreen = 255
        m_Original.uBlue = 255
        m_Original.uAlpha = 255
        m_Original.UVs[0] = 0.0
        m_Original.UVs[1] = 0.0
        m_Original.UVs[2] = 1.0
        m_Original.UVs[3] = 1.0
        m_Original.uBlend = 0

        m_SnapShot.rtRect.left = 0
        m_SnapShot.rtRect.top = 0
        m_SnapShot.rtRect.right = 0
        m_SnapShot.rtRect.bottom = 0
        m_SnapShot.uRed = 255
        m_SnapShot.uGreen = 255
        m_SnapShot.uBlue = 255
        m_SnapShot.uAlpha = 255
        m_SnapShot.UVs[0] = 0.0
        m_SnapShot.UVs[1] = 0.0
        m_SnapShot.UVs[2] = 1.0
        m_SnapShot.UVs[3] = 1.0
        m_SnapShot.uBlend = 0

        m_pTexture = None

        m_fAngle = 0

    self.m_Original: "PlaneSnapShot" = None
    self.m_SnapShot: "PlaneSnapShot" = None
    self.m_pTexture: "CTexture" = None
    self.m_fAngle: "float" = None

INIT_PLANESNAPSHOT = lambda  snap : None
snap.rtRect.left = 0
snap.rtRect.top = 0
snap.rtRect.right = 0
snap.rtRect.bottom = 0
\
snap.uRed = 255
snap.uGreen = 255
snap.uBlue = 255
snap.uAlpha = 255
\
snap.UVs[0] = 0.0
snap.UVs[1] = 0.0
snap.UVs[2] = 1.0
snap.UVs[3] = 1.0
\
snap.uBlend = 0

END_GUI


# #endif
