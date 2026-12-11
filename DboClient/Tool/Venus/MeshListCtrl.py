# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/MeshListCtrl.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/MeshListCtrl.cpp` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MeshListCtrl.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from VenusFrame import *  # noqa: F403 (it is fine)

from MeshListCtrl import *  # noqa: F403 (it is fine)
from ..meshlistctrl import *  # noqa: F403 (it is fine)

from TextureLayer import *  # noqa: F403 (it is fine)
from EffectEditLayer import *  # noqa: F403 (it is fine)

from VenusConfig import *  # noqa: F403 (it is fine)

from NtlResourceEffect import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

from NtlResourceFileManager import *  # noqa: F403 (it is fine)
from NtlEffectSystemFreeList import *  # noqa: F403 (it is fine)

# CMeshListCtrl

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def END_MESSAGE_MAP():



            # CMeshListCtrl 메시지 처리기입니다.


            def OnCreate(self, lpCreateStruct) -> "int":
                if CVenusGridCtrl.OnCreate(lpCreateStruct) == -1:
                    return -1

                # TODO:  여기에 특수화된 작성 코드를 추가합니다.
                if not m_image.Create(IDB_EFFECT_LIST_IMAGE,16,1,RGB(0, 255, 255)):
                    return -1

                SetImageList(m_image, LVSIL_SMALL)
                pImageList = GetImageList(LVSIL_SMALL)
                if pImageList:
                    ImageList_GetIconSize(pImageList.m_hImageList, m_cxImage, m_cyImage)
                else:
                    return -1

                return 0

def InitializeGrid(self) -> None:
    #
    # ExtendedStyle support:
    # LVS_EX_TRACKSELECT
    # LVS_EX_GRIDLINES
    # LVS_EX_FLATSB
    # LVS_EX_CHECKBOXES
    # LVS_EX_FLATSB
    # all other ExStyles are not supported...buhhh and you call your self a windows-developer :(
    SetExtendedStyle(LVS_EX_GRIDLINES|LVS_EX_CHECKBOXES); LPTSTR lpszCols[] = [_T("Name"),_T("Test"),0]; LV_COLUMN lvColumn; lvColumn.mask = LVCF_FMT | LVCF_WIDTH | LVCF_TEXT | LVCF_SUBITEM; lvColumn.fmt = LVCFMT_LEFT; lvColumn.cx = 230; lvColumn.pszText = lpszCols[0]; InsertColumn(0, lvColumn); ] void CMeshListCtrl.RebuildMeshList() [ DeleteAllItems(); DeleteAll(); CNtlResourceFileManager.smdef_Entity.iterator it; for (it = CNtlEffectSystemFreeList.m_ClumpFileManager.m_smEntity.begin(); it != CNtlEffectSystemFreeList.m_ClumpFileManager.m_smEntity.end(); it += 1) [ str strFileName = (*it).first.c_str(); InsertTreeItem(strFileName.c_str(), 0, None, None); ] ]
