# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CInput.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CInput.cpp` (358 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CInput.cpp
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from StdAfx import *  # noqa: F403 (it is fine)

from CInput import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Name			: Initialize
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Initialize(self) -> None:
    ZeroMemory( m_pKeyState, len( SKeyState * ) * MAX_KEY_COUNT )

    m_pMouseState = None

    m_hWnd = None

    return


#-----------------------------------------------------------------------------
# Name			: Create
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Create(self, hWnd) -> "RwBool":
    m_hWnd = hWnd

    m_pMouseState = NTL_NEW SMouseState

    CreateKeyState( VK_LEFT )
    CreateKeyState( VK_RIGHT )
    CreateKeyState( VK_UP )
    CreateKeyState( VK_DOWN )

    CreateKeyState( VK_FORWARD )
    CreateKeyState( VK_BACKWARD )
    CreateKeyState( VK_SLIDE_LEFT )
    CreateKeyState( VK_SLIDE_RIGHT )

    CreateKeyState( VK_INSERT )
    CreateKeyState( VK_DELETE )
    CreateKeyState( VK_MULTIPLY )
    CreateKeyState( VK_DIVIDE )

    CreateKeyState( VK_CONSOLE )

    CreateKeyState( VK_F1 )
    CreateKeyState( VK_F2 )
    CreateKeyState( VK_F3 )
    CreateKeyState( VK_F4 )
    CreateKeyState( VK_F5 )
    CreateKeyState( VK_F6 )
    CreateKeyState( VK_F7 )
    CreateKeyState( VK_F8 )

    CreateKeyState( VK_LBUTTON )
    CreateKeyState( VK_RBUTTON )

    CreateKeyState( VK_ADD )
    CreateKeyState( VK_SUBTRACT )

    CreateKeyState( VK_TAB )

    return True


#-----------------------------------------------------------------------------
# Name			: Create
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    for iIndex in range(0, MAX_KEY_COUNT):
        DestroyKeyState( iIndex )

    if m_pMouseState != None:
        NTL_DELETE( m_pMouseState )

        m_pMouseState = None

    return


#-----------------------------------------------------------------------------
# Name			: Update
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Update(self) -> None:
    for iIndex in range(0, MAX_KEY_COUNT):
        if m_pKeyState[iIndex] != None:
            m_pKeyState[iIndex].Update()

    if m_pMouseState != None:
        m_pMouseState.Update( m_hWnd )

    return


#-----------------------------------------------------------------------------
# Name			: PostUpdate
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def PostUpdate(self) -> None:
    for iIndex in range(0, MAX_KEY_COUNT):
        if m_pKeyState[iIndex] != None:
            m_pKeyState[iIndex].PostUpdate()

    if m_pMouseState != None:
        m_pMouseState.PostUpdate()

    return


#-----------------------------------------------------------------------------
# Name			: EnableAllKeyState
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def EnableAllKeyState(self) -> None:
    for iIndex in range(0, MAX_KEY_COUNT):
        if m_pKeyState[iIndex] != None:
            m_pKeyState[iIndex].Enable()

    return


#-----------------------------------------------------------------------------
# Name			: DisableAllKeyState
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DisableAllKeyState(self) -> None:
    for iIndex in range(0, MAX_KEY_COUNT):
        if m_pKeyState[iIndex] != None:
            m_pKeyState[iIndex].Disable()

    return


#-----------------------------------------------------------------------------
# Name			: EnableKeyState
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def EnableKeyState(self, iVirtualKeyCode) -> None:
    if iVirtualKeyCode >= MAX_KEY_COUNT:
        return

    if m_pKeyState[iVirtualKeyCode] != None:
        m_pKeyState[iVirtualKeyCode].Enable()

    return


#-----------------------------------------------------------------------------
# Name			: DisableKeyState
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DisableKeyState(self, iVirtualKeyCode) -> None:
    if iVirtualKeyCode >= MAX_KEY_COUNT:
        return

    if m_pKeyState[iVirtualKeyCode] != None:
        m_pKeyState[iVirtualKeyCode].Disable()

    return


#-----------------------------------------------------------------------------
# Name			: CreateKeyState
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateKeyState(self, iVirtualKeyCode) -> "RwBool":
    if iVirtualKeyCode >= MAX_KEY_COUNT:
        return False

    if m_pKeyState[iVirtualKeyCode] != None:
        return False

    m_pKeyState[iVirtualKeyCode] = NTL_NEW SKeyState( iVirtualKeyCode )

    return True


#-----------------------------------------------------------------------------
# Name			: CreateKeyState
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyKeyState(self, iVirtualKeyCode) -> None:
    if iVirtualKeyCode >= MAX_KEY_COUNT:
        return

    if m_pKeyState[iVirtualKeyCode] == None:
        return

    NTL_DELETE( m_pKeyState[iVirtualKeyCode] )
    m_pKeyState[iVirtualKeyCode] = None

    return


#-----------------------------------------------------------------------------
# Name			: UpdateMouseWheel
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def UpdateMouseWheel(self, iDelta) -> "RwBool":
    if m_pMouseState == None:
        return False

    m_pMouseState.UpdateWheel( iDelta )

    return True


#-----------------------------------------------------------------------------
# Name			: IsCursorInClient
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def IsCursorInClient(self) -> "RwBool":
    if m_pMouseState == None:
        return False

    return m_pMouseState.IsInClient()


#*****************************************************************************
#
# End of File : CInput.cpp
#
#*****************************************************************************
