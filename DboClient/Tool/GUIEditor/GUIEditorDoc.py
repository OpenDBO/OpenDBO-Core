# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/GUIEditorDoc.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/GUIEditorDoc.cpp` (115 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# GUIEditorDoc.cpp : CGUIEditorDoc 클래스의 구현
#

from stdafx import *  # noqa: F403 (it is fine)
from GUIEditor import *  # noqa: F403 (it is fine)

from GUIEditorDoc import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif

g_pDocument = None


# CGUIEditorDoc

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def ON_COMMAND(arg0, OnFileOpen):
            def ON_COMMAND(arg0, OnFileSave):
                def ON_COMMAND(arg0, OnFileSave):
                    def END_MESSAGE_MAP():

                        # The document itself holds nothing: File > Open loads a .rsr, .srf or picture as the file tree does,
                        # and File > Save writes the loaded resource and surface lists (each asks where).
                        def OnFileOpen(self) -> None:
                            CFileDialog dialog( True, None, None, OFN_HIDEREADONLY | OFN_FILEMUSTEXIST, "GUI files (*.rsr;*.srf;*.png;*.dds;*.bmp;*.tga)|*.rsr;*.srf;*.png;*.dds;*.bmp;*.tga|" "Resource lists (*.rsr)|*.rsr|Surface lists (*.srf)|*.srf|Pictures (*.png;*.dds;*.bmp;*.tga)|*.png;*.dds;*.bmp;*.tga|" "All files (*.*)|*.*||" )
                            strWorkDir = m_DataManager.GetWorkDir()
                            dialog.m_ofn.lpstrInitialDir = strWorkDir
                            if dialog.DoModal() != IDOK:
                                return

                            if not m_DataManager.OpenFile( dialog.GetPathName() ):
                                AfxMessageBox( "Can not open " + dialog.GetPathName() + ".\nGUIEditor opens resource lists (.rsr), surface lists (.srf) and PNG, DDS, BMP or TGA pictures.", MB_ICONWARNING )

def OnFileSave(self) -> None:
    if not m_DataManager.IsRsrFileLoad() and not m_DataManager.IsSrfFileLoad():
        AfxMessageBox( "Open a resource list (.rsr) or a surface list (.srf) first.", MB_ICONINFORMATION )
        return

    if m_DataManager.IsRsrFileLoad():
        m_DataManager.SaveRsrFile()
    if m_DataManager.IsSrfFileLoad():
        m_DataManager.SaveSrfFile()


# CGUIEditorDoc 생성/소멸

def __init__(self):
    # TODO: 여기에 일회성 생성 코드를 추가합니다.
    g_pDocument = self

def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnNewDocument(self) -> "BOOL":
    if not CDocument.OnNewDocument():
        return False

    # TODO: 여기에 다시 초기화 코드를 추가합니다.
    # SDI 문서는 이 문서를 다시 사용합니다.

    return True




# CGUIEditorDoc serialization

def Serialize(self, ar) -> None:
    if ar.IsStoring():
        pass  # TODO(snake): port the rest of this
        # TODO: 여기에 저장 코드를 추가합니다.
    else:
        pass  # TODO(snake): port the rest of this
        # TODO: 여기에 로딩 코드를 추가합니다.


# CGUIEditorDoc 진단

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CDocument.AssertValid()

def Dump(self, dc) -> None:
    CDocument.Dump(dc)
# #endif //_DEBUG


# CGUIEditorDoc 명령
