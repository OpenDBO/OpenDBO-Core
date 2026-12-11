# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLDistanceFilterGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLDistanceFilterGroup.h` (107 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLDistanceFilterGroup.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 12. 12
# Abstract		: Presentation distance filtering group
#
# Desc         :
#

# #ifndef __NTL_PLDISTANCEFILTER_GROUP_H__  (preprocessor? i barely know her)
__NTL_PLDISTANCEFILTER_GROUP_H__ = True

CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")

#
# \ingroup NtlPresentation
# 같은 종류의 entity를 group 관리하는 객체.
# stl 연관 배열 map을 사용한다.
#

class CNtlPLDistanceFilterGroup:
    # public:  (we are all consenting adults here)

    class AnonymousEnum9168(IntEnum):
        MAX_DIST_FILTER_GROUP = 200

    MapSet = dict
    ListGroup = list


    # private:  (we are all consenting adults here)

    self.m_bFirst: "RwBool" = None
    self.m_itCurr: "ListGroup.iterator" = None
    self.m_listGroup: "ListGroup" = None

    def AllocateSet(self) -> "MapSet": ...
    def DeAllocateSet(self, pSet) -> None: ...
    def FindInsert(self) -> "MapSet": ...

    # public:  (we are all consenting adults here)

    #
    # constructor for Presentation distance filtering group
    #

    def __init__(self): ...

    #
    # destructor for Presentation distance filtering group
    #

    def __del__(self): ...

    #
    # distance filtering group 객체가 생성된 다음 호출하는 함수.
    # \see Destroy
    def Create(self) -> "RwBool": ...

    #
    # distance filtering group 객체가 삭제되기 전에 호출하는 함수.
    # \see Create
    def Destroy(self) -> None: ...

    #
    # distance filtering group에 entity를 추가한다.
    # \see RemoveEntity
    def AddEntity(self, pPLEntity) -> None: ...

    #
    # distance filtering group에 entity를 제거한다.
    # \see RemoveEntity
    def RemoveEntity(self, pPLEntity) -> None: ...

    #
    # next update filter을 얻어온다.
    def GetNextUpdateSet(self) -> "MapSet": ...

    #
    # distance filtering group을 얻어온다.
    def GetEntities(self) -> "ListGroup": ...

    #
    # distance filtering set 갯수.
    def GetFilterSetCount(self) -> "RwInt32": ...

    #
    # distance filtering group에 포함된 총 entity의 갯수.
    def GetEntityCount(self) -> "RwInt32": ...

# #endif
