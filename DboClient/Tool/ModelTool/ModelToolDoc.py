# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/ModelToolDoc.py

Python module, lovingly hand-ported from `DboClient/Tool/ModelTool/ModelToolDoc.cpp` (154 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ModelToolDoc.cpp : implementation of the CModelToolDoc class
#

from stdafx import *  # noqa: F403 (it is fine)
from ModelTool import *  # noqa: F403 (it is fine)

from ModelToolApplication import *  # noqa: F403 (it is fine)
from ModelToolDoc import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CModelToolDoc

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_COMMAND(arg0, OnFileNew):
            def ON_COMMAND(arg0, OnFileSave):
                def ON_COMMAND(arg0, OnFileSaveAs):
                    def ON_COMMAND(arg0, OnViewViewhierarchy):
                        def ON_COMMAND(arg0, OnViewViewworld):
                            def ON_UPDATE_COMMAND_UI(arg0, OnUpdateViewViewworld):
                                def ON_COMMAND(arg0, OnViewViewwireframe):
                                    def ON_UPDATE_COMMAND_UI(arg0, OnUpdateViewViewhierarchy):
                                        def ON_UPDATE_COMMAND_UI(arg0, OnUpdateViewViewwireframe):
                                            def END_MESSAGE_MAP():


                                                # CModelToolDoc construction/destruction

                                                def __init__(self):
                                                    pass  # TODO(snake): port the rest of this
                                                    # TODO: add one-time construction code here


def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnNewDocument(self) -> "BOOL":
    #if (!CDocument::OnNewDocument())
    #	return FALSE;

    #// TODO: add reinitialization code here
    #// (SDI documents will reuse this document)

    return True




# CModelToolDoc serialization

def Serialize(self, ar) -> None:
    if ar.IsStoring():
        pass  # TODO(snake): port the rest of this
        # TODO: add storing code here
    else:
        pass  # TODO(snake): port the rest of this
        # TODO: add loading code here


# CModelToolDoc diagnostics

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CDocument.AssertValid()

def Dump(self, dc) -> None:
    CDocument.Dump(dc)
# #endif //_DEBUG


# CModelToolDoc commands

def OnOpenDocument(self, lpszPathName) -> "BOOL":
    #if (!CDocument::OnOpenDocument(lpszPathName))
    #	return FALSE;

    return True

def OnFileNew(self) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: Add your command handler code here

def OnFileSave(self) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: Add your command handler code here

def OnFileSaveAs(self) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: Add your command handler code here

def OnViewViewhierarchy(self) -> None:
    # TODO: Add your command handler code here
    bViewHierarchy = CModelToolApplication.GetInstance().GetHierarchyView()
    CModelToolApplication.GetInstance().SetHierarchyView(not bViewHierarchy)

def OnUpdateViewViewhierarchy(self, pCmdUI) -> None:
    # TODO: Add your command update UI handler code here
    bViewHierarchy = CModelToolApplication.GetInstance().GetHierarchyView()
    pCmdUI.SetCheck(bViewHierarchy)

def OnViewViewworld(self) -> None:
    # TODO: Add your command handler code here
    bViewWorld = CModelToolApplication.GetInstance().GetWorldView()
    CModelToolApplication.GetInstance().SetWorldView(not bViewWorld)

def OnUpdateViewViewworld(self, pCmdUI) -> None:
    # TODO: Add your command update UI handler code here
    bViewWorld = CModelToolApplication.GetInstance().GetWorldView()
    pCmdUI.SetCheck(bViewWorld)

def OnViewViewwireframe(self) -> None:
    # TODO: Add your command handler code here
    bViewWireframe = CModelToolApplication.GetInstance().GetWireView()
    CModelToolApplication.GetInstance().SetWireView(not bViewWireframe)

def OnUpdateViewViewwireframe(self, pCmdUI) -> None:
    # TODO: Add your command update UI handler code here
    bViewWireframe = CModelToolApplication.GetInstance().GetWireView()
    pCmdUI.SetCheck(bViewWireframe)
