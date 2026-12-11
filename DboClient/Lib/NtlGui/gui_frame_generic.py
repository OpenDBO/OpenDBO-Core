# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_frame_generic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_frame_generic.cpp` (55 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_frame_generic import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)

START_GUI

def __init__(self, pSelf):
    super().__init__()  # was a C++ initializer list: m_bFill(false), m_pFrame(pSelf)
    m_SlotSetOptions = m_pFrame.SigSetOptions().Connect( self, CFrame_Generic.OnSetOptions)

def AddSurface(self, surface) -> "VOID":
    rtSnap = surface.m_SnapShot.rtRect
    rtScreen = m_pFrame.GetScreenRect()

    surface.m_SnapShot.rtRect.left = rtScreen.left + rtSnap.left
    surface.m_SnapShot.rtRect.top = rtScreen.top + rtSnap.top
    surface.m_SnapShot.rtRect.right = surface.m_SnapShot.rtRect.left + rtSnap.GetWidth()
    surface.m_SnapShot.rtRect.bottom = surface.m_SnapShot.rtRect.top + rtSnap.GetHeight()

    m_stlSurface.push_back(surface)

def OnSetOptions(self, options) -> "VOID":
    if options.Exists("mode"):
        pass  # TODO(snake): port the rest of this
        # std::string v = options.GetValue("mode");
        #
        # if (v == "center") mode = center;
        # else if (v == "stretch") mode = stretch;
        # else if (v == "tile") mode = tile;
        # else
        # assert(0 && "unknown frame mode");

    if options.Exists( "surface_file" ):
        file = options.GetValue( "surface_file" )
        pSurfaceManager = m_pFrame.GetSurfaceManager()
        if pSurfaceManager:
            nCount = options.Count( "surface" )
            for i in range(0, nCount):
                AddSurface(pSurfaceManager.GetSurface(file,options.GetValue("surface",i)))


END_GUI
