# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldSchedule.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldSchedule.h` (840 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSchedule import *  # noqa: F403 (it is fine)
from NtlWorldCommon import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

#
# WorldFileFormat - Schedule
# WorldData가 변경되면 Schedule Loading 부분 또한 규칙에 맞게 변경해주어야 한다.

CNtlSCDEField = object  # forward declaration (python: "what is a forward declaration")
CNtlSCDESector = object  # forward declaration (python: "what is a forward declaration")

class ESCHEDULE_FREELIST_TYPE(IntEnum):
    ESCHEDULE_FREELIST_FIELD_DELETE = 0
    ESCHEDULE_FREELIST_FIELD_CREATE = auto()
    ESCHEDULE_FREELIST_FIELD_CREATE_INDOOR = auto()
    ESCHEDULE_FREELIST_FIELD = auto()
    ESCHEDULE_FREELIST_MHD = auto()
    ESCHEDULE_FREELIST_MHD_INDOOR = auto()
    ESCHEDULE_FREELIST_DOODADS = auto()
    ESCHEDULE_FREELIST_DOODADS_INDOOR = auto()
    ESCHEDULE_FREELIST_WATER = auto()
    ESCHEDULE_FREELIST_SHADOW = auto()
    ESCHEDULE_FREELIST_EFFECT = auto()
    ESCHEDULE_FREELIST_SE = auto()
    # CZ-SS
    #ESCHEDULE_FREELIST_SS,
    ESCHEDULE_FREELIST_SECTORCULL = auto()
    ESCHEDULE_FREELIST_TITETRANSPARENCY = auto()
    ESCHEDULE_FREELIST_SHORELINE = auto()
    ESCHEDULE_FREELIST_DECAL = auto()
    ESCHEDULE_FREELIST_PLANT = auto()
    ESCHEDULE_FREELIST_WORLDLIGHT = auto()
    ESCHEDULE_FREELIST_OCCLUDER = auto()
    ESCHEDULE_FREELIST_HEATHAZEOBJECT = auto()
    ESCHEDULE_FREELIST_LIGHT_OBJECT = auto()
    ESCHEDULE_FREELIST_DECAL_VOLUME = auto()
    ESCHEDULE_FREELIST_GAME_PROPERTY = auto()
    ESCHEDULE_FREELIST_DOJO = auto()

    ESCHEDULE_FREELIST_NUM = auto()

class CNtlWorldSchedulerFreeList:
    self.m_pFreeList = [None] * ESCHEDULE_FREELIST_NUM  # was RwFreeList[ESCHEDULE_FREELIST_NUM]
    self.m_iRefCount: "RwInt32" = None  # AllocFreeList나 DeAllocFreeList가 2번 호출 되는걸 막는다.

    # public:  (we are all consenting adults here)
    def AllocFreeList(self) -> "RwBool": ...
    def DeAllocFreeList(self) -> None: ...
    def Alloc(self, eType) -> None: ...
    def Free(self, eType, p) -> None: ...

class CNtlWorldFieldScheduler(CScheduler):
    pass  # TODO(snake): port the rest of this

class CNtlWorldCreateScheduler(CScheduler):
    def SchedulingProcess(self) -> "RwBool": ...

class CNtlWorldDeleteScheduler(CScheduler):
    pass  # TODO(snake): port the rest of this

class CNtlWorldScheduler:
    # protected:  (we are all consenting adults here)
    self.m_WCS: "CNtlWorldCreateScheduler" = None
    self.m_WDS: "CNtlWorldDeleteScheduler" = None
    self.m_vLastPos: "RwV3d" = None
    self.m_fElapsedTime: "RwReal" = None


    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...


    def RemoveSchedule(self, iPrimaryKey) -> None: ...
    def ClearSchedule(self) -> None: ...

    def CreateField(self, iFieldIdx) -> None: ...
    def DeleteField(self, iFieldIdx) -> None: ...

    def Scheduling(self, fElapsedTime, vAvatarPos) -> "RwBool": ...

    def GetLastPos(self) -> "RwV3d":
        return m_vLastPos

# class CNtlWorldScheduler
# {
# protected:
# 	CNtlWorldFieldScheduler		m_NtlWorldFieldScheduler;
#
# 	RwV3d						m_vLastPos;
# 	RwReal						m_fElapsedTime;
#
#
# public:
# 	CNtlWorldScheduler();
# 	virtual ~CNtlWorldScheduler();
#
#
# 	//virtual void				RemoveSchedule(RwInt32 iPrimaryKey);
# 	//virtual void				ClearSchedule();
#
# 	void						CreateField(RwInt32 iFieldIdx);
# 	void						DeleteField(RwInt32 iFieldIdx);
#
# 	RwBool						Scheduling(RwReal fElapsedTime, RwV3d& vAvatarPos);
#
# 	RwV3d						GetLastPos() { return m_vLastPos; }
# };



