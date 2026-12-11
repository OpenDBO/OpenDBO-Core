# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool2/MTItemPool.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool2/MTItemPool.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from MTItem import *  # noqa: F403 (it is fine)

MapItem = dict
#
# \ingroup ModelTool2
# \brief Model Tool에서 생성된 Item들을 관리하는 Pool 클래스. Item은 TreeItem과 ItemView Pane 두군데서 같이 사용하기 때문에
# Pool 클래스를 통해서 사용한다.
# \date 2006-11-02
# \author agebreak
class CMTItemPool:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CMTItemPool":
        return m_pInstance

    def AddItem(self, pItem) -> None: ...  #/< Item을 Map에 추가한다.
    def GetItem(self, strItemName) -> "CMTItem": ...  #/< Map에서 Item을 가져온다.

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CMTItemPool" = None

    self.m_mapItem: "MapItem" = None  #/< 생성된 Item들의 Map
