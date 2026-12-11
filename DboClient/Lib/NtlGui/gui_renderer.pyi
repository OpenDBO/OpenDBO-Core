# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_renderer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_renderer.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_RENDERER_H__  (preprocessor? i barely know her)
__GUI_RENDERER_H__ = True

from gui_define import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI


GUI_UV_START = 0.01
GUI_UV_END = 0.99

CTexture = object  # forward declaration (python: "what is a forward declaration")

class CGuiRenderer:
    # private:  (we are all consenting adults here)

    # 버퍼에 타입을 둔다.
    @dataclass  # was a struct
    class _tagRenderBuffer:
        self.SnapShot: "PlaneSnapShot" = None
        self.pTexture: "CTexture" = None
        self.fZRot: "FLOAT" = None
        self.pClipping: "CRectangle" = None

    self.m_nBufferNum: "int" = None
    self.m_nTopBufferNum: "int" = None
    self.m_nRenderNum: "int" = None
    self.m_nRenderTopNum: "int" = None

    self.m_pRenderBuffer: "SRenderBuffer" = None
    self.m_pRenderTopBuffer: "SRenderBuffer" = None

    def BufferGrow(self, arg1) -> "VOID": ...
    def BufferTopGrow(self, arg1) -> "VOID": ...

    def RenderBuffer(self, pSnapShot, pTexture, fZRot) -> "VOID": ...

    #VOID ApplyClippingRect( const PlaneSnapShot* pSnapShot, const CRectangle* pClippingRect );

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def ResetRender(self, arg1) -> "VOID": ...
    def RenderQueue(self, pSnapShot, pTexture, bRenderTop=False, fZRot=0.0, pClippingRect=None) -> "VOID": ...
    def RenderBuffer(self, pSnapShot, pTexture, pClippingRect=None) -> "VOID": ...
    def Render(self, arg1) -> "VOID": ...

    # protected:  (we are all consenting adults here)

    self.m_2dVertices = [None] * 4  # was RwIm2DVertex[4]


END_GUI

g_GuiRenderer: "gui.CGuiRenderer" = None

# #endif
