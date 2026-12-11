# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_guimanager_generic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_guimanager_generic.cpp` (622 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_guimanager_generic import *  # noqa: F403 (it is fine)

#///////////////////////////////////////////////////////////////////////////
# CL_GUIManager_Generic construction:

START_GUI

GUI_DEFAULT_SIZE_WIDTH = 1024
GUI_DEFAULT_SIZE_HEIGHT = 768

float CGUIManager_Generic.m_fZoomFactor_Width = 1.0
float CGUIManager_Generic.m_fZoomFactor_Height = 1.0


def __init__(self, pOwner):
    super().__init__()  # was a C++ initializer list: 
        pass  # TODO(snake): port the rest of this
    m_pOwner(pOwner),
m_pParent(None),
m_nCurrTabID(0),
m_pCompFocus(pOwner),
m_pCompCaptureMouse(None),
m_pCompMouseOver(None),
m_pCompDrag(None),
m_nDataDrag(None),
m_bDrag(False)
    m_pOwner.SetGuiManager(m_pOwner)
    m_SlotBeforeRemove = m_pOwner.SigBeforeRemove().Connect(self, CGUIManager_Generic.OnBeforeRemove)

def __del__(self):
    pass  # TODO(snake): port the rest of this


#///////////////////////////////////////////////////////////////////////////
# CL_GUIManager_Generic attributes:

def GetCapturedMouse(self, arg1) -> "CComponent":
    return m_pCompCaptureMouse

def GetFocus(self, arg1) -> "CComponent":
    return m_pCompFocus

def GetMouseOver(self, arg1) -> "CComponent":
    return m_pCompMouseOver

#///////////////////////////////////////////////////////////////////////////
# CL_GUIManager_Generic operations:

def AddPopup(self, pComponent) -> "VOID":
    list.iterator begin,end,the
    begin = m_listPopup.begin()
    end = m_listPopup.end()

    for the in range(begin, end):
        if (*the) == pComponent:
            return

    m_listPopup.push_back(pComponent)

def RemovePopup(self, pComponent) -> "VOID":
    list.iterator the
    for the in range(m_listPopup.begin(), m_listPopup.end()):
        if *the == pComponent:
            m_listPopup.erase(the)
            return


def SetFocus(self, pComponent) -> "VOID":
    if m_pCompFocus == pComponent:
        return

    m_pCompFocus.SigLostFocus()()
    m_pCompFocus = pComponent
    m_pCompFocus.SigGotFocus()()

def Quit(self, arg1) -> "VOID":
    m_bQuitRun = True

def Run(self, arg1) -> "VOID":
    m_bQuitRun = False
    while not m_bQuitRun:
        Show()

def Show(self) -> "VOID":
    if m_pParent:
        m_pParent.Show()

    m_pOwner.Paint()

def IsEnableInput(self, arg1) -> "bool":
    return ( m_mapDisableInput.size() == 0 ) ? True : False

def EnableInput(self, key) -> "VOID":
    key64 = key

    it = m_mapDisableInput.find( key64 )

    if it != m_mapDisableInput.end():
        (*it).second -= 1

        if (*it).second <= 0:
            m_mapDisableInput.erase( it )

def DisableInput(self, key) -> "VOID":
    key64 = key
    nCount = 0

    it = m_mapDisableInput.find( key64 )

    if it != m_mapDisableInput.end():
        (*it).second += 1
    else:
        m_mapDisableInput[key64] = 1

def GuiCaptureMouse(self, pComponent) -> "VOID":
    m_pCompCaptureMouse = pComponent

def GuiReleaseMouse(self, arg1) -> "VOID":
    m_pCompCaptureMouse = None

def FindFocusComponent(self, pDevice, key) -> "CComponent":
    focus_component = m_pCompFocus

    if m_pCompCaptureMouse:
        m_pCompFocus = m_pCompCaptureMouse
    elif pDevice.m_Type == CInputDevice.TYPE_MOUSE:
        m_pCompFocus = m_pOwner.GetComponentAt(key.m_fX - m_pOwner.GetPosition().left,key.m_fY - m_pOwner.GetPosition().top)

    return m_pCompFocus

