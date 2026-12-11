# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorBase.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorBase.h` (180 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlBehaviorBase.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 2. 9
# Abstract		: actor behavior class
#
# Desc         :
#

# #ifndef __NTL_BEHAVIORBASE_H__  (preprocessor? i barely know her)
__NTL_BEHAVIORBASE_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlBehaviorDef import *  # noqa: F403 (it is fine)
from NtlDumpTarget import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)


CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")

CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")

#/////////////////////////////////////////////

DECLEAR_BEHAVIOR_FACTROY = lambda class_name: None
\
CNtlBehaviorBase* CreateBehaviorFactory(void) \
{ \
return NTL_NEW class_name
\
\
void DestroyBehaviorFactory(CNtlBehaviorBase *pBehavior) \
{ \
NTL_DELETE( pBehavior ); \

#/////////////////////////////////////////////

CREATE_BEHAVIOR_FACTORY = lambda behavior_inst: None
behavior_inst.CreateBehaviorFactory()

DELETE_BEHAVIOR_FACTORY = lambda behavior_inst: None
behavior_inst.DestroyBehaviorFactory(behavior_inst)

#/////////////////////////////////////////////

#/////////////////////////////////////////////////////////////////////////////////////////////////
#

class CNtlBehaviorBase:
    # protected:  (we are all consenting adults here)

    self.m_uiBehaviorId: "RwUInt32" = None
    self.m_strName = [None] * NTL_MAX_BEHAVIOR_NAME  # was RwChar[NTL_MAX_BEHAVIOR_NAME]
    self.m_bFinish: "RwBool" = None

    list m_listPLEntity

    self.m_pActor: "CNtlSobActor" = None

    def __init__(self): ...

    # private:  (we are all consenting adults here)

    def RemoveAllPLEntity(self) -> None: ...

    # public:  (we are all consenting adults here)

    self.operator = (const CNtlBehaviorBase& Behavior)
    def __del__(self): ...

    @abstractmethod
    def CreateBehaviorFactory(self) -> "CNtlBehaviorBase": ...
    @abstractmethod
    def DestroyBehaviorFactory(self, pBehavior) -> None: ...

    def Enter(self) -> None: ...
    def Update(self, fElapsed) -> None:
        pass
    def Exit(self) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def Dump(self, dump) -> None: ...

    def UpdateData(self) -> None:
        pass

    def Clone(self, pBehavior) -> None: ...

    def SetBehaviorId(self, uiBehaviorId) -> None: ...
    def GetBehaviorId(self) -> "RwUInt32": ...

    def SetBehaviorName(self, pName) -> None: ...
    def GetBehaviorName(self) -> "RwChar": ...

    def SetActor(self, pActor) -> None: ...
    def GetActor(self) -> "CNtlSobActor": ...

    #
    # visual
    def AddPLEntity(self, pPLEntity) -> None: ...

    def Finish(self) -> None: ...
    def IsFinish(self) -> "RwBool": ...

def SetBehaviorId(self, uiBehaviorId) -> None:
    m_uiBehaviorId = uiBehaviorId

def GetBehaviorId(self) -> "RwUInt32":
    return m_uiBehaviorId

def SetBehaviorName(self, pName) -> None:
    if pName:
        strcpy_s(m_strName, NTL_MAX_BEHAVIOR_NAME, pName)

def GetBehaviorName(self) -> "RwChar":
    return m_strName

def SetActor(self, pActor) -> None:
    m_pActor = CNtlSobActor(pActor)

def GetActor(self) -> "CNtlSobActor":
    return m_pActor

def Finish(self) -> None:
    m_bFinish = True

def IsFinish(self) -> "RwBool":
    return m_bFinish


#/////////////////////////////////////////////////////////////////////////////////////////////////
#

class CNtlBehaviorFrame(CNtlBehaviorBase):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # private:  (we are all consenting adults here)

    list m_listChild

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def Exit(self) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def Dump(self, dump) -> None: ...

    def SetActor(self, pActor) -> None: ...

    def AddChild(self, pBehavior) -> None: ...

# #endif
