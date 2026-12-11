# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_define.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_define.h` (220 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __GUI_DEFINE_H__  (preprocessor? i barely know her)
__GUI_DEFINE_H__ = True

# #pragma warning (disable:4995)
# #pragma warning (disable:4786)

START_GUI = namespace gui {
END_GUI = }
USING_GUI = using namespace gui

#
# \brief 占쏙옙占쏙옙占쏙옙트占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占싹댐옙 占쏙옙占쏙옙占쏙옙
class COMPONENT_STYLE(IntEnum):
    COMP_HER_SCROLL = 0x00000001  #/< 占쏙옙占쏙옙 占쏙옙크占쏙옙 ( Horizontal scroll )
    COMP_VER_SCROLL = 0x00000002  #/< 占쏙옙占쏙옙 占쏙옙크占쏙옙 ( Vertical scroll )
    COMP_TEXT_LEFT = 0x00000004  #/< Text : 占쏙옙占쏙옙 占쏙옙占쏙옙
    COMP_TEXT_CENTER = 0x00000008  #/< Text : 占쌩억옙 占쏙옙占쏙옙
    COMP_TEXT_RIGHT = 0x00000010  #/< Text : 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙
    COMP_TEXT_UP = 0x00000020  #/< Text : 상단 정렬
    COMP_TEXT_VERTICAL_CENTER = 0x00000040  #/< Text : 占쌩댐옙 占쏙옙占쏙옙
    COMP_TEXT_DOWN = 0x00000080  #/< Text : 占싹댐옙 占쏙옙占쏙옙

#
# \brief Text�� ��� ó��
class TEXT_BK(IntEnum):
    BK_TRANSPARENT = auto()  #/< 占쏙옙占쏙옙
    BK_OPAQUE = auto()  #/< 占쏙옙占쏙옙占쏙옙

#
# \brief Text占쏙옙 효占쏙옙
class TEXT_EFFECT(IntEnum):
    TE_NONE = auto()
    TE_SHADOW = auto()  #/< 占쌓몌옙占쏙옙
    TE_OUTLINE = auto()  #/< outline

GUI_MAX_PATH = 512
GUI_TEXT_BUFFER_SIZE = 1024
GUI_NUMBER_BUFFER_SIZE = 32

DEFAULT_FONT = "Default"
DEFAULT_FONTW = L"Default"
DEFAULT_FONT_SIZE = 90
DEFAULT_FONT_ATTR = 0

DETAIL_FONT = "detail"
DETAIL_FONTW = L"detail"

DEFAULT_SHADOW_EFFECT_VALUE = 1
DEFAULT_OUTLINE_EFFECT_VALUE = 0

DEFAULT_BKMODE = BK_TRANSPARENT
DEFAULT_TEXTEFFECTMODE = TE_NONE

DEFAULT_TEXTCOLOR = RGB(255,255,255)
DEFAULT_BKCOLOR = RGB(0,0,0)
DEFAULT_TEXTEFFECTCOLOR = RGB(0,0,0)
DEFAULT_SELECTCOLOR = RGB(255,32,32)
DEFAULT_DISABLECOLOR = RGB(150,150,150)

DEFAULT_BUTTON_UP_COLOR = RGB(255, 255, 255)
DEFAULT_BUTTON_DOWN_COLOR = RGB(255, 210, 29)
DEFAULT_BUTTON_FOCUS_COLOR = RGB(255, 255, 255)
DEFAULT_BUTTON_DISABLED_COLOR = RGB(150, 150, 150)

DEFAULT_TABCOLOR = RGB(183,191,195)
DEFAULT_TABSELCOLOR = RGB(244,215,98)
DEFAULT_TABFOCUSCOLOR = RGB(255,255,255)

DEFAULT_TEXTCOLOR_RED = 255
DEFAULT_TEXTCOLOR_GREEN = 255
DEFAULT_TEXTCOLOR_BLUE = 255

DEFAULT_BKCOLOR_RED = 0
DEFAULT_BKCOLOR_GREEN = 0
DEFAULT_BKCOLOR_BLUE = 0

DEFAULT_TEXTEFFECTCOLOR_RED = 0
DEFAULT_TEXTEFFECTCOLOR_GREEN = 0
DEFAULT_TEXTEFFECTCOLOR_BLUE = 0

DEFAULT_DISABLECOLOR_RED = 173
DEFAULT_DISABLECOLOR_GREEN = 173
DEFAULT_DISABLECOLOR_BLUE = 173

DEFAULT_SELECTCOLOR_RED = 255
DEFAULT_SELECTCOLOR_GREEN = 32
DEFAULT_SELECTCOLOR_BLUE = 32

DEFAULT_TABSELCOLOR_RED = 244
DEFAULT_TABSELCOLOR_GREEN = 215
DEFAULT_TABSELCOLOR_BLUE = 98

DEFAULT_TABCOLOR_RED = 183
DEFAULT_TABCOLOR_GREEN = 191
DEFAULT_TABCOLOR_BLUE = 195

