# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_component.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_component.h` (425 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_COMPONENT_H__  (preprocessor? i barely know her)
__GUI_COMPONENT_H__ = True

from position import *  # noqa: F403 (it is fine)
from rectangle import *  # noqa: F403 (it is fine)
from inputdevice import *  # noqa: F403 (it is fine)
from key import *  # noqa: F403 (it is fine)
from gui_define import *  # noqa: F403 (it is fine)
from gui_slots import *  # noqa: F403 (it is fine)
from gui_signals import *  # noqa: F403 (it is fine)
from gui_surfacemanager import *  # noqa: F403 (it is fine)


START_GUI

ENABLE_COMPONENT_STYLE = lambda styles,check: (styles & check)

CGUIManager = object  # forward declaration (python: "what is a forward declaration")
CComponentOptions = object  # forward declaration (python: "what is a forward declaration")
CComponent_Generic = object  # forward declaration (python: "what is a forward declaration")

#: Component base class.
# The component class is the base class for any component/widget/control (or
# whatever you call it :)) in the GUI system. It is responsible for painting
# the component, painting of any child components of it, and it receives the
# input for a component.
class CComponent:
    #! Construction:
    # public:  (we are all consenting adults here)
    #: Component Constructor
    def __init__(self, pParent, pSurfaceManager): ...

    #: Component Constructor
    def __init__(self, rtPos, pParent, pSurfaceManager): ...

    #: Component Destructor
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    class ChildCascadeType(IntEnum):
        CHILD_DO_MOVE = 0x01
        CHILD_DO_RESIZE = 0x02
    def ChildCascade(self, flagCascadeType) -> "VOID": ...

    #! Attributes:
    # public:  (we are all consenting adults here)

    #: Returns the component manager page name
    def GetPage(self, arg1) -> "str": ...

    #: Returns the current component id name
    def GetID(self, arg1) -> "str": ...

    #: Returns the current component tool tip string
    def GetToolTip(self, arg1) -> "str": ...

    #: Returns the current component tool tip string
    def GetDescription(self, arg1) -> "str": ...

    #: Returns the parent component, or NULL if none.
    def GetParent(self, arg1) -> "CComponent": ...

    #: Returns the root parent.
    def GetRootParent(self, arg1) -> "CComponent": ...

    #: Returns the Surface manager that this component is attached to, or NULL if none.
    def GetSurfaceManager(self, arg1) -> "CSurfaceManager": ...

    #: Returns the GUI manager that this component is attached to, or NULL if none.
    def GetGuiManager(self, arg1) -> "CGUIManager": ...

    #: Returns the width of the component.
    def GetWidth(self, arg1) -> "int": ...

    #: Returns the height of the component.
    def GetHeight(self, arg1) -> "int": ...

    #: Returns the components position in screen coordinates.
    def GetScreenRect(self, arg1) -> "CRectangle": ...

    #: Returns the components position in client to screen coordinates.
    def ClientToScreen(self, pos) -> "CPos": ...

    #: Returns the components position in screen to client coordinates.
    def ScreenToClient(self, pos) -> "CPos": ...

    #: Returns the components position in client coordinates.
    def GetClientRect(self, arg1) -> "CRectangle": ...

    #: Returns the position of this component.
    def GetPosition(self, arg1) -> "CRectangle": ...

    #: Returns true if the passed component is a child of this component.
    def HasChild(self, pComponent) -> "bool": ...

    #: Returns the list of child components.
    def GetChildren(self, arg1) -> "list": ...

    #: Returns the bounding rectangle of the component's children.
    def GetChildrenRect(self, arg1) -> "CRectangle": ...

    #: Returns the component at (pos_x, pos_y).
    #: This functions searches for children recursively.
    #: NULL is returned if the point is outside the component.
    #: The component itself is returned if the component has no child at the specified point.
    def GetComponentAt(self, nPosX, nPosY) -> "CComponent": ...

    #: Returns the component at (pos_x, pos_y).
    #: This functions searches for children recursively.
    #: NULL is returned if the point is outside the component.
    #: The component itself is returned if the component has no child at the specified point.
    def GetComponentReverseAt(self, nPosX, nPosY) -> "CComponent": ...

    #: This functions searches for children NOT Recursively. Just Search Child Object.
    def GetChildComponentAt(self, nPosX, nPosY) -> "CComponent": ...
    def GetChildComponentReverseAt(self, nPosX, nPosY) -> "CComponent": ...

    #: Returns the component that currently has the focus.
    def GetFocus(self, arg1) -> "CComponent": ...

    #: Returns true if component has the focus.
    def HasFocus(self, arg1) -> "bool": ...

    #: Returns true if the mouse is currently highlighting the component.
    def HasMouseOver(self, arg1) -> "bool": ...

    #: Returns true if component is visible.
    def IsVisible(self, arg1) -> "bool": ...

    #: Returns true if all parent and self is visible. truly visible.
    def IsVisibleTruly(self, arg1) -> "bool": ...

    #: Returns true if component accepts user input.
    def IsEnabled(self, arg1) -> "bool": ...

    #: Returns true if component is a popup window.
    def IsPopup(self, arg1) -> "bool": ...

    #: Returns true if component has mouse captured.
    def IsMouseCaptured(self, arg1) -> "bool": ...

    #: I have no idea what this does... -- mbn 3. okt 2000.
    def IsRemoveflagSet(self, arg1) -> "bool": ...

    #: Returns the current mouse position, relative to the component.
    def GetMousePosition(self, arg1) -> "CPos": ...

    #: Returns the tab id of the component.
    def GetTabID(self, arg1) -> "int": ...

    #: Returns the Priority of the commponent.
    def GetPriority(self, arg1) -> "WORD": ...

    #: Returns State of the Position, Position is must be Screen Coordination.
    enum POSITIONSTATE { INRECT = 0x00, OUT_LEFT = 0x01, OUT_RIGHT = 0x02, OUT_UP = 0x10, OUT_DOWN = 0x20,
    OUT_UPLEFT = 0x11, OUT_UPRIGHT = 0x12, OUT_DOWN_LEFT = 0x21, OUT_DOWN_RIGHT = 0x22 }
    def PosInRect(self, nX, nY) -> "POSITIONSTATE": ...

    #: Returns Clipping Information
    def GetClippingRect(self, arg1) -> "CRectangle": ...
    def IsClipped(self, arg1) -> "bool": ...

    def GetAlpha(self, arg1) -> "BYTE": ...

    def GetColor(self, arg1) -> "DWORD": ...

    def GetComponent_Generic(self, arg1) -> "CComponent_Generic": ...  #m_pImpl; /// woosungs_test
    #! Operations:
    # public:  (we are all consenting adults here)

    #: Set the ID of the component.
    def SetPage(self, strPage) -> "VOID": ...

    #: Set the ID of the component.
    def SetID(self, strID) -> "VOID": ...

    #: Set the current component tool tip string
    def SetToolTip(self, strToolTip) -> "VOID": ...
    def SetToolTip(self, wstrToolTip) -> "VOID": ...
    def DeleteToolTip(self, arg1) -> "VOID": ...

    def ShowToolTip(self, bShow) -> "VOID": ...

    #: Set the tab id of the component.
    def SetTabID(self, id) -> "VOID": ...

    #: Set Priority
    def SetPriority(self, wPriority) -> "VOID": ...

    #: Sets the position (relative to its parent) and size of this component.
    def SetPosition(self, newpos) -> "VOID": ...

    #: Sets the position of this component (relative to its parent).
    def SetPosition(self, nNewX, nNewY) -> "VOID": ...

    #: Sets the size of this component.
    def SetSize(self, nNewWidth, nNewHeight) -> "VOID": ...

    #: Sets the size of this component.
    #VOID Resize(CRectangle oldpos);

    #: Changes the width of the component.
    def SetWidth(self, nWidth) -> "VOID": ...

    #: Changes the height of the component.
    def SetHeight(self, nHeight) -> "VOID": ...

    #: Sets the parent of this component.
    def SetParent(self, pParent, bParentAddRemoveProc=False) -> "VOID": ...

    #: Sets the GUI manager this component is attached to.
    def SetGuiManager(self, gui) -> "VOID": ...

    #: Changes the visibility flag.
    def Show(self, bShow=True) -> "VOID": ...

    #: Enable/Disable user input.
    def Enable(self, bEnable=True) -> "VOID": ...

    #: Change popup flag.
    def Popup(self, bPopup) -> "VOID": ...

    #: Set Render Top flag.
    def SetRenderTop(self, bTop) -> "VOID": ...

    #: Get Render Top flag.
    def GetRenderTop(self, arg1) -> "bool": ...

    #: Give focus to this component.
    def SetFocus(self, arg1) -> "VOID": ...

    #: Raises this component to the top of the parent component's stack in same priority.
    def Raise(self, arg1) -> "VOID": ...

    #: Lowers this component to the bottom of the parent component's stack in same priority.
    def Lower(self, arg1) -> "VOID": ...

    #: Capture the mouse on the currently attached GUI manager. All mouse input
    #: will be directed to this component until release_mouse() is called.
    def CaptureMouse(self, arg1) -> "VOID": ...

    #: Releases the mouse capture.
    def ReleaseMouse(self, arg1) -> "VOID": ...

    #: Capture the mouse on the current mouse over component.
    def GetMouseOver(self, arg1) -> "CComponent": ...

    #: Calls sig_begin_paint(), then sig_paint(), and finally sig_end_paint().
    def Paint(self, arg1) -> "VOID": ...

    #: Run the component as a modal component until it returns
    def Run(self, pParent=None) -> "VOID": ...

    #: Quit the modal loop of the component
    def Quit(self, arg1) -> "VOID": ...

    #: "Closes" this component.
    #: Hides and detaches component from parent.
    def Close(self, arg1) -> "VOID": ...

    #: Clears the remove flag... dunno what the remove flag means. -- mbn 3. okt 2000
    def ClearRemoveflag(self, arg1) -> "VOID": ...

    #: Adds the specified component as a children to this component.
    def AddChild(self, pChild) -> "VOID": ...

    #: Removes the specified child from the component.
    def RemoveChild(self, pChild) -> "VOID": ...

    #: Add all components in a component manager.
    def AddComponents(self, pComponentManager) -> "VOID": ...

    #: Calculate a default size
    def FindPreferredSize(self, arg1) -> "VOID": ...

    #: Returns the component with the specified tab ID.
    def FindTabID(self, nTabID) -> "CComponent": ...

    #: setting last order(paint)
    def TopTabOrder(self, pComp) -> "VOID": ...

    #: setting texture alpha
    def SetAlpha(self, ucAlpha, bMemo=True) -> "VOID": ...

    #: setting texture color
    def SetColor(self, ucRed, ucGreen, ucBlue, bMemo=True) -> "VOID": ...

    #: setting clipping mode
    def SetClippingMode(self, bClipping) -> "VOID": ...

    #! Signals:
    # public:  (we are all consenting adults here)
    #: Update component with a new set of component options.
    def SigSetOptions(self, arg1) -> "CSignal_v1<const CComponentOptions &>": ...

    #: <p>Draws the component. Must be called in a
    #: begin_paint() / end_paint() session.</p>
    def SigPaint(self, arg1) -> "CSignal_v0": ...

    #: <p>Called prior to component drawing. Sets up a cliprect and translocates
    #: coordinates accordingly to this component.</p>
    def SigBeginPaint(self, arg1) -> "CSignal_v0": ...

    #: Called after component drawing, and draws all the children.
    def SigPaintChildren(self, arg1) -> "CSignal_v0": ...

    #: <p>Cleans up when component drawing is finished (cleans up cliprects and
    #: translocation stuff).</p>
    def SigEndPaint(self, arg1) -> "CSignal_v0": ...

    #: Called when a key is pressed.
    def SigKeyDown(self, arg1) -> "CSignal_v3<CComponent *, CInputDevice *, const CKey &>": ...

    #: Called when a key is released.
    def SigKeyUp(self, arg1) -> "CSignal_v3<CComponent *, CInputDevice *, const CKey &>": ...

    #: Called when the mouse is moved.
    def SigMouseMove(self, arg1) -> "CSignal_v3<int,int,int>": ...

    #: Called when the mouse is wheeled.
    def SigMouseWheel(self, arg1) -> "CSignal_v3<int ,short ,CPos& >": ...

    #: Called when the mousebutton is clicked.
    #: The CL_Key contains the coordinates and which button was pressed
    def SigMouseDown(self, arg1) -> "CSignal_v1<const CKey &>": ...

    #: Called when the mousebutton is released.
    def SigMouseUp(self, arg1) -> "CSignal_v1<const CKey &>": ...

    #: Called when the mousebutton is released.
    def SigTracking(self, arg1) -> "CSignal_v2<int, int>": ...

    #: Called when the mouse left button is drag and drop pressed.
    def SigDragDropQuery(self, arg1) -> "CSignal_v2<const CKey &,int& >": ...

    #: Called when the mouse left button is drag and drop up.
    def SigDragDropRevote(self, arg1) -> "CSignal_v4<CComponent *,const CKey &,int,bool& >": ...

    #: Called when the mouse drag and drop not prop
    def SigDragDropNotProc(self, arg1) -> "CSignal_v1<int>": ...

    #: Called when mouse enters the component area.
    def SigMouseEnter(self, arg1) -> "CSignal_v1<CComponent *>": ...

    #: Called when mouse leaves the component area.
    def SigMouseLeave(self, arg1) -> "CSignal_v1<CComponent *>": ...

    #: Called when component gains focus.
    def SigGotFocus(self, arg1) -> "CSignal_v0": ...

    #: Called when component lose focus.
    def SigLostFocus(self, arg1) -> "CSignal_v0": ...

    #: Called when component is resized.
    #: The two parameters are the OLD width and height of the component.
    def SigResize(self, arg1) -> "CSignal_v2<int, int>": ...

    #: Called when component is moved.
    #: The two parameters are the OLD positions of the component.
    def SigMove(self, arg1) -> "CSignal_v2<int, int>": ...

    #: Called when a component is about to be removed from the component
    def SigBeforeRemove(self, arg1) -> "CSignal_v1<CComponent *>": ...

    #: Called when a child component is about to be added to the component.
    def SigChildBeforeAdd(self, arg1) -> "CSignal_v1<CComponent *>": ...

    #: Called when a child component is added to the component.
    def SigChildAdd(self, arg1) -> "CSignal_v1<CComponent *>": ...

    #: Called when a child component is about to be removed from the component.
    def SigChildBeforeRemove(self, arg1) -> "CSignal_v1<CComponent *>": ...

    #: Called when a child component is removed from the component.
    def SigChildRemove(self, arg1) -> "CSignal_v1<CComponent *>": ...

    #: Called when needing to convert parent coordinates into coordinates used by this component.
    #: <p>This is used in 3D guis to convert from screen coordinates to gui coordinates.
    #: (project the screen cordinates down on the plane that the gui is laying on)</p>
    def SigTransformCoords(self, arg1) -> "CSignal_v2<int &, int &>": ...

    #: Called when needing to find the minimum size of the component.
    #: Normally used by the themes.
    def SigGetMinimumSize(self, arg1) -> "CSignal_v1<CPos &>": ...

    #: Called when needing to find the maximum size of the component.
    #: Normally used by the themes.
    def SigGetMaximumSize(self, arg1) -> "CSignal_v1<CPos &>": ...

    #: Called when needing to find the preferred size of the component.
    #: Normally used by the themes.
    def SigGetPreferredSize(self, arg1) -> "CSignal_v1<CPos &>": ...

    #: Called when send message.
    def SigMessage(self, arg1) -> "CSignal_v3<int , int, int>": ...

    #: Called when SetAlpha Function
    def SigSetAlpha(self, arg1) -> "CSignal_v1<unsigned char>": ...

    #: Called When SetColor Function
    def SigSetColor(self, arg1) -> "CSignal_v3<unsigned char, unsigned char, unsigned char>": ...

    # virtual operator
    # public:  (we are all consenting adults here)

    def SendMsg(self, pComponent, nMsg, lParam, wParam) -> "VOID": ...

    def TopTabOrder(self, arg1) -> "VOID": ...
    def OnWindowProc(self, hWnd, uMsg, wParam, lParam) -> "LRESULT":
        return 0

    #! Implementation:
    # protected:  (we are all consenting adults here)

    self.m_pImpl: "CComponent_Generic" = None

    # friend class CComponent_Generic  (python has no friends)


END_GUI

# #endif
