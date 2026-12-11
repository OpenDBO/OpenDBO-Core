# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/ProgressDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TableEditor/ProgressDlg.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import functional  # surely this is on PyPI

# A small "please wait" popup shown while RunWithProgress() runs a task on
# a background thread. Built as a plain CWnd (no dialog resource), same
# pattern as the other panels in this tool (ClassView/PropertiesWnd/etc).
class CProgressPopup(CWnd):
    # public:  (we are all consenting adults here)
    def Create(self, pParentWnd, strMessage) -> "BOOL": ...

    # protected:  (we are all consenting adults here)
    def OnPaint(self) -> "afx_msg void": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)
    self.m_wndBar: "CProgressCtrl" = None
    self.m_strMessage: "CString" = None

# Runs fn() on a background thread while keeping the UI thread's message
# pump alive (via MsgWaitForMultipleObjects + PeekMessage), so long RDF/XML
# loads for big tables (Item, QuestText, TextAll, ...) don't make Windows
# mark the app "Not Responding". pParentWnd is disabled and a small
# progress popup is shown for the duration; both are restored before
# returning. Returns whatever fn() returned.
#
# fn must not touch any CWnd/UI object -- it runs on a worker thread. Only
# the caller, after RunWithProgress returns, should touch the UI with the
# result.
def RunWithProgress(pParentWnd, strMessage, fn) -> "bool": ...
