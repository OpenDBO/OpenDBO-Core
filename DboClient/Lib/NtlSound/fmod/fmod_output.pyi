# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/fmod/fmod_output.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/fmod/fmod_output.h` (123 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ========================================================================================
# FMOD Core API - output development header file.
# Copyright (c), Firelight Technologies Pty, Ltd. 2004-2024.
# 
# Use this header if you are wanting to develop your own output plugin to use with
# FMOD's output system.  With this header you can make your own output plugin that FMOD
# can register and use.  See the documentation and examples on how to make a working
# plugin.
# 
# For more detail visit:
# https://fmod.com/docs/2.02/api/plugin-api-output.html
# ========================================================================================
# #ifndef _FMOD_OUTPUT_H  (preprocessor? i barely know her)
_FMOD_OUTPUT_H = True

FMOD_OUTPUT_STATE = struct FMOD_OUTPUT_STATE
FMOD_OUTPUT_OBJECT3DINFO = struct FMOD_OUTPUT_OBJECT3DINFO

#
# Output constants
FMOD_OUTPUT_PLUGIN_VERSION = 5

FMOD_OUTPUT_METHOD = unsigned int
FMOD_OUTPUT_METHOD_MIX_DIRECT = 0
FMOD_OUTPUT_METHOD_MIX_BUFFERED = 1

#
# Output callbacks
# typedef FMOD_RESULT (F_CALL *FMOD_OUTPUT_GETNUMDRIVERS_CALLBACK)    (FMOD_OUTPUT_STATE *output_state, int *numdrivers)
# typedef FMOD_RESULT (F_CALL *FMOD_OUTPUT_GETDRIVERINFO_CALLBACK)    (FMOD_OUTPUT_STATE *output_state, int id, char *name, int namelen, FMOD_GUID *guid, int *systemrate, FMOD_SPEAKERMODE *speakermode, int *speakermodechannels)
# typedef FMOD_RESULT (F_CALL *FMOD_OUTPUT_INIT_CALLBACK)             (FMOD_OUTPUT_STATE *output_state, int selecteddriver, FMOD_INITFLAGS flags, int *outputrate, FMOD_SPEAKERMODE *speakermode, int *speakermodechannels, FMOD_SOUND_FORMAT *outputformat, int dspbufferlength, int *dspnumbuffers, int *dspnumadditionalbuffers, void *extradriverdata)
# typedef FMOD_RESULT (F_CALL *FMOD_OUTPUT_START_CALLBACK)            (FMOD_OUTPUT_STATE *output_state)
# typedef FMOD_RESULT (F_CALL *FMOD_OUTPUT_STOP_CALLBACK)             (FMOD_OUTPUT_STATE *output_state)
# typedef FMOD_RESULT (F_CALL *FMOD_OUTPUT_CLOSE_CALLBACK)            (FMOD_OUTPUT_STATE *output_state)
# typedef FMOD_RESULT (F_CALL *FMOD_OUTPUT_UPDATE_CALLBACK)           (FMOD_OUTPUT_STATE *output_state)
# typedef FMOD_RESULT (F_CALL *FMOD_OUTPUT_GETHANDLE_CALLBACK)        (FMOD_OUTPUT_STATE *output_state, void **handle)
# typedef FMOD_RESULT (F_CALL *FMOD_OUTPUT_MIXER_CALLBACK)            (FMOD_OUTPUT_STATE *output_state)
# typedef FMOD_RESULT (F_CALL *FMOD_OUTPUT_OBJECT3DGETINFO_CALLBACK)  (FMOD_OUTPUT_STATE *output_state, int *maxhardwareobjects)
# typedef FMOD_RESULT (F_CALL *FMOD_OUTPUT_OBJECT3DALLOC_CALLBACK)    (FMOD_OUTPUT_STATE *output_state, void **object3d)
# typedef FMOD_RESULT (F_CALL *FMOD_OUTPUT_OBJECT3DFREE_CALLBACK)     (FMOD_OUTPUT_STATE *output_state, void *object3d)
# typedef FMOD_RESULT (F_CALL *FMOD_OUTPUT_OBJECT3DUPDATE_CALLBACK)   (FMOD_OUTPUT_STATE *output_state, void *object3d, const FMOD_OUTPUT_OBJECT3DINFO *info)
# typedef FMOD_RESULT (F_CALL *FMOD_OUTPUT_OPENPORT_CALLBACK)         (FMOD_OUTPUT_STATE *output_state, FMOD_PORT_TYPE portType, FMOD_PORT_INDEX portIndex, int *portId, int *portRate, int *portChannels, FMOD_SOUND_FORMAT *portFormat)
# typedef FMOD_RESULT (F_CALL *FMOD_OUTPUT_CLOSEPORT_CALLBACK)        (FMOD_OUTPUT_STATE *output_state, int portId)
# typedef FMOD_RESULT (F_CALL *FMOD_OUTPUT_DEVICELISTCHANGED_CALLBACK)(FMOD_OUTPUT_STATE *output_state)

