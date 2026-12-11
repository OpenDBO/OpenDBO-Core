# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusPlayerEvent.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/VenusPlayerEvent.cpp` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	VenusPlayerEvent.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from StdAfx import *  # noqa: F403 (it is fine)
from ..venusplayerevent import *  # noqa: F403 (it is fine)

def __init__(self, strName):
    m_strName = strName

def __del__(self):
    m_Avatar.Delete()

def Delete(self) -> None:
    m_Avatar.Delete()

def DeleteEffectEntity(self) -> None:
    m_Avatar.DeleteEffectEntity()

def Create(self) -> None:
    m_Avatar.Create()

def CopyData(self, pSrcPlayerEvent) -> None:
    m_Avatar.CopyData(pSrcPlayerEvent.m_Avatar)

#------------------------------------------------------------------
#	FuncName	: Update
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Update(self, fElapsedTime) -> "RwBool":
    m_Avatar.Update(fElapsedTime)
    return True

#------------------------------------------------------------------
#	FuncName	: Render
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Render(self) -> "RwBool":
    m_Avatar.Render()
    return True


#------------------------------------------------------------------
#	FuncName	: Save
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Save(self, pFile) -> "RwBool":
    return m_Avatar.Save(pFile)


#------------------------------------------------------------------
#	FuncName	: Load
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Load(self, pFile) -> "RwBool":
    return m_Avatar.Load(pFile)
