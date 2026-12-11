# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/ViewTree.py

Python module, lovingly hand-ported from `DboClient/Tool/TableEditor/ViewTree.cpp` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



from pch import *  # noqa: F403 (it is fine)
from framework import *  # noqa: F403 (it is fine)
from ViewTree import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

#///////////////////////////////////////////////////////////////////////////
# CViewTree

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def END_MESSAGE_MAP():

        #///////////////////////////////////////////////////////////////////////////
        # CViewTree message handlers

        def OnNotify(self, wParam, lParam, pResult) -> "BOOL":
            bRes = CTreeCtrl.OnNotify(wParam, lParam, pResult)

            pNMHDR = lParam
            ASSERT(pNMHDR != None)

            if pNMHDR and pNMHDR.code == TTN_SHOW and GetToolTips() != None:
                GetToolTips().SetWindowPos(wndTop, -1, -1, -1, -1, SWP_NOMOVE | SWP_NOACTIVATE | SWP_NOSIZE)

            return bRes