#///////////////////////////////////////////////////////////////////////

class CNtlWSEFieldDelete(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_iFieldIdx: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, iFieldIdx): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_FIELD_DELETE)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_FIELD_DELETE, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#///////////////////////////////////////////////////////////////////////

class CNtlWSEFieldCreate(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_iFieldIdx: "RwInt32" = None
    self.m_pFile: "FILE" = None

    self.m_Scheduler: "CScheduler" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, iFieldIdx): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_FIELD_CREATE)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_FIELD_CREATE, p)

    def GetUsedTime(self) -> "RwReal":
        if m_eScheduleStep == ESCHEDULE_STEP_SCHEDULING:
            if m_Scheduler.GetFirstScedule():
                return m_Scheduler.GetFirstScedule().GetUsedTime()
            return 0.0
        return m_fUsedTime

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////

class CNtlWSEFieldCreateIndoor(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_iFieldIdx: "RwInt32" = None
    self.m_pFile: "FILE" = None

    self.m_Scheduler: "CScheduler" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, iFieldIdx): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_FIELD_CREATE_INDOOR)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_FIELD_CREATE_INDOOR, p)

    def GetUsedTime(self) -> "RwReal":
        if m_eScheduleStep == ESCHEDULE_STEP_SCHEDULING:
            if m_Scheduler.GetFirstScedule():
                return m_Scheduler.GetFirstScedule().GetUsedTime()
            return 0.0
        return m_fUsedTime

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#///////////////////////////////////////////////////////////////////////

class CNtlWSEField(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_iFieldIdx: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, iFieldIdx): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_FIELD)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_FIELD, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#///////////////////////////////////////////////////////////////////////

class CNtlWSEMHD(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_pNtlWorldSector: "CNtlWorldSector" = None
    self.m_pFile: "FILE" = None
    self.m_iFilePos: "RwUInt32" = None

    self.m_pFieldTexInfo: "sCUR_FIELD_TEX_INFO" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, pNtlWorldSector, pFile, iFilePos, pFieldTexInfo): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_MHD)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_MHD, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////

class CNtlWSEMHDIndoor(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_pNtlWorldSector: "CNtlWorldSector" = None
    self.m_pFile: "FILE" = None
    self.m_iFilePos: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, pNtlWorldSector, pFile, iFilePos): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_MHD_INDOOR)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_MHD_INDOOR, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////

class CNtlWSEDoodads(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_pNtlWorldSector: "CNtlWorldSector" = None
    self.m_pFile: "FILE" = None
    self.m_iFilePos: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, pNtlWorldSector, pFile, iFilePos): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_DOODADS)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_DOODADS, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////

class CNtlWSEDoodadsIndoor(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_pNtlWorldSector: "CNtlWorldSector" = None
    self.m_pFile: "FILE" = None
    self.m_iFilePos: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, pNtlWorldSector, pFile, iFilePos): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_DOODADS_INDOOR)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_DOODADS_INDOOR, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////

class CNtlWSEWater(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_pNtlWorldSector: "CNtlWorldSector" = None
    self.m_pFile: "FILE" = None
    self.m_iFilePos: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, pNtlWorldSector, pFile, iFilePos): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_WATER)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_WATER, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////

class CNtlWSEShadow(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_pNtlWorldSector: "CNtlWorldSector" = None
    self.m_pFile: "FILE" = None
    self.m_iFilePos: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, pNtlWorldSector, pFile, iFilePos): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_SHADOW)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_SHADOW, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////

class CNtlWSEEffect(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_pNtlWorldSector: "CNtlWorldSector" = None
    self.m_pFile: "FILE" = None
    self.m_iFilePos: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, pNtlWorldSector, pFile, iFilePos): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_EFFECT)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_EFFECT, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////

class CNtlWSESE(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_pNtlWorldSector: "CNtlWorldSector" = None
    self.m_pFile: "FILE" = None
    self.m_iFilePos: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, pNtlWorldSector, pFile, iFilePos): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_SE)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_SE, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////
