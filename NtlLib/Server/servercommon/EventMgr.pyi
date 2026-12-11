# -*- coding: utf-8 -*-
"""
NtlLib/Server/servercommon/EventMgr.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/servercommon/EventMgr.h` (273 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __EVENTMGR_H  (preprocessor? i barely know her)
__EVENTMGR_H = True

from NtlSingleton import *  # noqa: F403 (it is fine)
import map  # surely this is on PyPI

from CallBack import *  # noqa: F403 (it is fine)


class EventTypes(IntEnum):
    EVENT_UNK = 0
    EVENT_PLAYER_COMBAT = auto()
    EVENT_DEAD_TIME = auto()
    EVENT_FREEBATTLE = auto()
    EVENT_PLAYER_DISABLE_TRIGGER = auto()
    EVENT_ON_LAVA = auto()
    EVENT_INVINCIBLE = auto()

    EVENT_ITEM_OWNERSHIP = auto()
    EVENT_ITEM_DESTROY = auto()

    EVENT_TELEPORT_PROPOSAL = auto()

    EVENT_SERVER_SHUT_DOWN = auto()

    EVENT_TRIGGEROBJ_DESTROY = auto()

    EVENT_MASCOT_VP_REGEN = auto()

    SERVER_EVENT_KEEP_ALIVE = auto()
    SERVER_EVENT_LOAD_UPDATE = auto()

    EVENT_DOJO_WAR_REQUEST = auto()

    EVENT_SERVER_SESSION_UPDATE = auto()
    EVENT_QUERY_SERVER_SESSION_UPDATE = auto()

class EventFlags(IntEnum):
    EVENT_FLAG_DO_NOT_EXECUTE_IN_WORLD_CONTEXT = 0x1
    EVENT_FLAG_DELETES_OBJECT = 0x2

@dataclass  # was a struct
class TimedEvent:
    def __init__(self, object, callback, type, time, repeat, flags):
        def obj(self, ref):
            pass

        self.obj: "void" = None
    self.cb: "CallbackBase" = None
    self.eventType: "int" = None
    self.eventFlag: "int" = None
    self.msTime: "DWORD" = None
    self.currTime: "DWORD" = None
    self.repeats: "DWORD" = None
    self.deleted: "bool" = None
    self.instanceId: "int" = None
    self.ref: "LONG" = None  # LONG == long on Windows; 32-bit on Linux, as InterlockedIncrement(volatile LONG*) expects

    def Allocate(self, object, callback, type, time, repeat, flags) -> "TimedEvent": ...

    def DecRef(self) -> None:
        InterlockedDecrement(ref)
        if ref <= 0:
            del cb
            del self

    def IncRef(self) -> None:
        InterlockedIncrement(ref)

EventableObjectHolder = object  # forward declaration (python: "what is a forward declaration")
HolderMap = dict

class EventMgr(CNtlSingleton <EventMgr>):

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass
    def __del__(self):
        pass

    # public:  (we are all consenting adults here)
    # template <class Class>  (duck typing has entered the chat)
    def AddEvent(self, obj, method, type, time, repeats, flags) -> None:
        # create a timed event
        event = TimedEvent(obj, CallbackP0<Class>(obj, method), type, time, repeats, flags)

        # add this to the object's list, updating will all be done later on...
        obj.event_AddEvent(event)

    # template <class Class, typename P1>  (duck typing has entered the chat)
    def AddEvent(self, obj, P1, p1, type, time, repeats, flags) -> None:
        # create a timed event
        event = TimedEvent(obj, CallbackP1<Class, P1>(obj, method, p1), type, time, repeats, flags)

        # add this to the object's list, updating will all be done later on...
        obj.event_AddEvent(event)

    # template <class Class, typename P1, typename P2>  (duck typing has entered the chat)
    def AddEvent(self, obj, P2, p1, p2, type, time, repeats, flags) -> None:
        # create a timed event
        event = TimedEvent(obj, CallbackP2<Class, P1, P2>(obj, method, p1, p2), type, time, repeats, flags)

        # add this to the object's list, updating will all be done later on...
        obj.event_AddEvent(event)

    # template <class Class, typename P1, typename P2, typename P3>  (duck typing has entered the chat)
    def AddEvent(self, obj, P3, p1, p2, p3, type, time, repeats, flags) -> None:
        # create a timed event
        event = TimedEvent(obj, CallbackP3<Class, P1, P2, P3>(obj, method, p1, p2, p3), type, time, repeats, flags)

        # add this to the object's list, updating will all be done later on...
        obj.event_AddEvent(event)

    # template <class Class, typename P1, typename P2, typename P3, typename P4>  (duck typing has entered the chat)
    def AddEvent(self, obj, P4, p1, p2, p3, p4, type, time, repeats, flags) -> None:
        # create a timed event
        event = TimedEvent(obj, CallbackP4<Class, P1, P2, P3, P4>(obj, method, p1, p2, p3, p4), type, time, repeats, flags)

        # add this to the object's list, updating will all be done later on...
        obj.event_AddEvent(event)

    # template <class Class, typename P1, typename P2, typename P3, typename P4, typename P5>  (duck typing has entered the chat)
    def AddEvent(self, obj, P5, p1, p2, p3, p4, p5, type, time, repeats, flags) -> None:
        # create a timed event
        event = TimedEvent(obj, CallbackP5<Class, P1, P2, P3, P4, P5>(obj, method, p1, p2, p3, p4, p5), type, time, repeats, flags)

        # add this to the object's list, updating will all be done later on...
        obj.event_AddEvent(event)

    # template <class Class, typename P1, typename P2, typename P3, typename P4, typename P5, typename P6>  (duck typing has entered the chat)
    def AddEvent(self, obj, P6, p1, p2, p3, p4, p5, p6, type, time, repeats, flags) -> None:
        # create a timed event
        event = TimedEvent(obj, CallbackP6<Class, P1, P2, P3, P4, P5, P6>(obj, method, p1, p2, p3, p4, p5, p6), type, time, repeats, flags)

        # add this to the object's list, updating will all be done later on...
        obj.event_AddEvent(event)

    # template <class Class, typename P1, typename P2, typename P3, typename P4, typename P5, typename P6, typename P7>  (duck typing has entered the chat)
    def AddEvent(self, obj, P7, p1, p2, p3, p4, p5, p6, p7, type, time, repeats, flags) -> None:
        # create a timed event
        event = TimedEvent(obj, CallbackP7<Class, P1, P2, P3, P4, P5, P6, P7>(obj, method, p1, p2, p3, p4, p5, p6, p7), type, time, repeats, flags)

        # add this to the object's list, updating will all be done later on...
        obj.event_AddEvent(event)

    # template <class Class, typename P1, typename P2, typename P3, typename P4, typename P5, typename P6, typename P7, typename P8>  (duck typing has entered the chat)
    def AddEvent(self, obj, P8, p1, p2, p3, p4, p5, p6, p7, p8, type, time, repeats, flags) -> None:
        # create a timed event
        event = TimedEvent(obj, CallbackP8<Class, P1, P2, P3, P4, P5, P6, P7, P8>(obj, method, p1, p2, p3, p4, p5, p6, p7, p8), type, time, repeats, flags)

        # add this to the object's list, updating will all be done later on...
        obj.event_AddEvent(event)


    # template <class Class, typename P1, typename P2, typename P3, typename P4, typename P5, typename P6, typename P7, typename P8, typename P9>  (duck typing has entered the chat)
    def AddEvent(self, obj, P9, p1, p2, p3, p4, p5, p6, p7, p8, p9, type, time, repeats, flags) -> None:
        # create a timed event
        event = TimedEvent(obj, CallbackP9<Class, P1, P2, P3, P4, P5, P6, P7, P8, P9>(obj, method, p1, p2, p3, p4, p5, p6, p7, p8, p9), type, time, repeats, flags)

        # add this to the object's list, updating will all be done later on...
        obj.event_AddEvent(event)

    # template <class Class, typename P1, typename P2, typename P3, typename P4, typename P5, typename P6, typename P7, typename P8, typename P9, typename P10>  (duck typing has entered the chat)
    def AddEvent(self, obj, P10, p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, type, time, repeats, flags) -> None:
        # create a timed event
        event = TimedEvent(obj, CallbackP10<Class, P1, P2, P3, P4, P5, P6, P7, P8, P9, P10>(obj, method, p1, p2, p3, p4, p5, p6, p7, p8, p9, p10), type, time, repeats, flags)

        # add this to the object's list, updating will all be done later on...
        obj.event_AddEvent(event)
    def RemoveEvents(self, obj) -> None:
        obj.event_RemoveEvents(-1)
    def RemoveEvents(self, obj, type) -> None:
        obj.event_RemoveEvents(type)

    def ModifyEventTimeLeft(self, obj, type, time, unconditioned=True) -> None:
        obj.event_ModifyTimeLeft(type, time,unconditioned)

    def ModifyEventTimeAndTimeLeft(self, obj, type, time) -> None:
        obj.event_ModifyTimeAndTimeLeft(type, time)

    def ModifyEventTime(self, obj, type, time) -> None:
        obj.event_ModifyTime(type, time)

    def HasEvent(self, obj, type) -> "bool":
        return obj.event_HasEvent(type)

    def GetEventTimeLeft(self, obj, type) -> "DWORD":
        return obj.event_GetTimeLeft(type)
    def GetEventRepeatLeft(self, obj, type) -> "DWORD":
        return obj.event_GetRepeatLeft(type)

    def GetEventHolder(self, InstanceId) -> "EventableObjectHolder":
        itr = mHolders.find(InstanceId)
        if itr == mHolders.end():
            return 0
        return itr.second

    def AddEventHolder(self, holder, InstanceId) -> None:
        mHolders.insert( HolderMap.value_type( InstanceId, holder) )

    def RemoveEventHolder(self, InstanceId) -> None:
        mHolders.erase(InstanceId)

    def RemoveEventHolder(self, holder) -> None:
        itr = mHolders.begin()
        while True:  # was: for(; itr != mHolders.end(); ++itr)  TODO(snake): figure out what this loop does
            if itr.second == holder:
                mHolders.erase(itr)
                return

    # protected:  (we are all consenting adults here)
    self.mHolders: "HolderMap" = None

GetEventMgr = lambda : EventMgr.GetInstance()
g_pEventMgr = GetEventMgr()


# #endif