DEFAULT_TABFOCUSCOLOR_RED = 255
DEFAULT_TABFOCUSCOLOR_GREEN = 255
DEFAULT_TABFOCUSCOLOR_BLUE = 255

DEFAULT_BUTTON_UP_COLOR_RED = 255
DEFAULT_BUTTON_UP_COLOR_GREEN = 255
DEFAULT_BUTTON_UP_COLOR_BLUE = 255

DEFAULT_BUTTON_DOWN_COLOR_RED = 255
DEFAULT_BUTTON_DOWN_COLOR_GREEN = 210
DEFAULT_BUTTON_DOWN_COLOR_BLUE = 29

DEFAULT_BUTTON_FOCUS_COLOR_RED = 255
DEFAULT_BUTTON_FOCUS_COLOR_GREEN = 255
DEFAULT_BUTTON_FOCUS_COLOR_BLUE = 255

DEFAULT_BUTTON_DISABLED_COLOR_RED = 150
DEFAULT_BUTTON_DISABLED_COLOR_GREEN = 150
DEFAULT_BUTTON_DISABLED_COLOR_BLUE = 150

DEFAULT_ALPHA = 255

GUI_BUTTON_DOWN_COORD_X = 2
GUI_BUTTON_DOWN_COORD_Y = 2

DEFAULT_SLIDER_WIDTH = 16
DEFAULT_SLIDER_HEIGHT = 16

GUI_MOUSE_WHEEL_DELTA = 120

COMPPAGE_HANDLE = uintptr_t
RESOURCE_HANDLE = uintptr_t

UNISCRIBE_DLLNAME = L"\\usp10.dll"

GETPROCADDRESS = lambda  Module, APIName, Temp : None
Temp = GetProcAddress( Module, #APIName ); \
if Temp:
    \
*(FARPROC*)&_##APIName = Temp

PLACEHOLDERPROC = lambda  APIName : None
_##APIName = Dummy_##APIName

IMM32_DLLNAME = L"\\imm32.dll"
VER_DLLNAME = L"\\version.dll"

GUI_PI = 3.1415926535897932384626433832795028841971693993751
GUI_DEG2RAD = lambda _x: ((_x) * ( (GUI_PI) / (180.0) ))
GUI_RAD2DEG = lambda _x: ((_x) * ( (180.0) / (GUI_PI) ))

#////////////////////////////////////////////////////////////////////////////////////
# staticbox symbol macro
# desc : 占쏙옙침표, 占쏙옙占쏙옙占쏙옙표 占쏙옙.
#////////////////////////////////////////////////////////////////////////////////////
STATICBOX_SYMBOL_CHARACTER_PERIOD = L'.'
STATICBOX_SYMBOL_STRING_ELLIPSIS = L"..."
STATICBOX_NULL_STRING = L'\0'

#////////////////////////////////////////////////////////////////////////////////////
# FONT
# desc : Period, writing ellipsis, and so on.
#////////////////////////////////////////////////////////////////////////////////////

##define FONT_USE_32BIT

#////////////////////////////////////////////////////////////////////////////////////
# SoundLib
# desc : Sound library
#////////////////////////////////////////////////////////////////////////////////////

FMOD_SOUND_ATTACHED_TO_GUI = True

#////////////////////////////////////////////////////////////////////////////////////
# memory pool macro
# desc : Once you use the pool of Renderware.
#////////////////////////////////////////////////////////////////////////////////////

##define RENDERWARE
#
##ifdef RENDERWARE
#
##define GUI_DECLEAR_MEMORY_POOL(class_name, blocksize) \
#public: \
#	static RwInt32 m_i##class_name##AddRef; \
#	static RwFreeList *m_p##class_name##FreeList; \
#	void* operator new(size_t size)  \
#{ \
#	if(m_p##class_name##FreeList == NULL) \
#{ \
#	m_p##class_name##FreeList = RwFreeListCreate(sizeof(class_name), blocksize, 16, rwMEMHINTDUR_GLOBAL); \
#} \
#	m_i##class_name##AddRef++; \
#	return RwFreeListAlloc(m_p##class_name##FreeList, rwMEMHINTDUR_GLOBAL); \
#} \
#	void operator delete(void *pObj) \
#{ \
#	if(m_p##class_name##FreeList) \
#{ \
#	RwFreeListFree(m_p##class_name##FreeList, pObj); \
#	m_i##class_name##AddRef--; \
#	if(m_i##class_name##AddRef <= 0) \
#{ \
#	RwFreeListDestroy(m_p##class_name##FreeList); \
#	m_p##class_name##FreeList = NULL; \
#} \
#} \
#}
##define GUI_DEFINITION_MEMORY_POOL(class_name) \
#	RwInt32 class_name::m_i##class_name##AddRef = 0; \
#	RwFreeList* class_name::m_p##class_name##FreeList = 0;

##endif//RENDERWARE

# #endif
