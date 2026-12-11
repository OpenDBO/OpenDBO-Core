# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_component.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_component.cpp` (1147 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_component import *  # noqa: F403 (it is fine)
from gui_component_generic import *  # noqa: F403 (it is fine)
from gui_guimanager import *  # noqa: F403 (it is fine)
from gui_componentmanager import *  # noqa: F403 (it is fine)
from gui_componentmanager_generic import *  # noqa: F403 (it is fine)
from mouse import *  # noqa: F403 (it is fine)
import vector  # surely this is on PyPI

#///////////////////////////////////////////////////////////////////////////
# Construction:

START_GUI

def __init__(self, pParent, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: m_pImpl(NULL)
    m_pImpl = NTL_NEW CComponent_Generic( self, pParent, pSurfaceManager )

    if pParent != None:
        pParent.AddChild(self)

    SetPosition( CRectangle( 0, 0, 0, 0 ) )

def __init__(self, rtPos, pParent, pSurfaceManager):
    super().__init__()  # was a C++ initializer list: m_pImpl(NULL)
    m_pImpl = NTL_NEW CComponent_Generic(self, pParent,pSurfaceManager)

    if pParent != None:
        pParent.AddChild(self)

    SetPosition( rtPos )

def __del__(self):
    # GUI Manager pointer를 구한다.
    pGuiMgr = GetGuiManager()

    if IsPopup():
        GetGuiManager().RemovePopup(self)

    if m_pImpl.m_pParent != None:
        m_pImpl.m_pParent.RemoveChild(self)
        m_pImpl.m_pParent = None

    list.iterator the
    for the in range(m_pImpl.m_stlChildren.begin(), m_pImpl.m_stlChildren.end()):
        if pGuiMgr:
            pGuiMgr.m_pImpl.m_SigBeforeRemove(*the)

        m_pImpl.m_stlDeleteChildren.push_back(*the)

    if pGuiMgr:
        pGuiMgr.m_pImpl.m_SigBeforeRemove(self)

    m_pImpl.m_SigBeforeRemove(self)

    NTL_DELETE( m_pImpl )

#///////////////////////////////////////////////////////////////////////////
# Attributes:

def GetPage(self, arg1) -> "str":
    return m_pImpl.m_strPage

def GetID(self, arg1) -> "str":
    return m_pImpl.m_strID

def GetToolTip(self, arg1) -> "str":
    return m_pImpl.m_wstrToolTip

def GetDescription(self, arg1) -> "str":
    return m_pImpl.m_strDescription

def GetParent(self, arg1) -> "CComponent":
    return m_pImpl.m_pParent

def GetRootParent(self, arg1) -> "CComponent":
    if m_pImpl.m_pParent:
        return m_pImpl.m_pParent.GetRootParent()
    else:
        return self

def GetSurfaceManager(self, arg1) -> "CSurfaceManager":
    if m_pImpl.m_pSurfaceMgr != None:
        return m_pImpl.m_pSurfaceMgr
    if m_pImpl.m_pParent != None:
        return m_pImpl.m_pParent.GetSurfaceManager()

    return None

def GetGuiManager(self, arg1) -> "CGUIManager":
    #if (m_pImpl->m_pGuiMgr != NULL)
    #	return m_pImpl->m_pGuiMgr;
    #if (m_pImpl->m_pParent != NULL)
    #	return m_pImpl->m_pParent->GetGuiManager();
    #return NULL;
    return m_pImpl.m_pGuiMgr


def GetWidth(self, arg1) -> "int":
    return m_pImpl.m_rtPosition.right - m_pImpl.m_rtPosition.left

def GetHeight(self, arg1) -> "int":
    return m_pImpl.m_rtPosition.bottom - m_pImpl.m_rtPosition.top

def GetScreenRect(self, arg1) -> "CRectangle":
    if m_pImpl.m_pParent == None:
        return m_pImpl.m_rtPosition
    else:
        r = m_pImpl.m_pParent.GetScreenRect()

        return CRectangle( r.left + m_pImpl.m_rtPosition.left, r.top + m_pImpl.m_rtPosition.top, r.left + m_pImpl.m_rtPosition.right, r.top + m_pImpl.m_rtPosition.bottom)

def ClientToScreen(self, pos) -> "CPos":
    rtScreen = GetScreenRect()
    ptPos: "CPos" = None
    ptPos.x = rtScreen.left+pos.x
    ptPos.y = rtScreen.top+pos.y
    return ptPos

def ScreenToClient(self, pos) -> "CPos":
    rtScreen = GetScreenRect()
    ptPos: "CPos" = None
    ptPos.x = pos.x-rtScreen.left
    ptPos.y = pos.y-rtScreen.top
    return ptPos


def GetClientRect(self, arg1) -> "CRectangle":
    rect = GetPosition()
    newrect = rect
    newrect.left = 0
    newrect.top = 0
    newrect.right = rect.GetWidth()
    newrect.bottom = rect.GetHeight()

    return newrect

def GetPosition(self, arg1) -> "CRectangle":
    return m_pImpl.m_rtPosition

def HasChild(self, pComponent) -> "bool":
    for d in :list<CComponent *>.iterator it = m_pImpl.m_stlChildren.begin() ; it != m_pImpl.m_stlChildren.end() ; it += 1:
        if *it == pComponent or (*it).HasChild( pComponent ):
            return True

    return False

def GetChildren(self, arg1) -> "list":
    return m_pImpl.m_stlChildren

def GetChildrenRect(self, arg1) -> "CRectangle":
    CRectangle rect(0, 0, 0, 0)

    for d in :list<CComponent*>.iterator it = m_pImpl.m_stlChildren.begin() ; it != m_pImpl.m_stlChildren.end() ; it += 1:
        comp = (*it)
        childrect = comp.GetPosition()

        if childrect.left < rect.left:
            rect.left = childrect.left
        if childrect.top < rect.top:
            rect.top = childrect.top
        if childrect.right > rect.right:
            rect.right = childrect.right
        if childrect.bottom > rect.bottom:
            rect.bottom = childrect.bottom

    return rect

# 아래에 찍히는 자식부터 찾음
def GetComponentAt(self, nPosX, nPosY) -> "CComponent":
    list.reverse_iterator it
    for it in range(m_pImpl.m_stlChildren.rbegin(), m_pImpl.m_stlChildren.rend()):
        cur_component = (*it)

        if cur_component.IsEnabled() and cur_component.IsVisible():
            r = cur_component.GetPosition()

            if nPosX >= r.left and nPosX < r.right and nPosY >= r.top and nPosY < r.bottom:
                return cur_component.GetComponentAt(nPosX - r.left, nPosY - r.top)

    return self

# 위에 찍히는 자식부터 찾음
def GetComponentReverseAt(self, nPosX, nPosY) -> "CComponent":
    list.iterator it
    for it in range(m_pImpl.m_stlChildren.begin(), m_pImpl.m_stlChildren.end()):
        cur_component = (*it)

        if cur_component.IsEnabled() and cur_component.IsVisible():
            r = cur_component.GetPosition()

            if nPosX >= r.left and nPosX < r.right and nPosY >= r.top and nPosY < r.bottom:
                return cur_component.GetComponentReverseAt(nPosX - r.left, nPosY - r.top)

    return self

def GetChildComponentAt(self, nPosX, nPosY) -> "CComponent":
    list.reverse_iterator it
    for it in range(m_pImpl.m_stlChildren.rbegin(), m_pImpl.m_stlChildren.rend()):
        cur_component = (*it)

        if cur_component.IsEnabled() and cur_component.IsVisible():
            r = cur_component.GetPosition()

            if nPosX >= r.left and nPosX < r.right and nPosY >= r.top and nPosY < r.bottom:
                return cur_component

    return None

def GetChildComponentReverseAt(self, nPosX, nPosY) -> "CComponent":
    list.iterator it
    for it in range(m_pImpl.m_stlChildren.begin(), m_pImpl.m_stlChildren.end()):
        cur_component = (*it)

        if cur_component.IsEnabled() and cur_component.IsVisible():
            r = cur_component.GetPosition()

            if nPosX >= r.left and nPosX < r.right and nPosY >= r.top and nPosY < r.bottom:
                return cur_component

    return None

def GetFocus(self, arg1) -> "CComponent":
    return GetGuiManager().GetFocus()

def HasFocus(self, arg1) -> "bool":
    return GetFocus() == self

def HasMouseOver(self, arg1) -> "bool":
    x = CMouse.GetX()
    y = CMouse.GetY()

    rect = GetScreenRect()

    if rect.PtInRect(x, y):
        return True

    return False

def IsVisible(self, arg1) -> "bool":
    return m_pImpl.m_bVisible

def IsVisibleTruly(self, arg1) -> "bool":
    bVisible = IsVisible()

    if bVisible:
        if m_pImpl.m_pParent:
            return m_pImpl.m_pParent.IsVisibleTruly()
        else:
            return bVisible
    else:
        return bVisible

def IsEnabled(self, arg1) -> "bool":
    return m_pImpl.m_bEnabled


def IsPopup(self, arg1) -> "bool":
    return m_pImpl.m_bPopup

def SetRenderTop(self, bTop) -> "VOID":
    m_pImpl.m_bRenderTop = bTop


def GetRenderTop(self, arg1) -> "bool":
    return m_pImpl.m_bRenderTop


def IsMouseCaptured(self, arg1) -> "bool":
    return m_pImpl.m_bCaptured

def IsRemoveflagSet(self, arg1) -> "bool":
    return m_pImpl.m_bRemoveflag

def GetMousePosition(self, arg1) -> "CPos":

    CPos pos(CMouse.GetX(),CMouse.GetY())
    screen = GetScreenRect()
    pos.x -= screen.left
    pos.y -= screen.top

    return pos

def GetTabID(self, arg1) -> "int":
    return m_pImpl.m_nTabID

def GetPriority(self, arg1) -> "WORD":
    return m_pImpl.m_wPriority

def PosInRect(self, nX, nY) -> "CComponent.POSITIONSTATE":
    rtScreen = GetScreenRect()
    retval = INRECT

    if rtScreen.left > nX:
        retval |= OUT_LEFT
    elif rtScreen.right <= nX:
        retval |= OUT_RIGHT

    if rtScreen.top > nY:
        retval |= OUT_UP
    elif rtScreen.bottom <= nY:
        retval |= OUT_DOWN

    return retval

def GetClippingRect(self, arg1) -> "CRectangle":
    return &m_pImpl.m_rtClipping

def IsClipped(self, arg1) -> "bool":
    return m_pImpl.m_bClipping

def GetAlpha(self, arg1) -> "BYTE":
    return m_pImpl.m_ucAlpha

def GetColor(self, arg1) -> "DWORD":
    return m_pImpl.m_uiColor
#/ woosungs_test
def GetComponent_Generic(self, arg1) -> "CComponent_Generic":
    return m_pImpl
#///////////////////////////////////////////////////////////////////////////
# Operations:

def SetPage(self, strPage) -> "VOID":
    m_pImpl.m_strPage = strPage

def SetID(self, strID) -> "VOID":
    m_pImpl.m_strID = strID

def SetToolTip(self, strToolTip) -> "VOID":
    nLen = strToolTip.size()
    pBuffer = [None] * GUI_TEXT_BUFFER_SIZE  # was WCHAR[GUI_TEXT_BUFFER_SIZE]
    .MultiByteToWideChar( GetACP(), 0, strToolTip.c_str(), -1, pBuffer, nLen+1 )

    m_pImpl.SetToolTip( str( pBuffer ) )

def SetToolTip(self, wstrToolTip) -> "VOID":
    m_pImpl.SetToolTip( wstrToolTip )

def DeleteToolTip(self, arg1) -> "VOID":
    m_pImpl.m_wstrToolTip.clear()
    m_pImpl.HideToolTip()

def ShowToolTip(self, bShow) -> "VOID":
    if bShow:
        m_pImpl.ShowToolTip()
    else:
        m_pImpl.HideToolTip()

def SetTabID(self, id) -> "VOID":
    m_pImpl.m_nTabID = id

# 1. Priority 변경시 변경된 Priority 제일 앞에 위치하게 된다.
def SetPriority(self, wPriority) -> "VOID":
    if wPriority == m_pImpl.m_wPriority:
        return

    m_pImpl.m_wPriority = wPriority

    pParent = m_pImpl.m_pParent

    if pParent:
        list& ParentChildList = pParent.m_pImpl.m_stlChildren
        ParentChildList.remove( self )

        list.iterator it
        bNotInserted = True

        for it in range(ParentChildList.begin(), ParentChildList.end()):
            pAddedChildComp = CComponent( (*it) )

            if GetPriority() >= pAddedChildComp.GetPriority():
                ParentChildList.insert( it, self )
                bNotInserted = False
                break

        if bNotInserted:
            ParentChildList.push_back( self )

def ChildCascade(self, flagCascadeType) -> "VOID":
    rtOldPos: "CRectangle" = None
    list.iterator it = m_pImpl.m_stlChildren.begin()
    while True:  # was: for(; it != m_pImpl->m_stlChildren.end() ; ++it)  TODO(snake): figure out what this loop does
        pComp = *it

        rtOldPos = pComp.GetPosition()
        pComp.m_pImpl.CalcClippingRect()
        if flagCascadeType & CHILD_DO_MOVE:
            pComp.m_pImpl.m_SigMove(rtOldPos.left,rtOldPos.top)
        # Even if the parent is resized, the child is not resized by policy.
        #if( flagCascadeType & CHILD_DO_RESIZE )
        #	(*it)->m_pImpl->m_SigResize(rtOldPos.GetWidth(),rtOldPos.GetHeight());
        pComp.ChildCascade( flagCascadeType )

def SetPosition(self, newpos) -> "VOID":
    old_x = m_pImpl.m_rtPosition.left
    old_y = m_pImpl.m_rtPosition.top

    old_width = GetWidth()
    old_height = GetHeight()

    flagChildCascade = 0

    m_pImpl.m_rtPosition = newpos
    m_pImpl.CalcClippingRect()

    if old_x != m_pImpl.m_rtPosition.left or old_y != m_pImpl.m_rtPosition.top:
        m_pImpl.m_SigMove(old_x, old_y)
        flagChildCascade |= CHILD_DO_MOVE
    if old_width != GetWidth() or old_height != GetHeight():
        m_pImpl.m_SigResize(old_width, old_height)
        flagChildCascade |= CHILD_DO_RESIZE

    if flagChildCascade:
        ChildCascade( flagChildCascade )



def SetPosition(self, nNewX, nNewY) -> "VOID":
    old_x = m_pImpl.m_rtPosition.left
    old_y = m_pImpl.m_rtPosition.top

    m_pImpl.m_rtPosition.right = GetWidth() + nNewX
    m_pImpl.m_rtPosition.bottom = GetHeight() + nNewY

    m_pImpl.m_rtPosition.left = nNewX
    m_pImpl.m_rtPosition.top = nNewY

    if old_x != m_pImpl.m_rtPosition.left or old_y != m_pImpl.m_rtPosition.top:
        m_pImpl.CalcClippingRect()
        m_pImpl.m_SigMove(old_x, old_y)
        ChildCascade( CHILD_DO_MOVE )

def SetSize(self, nNewWidth, nNewHeight) -> "VOID":
    old_width = GetWidth()
    old_height = GetHeight()

    m_pImpl.m_rtPosition.right = m_pImpl.m_rtPosition.left + nNewWidth
    m_pImpl.m_rtPosition.bottom = m_pImpl.m_rtPosition.top + nNewHeight

    if old_width != GetWidth() or old_height != GetHeight():
        m_pImpl.CalcClippingRect()
        m_pImpl.m_SigResize(old_width, old_height)
        ChildCascade( CHILD_DO_RESIZE )

#VOID CComponent::Resize(CRectangle oldpos)
#{
#
#}

def SetWidth(self, nWidth) -> "VOID":
    old_width = GetWidth()

    m_pImpl.m_rtPosition.right = m_pImpl.m_rtPosition.left + nWidth

    if old_width != GetWidth():
        m_pImpl.m_SigResize(old_width, GetHeight())
        ChildCascade( CHILD_DO_RESIZE )

def SetHeight(self, nHeight) -> "VOID":
    old_height = GetHeight()

    m_pImpl.m_rtPosition.bottom = m_pImpl.m_rtPosition.top + nHeight

    if old_height != GetHeight():
        m_pImpl.m_SigResize(GetWidth(), old_height)
        ChildCascade( CHILD_DO_RESIZE )

def SetParent(self, pParent, bParentAddRemoveProc=False */) -> "VOID":
    # Added functionality: handle externally
    if bParentAddRemoveProc:
        if m_pImpl.m_pParent:
            m_pImpl.m_pParent.RemoveChild(self)

        pParent.AddChild(self)

        # Position adjustment
        rect = GetPosition()
        m_pImpl.CalcClippingRect()
        m_pImpl.m_SigMove(rect.left, rect.top)
        # m_pImpl->m_SigResize(rect.GetWidth(), rect.GetHeight());
        ChildCascade(CHILD_DO_MOVE)
    # Original functionality: handle internally
    else:
        m_pImpl.m_pParent = pParent

def SetGuiManager(self, gui) -> "VOID":
    m_pImpl.m_pGuiMgr = gui

def Show(self, bShow) -> "VOID":
    m_pImpl.m_bVisible = bShow

    # When the sub-window closes, the tooltip in the main window closes as well.
    if not bShow:
        m_pImpl.CheckToolTipHide()

def Enable(self, bEnable) -> "VOID":
    m_pImpl.m_bEnabled = bEnable

def Popup(self, bPopup) -> "VOID":
    m_pImpl.m_bPopup = bPopup
    if bPopup:
        GetGuiManager().AddPopup(self)
    else:
        GetGuiManager().RemovePopup(self)

def SetFocus(self, arg1) -> "VOID":
    GetGuiManager().SetFocus(self)

def Raise(self, arg1) -> "VOID":
    pParent = m_pImpl.m_pParent

    if pParent:
        list& ParentChildList = pParent.m_pImpl.m_stlChildren
        ParentChildList.remove( self )

        list.iterator it
        bNotInserted = True

        for it in range(ParentChildList.begin(), ParentChildList.end()):
            pAddedChildComp = CComponent( (*it) )

            if GetPriority() >= pAddedChildComp.GetPriority():
                ParentChildList.insert( it, self )
                bNotInserted = False
                break

        if bNotInserted:
            ParentChildList.push_back( self )

def Lower(self, arg1) -> "VOID":
    pParent = m_pImpl.m_pParent

    if pParent:
        list& ParentChildList = pParent.m_pImpl.m_stlChildren
        ParentChildList.remove( self )

        list.iterator it
        bNotInserted = True

        for it in range(ParentChildList.begin(), ParentChildList.end()):
            pAddedChildComp = CComponent( (*it) )

            if GetPriority() > pAddedChildComp.GetPriority():
                ParentChildList.insert( it, self )
                bNotInserted = False
                break

        if bNotInserted:
            ParentChildList.push_back( self )

def CaptureMouse(self, arg1) -> "VOID":
    gui = GetGuiManager()
    if gui != None:
        gui.GuiCaptureMouse(self)
        m_pImpl.m_bCaptured = True



def ReleaseMouse(self, arg1) -> "VOID":
    gui = GetGuiManager()
    if gui != None:
        gui.GuiReleaseMouse()
        m_pImpl.m_bCaptured = False


def GetMouseOver(self, arg1) -> "CComponent":
    gui = GetGuiManager()
    if gui == None:
        return None

    return gui.GetMouseOver()


def Paint(self, arg1) -> "VOID":
    m_pImpl.m_SigPaint()
    m_pImpl.m_SigChildPaint()

def Run(self, pParent) -> "VOID":
    pass  # TODO(snake): port the rest of this
    #	CGUIManager modal_gui(pParent);
    #	modal_gui.AddChild(this);
    #	modal_gui.Run();

def Quit(self, arg1) -> "VOID":
    GetGuiManager().Quit()

def Close(self, arg1) -> "VOID":
    if GetGuiManager() != None:
        GetGuiManager().Quit()

    if GetParent() != None:
        GetParent().RemoveChild(self)

def ClearRemoveflag(self, arg1) -> "VOID":
    m_pImpl.m_bRemoveflag = False

# 1. Priority가 같은 녀석들중 제일앞(가장위에뜬다.)에 끼워넣는다.
# 2. Priority가 낮은 녀석들은 뒤로 보낸다.
# 3. Priority가 높은 녀석들은 앞으로 보낸다.

def AddChild(self, pChild) -> "VOID":
    if HasChild( pChild ):
        return

    m_pImpl.m_SigChildBeforeAdd( pChild )

    list.iterator it
    bNotInserted = True

    for it in range(m_pImpl.m_stlChildren.begin(), m_pImpl.m_stlChildren.end()):
        pAddedChildComp = CComponent( (*it) )

        if pChild.GetPriority() >= pAddedChildComp.GetPriority():
            m_pImpl.m_stlChildren.insert( it, pChild )
            bNotInserted = False
            break

    if bNotInserted:
        m_pImpl.m_stlChildren.push_back( pChild )

    pChild.SetParent( self )

    m_pImpl.m_SigChildAdd( pChild )

def RemoveChild(self, pChild) -> "VOID":
    m_pImpl.m_SigChildBeforeRemove( pChild )

    pChild.SetParent( None )
    m_pImpl.m_stlChildren.remove( pChild )

    m_pImpl.m_SigChildRemove( pChild )

def AddComponents(self, pComponentManager) -> "VOID":
    pass  # TODO(snake): port the rest of this
    #
    # std::vector<CComponent *> components;
    # ((CComponentManager_Generic *) pComponentManager)->GetRootComponentList(components);
    #
    # for ( std::vector<CComponent *>::iterator it = components.begin(); it != components.end(); it++)
    # {
    # AddChild(*it);
    # }



def FindPreferredSize(self, arg1) -> "VOID":
    m_pImpl.FindPreferredSize()

def FindTabID(self, nTabID) -> "CComponent":
    if m_pImpl.m_nTabID == nTabID:
        return self

    list.iterator it
    for it in range(m_pImpl.m_stlChildren.begin(), m_pImpl.m_stlChildren.end()):
        comp = (*it).FindTabID( nTabID )
        if comp:
            return comp

    return None

# 현재 Raise와 별다른 차이 가 없는 기능을 하고 있음. 주석처리함.
def TopTabOrder(self, pComp) -> "VOID":
    pass  # TODO(snake): port the rest of this
    #std::list<CComponent*>::iterator it;

    #for(it = m_pImpl->m_stlChildren.begin() ; it != m_pImpl->m_stlChildren.end() ; ++it )
    #{
    #	CComponent* comp = (*it);
    #	if(comp == pComp)
    #	{
    #		m_pImpl->m_stlChildren.erase(it);
    #		break;
    #	}
    #}

    #//if(it != m_pImpl->m_stlChildren.end())
    #m_pImpl->m_stlChildren.push_front(pComp);

# 별 의미 없는 로직을 수행하고 있어 주석처리함.
# pParent->TopTabOrder( this ); 로 해야 함.
def TopTabOrder(self, arg1) -> "VOID":
    pass  # TODO(snake): port the rest of this
    #	CComponent *pParent = GetParent();
    #	if(pParent)
    #		pParent->TopTabOrder();

def SetAlpha(self, ucAlpha, bMemo=True */) -> "VOID":
    # 설정값 저장
    if bMemo:
        m_pImpl.m_ucAlpha = ucAlpha
    # 자신 변경
    m_pImpl.m_SigSetAlpha( ucAlpha )
    # 자식 변경
    for d in :list<CComponent *>.iterator it = m_pImpl.m_stlChildren.begin() ; it != m_pImpl.m_stlChildren.end() ; it += 1:
        (*it).SetAlpha( ucAlpha )

def SetColor(self, ucRed, ucGreen, ucBlue, bMemo=True */) -> "VOID":
    # 설정값 저장
    if bMemo:
        m_pImpl.m_uiColor = RGB( ucRed, ucGreen, ucBlue )
    # 자신 변경
    m_pImpl.m_SigSetColor( ucRed, ucGreen, ucBlue )
    # 자식 변경
    for d in :list<CComponent *>.iterator it = m_pImpl.m_stlChildren.begin() ; it != m_pImpl.m_stlChildren.end() ; it += 1:
        (*it).SetColor( ucRed, ucGreen, ucBlue )

def SetClippingMode(self, bClipping) -> "VOID":
    m_pImpl.m_bClipping = bClipping

    SetPosition( GetPosition() )

#///////////////////////////////////////////////////////////////////////////
# Signals:

def SigSetOptions(self, arg1) -> "CSignal_v1<const CComponentOptions &>":
    return m_pImpl.m_SigSetOptions

def SigPaint(self) -> "CSignal_v0":
    return m_pImpl.m_SigPaint

def SigMouseDown(self, arg1) -> "CSignal_v1<const CKey &>":
    return m_pImpl.m_SigMouseDown

def SigMouseUp(self, arg1) -> "CSignal_v1<const CKey &>":
    return m_pImpl.m_SigMouseUp

def SigTracking(self, arg1) -> "CSignal_v2<int, int>":
    return m_pImpl.m_SigTracking

def SigDragDropQuery(self, arg1) -> "CSignal_v2<const CKey &,int& >":
    return m_pImpl.m_SigDragDropQuery

def SigDragDropRevote(self, arg1) -> "CSignal_v4<CComponent *,const CKey &,int,bool&>":
    return m_pImpl.m_SigDragDropRevote

def SigDragDropNotProc(self, arg1) -> "CSignal_v1<int>":
    return m_pImpl.m_SigDragDropNotProc


def SigKeyDown(self, arg1) -> "CSignal_v3<CComponent *, CInputDevice *, const CKey &>":
    return m_pImpl.m_SigKeyDown

def SigKeyUp(self, arg1) -> "CSignal_v3<CComponent *, CInputDevice *, const CKey &>":
    return m_pImpl.m_SigKeyUp

def SigMouseMove(self, arg1) -> "CSignal_v3<int, int, int>":
    return m_pImpl.m_SigMouseMove


def SigMouseWheel(self, arg1) -> "CSignal_v3<int ,short ,CPos& >":
    return m_pImpl.m_SigMouseWheel

def SigGotFocus(self, arg1) -> "CSignal_v0":
    return m_pImpl.m_SigGotFocus

def SigLostFocus(self, arg1) -> "CSignal_v0":
    return m_pImpl.m_SigLostFocus

def SigResize(self, arg1) -> "CSignal_v2<int, int>":
    return m_pImpl.m_SigResize

def SigMove(self, arg1) -> "CSignal_v2<int, int>":
    return m_pImpl.m_SigMove

def SigMouseEnter(self, arg1) -> "CSignal_v1<CComponent *>":
    return m_pImpl.m_SigMouseEnter

def SigMouseLeave(self, arg1) -> "CSignal_v1<CComponent *>":
    return m_pImpl.m_SigMouseLeave

def SigTransformCoords(self, arg1) -> "CSignal_v2<int &, int &>":
    return m_pImpl.m_SigTransformCoords

def SigChildAdd(self, arg1) -> "CSignal_v1<CComponent *>":
    return m_pImpl.m_SigChildAdd

def SigChildRemove(self, arg1) -> "CSignal_v1<CComponent *>":
    return m_pImpl.m_SigChildRemove

def SigBeforeRemove(self, arg1) -> "CSignal_v1<CComponent *>":
    return m_pImpl.m_SigBeforeRemove

def SigChildBeforeAdd(self, arg1) -> "CSignal_v1<CComponent *>":
    return m_pImpl.m_SigChildBeforeAdd

def SigChildBeforeRemove(self, arg1) -> "CSignal_v1<CComponent *>":
    return m_pImpl.m_SigChildBeforeRemove

def SigGetMinimumSize(self, arg1) -> "CSignal_v1<CPos &>":
    return m_pImpl.m_SigGetMinimumSize

def SigGetMaximumSize(self, arg1) -> "CSignal_v1<CPos &>":
    return m_pImpl.m_SigGetMaxiumSize

def SigGetPreferredSize(self, arg1) -> "CSignal_v1<CPos &>":
    return m_pImpl.m_SigGetPreferredSize

def SigMessage(self, arg1) -> "CSignal_v3<int , int, int>":
    return m_pImpl.m_SigSendMsg

def SendMsg(self, pComponent, nMsg, lParam, wParam) -> "VOID":
    pComponent.SigMessage()(nMsg,lParam,wParam)

def SigSetAlpha(self, arg1) -> "CSignal_v1<unsigned char>":
    return m_pImpl.m_SigSetAlpha

def SigSetColor(self, arg1) -> "CSignal_v3<unsigned char, unsigned char, unsigned char>":
    return m_pImpl.m_SigSetColor

END_GUI
