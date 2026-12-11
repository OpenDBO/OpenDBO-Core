# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorVehicleDirHelper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorVehicleDirHelper.h` (197 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlBehaviorVehicleDirHelper.h
# Author		: JeongHo, Rho
# Copyright	: (주)NTL
# Date			: 2008. 11. 14
# Abstract		: vehicle helper class
#
# Desc         :
#

# #ifndef __NTL_BEHAVIOR_VEHICLE_DIR_HELPER_H_  (preprocessor? i barely know her)
__NTL_BEHAVIOR_VEHICLE_DIR_HELPER_H_ = True


from ceventhandler import *  # noqa: F403 (it is fine)


CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")
CNtlSobVehicle = object  # forward declaration (python: "what is a forward declaration")
CNtlBHVehicleEntity = object  # forward declaration (python: "what is a forward declaration")


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlBHVehicleEntityMng:
    # public:  (we are all consenting adults here)
    vecdef_EntityList = list
    vecdef_EntityListIT = vecdef_EntityList.iterator

    # protected:  (we are all consenting adults here)
    self.m_defEntityList: "vecdef_EntityList" = None
    self.m_defEntityListIT: "vecdef_EntityListIT" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def AttachEntity(self, pEntity) -> None: ...
    def ClearEntity(self) -> None: ...
    def Update(self, fElapseTime) -> "RwBool": ...
    def HandleEvents(self, pMsg) -> None: ...


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlBHVehicleEntity:
    # protected:  (we are all consenting adults here)
    self.m_pDriver: "CNtlSobActor" = None
    self.m_pVehicle: "CNtlSobVehicle" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pDriver, pVehicle):
        m_pDriver = pDriver
        m_pVehicle = pVehicle

    def __del__(self):
        return

    # public:  (we are all consenting adults here)
    @abstractmethod
    def Begin(self) -> "RwBool": ...
    @abstractmethod
    def Update(self, fElapseTime) -> "RwBool": ...
    @abstractmethod
    def End(self) -> None: ...
    @abstractmethod
    def HandleEvents(self, pMsg) -> None: ...


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlBHVehicleSyncGroup(CNtlBHVehicleEntity):
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sSYNC_ENTITY:
        self.bFinish: "RwBool" = None
        self.pEntity: "CNtlBHVehicleEntity" = None

        def __init__(self):
            bFinish = False
            pEntity = None

    vecdef_SyncGroupList = list

    # protected:  (we are all consenting adults here)
    self.m_defSyncGroupList: "vecdef_SyncGroupList" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pDriver, pVehicle):
        super().__init__()  # was a C++ initializer list: CNtlBHVehicleEntity( pDriver, pVehicle )

        def __del__(self): ...

    # public:  (we are all consenting adults here)
    def AttachEntity(self, pEntity) -> None: ...
    def ClearEntity(self) -> None: ...

    def Begin(self) -> "RwBool": ...
    def Update(self, fElapseTime) -> "RwBool": ...
    def End(self) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlBHVehicleAOIRideOn(CNtlBHVehicleEntity):
    # protected:  (we are all consenting adults here)
    self.m_bFinish: "RwBool" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pDriver, pVehicle):
        super().__init__()  # was a C++ initializer list: CNtlBHVehicleEntity( pDriver, pVehicle )

        def __del__(self):
            return

        # public:  (we are all consenting adults here)
    def Begin(self) -> "RwBool": ...
    def Update(self, fElapseTime) -> "RwBool": ...
    def End(self) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlBHVehicleNoDirRideOn(CNtlBHVehicleEntity):
    # protected:  (we are all consenting adults here)
    self.m_fSpawnTime: "RwReal" = None

    self.m_vSpawnPos: "RwV3d" = None
    self.m_vVehiclePos: "RwV3d" = None

    self.m_bFinish: "RwBool" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pDriver, pVehicle): ...

    def __del__(self):
        return

    # public:  (we are all consenting adults here)
    def Begin(self) -> "RwBool": ...
    def Update(self, fElapseTime) -> "RwBool": ...
    def End(self) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...


#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlBHVehicleCharThrowVehicleItem(CNtlBHVehicleEntity):
    # protected:  (we are all consenting adults here)
    self.m_bFinish: "RwBool" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pDriver, pVehicle):
        super().__init__()  # was a C++ initializer list: CNtlBHVehicleEntity( pDriver, pVehicle )

        def __del__(self):
            return

        # public:  (we are all consenting adults here)
    def Begin(self) -> "RwBool": ...
    def Update(self, fElapseTime) -> "RwBool": ...
    def End(self) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...

#/////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////



# #endif