def OnKeyPress(self, pDevice, key) -> "VOID":
    if not IsEnableInput():
        return

    focus_component = m_pCompFocus
    if focus_component == None:
        m_pOwner.SigCaptureKeyDown()(focus_component, pDevice, key)
        return
    #
    # if (key.m_nID == CL_KEY_TAB)
    # {
    # if (CL_Keyboard::get_keycode(CL_KEY_LSHIFT) || CL_Keyboard::get_keycode(CL_KEY_RSHIFT))
    # focus_component = tab_previous();
    # else
    # focus_component = tab_next();
    # }

    # If component is disabled, do not send event:
    if focus_component.IsEnabled() == False:
        m_pOwner.SigCaptureKeyDown()(focus_component, pDevice, key)
        return

    focus_component.SigKeyDown()(focus_component, pDevice, key)
    m_pOwner.SigCaptureKeyDown()(focus_component, pDevice, key)

def OnCharPress(self, pDevice, key) -> "VOID":
    pass  # TODO(snake): port the rest of this
    #CComponent *focus_component = m_pCompFocus;
    #	m_pOwner->SigCaptureKeyDown()(focus_component, pDevice, key);

def OnKeyRelease(self, pDevice, key) -> "VOID":
    if not IsEnableInput():
        return

    focus_component = m_pCompFocus
    if focus_component == None:
        m_pOwner.SigCaptureKeyUp()(focus_component, pDevice, key)
        return

    # Do not pass tab support down through the gui:
    #	if (key.m_nID == CL_KEY_TAB)
    #		return;

    # If component is disabled, do not send event:
    if focus_component.IsEnabled() == False:
        m_pOwner.SigCaptureKeyUp()(focus_component, pDevice, key)
        return

    # Send key up event:
    focus_component.SigKeyUp()(focus_component, pDevice, key)
    m_pOwner.SigCaptureKeyUp()(focus_component, pDevice, key)

def OnMouseMove(self, nKeys, nX, nY) -> "VOID":
    if not IsEnableInput():
        return

    if m_pCompDrag and not m_bDrag and (nKeys & UD_MK_LBUTTON):
        nDragDelta = (m_ptDragStartPos.x - nX)*(m_ptDragStartPos.x - nX) + (m_ptDragStartPos.y - nY)*(m_ptDragStartPos.y - nY)

        if nDragDelta >= 200:
            newkey: "CKey" = None
            newkey.m_nID = UD_LEFT_BUTTON
            newkey.m_nState = CKey.PRESSED
            ptClientPos = m_pCompDrag.ScreenToClient(m_ptDragStartPos)
            newkey.m_fX = ptClientPos.x
            newkey.m_fY = ptClientPos.y

            m_pCompDrag.SigDragDropQuery()(newkey, m_nDataDrag)
            m_bDrag = True

    pos: "CPos" = None
    pos.x = nX
    pos.y = nY

    CMouse.m_nX = nX
    CMouse.m_nY = nY

    m_pOwner.SigTransformCoords()(nX, nY)
    m_SigCaptureMouseMove( nKeys, nX, nY )

    focus_component = m_pCompCaptureMouse
    if not m_pCompCaptureMouse:
        if m_listPopup.empty():
            focus_component = m_pOwner.GetComponentReverseAt( nX - m_pOwner.GetPosition().left, nY - m_pOwner.GetPosition().top)
        else:
            list.reverse_iterator the = m_listPopup.rbegin()
            pCompPopup = *the
            focus_component = pCompPopup.GetComponentReverseAt( nX - pCompPopup.GetScreenRect().left, nY - pCompPopup.GetScreenRect().top)

    # Make coordinates relative to focus component.
    nX -= focus_component.GetScreenRect().left
    nY -= focus_component.GetScreenRect().top
    # Send mouse enter and mouse leave signals:
    DoMouseEnterLeave(nX, nY, focus_component)

    pos = focus_component.ScreenToClient(pos)

    focus_component.SigMouseMove()(nKeys, pos.x, pos.y)

