# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviEntityFactory.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviEntityFactory.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_ENTITY_FACTORY_H_  (preprocessor? i barely know her)
_NTL_NAVI_ENTITY_FACTORY_H_ = True


CNtlNaviEntity = object  # forward declaration (python: "what is a forward declaration")

CNtlNaviWorld_WE = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviWorldProp_WE = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviFieldProp_WE = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviFieldGroup_WE = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviFieldHeight_WE = object  # forward declaration (python: "what is a forward declaration")

CNtlNaviWorld_PE = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviWorldProp_PE = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviWorldGroup_PE = object  # forward declaration (python: "what is a forward declaration")
CNtlNaviFieldGroup_PE = object  # forward declaration (python: "what is a forward declaration")


class CNtlNaviEntityFactory:
    # public:  (we are all consenting adults here)
    mapdef_EntityList = dict


    # protected:  (we are all consenting adults here)
    self.s_defWEEntityList: "mapdef_EntityList" = None
    self.s_defPEEntityList: "mapdef_EntityList" = None


    # public:  (we are all consenting adults here)
    def CreateEntity_World_WE(self) -> "CNtlNaviWorld_WE": ...
    def CreateEntity_WorldProp_WE(self) -> "CNtlNaviWorldProp_WE": ...
    def CreateEntity_FieldProp_WE(self) -> "CNtlNaviFieldProp_WE": ...
    def CreateEntity_FieldGroup_WE(self) -> "CNtlNaviFieldGroup_WE": ...
    def CreateEntity_FieldHeight_WE(self) -> "CNtlNaviFieldHeight_WE": ...
    def DeleteEntity_WE(self, pEntity) -> None: ...
    def DeleteAllEntity_WE(self) -> None: ...

    def CreateEntity_World_PE(self) -> "CNtlNaviWorld_PE": ...
    def CreateEntity_WorldProp_PE(self) -> "CNtlNaviWorldProp_PE": ...
    def CreateEntity_WorldGroup_PE(self) -> "CNtlNaviWorldGroup_PE": ...
    def CreateEntity_FieldGroup_PE(self) -> "CNtlNaviFieldGroup_PE": ...
    def DeleteEntity_PE(self, pEntity) -> None: ...
    def DeleteAllEntity_PE(self) -> None: ...

    def DeleteAllEntity(self) -> None: ...


# #endif
