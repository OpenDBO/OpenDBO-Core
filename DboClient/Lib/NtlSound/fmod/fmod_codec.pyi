# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/fmod/fmod_codec.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/fmod/fmod_codec.h` (137 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ========================================================================================
# FMOD Core API - Codec development header file.
# Copyright (c), Firelight Technologies Pty, Ltd. 2004-2024.
# 
# Use this header if you are wanting to develop your own file format plugin to use with
# FMOD's codec system.  With this header you can make your own fileformat plugin that FMOD
# can register and use.  See the documentation and examples on how to make a working
# plugin.
# 
# For more detail visit:
# https://fmod.com/docs/2.02/api/core-api.html
# ========================================================================================
# #ifndef _FMOD_CODEC_H  (preprocessor? i barely know her)
_FMOD_CODEC_H = True

#
# Codec types
FMOD_CODEC_STATE = struct FMOD_CODEC_STATE
FMOD_CODEC_WAVEFORMAT = struct FMOD_CODEC_WAVEFORMAT

#
# Codec constants
FMOD_CODEC_PLUGIN_VERSION = 1

FMOD_CODEC_SEEK_METHOD = int
FMOD_CODEC_SEEK_METHOD_SET = 0
FMOD_CODEC_SEEK_METHOD_CURRENT = 1
FMOD_CODEC_SEEK_METHOD_END = 2

#
# Codec callbacks
# typedef FMOD_RESULT (F_CALLBACK *FMOD_CODEC_OPEN_CALLBACK)         (FMOD_CODEC_STATE *codec_state, FMOD_MODE usermode, FMOD_CREATESOUNDEXINFO *userexinfo)
# typedef FMOD_RESULT (F_CALLBACK *FMOD_CODEC_CLOSE_CALLBACK)        (FMOD_CODEC_STATE *codec_state)
# typedef FMOD_RESULT (F_CALLBACK *FMOD_CODEC_READ_CALLBACK)         (FMOD_CODEC_STATE *codec_state, void *buffer, unsigned int samples_in, unsigned int *samples_out)
# typedef FMOD_RESULT (F_CALLBACK *FMOD_CODEC_GETLENGTH_CALLBACK)    (FMOD_CODEC_STATE *codec_state, unsigned int *length, FMOD_TIMEUNIT lengthtype)
# typedef FMOD_RESULT (F_CALLBACK *FMOD_CODEC_SETPOSITION_CALLBACK)  (FMOD_CODEC_STATE *codec_state, int subsound, unsigned int position, FMOD_TIMEUNIT postype)
# typedef FMOD_RESULT (F_CALLBACK *FMOD_CODEC_GETPOSITION_CALLBACK)  (FMOD_CODEC_STATE *codec_state, unsigned int *position, FMOD_TIMEUNIT postype)
# typedef FMOD_RESULT (F_CALLBACK *FMOD_CODEC_SOUNDCREATE_CALLBACK)  (FMOD_CODEC_STATE *codec_state, int subsound, FMOD_SOUND *sound)
# typedef FMOD_RESULT (F_CALLBACK *FMOD_CODEC_GETWAVEFORMAT_CALLBACK)(FMOD_CODEC_STATE *codec_state, int index, FMOD_CODEC_WAVEFORMAT *waveformat)

#
# Codec functions
# typedef FMOD_RESULT (F_CALLBACK *FMOD_CODEC_METADATA_FUNC)         (FMOD_CODEC_STATE *codec_state, FMOD_TAGTYPE tagtype, char *name, void *data, unsigned int datalen, FMOD_TAGDATATYPE datatype, int unique)
# typedef void *      (F_CALLBACK *FMOD_CODEC_ALLOC_FUNC)            (unsigned int size, unsigned int align, const char *file, int line)
# typedef void        (F_CALLBACK *FMOD_CODEC_FREE_FUNC)             (void *ptr, const char *file, int line)
# typedef void        (F_CALLBACK *FMOD_CODEC_LOG_FUNC)              (FMOD_DEBUG_FLAGS level, const char *file, int line, const char *function, const char *string, ...)