def OnMouseWheel(self, nFalgs, shDelta, nX, nY) -> "VOID":
    if not IsEnableInput():
        return

    pos: "CPos" = None
    pos.x = nX
    pos.y = nY

    m_pOwner.SigTransformCoords()(nX, nY)
    m_SigCaptureWheelMove( nFalgs, shDelta, pos )

    focus_component = m_pCompCaptureMouse
    if not m_pCompCaptureMouse:
        if m_listPopup.empty():
            focus_component = m_pOwner.GetComponentReverseAt( nX - m_pOwner.GetPosition().left, nY - m_pOwner.GetPosition().top)
        else:
            list.reverse_iterator the = m_listPopup.rbegin()
            pCompPopup = *the
            focus_component = pCompPopup.GetComponentReverseAt( nX - pCompPopup.GetScreenRect().left, nY - pCompPopup.GetScreenRect().top)

    # Make coordinates relative to focus component.
    SetFocus(focus_component)
    pos = m_pCompFocus.ScreenToClient(pos)

    m_pCompFocus.SigMouseWheel()(nFalgs,shDelta,pos)

def OnMouseDown(self, key, nX, nY) -> "VOID":
    if not IsEnableInput():
        return

    m_pOwner.SigTransformCoords()(nX, nY)
    m_SigCaptureMouseDown( key )

    focus_component = m_pCompCaptureMouse
    if not m_pCompCaptureMouse:
        if m_listPopup.empty():
            focus_component = m_pOwner.GetComponentReverseAt( nX - m_pOwner.GetPosition().left, nY - m_pOwner.GetPosition().top)
        else:
            list.reverse_iterator the = m_listPopup.rbegin()
            pCompPopup = *the
            focus_component = pCompPopup.GetComponentReverseAt( nX - pCompPopup.GetScreenRect().left, nY - pCompPopup.GetScreenRect().top)

    # Make coordinates relative to focus component.

    SetFocus(focus_component)

    newkey = key
    pos: "CPos" = None
    pos.x = newkey.m_fX
    pos.y = newkey.m_fY
    pos = focus_component.ScreenToClient(pos)
    newkey.m_fX = pos.x
    newkey.m_fY = pos.y

    focus_component.SigMouseDown()(newkey)

    if key.m_nID == UD_LEFT_BUTTON:
        m_ptDragStartPos.x = nX
        m_ptDragStartPos.y = nY
        m_pCompDrag = focus_component

    focus_component.TopTabOrder()

    m_SigCaptureEndMouseDown( key )

def OnMouseUp(self, key, nX, nY) -> "VOID":
    if not IsEnableInput():
        return

    m_pOwner.SigTransformCoords()(nX, nY)
    m_SigCaptureMouseUp( key )

    focus_component = m_pCompCaptureMouse
    if not m_pCompCaptureMouse:
        if m_listPopup.empty():
            focus_component = m_pOwner.GetComponentReverseAt( nX - m_pOwner.GetPosition().left, nY - m_pOwner.GetPosition().top)
        else:
            list.reverse_iterator the = m_listPopup.rbegin()
            pCompPopup = *the
            focus_component = pCompPopup.GetComponentReverseAt( nX - pCompPopup.GetScreenRect().left, nY - pCompPopup.GetScreenRect().top)

    # Make coordinates relative to focus component.

    newkey = key
    pos: "CPos" = None
    pos.x = newkey.m_fX
    pos.y = newkey.m_fY
    pos = focus_component.ScreenToClient(pos)
    newkey.m_fX = pos.x
    newkey.m_fY = pos.y

    focus_component.SigMouseUp()(newkey)

    if key.m_nID == UD_LEFT_BUTTON and m_pCompDrag:
        bSuccess = False
        focus_component.SigDragDropRevote()(m_pCompDrag,newkey,m_nDataDrag,bSuccess)
        if not bSuccess:
            m_pCompDrag.SigDragDropNotProc()(m_nDataDrag)

    m_bDrag = False
    m_pCompDrag = None
    m_nDataDrag = None

def SendMsg(self, nMsg, lParam, wParam) -> "VOID":
    m_pOwner.SigMessage()(nMsg,lParam,wParam)

def OnWindowProc(self, hWnd, uMsg, wParam, lParam) -> "LRESULT":
    if m_pCompFocus != None:
        return m_pCompFocus.OnWindowProc(hWnd,uMsg,wParam,lParam)
    return 0


