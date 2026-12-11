# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLEntityFreeList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLEntityFreeList.h` (80 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLEntityFreeList.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 11
# Abstract		: Presentation layer entity free list
#
# Desc         :
#

# #ifndef __NTL_PLENTITY_FREELIST_H__  (preprocessor? i barely know her)
__NTL_PLENTITY_FREELIST_H__ = True

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
from NtlPLDef import *  # noqa: F403 (it is fine)

#
# \ingroup NtlPresentation
# memory 단편화를 방지하기 위한 entity memory pool class.
# renderware의 free list를 사용한다.
#

class CNtlPLEntityFreeList:
    # private:  (we are all consenting adults here)

    self.m_pObjFreeList: "RwFreeList" = None
    /* object memory pool **/
    self.m_pCharFreeList: "RwFreeList" = None
    /* character memory pool **/
    # by agebreak
    self.m_pEffectFreeList: "RwFreeList" = None
    /* effect memory pool **/
    # woody1019
    self.m_pWorldFreeList: "RwFreeList" = None
    self.m_pSoundFreeList: "RwFreeList" = None
    self.m_pSoundBGMFreeList: "RwFreeList" = None
    # jhssugi
    self.m_pDummyWorldFreeList: "RwFreeList" = None
    /** dummy world free list */
    # by hodong
    self.m_pItemFreeList: "RwFreeList" = None
    self.m_pPlayerNameFreeList: "RwFreeList" = None
    self.m_pDamageBoxFreeList: "RwFreeList" = None
    self.m_pDecalFreeList: "RwFreeList" = None
    self.m_pSunFreeList: "RwFreeList" = None  # Sun free list by agebreak
    self.m_pPlanetFreeList: "RwFreeList" = None  # Sun free list 문제로 Planet freelist 추가
    # public:  (we are all consenting adults here)

    #
    # entity free list 객체를 initialize시키는 함수.
    # \see Destroy
    def AllocFreeList(self) -> "RwBool": ...

    #
    # entity free list 객체를 terminate시키는 함수.
    # \see Destroy
    def DeAllocFreeList(self) -> None: ...

    #
    # free list memory를 할당한다.
    # \param eType entity type
    # \return 성공하면 요청한 free list memory , 실패하면 NULL
    # \see Free
    def Alloc(self, eType) -> None: ...

    #
    # free list memory를 해제한다.
    # \param eType entity type
    # \param pObj 해제할 free list memory.
    # \see Alloc
    def Free(self, eType, pObj) -> None: ...

# #endif
