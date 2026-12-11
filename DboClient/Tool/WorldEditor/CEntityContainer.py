# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEntityContainer.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEntityContainer.cpp` (115 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEntityContainer.cpp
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

from CEntityContainer import *  # noqa: F403 (it is fine)
from CSceneManager import *  # noqa: F403 (it is fine)
from CEntityFactory import *  # noqa: F403 (it is fine)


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
    m_iCount = 0

    return


#-----------------------------------------------------------------------------
# Name			: DestroyEntity
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyEntity(self, pEntityToDestroyed) -> "RwBool":
    if GetSceneManager() != None:
        return GetSceneManager().DestroyEntity( pEntityToDestroyed )
    else:
        g_pEntityFactory.DestroyEntity( pEntityToDestroyed )

        return True


#-----------------------------------------------------------------------------
# Name			: ReportState
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ReportState(self, pLogMessageManager, iTab) -> "RwBool":
    bResult = True

    if ReportSelfState( pLogMessageManager, iTab ) == False:
        bResult = False

    if ReportChildState( pLogMessageManager, iTab ) == False:
        bResult = False

    return bResult


#-----------------------------------------------------------------------------
# Name			: ReportSelfState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ReportSelfState(self, pLogMessageManager, iTab) -> "RwBool":
    szBuffer = [None] * 256  # was RwChar[256]
    rwsprintf( szBuffer, RWSTRING( "Count : %d" ), m_iCount )

    pLogMessageManager.SetLastLogMessageWithTab( szBuffer, iTab )

    # m_pProperty->ReportState( pLogMessageManager, iTab + 1 );

    return True


#*****************************************************************************
#
# End of File : CEntityContainer.cpp
#
#*****************************************************************************
