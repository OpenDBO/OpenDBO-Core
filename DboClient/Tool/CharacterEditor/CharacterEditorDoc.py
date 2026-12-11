# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/CharacterEditorDoc.py

Python module, lovingly hand-ported from `DboClient/Tool/CharacterEditor/CharacterEditorDoc.cpp` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# CharacterEditorDoc.cpp : CCharacterEditorDoc 클래스의 구현
#

from stdafx import *  # noqa: F403 (it is fine)
from CharacterEditor import *  # noqa: F403 (it is fine)

from CharacterEditorDoc import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CCharacterEditorDoc

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        def END_MESSAGE_MAP():


            # CCharacterEditorDoc 생성/소멸

            def __init__(self):
                pass  # TODO(snake): port the rest of this
                # TODO: 여기에 일회성 생성 코드를 추가합니다.


def __del__(self):
    pass  # TODO(snake): port the rest of this

def OnNewDocument(self) -> "BOOL":
    if not CDocument.OnNewDocument():
        return False

    # TODO: 여기에 다시 초기화 코드를 추가합니다.
    # SDI 문서는 이 문서를 다시 사용합니다.

    return True




# CCharacterEditorDoc serialization

def Serialize(self, ar) -> None:
    if ar.IsStoring():
        pass  # TODO(snake): port the rest of this
        # TODO: 여기에 저장 코드를 추가합니다.
    else:
        pass  # TODO(snake): port the rest of this
        # TODO: 여기에 로딩 코드를 추가합니다.


# CCharacterEditorDoc 진단

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CDocument.AssertValid()

def Dump(self, dc) -> None:
    CDocument.Dump(dc)
# #endif //_DEBUG


# CCharacterEditorDoc 명령
