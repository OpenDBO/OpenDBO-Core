# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_component_generic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_component_generic.h` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_COMPONENT_GENERIC_H__  (preprocessor? i barely know her)
__GUI_COMPONENT_GENERIC_H__ = True

from rectangle import *  # noqa: F403 (it is fine)
from position import *  # noqa: F403 (it is fine)
from inputdevice import *  # noqa: F403 (it is fine)
from key import *  # noqa: F403 (it is fine)
from gui_define import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)
from gui_signals import *  # noqa: F403 (it is fine)

START_GUI

CComponent = object  # forward declaration (python: "what is a forward declaration")
CGUIManager = object  # forward declaration (python: "what is a forward declaration")
CSurfaceManager = object  # forward declaration (python: "what is a forward declaration")

class CComponent_Generic:
    # public:  (we are all consenting adults here)
    def __init__(self, pOwner, pParent, pSurfaceManager): ...
    def __del__(self): ...

    def SetOptions(self, options) -> "VOID": ...
    def FindPreferredSize(self, arg1) -> "VOID": ...
    def PaintChildren(self, arg1) -> "VOID": ...
    def CalcClippingRect(self, arg1) -> "VOID": ...

    self.m_strPage: "str" = None
    self.m_strID: "str" = None
    self.m_strDescription: "str" = None
    self.m_wstrToolTip: "str" = None
    self.m_pOwner: "CComponent" = None
    self.m_pParent: "CComponent" = None

    self.m_rtPosition: "CRectangle" = None

    self.m_pSurfaceMgr: "CSurfaceManager" = None
    self.m_pGuiMgr: "CGUIManager" = None

    self.m_bCaptured: "bool" = None
    self.m_bVisible: "bool" = None
    self.m_bEnabled: "bool" = None
    self.m_bPopup: "bool" = None
    self.m_bRemoveflag: "bool" = None
    self.m_bRenderTop: "bool" = None  # top level rendering 할것인가?

    self.m_nTabID: "int" = None
    self.m_wPriority: "WORD" = None  # 우선순위. 큰 순서대로 화면 앞에 찍히게 된다. `
    # 작은 녀석이 큰녀석 앞으로 갈 수 없음. 기본값 0x7fff ( 32767 ).

    self.m_rtClipping: "CRectangle" = None  # 부모 영역 밖에 있는 영역을 잘라낸 스크린좌표. 나중에 Surface에 RwIm2DVertex를 포함하게 되면, 상대좌표로 바꾸고 RwIm2DVertex를 직접 바꾼다.
    self.m_bClipping: "bool" = None

    self.m_ucAlpha: "BYTE" = None
    self.m_uiColor: "DWORD" = None

    list m_stlChildren
    list m_stlDeleteChildren

    CSignal_v1<const CComponentOptions &> m_SigSetOptions
    self.m_SigPaint: "CSignal_v0" = None
    self.m_SigChildPaint: "CSignal_v0" = None
    CSignal_v3<CComponent*, CInputDevice *, const CKey &> m_SigKeyDown
    CSignal_v3<CComponent*, CInputDevice *, const CKey &> m_SigKeyUp
    CSignal_v3<int, int, int> m_SigMouseMove
    CSignal_v3<int, short, CPos&> m_SigMouseWheel
    CSignal_v1<CComponent*> m_SigMouseEnter
    CSignal_v1<CComponent*> m_SigMouseLeave
    CSignal_v1<const CKey &> m_SigMouseDown
    CSignal_v1<const CKey &> m_SigMouseUp
    CSignal_v2<int, int> m_SigTracking
    CSignal_v2<const CKey &,int& > m_SigDragDropQuery
    CSignal_v4<CComponent *,const CKey &,int,bool&> m_SigDragDropRevote
    self.m_SigDragDropNotProc: "CSignal_v1<int>" = None
    self.m_SigGotFocus: "CSignal_v0" = None
    self.m_SigLostFocus: "CSignal_v0" = None
    CSignal_v2<int, int> m_SigResize
    CSignal_v2<int, int> m_SigMove
    CSignal_v2<int &, int &> m_SigTransformCoords
    CSignal_v1<CComponent*> m_SigBeforeRemove
    CSignal_v1<CComponent*> m_SigChildAdd
    CSignal_v1<CComponent*> m_SigChildRemove
    CSignal_v1<CComponent*> m_SigChildBeforeAdd
    CSignal_v1<CComponent*> m_SigChildBeforeRemove
    CSignal_v1<CPos &> m_SigGetMinimumSize
    CSignal_v1<CPos &> m_SigGetMaxiumSize
    CSignal_v1<CPos &> m_SigGetPreferredSize
    self.m_SigSendMsg: "CSignal_v3<int,int,int>" = None
    CSignal_v1<unsigned char> m_SigSetAlpha
    CSignal_v3<unsigned char, unsigned char, unsigned char> m_SigSetColor

    self.m_SlotSetOptions: "CSlot" = None
    self.m_SlotPaintChildren: "CSlot" = None
    self.m_SlotMouseEnter: "CSlot" = None
    self.m_SlotMouseLeave: "CSlot" = None

    self.m_hTimer: "CTimerHandle" = None

    def SetToolTip(self, wstrToolTip) -> "VOID": ...
    def ShowToolTip(self, arg1) -> "VOID": ...
    def HideToolTip(self, arg1) -> "VOID": ...
    def CheckToolTipHide(self, arg1) -> "VOID": ...

    # private:  (we are all consenting adults here)
    def OnTimer(self, arg1) -> "VOID": ...
    def OnMouseEnter(self, pComponent) -> "VOID": ...
    def OnMouseLeave(self, pComponent) -> "VOID": ...

END_GUI

# #endif
