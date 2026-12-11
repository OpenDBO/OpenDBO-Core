# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/StringLocalConverter_Korean.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/StringLocalConverter_Korean.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# File			: StringLocalConverter_Korean.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2008. 12. 19
# Abstract		:
#
# Desc			: 한국어는 앞 글자 종성에 따라 변경이 되는 조사가 5가지 있다
#
# 예 ) 을/를, 이/가, 은/는, 와/과,
# 종성이 없거나 및 종성이 'ㄹ'이면 로/으로

# #ifndef __GUI_STRING_LOCAL_CONVERTER_KOREAN_H__  (preprocessor? i barely know her)
__GUI_STRING_LOCAL_CONVERTER_KOREAN_H__ = True

from StringLocalConverter_LocalBase import *  # noqa: F403 (it is fine)


START_GUI

class CStringLocalConverter_Korean(CStringLocalConverter_LocalBase):
    # public:  (we are all consenting adults here)
    def LocalStringCovert(self, pwcOutput, pwcText) -> None: ...

    # protected:  (we are all consenting adults here)
    #/< 유니코드 한글 음절의 종성 순서값을 반환한다
    def GetKoreanThirdSound(self, pwcText) -> "RwInt32": ...

END_GUI

# #endif // __GUI_STRING_LOCAL_CONVERTER_KOREAN_H__
