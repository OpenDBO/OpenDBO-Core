# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_button.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_button.h` (205 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#//////////////////////////////////////////////////////////////////////////////
# Name: class gui:CButton
# Desc: Button
#
# 2006.07.6 Fixed Peessi@hitel.net
#				1. Render routine changes, code cleanup.
#
# To Be Desired:
#//////////////////////////////////////////////////////////////////////////////

# #ifndef __GUI_BUTTON_H__  (preprocessor? i barely know her)
__GUI_BUTTON_H__ = True

from gui_component import *  # noqa: F403 (it is fine)
from gui_surface import *  # noqa: F403 (it is fine)

START_GUI

CStaticBox = object  # forward declaration (python: "what is a forward declaration")
CButton_Generic = object  # forward declaration (python: "what is a forward declaration")

#: Button component
class CButton(CComponent):
    #! Construction:
    # public:  (we are all consenting adults here)

    #: Button Constructor
    def __init__(self, pParent, pSurfaceManager, bToggleMode=False): ...
    def __init__(self, rtRect, pParent, pSurfaceManager, bToggleMode=False): ...
    def __init__(self, ptRect, text, pParent, pSurfaceManager, bToggleMode=False): ...
    def __init__(self, ptRect, text, pParent, pSurfaceManager, bToggleMode=False): ...

    #: Button Constructor
    def __init__(self, ptRect, text, Up, Down, Disable, Focus, colorUpText, colorDownText, colorFocusText, colorDisableText, nCoordTextDownX, nCoordTextDownY, pParent, pSurfaceManager, bToggleMode=False): ...

    def __init__(self, ptRect, text, Up, Down, Disable, Focus, colorUpText, colorDownText, colorFocusText, colorDisableText, nCoordTextDownX, nCoordTextDownY, pParent, pSurfaceManager, bToggleMode=False): ...

    #: Button Destructor
    def __del__(self, arg1): ...

    #! Attributes:
    # public:  (we are all consenting adults here)

    #: Returns true if the button is a toggle button.
    def IsToggleButton(self, arg1) -> "bool": ...

    #: Returns true if the button pressed down, or false if it is standing up.
    def IsDown(self, arg1) -> "bool": ...

    #: Returns true if Click Enable is TRUE;
    def IsClickEnable(self, arg1) -> "BOOL": ...

    #: Retruns true if focused;
    def IsFocused(self, arg1) -> "BOOL": ...

    #: Returns the surface used when button is in the up-state.
    def GetSurfaceUp(self, arg1) -> "list": ...

    #: Returns the surface used when button is in the down-state.
    def GetSurfaceDown(self, arg1) -> "list": ...

    #: Returns the surface used when button is highlighted.
    def GetSurfaceFocus(self, arg1) -> "list": ...

    #: Returns the surface used when button is disabled.
    def GetSurfaceDisable(self, arg1) -> "list": ...

    #: Returns Text Component
    def GetTextComponent(self, arg1) -> "CStaticBox": ...

    #! Operations:
    # public:  (we are all consenting adults here)
    #: Sets the button text.
    def SetText(self, text) -> "VOID": ...
    def SetText(self, text) -> "VOID": ...
    def SetText(self, nNumber) -> None: ...

    #: Sets the Button text color.
    def SetTextUpColor(self, Color) -> "VOID": ...
    def SetTextUpAlpha(self, ucAlpha) -> "VOID": ...

    def SetTextDownColor(self, Color) -> "VOID": ...
    def SetTextDownAlpha(self, ucAlpha) -> "VOID": ...

    def SetTextFocusColor(self, Color) -> "VOID": ...
    def SetTextFocusAlpha(self, ucAlpha) -> "VOID": ...

    def SetTextDisableColor(self, Color) -> "VOID": ...
    def SetTextDisableAlpha(self, ucAlpha) -> "VOID": ...

    def SetTextFont(self, pFaceName, nHeight, nAttributes) -> "VOID": ...

    def SetTextStyle(self, dwStyle) -> "VOID": ...

    def SetTextEffectMode(self, nMode) -> "VOID": ...

    def SetTextEffectColor(self, color) -> "VOID": ...

    def SetTextEffectValue(self, nValue) -> "VOID": ...

    def ClearText(self, arg1) -> "VOID": ...

    def SetTextCoord(self, nX, nY) -> "VOID": ...

    def SetTextDownCoordDiff(self, nX, nY) -> "VOID": ...  # 버튼다운시 텍스트가 이동하는 값.

    def ApplyText(self, arg1) -> "VOID": ...  # 모든 정보가 다 입력된 후 한번 실행해준다.

    #: If toggle is true, pressing the button toggles it between an On and and Off state.
    #: If toggle is false, pressing the button causes an action, then the button returns to the unpressed state.
    def SetToggleMode(self, toggle=True) -> "VOID": ...

    #: Sets the state of the button to pressed down if enable is true or to standing up if enable is false.
    #: The pressed(), released() and toggled() signals are not emitted by this function.
    def SetDown(self, enable=True) -> "VOID": ...

    #: Toggle the button.
    #: The toggled() signal are emitted by this function.
    def Toggle(self, arg1) -> "VOID": ...

    #: Sets the surface used when button is in the up-state.
    def AddSurfaceUp(self, Surface) -> "VOID": ...

    #: Set the surface used when button is in the down-state.
    def AddSurfaceDown(self, Surface) -> "VOID": ...

    #: Sets the surface used when button is highlighted.
    def AddSurfaceFocus(self, Surface) -> "VOID": ...

    #: Sets the surface used when button is disabled.
    def AddSurfaceDisabled(self, Surface) -> "VOID": ...

    def Enable(self, bEnable=True) -> "VOID": ...

    def ClickEnable(self, bEnable=True) -> "VOID": ...

    #: Drops the focus look of a button that was hidden or moved away from the cursor,
    #: it never gets the mouse leave in that case.
    def ClearMouseFocus(self, arg1) -> "VOID": ...

    def SetClickSound(self, szClickSoundFilename) -> "VOID": ...
    def SetFocusSound(self, szFocusSoundFIlename) -> "VOID": ...
    def SetDisableSound(self, szDisableSoundFilename) -> "VOID": ...

    def SetClippingMode(self, bClipping) -> "VOID": ...
    #! Signals:
    # public:  (we are all consenting adults here)
    #: This signal is emitted whenever a toggle button changes status.
    #- bool on - Is true if the button is on, or false otherwise.
    def SigToggled(self, arg1) -> "CSignal_v2<CComponent*,bool>": ...

    #: This signal is emitted when the button is activated (i.e. first pressed down and then released when the mouse cursor is inside the button).
    def SigClicked(self, arg1) -> "CSignal_v1<CComponent*>": ...

    #: This signal is emitted when the button is pressed down.
    def SigPressed(self, arg1) -> "CSignal_v1<CComponent*>": ...

    #: This signal is emitted when the button is released.
    def SigReleased(self, arg1) -> "CSignal_v1<CComponent*>": ...

    #: This signal is emitted when the button is focused(true) or just way out of focus.
    def SigFocused(self, arg1) -> "CSignal_v2<CComponent*,bool>": ...

    #! Implementation:
    # private:  (we are all consenting adults here)

    def ResizeSurfaceUp(self, arg1) -> "VOID": ...
    def ResizeSurfaceDown(self, arg1) -> "VOID": ...
    def ResizeSurfaceFocus(self, arg1) -> "VOID": ...
    def ResizeSurfaceDisable(self, arg1) -> "VOID": ...

    #: Signals
    # private:  (we are all consenting adults here)

    def OnSetOptions(self, options) -> "VOID": ...
    def OnPaint(self, arg1) -> "VOID": ...
    def OnGetPreferredSize(self, size) -> "VOID": ...
    def OnMove(self, nX, nY) -> "VOID": ...
    def OnResize(self, nOldWidth, nOldHeight) -> "VOID": ...

    self.m_SlotSetOption: "CSlot" = None
    self.m_SlotPaint: "CSlot" = None
    self.m_SlotGetPreferredSize: "CSlot" = None
    self.m_SlotMove: "CSlot" = None
    self.m_SlotResize: "CSlot" = None

    # private:  (we are all consenting adults here)

    self.m_pButtonText: "CStaticBox" = None

    self.m_pImpl: "CButton_Generic" = None
    # friend class CButton_Generic  (python has no friends)

END_GUI

# #endif
