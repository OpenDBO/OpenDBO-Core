# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/TextureListDialog.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/TextureListDialog.cpp` (131 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# TextureListDialog.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from VenusFrame import *  # noqa: F403 (it is fine)

from TextureListDialog import *  # noqa: F403 (it is fine)

from TextureLayer import *  # noqa: F403 (it is fine)

from rwcore import *  # noqa: F403 (it is fine)

from NtlEffectSystemFreeList import *  # noqa: F403 (it is fine)
from ..texturelistdialog import *  # noqa: F403 (it is fine)

# CTextureListDialog 대화 상자입니다.

def IMPLEMENT_DYNCREATE(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CTextureListDialog::IDD, pParent)
        m_Initialized = False

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_TEXTURE_LIST, m_TextureList)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_NOTIFY(arg0, arg1, arg2):
            def END_MESSAGE_MAP():


                # CTextureListDialog 메시지 처리기입니다.
                def OnInitDialog(self) -> "BOOL":
                    CDialog.OnInitDialog()

                    # TODO:  여기에 추가 초기화 작업을 추가합니다.
                    m_TextureList.InitTreeCtrl()

                    m_Initialized = True
                    return True  # return TRUE unless you set the focus to a control
                    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    if m_Initialized:
        pass  # TODO(snake): port the rest of this

def PreTranslateMessage(self, pMsg) -> "BOOL":
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    if pMsg.message == WM_KEYDOWN:
        if pMsg.wParam == VK_RETURN:
            return False
        if pMsg.wParam == VK_ESCAPE:
            return False
        if pMsg.wParam == VK_F5:
            OnRefreshList()
    return CDialog.PreTranslateMessage(pMsg)

#------------------------------------------------------------------
#	FuncName	: SerializeList
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SerializeList(self) -> None:
    it: "CNtlResourceFileManager.svdef_String.iterator" = None
    for it in range(CNtlEffectSystemFreeList.m_TextureFileManager.m_svExt.begin(), CNtlEffectSystemFreeList.m_TextureFileManager.m_svExt.end()):
        m_TextureList.AddExt((*it).c_str())
    m_TextureList.SerializeList(CNtlEffectSystemFreeList.m_TextureFileManager.m_strPath.c_str())

def OnTvnSelchangedTextureList(self, pNMHDR, pResult) -> None:
    pNMTreeView = LPNMTREEVIEW(pNMHDR)
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    hItem = m_TextureList.GetSelectedItem()
    if hItem == None:
        pLayer = gGetEditLayer(EDIT_LAYER_TEXTURE)
        pLayer.CreateBitmap(None)
        return

    strFileName = m_TextureList.GetItemText(hItem)
    strPathName = CNtlEffectSystemFreeList.m_TextureFileManager.GetPathName(strFileName.GetBuffer(0))
    if strPathName != None:
        pLayer = gGetEditLayer(EDIT_LAYER_TEXTURE)
        pLayer.CreateBitmap(strPathName)
    else:
        pLayer = gGetEditLayer(EDIT_LAYER_TEXTURE)
        pLayer.CreateBitmap(None)

    *pResult = 0

def OnRefreshList(self) -> None:
    m_TextureList.DeleteAllItems()

    SerializeList()
