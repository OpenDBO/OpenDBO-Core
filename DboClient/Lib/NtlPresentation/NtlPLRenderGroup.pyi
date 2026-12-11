# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLRenderGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLRenderGroup.h` (131 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLSceneManager.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 01
# Abstract		: Presentation scene manager base class
#
# Desc         :
#

# #ifndef __NTL_PLRENDERGROUP_H__  (preprocessor? i barely know her)
__NTL_PLRENDERGROUP_H__ = True

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
import map  # surely this is on PyPI
import list  # surely this is on PyPI

CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup NtlPresentation
# 같은 종류의 entity를 group 관리하는 객체.
# stl 연관 배열 map을 사용한다.
#

class CNtlPLRenderGroup:
    # public:  (we are all consenting adults here)

    MapEntity = dict

    # private:  (we are all consenting adults here)

    self.m_uiLayer: "RwUInt32" = None
    self.m_mapEntity: "MapEntity" = None
    /* entity map container **/

    # public:  (we are all consenting adults here)

    #
    # destructor for Presentation render group
    #

    def __del__(self): ...

    #
    # render group 객체가 생성된 다음 호출하는 함수.
    # \see Destroy
    def Create(self) -> "RwBool": ...

    #
    # render group 객체가 삭제되기 전에 호출하는 함수.
    # \see Create
    def Destroy(self) -> None: ...

    #
    # render group layer setting.
    # \see GetLayer
    def SetLayer(self, uiLayer) -> None: ...

    #
    # render group layer 얻어오기.
    # \see SetLayer
    def GetLayer(self) -> "RwUInt32": ...

    #
    # group에 entity를 add 한다.
    # \param pEntity는 add할 entity pointer이다.
    # \see RemoveEntity
    def AddEntity(self, pEntity) -> "RwBool": ...

    #
    # group에 entity를 remove 한다.
    # \param pEntity는 remove할 entity pointer이다.
    # \see AddEntity
    def RemoveEntity(self, pEntity) -> None: ...

    #
    # group에서 해당 entity를 찾는다.
    # \param pEntity는 container에서 찾을 entity pointer
    # \return 성공하면 TRUE, 실패하면 FALSE
    def FindEntity(self, pEntity) -> "RwBool": ...

    #
    # group에서 entity 갯수를 구한다.
    # \return entity 갯수.
    def GetEntityCount(self) -> "RwInt32": ...

    #
    # group에 해당하는 entity container 참조를 리턴한다.
    # \return entity container(m_mapEntity) 참조를 리턴.
    def GetEntities(self) -> "MapEntity": ...

    #
    # group에 해당하는 모든 entity를 담는다.
    def Gets(self, listEntities) -> None: ...

def SetLayer(self, uiLayer) -> None:
    m_uiLayer = uiLayer

def GetLayer(self) -> "RwUInt32":
    return m_uiLayer


def GetEntities(self) -> "CNtlPLRenderGroup.MapEntity":
    return &m_mapEntity


# #endif