def DoMouseEnterLeave(self, nX, nY, pNewFocus) -> "VOID":
    pOldFocus = m_pCompMouseOver
    if nX < 0 or nY < 0 or nX >= pNewFocus.GetWidth() or nY >= pNewFocus.GetHeight():
        pNewFocus = 0

    # No signals needed if same component kept focus.
    if pOldFocus == pNewFocus:
        return

    if pOldFocus:
        pOldFocus.SigMouseLeave()(pOldFocus)
    if pNewFocus:
        pNewFocus.SigMouseEnter()(pNewFocus)

    m_pCompMouseOver = pNewFocus

def TabNext(self, arg1) -> "CComponent":
    # First try to find component by tab id:
    tab_component = m_pOwner.FindTabID(m_nCurrTabID += 1)
    if tab_component == 0:  # reached end, start from beginning
        m_nCurrTabID = 0
        tab_component = m_pOwner.FindTabID(m_nCurrTabID)
    if tab_component:
        SetFocus(tab_component)
        return m_pCompFocus

    # No tab ids - fall back to tree walking:
    if m_pCompFocus.GetChildren().empty():  # tab to sibling or uncle
        cur = m_pCompFocus

        while True:
            parent = cur.GetParent()
            if parent == 0:
                break

            # Search siblings:
            list.const_iterator it
            for it in range(parent.GetChildren().begin(), parent.GetChildren().end()):
                if *it == cur:
                    it += 1

                    # no more siblings
                    if it == parent.GetChildren().end():
                        break

                    # give sibling focus
                    SetFocus(*it)
                    return m_pCompFocus

            # Was last sibling, continue search in parent (uncles)
            cur = parent

        # if we are top node (no siblings), and got no children:
        if cur == m_pCompFocus:
            return m_pCompFocus

        # walked through all components. Restart at first component:
        SetFocus(m_pOwner)
        return m_pCompFocus
    else:  # tab to children
        # give first child focus
        SetFocus(m_pCompFocus.GetChildren().front())
        return m_pCompFocus

def TabPrevious(self, arg1) -> "CComponent":
    # First try to find component by tab id:
    tab_component = m_pOwner.FindTabID(m_nCurrTabID -= 1)
    if m_nCurrTabID == -1:  # reached beginning, start from end
        m_nCurrTabID = FindHighestTabID(m_pOwner)
        tab_component = m_pOwner.FindTabID(m_nCurrTabID)
    if tab_component:
        SetFocus(tab_component)
        return m_pCompFocus

    # No tab ids - fall back to tree walking:
    cur = m_pCompFocus
    while True:
        parent = cur.GetParent()
        if parent == 0:
            break

        # Search siblings:
        list.const_iterator it
        for it in range(parent.GetChildren().begin(), parent.GetChildren().end()):
            if *it == cur:
                # no more siblings
                if it == parent.GetChildren().begin():
                    break

                it -= 1

                # give sibling focus
                SetFocus(*it)
                return m_pCompFocus

        # Was last sibling, continue search in parent (uncles)
        cur = parent

    # walked through all components. Restart at end component:
    cur = m_pOwner
    while not cur.GetChildren().empty():
        cur = cur.GetChildren().back()
    SetFocus(cur)
    return m_pCompFocus

cl_max = lambda a,b: ((a > b) ? a : b)

def FindHighestTabID(self, pComponent) -> "int":
    id = cl_max(0, pComponent.GetTabID())
    const list children = pComponent.GetChildren()
    list.const_iterator it
    for it in range(children.begin(), children.end()):
        id = cl_max(id, FindHighestTabID(*it))
    return id


def OnBeforeRemove(self, pComp) -> "VOID":
    if m_pCompFocus == pComp:
        m_pCompFocus.SigLostFocus()()
        m_pCompFocus = m_pOwner
    if m_pCompCaptureMouse == pComp:
        m_pCompCaptureMouse = None
    if m_pCompMouseOver == pComp:
        m_pCompMouseOver = None
    if m_pCompDrag == pComp:
        m_pCompDrag = None

END_GUI
