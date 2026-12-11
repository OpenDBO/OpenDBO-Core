# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_precomp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlGui/gui_precomp.h` (146 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: precomp.h,v 1.10 2001/12/14 02:39:57 plasmoid Exp $
#
# ------------------------------------------------------------------------
# ClanLib, the platform independent game SDK.
#
# This library is distributed under the GNU LIBRARY GENERAL PUBLIC LICENSE
# version 2. See COPYING for details.
#
# For a total list of contributers see CREDITS.
#
# ------------------------------------------------------------------------

# #ifndef __GUI_PRECOMP_H__  (preprocessor? i barely know her)
__GUI_PRECOMP_H__ = True

# #ifndef WINVER				// Windows 95 및 Windows NT 4 이후 버전에서만 기능을 사용할 수 있습니다.
WINVER = 0x0500 // Windows 98과 Windows 2000 이후 버전에 맞도록 적합한 값으로 변경해 주십시오.
# #endif

# #ifndef _WIN32_WINNT		// Windows NT 4 이후 버전에서만 기능을 사용할 수 있습니다.
_WIN32_WINNT = 0x0500 // Windows 98과 Windows 2000 이후 버전에 맞도록 적합한 값으로 변경해 주십시오.
# #endif

# window
import windows  # surely this is on PyPI
import windowsx  # surely this is on PyPI
import winuser  # surely this is on PyPI
import tchar  # surely this is on PyPI
import imm  # surely this is on PyPI
import usp10  # surely this is on PyPI
import dimm  # surely this is on PyPI

# standard
import stdio  # surely this is on PyPI
import iostream  # surely this is on PyPI
import time  # surely this is on PyPI
import cstring  # surely this is on PyPI
import cstdlib  # surely this is on PyPI
import cctype  # surely this is on PyPI
import fcntl  # surely this is on PyPI
import io  # surely this is on PyPI
import assert  # surely this is on PyPI
import mmsystem  # surely this is on PyPI
import strsafe  # surely this is on PyPI
import stddef  # surely this is on PyPI
import stdlib  # surely this is on PyPI

# stl
import string  # surely this is on PyPI
import map  # surely this is on PyPI
import list  # surely this is on PyPI
import unordered_map  # surely this is on PyPI
import vector  # surely this is on PyPI
import deque  # surely this is on PyPI
import stack  # surely this is on PyPI
import set  # surely this is on PyPI

# renderware
import rwcore  # surely this is on PyPI
import rwplcore  # surely this is on PyPI

import rpworld  # surely this is on PyPI
import rpusrdat  # surely this is on PyPI
import rphanim  # surely this is on PyPI
import rpskin  # surely this is on PyPI
import rpmatfx  # surely this is on PyPI
import rphanim  # surely this is on PyPI
import rpprtstd  # surely this is on PyPI
import rpprtadv  # surely this is on PyPI
import rpuvanim  # surely this is on PyPI
import rpusrdat  # surely this is on PyPI
import rptoon  # surely this is on PyPI
import rpcollis  # surely this is on PyPI
import rpid  # surely this is on PyPI

import rtanim  # surely this is on PyPI
import rtfsyst  # surely this is on PyPI
import rtanim  # surely this is on PyPI
import rtquat  # surely this is on PyPI
import rtpick  # surely this is on PyPI
import rtray  # surely this is on PyPI
import rtdict  # surely this is on PyPI
import rtslerp  # surely this is on PyPI
import rtimport  # surely this is on PyPI
import rtintsec  # surely this is on PyPI
import rtpng  # surely this is on PyPI
import rtbmp  # surely this is on PyPI
import rtcharse  # surely this is on PyPI

# direct-x
import d3d9  # surely this is on PyPI
import d3dx9math  # surely this is on PyPI

#: gui frame work
from gui_guimanager import *  # noqa: F403 (it is fine)
from gui_setupgui import *  # noqa: F403 (it is fine)
from gui_componentmanager import *  # noqa: F403 (it is fine)
from gui_surfacemanager import *  # noqa: F403 (it is fine)
from gui_resourcemanager import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)

#: component
from gui_frame import *  # noqa: F403 (it is fine)
from gui_panel import *  # noqa: F403 (it is fine)
from gui_anipanel import *  # noqa: F403 (it is fine)
from gui_button import *  # noqa: F403 (it is fine)
from gui_scrollbar import *  # noqa: F403 (it is fine)
from gui_sliderbar import *  # noqa: F403 (it is fine)
from gui_inputbox import *  # noqa: F403 (it is fine)
from gui_outputbox import *  # noqa: F403 (it is fine)
from gui_hypertextbox import *  # noqa: F403 (it is fine)
from gui_dialog import *  # noqa: F403 (it is fine)
from gui_progressbar import *  # noqa: F403 (it is fine)
from gui_staticbox import *  # noqa: F403 (it is fine)
from gui_mdstaticbox import *  # noqa: F403 (it is fine)
from gui_htmlbox import *  # noqa: F403 (it is fine)
from gui_listbox import *  # noqa: F403 (it is fine)
from gui_balloon import *  # noqa: F403 (it is fine)
from gui_tooltip import *  # noqa: F403 (it is fine)
from gui_combobox import *  # noqa: F403 (it is fine)
from gui_tabbutton import *  # noqa: F403 (it is fine)
from gui_html_doc import *  # noqa: F403 (it is fine)
from gui_flash import *  # noqa: F403 (it is fine)
from gui_particle import *  # noqa: F403 (it is fine)
from gui_particlebox import *  # noqa: F403 (it is fine)

from gui_globalcomponent import *  # noqa: F403 (it is fine)

from gui_dynamicoutline import *  # noqa: F403 (it is fine)
from gui_effect_radar import *  # noqa: F403 (it is fine)
from gui_effect_flicker import *  # noqa: F403 (it is fine)
from gui_effect_path_chase import *  # noqa: F403 (it is fine)

# resource manager
from gui_font import *  # noqa: F403 (it is fine)
from gui_fontmanager import *  # noqa: F403 (it is fine)
from gui_texture import *  # noqa: F403 (it is fine)
from gui_texturemanager import *  # noqa: F403 (it is fine)

# Util Function
from GuiUtil import *  # noqa: F403 (it is fine)

# #endif
