# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/eventlistener_win32.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/eventlistener_win32.h` (245 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __EVENTLISTENERWIN32_H__  (preprocessor? i barely know her)
__EVENTLISTENERWIN32_H__ = True

class LISTENERSLOT_STATE(IntEnum):
    SLOT_ADD = auto()
    SLOT_REMOVE = auto()
    SLOT_CALL = auto()

class CEventListenerSlot:
    # public:  (we are all consenting adults here)

    self.m_nState: "int" = None

    def __del__(self):
        pass
    @abstractmethod
    def Call(self, hWnd, uMsg, wParam, lParam) -> "LRESULT": ...


# template <class Callbackclass>  (duck typing has entered the chat)
class CEventListenerMethod(CEventListenerSlot):
    # public:  (we are all consenting adults here)

    # typedef LRESULT (Callbackclass::*Callback)(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam)

    #: Method Slot V0 Constructor
    def __init__(self, cbclass, callback):
        super().__init__()  # was a C++ initializer list: m_cbclass(cbclass), m_callback(callback)

        def Call(self, hWnd, uMsg, wParam, lParam) -> "LRESULT":
            return (m_cbclass.*m_callback)(hWnd,uMsg,wParam,lParam)

    # public:  (we are all consenting adults here)

    self.m_cbclass: "Callbackclass" = None
    self.m_callback: "Callback" = None

#
# class CListenerHandle
# {
# public:
#
# std::list<CEventListenerSlot*>::iterator m_theHandle;
# };
#
# class CEventListener_Win32
# {
# public:
#
# ~CEventListener_Win32() { RemoveAll(); }
#
# template <class Callbackclass>
# static CListenerHandle AddListener(Callbackclass *cbclass,LRESULT (Callbackclass::*callback)(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam))
# {
# CEventListenerSlot *pSlot = (CEventListenerSlot*)NTL_NEW CEventListenerMethod<Callbackclass> (cbclass,callback);
# m_CallbackListener.push_back(pSlot);
#
# std::list<CEventListenerSlot*>::iterator the;
# the = m_CallbackListener.end();
# CListenerHandle handle;
# the--;
# handle.m_theHandle = the;
#
# return handle;
# }
#
# static VOID RemoveListener(CListenerHandle handle)
# {
# m_RemoveListener.push_back(handle);
# }
#
# static VOID RemoveAll(VOID)
# {
# m_RemoveListener.clear();
#
# if(m_CallbackListener.size() <= 0)
# return;
#
# std::list<CEventListenerSlot*>::iterator the;
# for(the = m_CallbackListener.begin(); the != m_CallbackListener.end() ; the++)
# {
# delete (CEventListenerSlot*)*the;
# }
#
# m_CallbackListener.erase(m_CallbackListener.begin(),m_CallbackListener.end());
#
# }
#
# static LRESULT Call(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam)
# {
# // listener remove
# if(m_RemoveListener.size() > 0)
# {
# CEventListenerMethod *pSlot;
# CListenerHandle handle;
# std::list<CListenerHandle>::iterator the;
# for(the = m_RemoveListener.begin() ; the != m_RemoveListener.end() ; the++)
# {
# handle = *the;
# pSlot = (CEventListenerMethod*)*handle.m_theHandle;
# delete pSlot;
# m_CallbackListener.erase(handle.m_theHandle);
# }
#
# m_RemoveListener.clear();
# }
#
# // listener call
# LRESULT lResult = 0;
#
# if(m_CallbackListener.size() == 0)
# return lResult;
# std::list<CEventListenerSlot*>::iterator the;
# the = m_CallbackListener.end();
# the--;
# CEventListenerSlot *pSlot = *the;
# if (!pSlot->Call(hWnd,uMsg,wParam,lParam) == 0)
# lResult = TRUE;
#
# return lResult;
#
#
# for(the = m_CallbackListener.begin() ; the != m_CallbackListener.end() ; the++)
# {
# CEventListenerSlot *pSlot = *the;
# if(!pSlot->Call(hWnd,uMsg,wParam,lParam) == 0)
# lResult = TRUE;
# }
#
#
# return lResult;
# }
#
# private:
#
# static std::list<CEventListenerSlot*> m_CallbackListener;
# static std::list<CListenerHandle> m_RemoveListener;
# };
#
#


MAX_LISTENER = 10

class CListenerHandle:
    # public:  (we are all consenting adults here)

    self.m_nHandle: "int" = None

class CEventListener_Win32:
    # public:  (we are all consenting adults here)

    def __del__(self):
        RemoveAll()

    # template <class Callbackclass>  (duck typing has entered the chat)
    def AddListener(self, cbclass, lParam) -> "CListenerHandle":
        handle: "CListenerHandle" = None
        handle.m_nHandle = -1
        for i in range(0, MAX_LISTENER):
            if m_pListener[i] == None:
                pSlot = NTL_NEW CEventListenerMethod<Callbackclass> (cbclass,callback)
                pSlot.m_nState = SLOT_ADD
                handle.m_nHandle = i
                m_pListener[i] = pSlot
                return handle

        return handle

    def RemoveListener(self, handle) -> "VOID":
        if m_pListener[handle.m_nHandle]:
            m_pListener[handle.m_nHandle].m_nState = SLOT_REMOVE

    def RemoveAll(self, arg1) -> "VOID":
        for i in range(0, MAX_LISTENER):
            NTL_DELETE( m_pListener[i] )

    def Call(self, hWnd, uMsg, wParam, lParam) -> "LRESULT":
        i: "int" = None
        # listener add/remove

        # listener call
        lResult = 0
        for i in range(0, MAX_LISTENER):
            if m_pListener[i] == None:
                continue
            if m_pListener[i].m_nState == SLOT_CALL:
                if not m_pListener[i].Call(hWnd,uMsg,wParam,lParam) == 0:
                    lResult = True

        for i in range(0, MAX_LISTENER):
            if m_pListener[i] == None:
                continue

            if m_pListener[i].m_nState == SLOT_ADD:
                m_pListener[i].m_nState = SLOT_CALL
            if m_pListener[i].m_nState == SLOT_REMOVE:
                NTL_DELETE( m_pListener[i] )

        return lResult

    # private:  (we are all consenting adults here)

    self.m_pListener = [None] * MAX_LISTENER  # was CEventListenerSlot[MAX_LISTENER]


# #endif