# CZ-SS
# class CNtlWSESS : public CScheduleElement
# {
# protected:
# 	CNtlWorldSector*		m_pNtlWorldSector;
# 	FILE*					m_pFile;
# 	RwInt32					m_iFilePos;
#
# public:
# 	CNtlWSESS(RwInt32 iPrimaryKey, RwReal fUsedTime, CNtlWorldSector* pNtlWorldSector, FILE* pFile, RwInt32 iFilePos);
# 	virtual ~CNtlWSESS();
#
# 	void* operator new(size_t size)
# 	{
# 		return CNtlWorldSchedulerFreeList::Alloc(ESCHEDULE_FREELIST_SS);
# 	}
#
# 	void operator delete(void *p)
# 	{
# 		CNtlWorldSchedulerFreeList::Free(ESCHEDULE_FREELIST_SS, p);
# 	}
#
# 	virtual RwBool		Begin();
# 	virtual RwBool		Scheduling();
# 	virtual RwBool		End();
# };

#////////////////////////////////////////////////////////////////////////

class CNtlWSESectorCull(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_pNtlWorldSector: "CNtlWorldSector" = None
    self.m_pFile: "FILE" = None
    self.m_iFilePos: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, pNtlWorldSector, pFile, iFilePos): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_SECTORCULL)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_SECTORCULL, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////

class CNtlWSETileTransparency(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_pNtlWorldSector: "CNtlWorldSector" = None
    self.m_pFile: "FILE" = None
    self.m_iFilePos: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, pNtlWorldSector, pFile, iFilePos): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_TITETRANSPARENCY)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_TITETRANSPARENCY, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////

class CNtlWSEShoreLine(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_pNtlWorldSector: "CNtlWorldSector" = None
    self.m_pFile: "FILE" = None
    self.m_iFilePos: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, pNtlWorldSector, pFile, iFilePos): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_SHORELINE)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_SHORELINE, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////

class CNtlWSEDecal(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_pNtlWorldSector: "CNtlWorldSector" = None
    self.m_pFile: "FILE" = None
    self.m_iFilePos: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, pNtlWorldSector, pFile, iFilePos): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_DECAL)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_DECAL, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////

class CNtlWSEPlant(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_pNtlWorldSector: "CNtlWorldSector" = None
    self.m_pFile: "FILE" = None
    self.m_iFilePos: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, pNtlWorldSector, pFile, iFilePos): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_PLANT)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_PLANT, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////

class CNtlWSEWorldLight(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_pNtlWorldSector: "CNtlWorldSector" = None
    self.m_pFile: "FILE" = None
    self.m_iFilePos: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, pNtlWorldSector, pFile, iFilePos): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_WORLDLIGHT)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_WORLDLIGHT, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////

class CNtlWSEOccluder(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_pNtlWorldSector: "CNtlWorldSector" = None
    self.m_pFile: "FILE" = None
    self.m_iFilePos: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, pNtlWorldSector, pFile, iFilePos): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_OCCLUDER)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_OCCLUDER, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////
class CNtlWSEHeatHazeObject(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_pNtlWorldSector: "CNtlWorldSector" = None
    self.m_pFile: "FILE" = None
    self.m_iFilePos: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, pNtlWorldSector, pFile, iFilePos): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_HEATHAZEOBJECT)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_HEATHAZEOBJECT, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////
class CNtlWSELightObject(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_pNtlWorldSector: "CNtlWorldSector" = None
    self.m_pFile: "FILE" = None
    self.m_iFilePos: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, pNtlWorldSector, pFile, iFilePos): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_LIGHT_OBJECT)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_LIGHT_OBJECT, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////
class CNtlWSEDecalVolume(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_pNtlWorldSector: "CNtlWorldSector" = None
    self.m_pFile: "FILE" = None
    self.m_iFilePos: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, pNtlWorldSector, pFile, iFilePos): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_DECAL_VOLUME)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_DECAL_VOLUME, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////
class CNtlWSEGameProperty(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_pNtlWorldSector: "CNtlWorldSector" = None
    self.m_pFile: "FILE" = None
    self.m_iFilePos: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, pNtlWorldSector, pFile, iFilePos): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_GAME_PROPERTY)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_GAME_PROPERTY, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...

#////////////////////////////////////////////////////////////////////////
class CNtlWSEDojo(CScheduleElement):
    # protected:  (we are all consenting adults here)
    self.m_pNtlWorldSector: "CNtlWorldSector" = None
    self.m_pFile: "FILE" = None
    self.m_iFilePos: "RwInt32" = None

    # public:  (we are all consenting adults here)
    def __init__(self, iPrimaryKey, fUsedTime, pNtlWorldSector, pFile, iFilePos): ...
    def __del__(self): ...

    def __operator__6e_65_77__(self, size) -> None:
        return CNtlWorldSchedulerFreeList.Alloc(ESCHEDULE_FREELIST_DOJO)

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        CNtlWorldSchedulerFreeList.Free(ESCHEDULE_FREELIST_DOJO, p)

    def Begin(self) -> "RwBool": ...
    def Scheduling(self) -> "RwBool": ...
    def End(self) -> "RwBool": ...