#
# Output functions
# typedef FMOD_RESULT (F_CALL *FMOD_OUTPUT_READFROMMIXER_FUNC)        (FMOD_OUTPUT_STATE *output_state, void *buffer, unsigned int length)
# typedef FMOD_RESULT (F_CALL *FMOD_OUTPUT_COPYPORT_FUNC)             (FMOD_OUTPUT_STATE *output_state, int portId, void *buffer, unsigned int length)
# typedef FMOD_RESULT (F_CALL *FMOD_OUTPUT_REQUESTRESET_FUNC)         (FMOD_OUTPUT_STATE *output_state)
# typedef void *      (F_CALL *FMOD_OUTPUT_ALLOC_FUNC)                (unsigned int size, unsigned int align, const char *file, int line)
# typedef void        (F_CALL *FMOD_OUTPUT_FREE_FUNC)                 (void *ptr, const char *file, int line)
# typedef void        (F_CALL *FMOD_OUTPUT_LOG_FUNC)                  (FMOD_DEBUG_FLAGS level, const char *file, int line, const char *function, const char *string, ...)

#
# Output structures
@dataclass  # was a struct
class FMOD_OUTPUT_DESCRIPTION:
    self.apiversion: "int" = None
    self.name: "char" = None
    self.version: "int" = None
    self.method: "FMOD_OUTPUT_METHOD" = None
    self.getnumdrivers: "FMOD_OUTPUT_GETNUMDRIVERS_CALLBACK" = None
    self.getdriverinfo: "FMOD_OUTPUT_GETDRIVERINFO_CALLBACK" = None
    self.init: "FMOD_OUTPUT_INIT_CALLBACK" = None
    self.start: "FMOD_OUTPUT_START_CALLBACK" = None
    self.stop: "FMOD_OUTPUT_STOP_CALLBACK" = None
    self.close: "FMOD_OUTPUT_CLOSE_CALLBACK" = None
    self.update: "FMOD_OUTPUT_UPDATE_CALLBACK" = None
    self.gethandle: "FMOD_OUTPUT_GETHANDLE_CALLBACK" = None
    self.mixer: "FMOD_OUTPUT_MIXER_CALLBACK" = None
    self.object3dgetinfo: "FMOD_OUTPUT_OBJECT3DGETINFO_CALLBACK" = None
    self.object3dalloc: "FMOD_OUTPUT_OBJECT3DALLOC_CALLBACK" = None
    self.object3dfree: "FMOD_OUTPUT_OBJECT3DFREE_CALLBACK" = None
    self.object3dupdate: "FMOD_OUTPUT_OBJECT3DUPDATE_CALLBACK" = None
    self.openport: "FMOD_OUTPUT_OPENPORT_CALLBACK" = None
    self.closeport: "FMOD_OUTPUT_CLOSEPORT_CALLBACK" = None
    self.devicelistchanged: "FMOD_OUTPUT_DEVICELISTCHANGED_CALLBACK" = None

@dataclass  # was a struct
class FMOD_OUTPUT_STATE:
    self.plugindata: "void" = None
    self.readfrommixer: "FMOD_OUTPUT_READFROMMIXER_FUNC" = None
    self.alloc: "FMOD_OUTPUT_ALLOC_FUNC" = None
    self.free: "FMOD_OUTPUT_FREE_FUNC" = None
    self.log: "FMOD_OUTPUT_LOG_FUNC" = None
    self.copyport: "FMOD_OUTPUT_COPYPORT_FUNC" = None
    self.requestreset: "FMOD_OUTPUT_REQUESTRESET_FUNC" = None

@dataclass  # was a struct
class FMOD_OUTPUT_OBJECT3DINFO:
    self.buffer: "float" = None
    self.bufferlength: "int" = None
    self.position: "FMOD_VECTOR" = None
    self.gain: "float" = None
    self.spread: "float" = None
    self.priority: "float" = None

#
# Output macros
FMOD_OUTPUT_READFROMMIXER = lambda _state, _buffer, _length: None
(_state).readfrommixer(_state, _buffer, _length)
FMOD_OUTPUT_ALLOC = lambda _state, _size, _align: None
(_state).alloc(_size, _align, __FILE__, __LINE__)
FMOD_OUTPUT_FREE = lambda _state, _ptr: None
(_state).free(_ptr, __FILE__, __LINE__)
FMOD_OUTPUT_LOG = lambda _state, _level, _location, _format, ...: None
(_state).log(_level, __FILE__, __LINE__, _location, _format, ##__VA_ARGS__)
FMOD_OUTPUT_COPYPORT = lambda _state, _id, _buffer, _length: None
(_state).copyport(_state, _id, _buffer, _length)
FMOD_OUTPUT_REQUESTRESET = lambda _state: None
(_state).requestreset(_state)

# #endif /* _FMOD_OUTPUT_H */
