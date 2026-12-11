# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/eventlistener_win32.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/eventlistener_win32.cpp` (9 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from eventlistener_win32 import *  # noqa: F403 (it is fine)

# std::list<CEventListenerSlot*> CEventListener_Win32::m_CallbackListener;
# std::list<CListenerHandle> CEventListener_Win32::m_RemoveListener;

CEventListenerSlot* CEventListener_Win32.m_pListener[MAX_LISTENER] = [None, ]
