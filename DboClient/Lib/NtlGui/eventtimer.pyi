# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/eventtimer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/eventtimer.h` (164 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __EVENTTIMER_H__  (preprocessor? i barely know her)
__EVENTTIMER_H__ = True


from NtlDebug import *  # noqa: F403 (it is fine)


class CEventTimerSlot:
    # public:  (we are all consenting adults here)

    def __del__(self):
        pass
    @abstractmethod
    def Call(self, arg1) -> "VOID": ...


# template <class Callbackclass>  (duck typing has entered the chat)
class CEventTimerMethod(CEventTimerSlot):
    # public:  (we are all consenting adults here)

    # typedef VOID (Callbackclass::*Callback)(VOID)

    #: Method Slot V0 Constructor
    #: DWORD dwInterval : 1/1000(sec)
    def __init__(self, dwInterval, cbclass, callback):
        super().__init__()  # was a C++ initializer list: m_cbclass(cbclass), m_callback(callback)
        m_dwInterval = dwInterval
        m_dwLastTime = timeGetTime()
        return

    def Call(self, arg1) -> "VOID":
        cur = timeGetTime()
        if m_dwLastTime > cur:
            m_dwLastTime = cur
        while cur >= m_dwLastTime + m_dwInterval:
            (m_cbclass.*m_callback)()
            m_dwLastTime += m_dwInterval

    # public:  (we are all consenting adults here)

    self.m_cbclass: "Callbackclass" = None
    self.m_callback: "Callback" = None
    self.m_dwInterval: "DWORD" = None
    self.m_dwLastTime: "DWORD" = None

class CTimerHandle:
    # public:  (we are all consenting adults here)

    self.m_bActive: "BOOL" = None
    list.iterator m_theHandle
    def __init__(self):
        m_bActive = False

class CEventTimer:
    # public:  (we are all consenting adults here)

    def __del__(self):
        RemoveAll()

    # template <class Callbackclass>  (duck typing has entered the chat)
    def AddTimer(self, dwInterval, cbclass, VOID) -> "CTimerHandle":
        pSlot = NTL_NEW CEventTimerMethod<Callbackclass> (dwInterval,cbclass,callback)
        m_CallbackTimer.push_back(pSlot)

        list.iterator the
        the = m_CallbackTimer.end()
        handle: "CTimerHandle" = None
        the -= 1
        handle.m_theHandle = the
        handle.m_bActive = True

        return handle

    def RemoveTimer(self, handle) -> "VOID":
        if handle.m_bActive:
            m_RemoveTimer.push_back(handle)
        handle.m_bActive = False

    def RemoveAll(self, arg1) -> "VOID":
        # listener remove
        if m_RemoveTimer.size() > 0:
            handle: "CTimerHandle" = None
            the: "list.iterator" = None
            for the in range(m_RemoveTimer.begin(), m_RemoveTimer.end()):
                handle = *the

                NTL_DELETE( *handle.m_theHandle )

                m_CallbackTimer.erase(handle.m_theHandle)

            m_RemoveTimer.clear()

        if m_CallbackTimer.size() <= 0:
            return

        list.iterator the
        for the in range(m_CallbackTimer.begin(), m_CallbackTimer.end()):
            NTL_DELETE( *the )

        m_CallbackTimer.erase(m_CallbackTimer.begin(),m_CallbackTimer.end())

    def KeepAlive(self, arg1) -> "VOID":
        if m_RemoveTimer.size() > 0:
            handle: "CTimerHandle" = None
            the: "list.iterator" = None
            for the in range(m_RemoveTimer.begin(), m_RemoveTimer.end()):
                handle = *the

                NTL_DELETE( *handle.m_theHandle )

                m_CallbackTimer.erase(handle.m_theHandle)

            m_RemoveTimer.clear()

        list.iterator the
        for the in range(m_CallbackTimer.begin(), m_CallbackTimer.end()):
            pSlot = *the
            pSlot.Call()

    # private:  (we are all consenting adults here)

    static list m_CallbackTimer
    self.m_RemoveTimer: "list" = None


# #endif