# typedef FMOD_RESULT (F_CALLBACK *FMOD_CODEC_FILE_READ_FUNC)        (FMOD_CODEC_STATE *codec_state, void *buffer, unsigned int sizebytes, unsigned int *bytesread)
# typedef FMOD_RESULT (F_CALLBACK *FMOD_CODEC_FILE_SEEK_FUNC)        (FMOD_CODEC_STATE *codec_state, unsigned int pos, FMOD_CODEC_SEEK_METHOD method)
# typedef FMOD_RESULT (F_CALLBACK *FMOD_CODEC_FILE_TELL_FUNC)        (FMOD_CODEC_STATE *codec_state, unsigned int *pos)
# typedef FMOD_RESULT (F_CALLBACK *FMOD_CODEC_FILE_SIZE_FUNC)        (FMOD_CODEC_STATE *codec_state, unsigned int *size)

#
# Codec structures
@dataclass  # was a struct
class FMOD_CODEC_DESCRIPTION:
    self.apiversion: "int" = None
    self.name: "char" = None
    self.version: "int" = None
    self.defaultasstream: "int" = None
    self.timeunits: "FMOD_TIMEUNIT" = None
    self.open: "FMOD_CODEC_OPEN_CALLBACK" = None
    self.close: "FMOD_CODEC_CLOSE_CALLBACK" = None
    self.read: "FMOD_CODEC_READ_CALLBACK" = None
    self.getlength: "FMOD_CODEC_GETLENGTH_CALLBACK" = None
    self.setposition: "FMOD_CODEC_SETPOSITION_CALLBACK" = None
    self.getposition: "FMOD_CODEC_GETPOSITION_CALLBACK" = None
    self.soundcreate: "FMOD_CODEC_SOUNDCREATE_CALLBACK" = None
    self.getwaveformat: "FMOD_CODEC_GETWAVEFORMAT_CALLBACK" = None

@dataclass  # was a struct
class FMOD_CODEC_WAVEFORMAT:
    self.name: "char" = None
    self.format: "FMOD_SOUND_FORMAT" = None
    self.channels: "int" = None
    self.frequency: "int" = None
    self.lengthbytes: "int" = None
    self.lengthpcm: "int" = None
    self.pcmblocksize: "int" = None
    self.loopstart: "int" = None
    self.loopend: "int" = None
    self.mode: "FMOD_MODE" = None
    self.channelmask: "FMOD_CHANNELMASK" = None
    self.channelorder: "FMOD_CHANNELORDER" = None
    self.peakvolume: "float" = None

@dataclass  # was a struct
class FMOD_CODEC_STATE_FUNCTIONS:
    self.metadata: "FMOD_CODEC_METADATA_FUNC" = None
    self.alloc: "FMOD_CODEC_ALLOC_FUNC" = None
    self.free: "FMOD_CODEC_FREE_FUNC" = None
    self.log: "FMOD_CODEC_LOG_FUNC" = None
    self.read: "FMOD_CODEC_FILE_READ_FUNC" = None
    self.seek: "FMOD_CODEC_FILE_SEEK_FUNC" = None
    self.tell: "FMOD_CODEC_FILE_TELL_FUNC" = None
    self.size: "FMOD_CODEC_FILE_SIZE_FUNC" = None

@dataclass  # was a struct
class FMOD_CODEC_STATE:
    self.plugindata: "void" = None
    self.waveformat: "FMOD_CODEC_WAVEFORMAT" = None
    self.functions: "FMOD_CODEC_STATE_FUNCTIONS" = None
    self.numsubsounds: "int" = None

#
# Codec macros
FMOD_CODEC_METADATA = lambda _state, _tagtype, _name, _data, _datalen, _datatype, _unique: None
(_state).functions.metadata(_state, _tagtype, _name, _data, _datalen, _datatype, _unique)
FMOD_CODEC_ALLOC = lambda _state, _size, _align: None
(_state).functions.alloc(_size, _align, __FILE__, __LINE__)
FMOD_CODEC_FREE = lambda _state, _ptr: None
(_state).functions.free(_ptr, __FILE__, __LINE__)
FMOD_CODEC_LOG = lambda _state, _level, _location, _format, ...: None
(_state).functions.log(_level, __FILE__, __LINE__, _location, _format, __VA_ARGS__)
FMOD_CODEC_FILE_READ = lambda _state, _buffer, _sizebytes, _bytesread: None
(_state).functions.read(_state, _buffer, _sizebytes, _bytesread)
FMOD_CODEC_FILE_SEEK = lambda _state, _pos, _method: None
(_state).functions.seek(_state, _pos, _method)
FMOD_CODEC_FILE_TELL = lambda _state, _pos: None
(_state).functions.tell(_state, _pos)
FMOD_CODEC_FILE_SIZE = lambda _state, _size: None
(_state).functions.size(_state, _size)

# #endif
