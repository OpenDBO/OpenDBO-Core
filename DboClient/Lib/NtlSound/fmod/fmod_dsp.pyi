# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/fmod/fmod_dsp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/fmod/fmod_dsp.h` (422 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ========================================================================================
# FMOD Core API - DSP header file.
# Copyright (c), Firelight Technologies Pty, Ltd. 2004-2024.
# 
# Use this header if you are wanting to develop your own DSP plugin to use with FMODs
# dsp system.  With this header you can make your own DSP plugin that FMOD can
# register and use.  See the documentation and examples on how to make a working plugin.
# 
# For more detail visit:
# https://fmod.com/docs/2.02/api/plugin-api-dsp.html
# =========================================================================================
# #ifndef _FMOD_DSP_H  (preprocessor? i barely know her)
_FMOD_DSP_H = True

from fmod_dsp_effects import *  # noqa: F403 (it is fine)

FMOD_DSP_STATE = struct FMOD_DSP_STATE
FMOD_DSP_BUFFER_ARRAY = struct FMOD_DSP_BUFFER_ARRAY
FMOD_COMPLEX = struct FMOD_COMPLEX

#
# DSP Constants
FMOD_PLUGIN_SDK_VERSION = 110
FMOD_DSP_GETPARAM_VALUESTR_LENGTH = 32

# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    FMOD_DSP_PROCESS_PERFORM,
    FMOD_DSP_PROCESS_QUERY

class FMOD_DSP_PAN_SURROUND_FLAGS(IntEnum):
    FMOD_DSP_PAN_SURROUND_DEFAULT = 0
    FMOD_DSP_PAN_SURROUND_ROTATION_NOT_BIASED = 1

    FMOD_DSP_PAN_SURROUND_FLAGS_FORCEINT = 65536

# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    FMOD_DSP_PARAMETER_TYPE_FLOAT,
    FMOD_DSP_PARAMETER_TYPE_INT,
    FMOD_DSP_PARAMETER_TYPE_BOOL,
    FMOD_DSP_PARAMETER_TYPE_DATA,

    FMOD_DSP_PARAMETER_TYPE_MAX,
    FMOD_DSP_PARAMETER_TYPE_FORCEINT = 65536

# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    FMOD_DSP_PARAMETER_FLOAT_MAPPING_TYPE_LINEAR,
    FMOD_DSP_PARAMETER_FLOAT_MAPPING_TYPE_AUTO,
    FMOD_DSP_PARAMETER_FLOAT_MAPPING_TYPE_PIECEWISE_LINEAR,

    FMOD_DSP_PARAMETER_FLOAT_MAPPING_TYPE_FORCEINT = 65536

# typedef enum
if True:  # scoped block (python does not have those, so here is an if)
    FMOD_DSP_PARAMETER_DATA_TYPE_USER = 0,
    FMOD_DSP_PARAMETER_DATA_TYPE_OVERALLGAIN = -1,
    FMOD_DSP_PARAMETER_DATA_TYPE_3DATTRIBUTES = -2,
    FMOD_DSP_PARAMETER_DATA_TYPE_SIDECHAIN = -3,
    FMOD_DSP_PARAMETER_DATA_TYPE_FFT = -4,
    FMOD_DSP_PARAMETER_DATA_TYPE_3DATTRIBUTES_MULTI = -5,
    FMOD_DSP_PARAMETER_DATA_TYPE_ATTENUATION_RANGE = -6,

#
# DSP Callbacks
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_CREATE_CALLBACK)                    (FMOD_DSP_STATE *dsp_state)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_RELEASE_CALLBACK)                   (FMOD_DSP_STATE *dsp_state)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_RESET_CALLBACK)                     (FMOD_DSP_STATE *dsp_state)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_READ_CALLBACK)                      (FMOD_DSP_STATE *dsp_state, float *inbuffer, float *outbuffer, unsigned int length, int inchannels, int *outchannels)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_PROCESS_CALLBACK)                   (FMOD_DSP_STATE *dsp_state, unsigned int length, const FMOD_DSP_BUFFER_ARRAY *inbufferarray, FMOD_DSP_BUFFER_ARRAY *outbufferarray, FMOD_BOOL inputsidle, FMOD_DSP_PROCESS_OPERATION op)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_SETPOSITION_CALLBACK)               (FMOD_DSP_STATE *dsp_state, unsigned int pos)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_SHOULDIPROCESS_CALLBACK)            (FMOD_DSP_STATE *dsp_state, FMOD_BOOL inputsidle, unsigned int length, FMOD_CHANNELMASK inmask, int inchannels, FMOD_SPEAKERMODE speakermode)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_SETPARAM_FLOAT_CALLBACK)            (FMOD_DSP_STATE *dsp_state, int index, float value)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_SETPARAM_INT_CALLBACK)              (FMOD_DSP_STATE *dsp_state, int index, int value)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_SETPARAM_BOOL_CALLBACK)             (FMOD_DSP_STATE *dsp_state, int index, FMOD_BOOL value)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_SETPARAM_DATA_CALLBACK)             (FMOD_DSP_STATE *dsp_state, int index, void *data, unsigned int length)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_GETPARAM_FLOAT_CALLBACK)            (FMOD_DSP_STATE *dsp_state, int index, float *value, char *valuestr)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_GETPARAM_INT_CALLBACK)              (FMOD_DSP_STATE *dsp_state, int index, int *value, char *valuestr)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_GETPARAM_BOOL_CALLBACK)             (FMOD_DSP_STATE *dsp_state, int index, FMOD_BOOL *value, char *valuestr)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_GETPARAM_DATA_CALLBACK)             (FMOD_DSP_STATE *dsp_state, int index, void **data, unsigned int *length, char *valuestr)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_SYSTEM_REGISTER_CALLBACK)           (FMOD_DSP_STATE *dsp_state)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_SYSTEM_DEREGISTER_CALLBACK)         (FMOD_DSP_STATE *dsp_state)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_SYSTEM_MIX_CALLBACK)                (FMOD_DSP_STATE *dsp_state, int stage)

#
# DSP Functions
# typedef void *      (F_CALL *FMOD_DSP_ALLOC_FUNC)                         (unsigned int size, FMOD_MEMORY_TYPE type, const char *sourcestr)
# typedef void *      (F_CALL *FMOD_DSP_REALLOC_FUNC)                       (void *ptr, unsigned int size, FMOD_MEMORY_TYPE type, const char *sourcestr)
# typedef void        (F_CALL *FMOD_DSP_FREE_FUNC)                          (void *ptr, FMOD_MEMORY_TYPE type, const char *sourcestr)
# typedef void        (F_CALL *FMOD_DSP_LOG_FUNC)                           (FMOD_DEBUG_FLAGS level, const char *file, int line, const char *function, const char *str, ...)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_GETSAMPLERATE_FUNC)                 (FMOD_DSP_STATE *dsp_state, int *rate)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_GETBLOCKSIZE_FUNC)                  (FMOD_DSP_STATE *dsp_state, unsigned int *blocksize)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_GETSPEAKERMODE_FUNC)                (FMOD_DSP_STATE *dsp_state, FMOD_SPEAKERMODE *speakermode_mixer, FMOD_SPEAKERMODE *speakermode_output)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_GETCLOCK_FUNC)                      (FMOD_DSP_STATE *dsp_state, unsigned long long *clock, unsigned int *offset, unsigned int *length)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_GETLISTENERATTRIBUTES_FUNC)         (FMOD_DSP_STATE *dsp_state, int *numlisteners, FMOD_3D_ATTRIBUTES *attributes)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_GETUSERDATA_FUNC)                   (FMOD_DSP_STATE *dsp_state, void **userdata)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_DFT_FFTREAL_FUNC)                   (FMOD_DSP_STATE *dsp_state, int size, const float *signal, FMOD_COMPLEX* dft, const float *window, int signalhop)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_DFT_IFFTREAL_FUNC)                  (FMOD_DSP_STATE *dsp_state, int size, const FMOD_COMPLEX *dft, float* signal, const float *window, int signalhop)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_PAN_SUMMONOMATRIX_FUNC)             (FMOD_DSP_STATE *dsp_state, FMOD_SPEAKERMODE sourceSpeakerMode, float lowFrequencyGain, float overallGain, float *matrix)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_PAN_SUMSTEREOMATRIX_FUNC)           (FMOD_DSP_STATE *dsp_state, FMOD_SPEAKERMODE sourceSpeakerMode, float pan, float lowFrequencyGain, float overallGain, int matrixHop, float *matrix)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_PAN_SUMSURROUNDMATRIX_FUNC)         (FMOD_DSP_STATE *dsp_state, FMOD_SPEAKERMODE sourceSpeakerMode, FMOD_SPEAKERMODE targetSpeakerMode, float direction, float extent, float rotation, float lowFrequencyGain, float overallGain, int matrixHop, float *matrix, FMOD_DSP_PAN_SURROUND_FLAGS flags)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_PAN_SUMMONOTOSURROUNDMATRIX_FUNC)   (FMOD_DSP_STATE *dsp_state, FMOD_SPEAKERMODE targetSpeakerMode, float direction, float extent, float lowFrequencyGain, float overallGain, int matrixHop, float *matrix)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_PAN_SUMSTEREOTOSURROUNDMATRIX_FUNC) (FMOD_DSP_STATE *dsp_state, FMOD_SPEAKERMODE targetSpeakerMode, float direction, float extent, float rotation, float lowFrequencyGain, float overallGain, int matrixHop, float *matrix)
# typedef FMOD_RESULT (F_CALL *FMOD_DSP_PAN_GETROLLOFFGAIN_FUNC)            (FMOD_DSP_STATE *dsp_state, FMOD_DSP_PAN_3D_ROLLOFF_TYPE rolloff, float distance, float mindistance, float maxdistance, float *gain)

#
# DSP Structures
@dataclass  # was a struct
class FMOD_DSP_BUFFER_ARRAY:
    self.numbuffers: "int" = None
    self.buffernumchannels: "int" = None
    self.bufferchannelmask: "FMOD_CHANNELMASK" = None
    self.buffers: "float" = None
    self.speakermode: "FMOD_SPEAKERMODE" = None

@dataclass  # was a struct
class FMOD_COMPLEX:
    self.real: "float" = None
    self.imag: "float" = None

@dataclass  # was a struct
class FMOD_DSP_PARAMETER_FLOAT_MAPPING_PIECEWISE_LINEAR:
    self.numpoints: "int" = None
    self.pointparamvalues: "float" = None
    self.pointpositions: "float" = None

@dataclass  # was a struct
class FMOD_DSP_PARAMETER_FLOAT_MAPPING:
    self.type: "FMOD_DSP_PARAMETER_FLOAT_MAPPING_TYPE" = None
    self.piecewiselinearmapping: "FMOD_DSP_PARAMETER_FLOAT_MAPPING_PIECEWISE_LINEAR" = None

@dataclass  # was a struct
class FMOD_DSP_PARAMETER_DESC_FLOAT:
    self.min: "float" = None
    self.max: "float" = None
    self.defaultval: "float" = None
    self.mapping: "FMOD_DSP_PARAMETER_FLOAT_MAPPING" = None

@dataclass  # was a struct
class FMOD_DSP_PARAMETER_DESC_INT:
    self.min: "int" = None
    self.max: "int" = None
    self.defaultval: "int" = None
    self.goestoinf: "FMOD_BOOL" = None
    const char* const* valuenames

@dataclass  # was a struct
class FMOD_DSP_PARAMETER_DESC_BOOL:
    self.defaultval: "FMOD_BOOL" = None
    const char* const* valuenames

@dataclass  # was a struct
class FMOD_DSP_PARAMETER_DESC_DATA:
    self.datatype: "int" = None

@dataclass  # was a struct
class FMOD_DSP_PARAMETER_DESC:
    self.type: "FMOD_DSP_PARAMETER_TYPE" = None
    self.name = [None] * 16  # was char[16]
    self.label = [None] * 16  # was char[16]
    self.description: "char" = None

    union
        floatdesc: "FMOD_DSP_PARAMETER_DESC_FLOAT" = None
        intdesc: "FMOD_DSP_PARAMETER_DESC_INT" = None
        booldesc: "FMOD_DSP_PARAMETER_DESC_BOOL" = None
        datadesc: "FMOD_DSP_PARAMETER_DESC_DATA" = None

@dataclass  # was a struct
class FMOD_DSP_PARAMETER_OVERALLGAIN:
    self.linear_gain: "float" = None
    self.linear_gain_additive: "float" = None

@dataclass  # was a struct
class FMOD_DSP_PARAMETER_3DATTRIBUTES:
    self.relative: "FMOD_3D_ATTRIBUTES" = None
    self.absolute: "FMOD_3D_ATTRIBUTES" = None

@dataclass  # was a struct
class FMOD_DSP_PARAMETER_3DATTRIBUTES_MULTI:
    self.numlisteners: "int" = None
    self.relative = [None] * FMOD_MAX_LISTENERS  # was FMOD_3D_ATTRIBUTES[FMOD_MAX_LISTENERS]
    self.weight = [None] * FMOD_MAX_LISTENERS  # was float[FMOD_MAX_LISTENERS]
    self.absolute: "FMOD_3D_ATTRIBUTES" = None

@dataclass  # was a struct
class FMOD_DSP_PARAMETER_ATTENUATION_RANGE:
    self.min: "float" = None
    self.max: "float" = None

@dataclass  # was a struct
class FMOD_DSP_PARAMETER_SIDECHAIN:
    self.sidechainenable: "FMOD_BOOL" = None

@dataclass  # was a struct
class FMOD_DSP_PARAMETER_FFT:
    self.length: "int" = None
    self.numchannels: "int" = None
    self.spectrum = [None] * 32  # was float[32]

@dataclass  # was a struct
class FMOD_DSP_DESCRIPTION:
    self.pluginsdkversion: "int" = None
    self.name = [None] * 32  # was char[32]
    self.version: "int" = None
    self.numinputbuffers: "int" = None
    self.numoutputbuffers: "int" = None
    self.create: "FMOD_DSP_CREATE_CALLBACK" = None
    self.release: "FMOD_DSP_RELEASE_CALLBACK" = None
    self.reset: "FMOD_DSP_RESET_CALLBACK" = None
    self.read: "FMOD_DSP_READ_CALLBACK" = None
    self.process: "FMOD_DSP_PROCESS_CALLBACK" = None
    self.setposition: "FMOD_DSP_SETPOSITION_CALLBACK" = None

    self.numparameters: "int" = None
    self.paramdesc: "FMOD_DSP_PARAMETER_DESC" = None
    self.setparameterfloat: "FMOD_DSP_SETPARAM_FLOAT_CALLBACK" = None
    self.setparameterint: "FMOD_DSP_SETPARAM_INT_CALLBACK" = None
    self.setparameterbool: "FMOD_DSP_SETPARAM_BOOL_CALLBACK" = None
    self.setparameterdata: "FMOD_DSP_SETPARAM_DATA_CALLBACK" = None
    self.getparameterfloat: "FMOD_DSP_GETPARAM_FLOAT_CALLBACK" = None
    self.getparameterint: "FMOD_DSP_GETPARAM_INT_CALLBACK" = None
    self.getparameterbool: "FMOD_DSP_GETPARAM_BOOL_CALLBACK" = None
    self.getparameterdata: "FMOD_DSP_GETPARAM_DATA_CALLBACK" = None
    self.shouldiprocess: "FMOD_DSP_SHOULDIPROCESS_CALLBACK" = None
    self.userdata: "void" = None

    self.sys_register: "FMOD_DSP_SYSTEM_REGISTER_CALLBACK" = None
    self.sys_deregister: "FMOD_DSP_SYSTEM_DEREGISTER_CALLBACK" = None
    self.sys_mix: "FMOD_DSP_SYSTEM_MIX_CALLBACK" = None


@dataclass  # was a struct
class FMOD_DSP_STATE_DFT_FUNCTIONS:
    self.fftreal: "FMOD_DSP_DFT_FFTREAL_FUNC" = None
    self.inversefftreal: "FMOD_DSP_DFT_IFFTREAL_FUNC" = None

@dataclass  # was a struct
class FMOD_DSP_STATE_PAN_FUNCTIONS:
    self.summonomatrix: "FMOD_DSP_PAN_SUMMONOMATRIX_FUNC" = None
    self.sumstereomatrix: "FMOD_DSP_PAN_SUMSTEREOMATRIX_FUNC" = None
    self.sumsurroundmatrix: "FMOD_DSP_PAN_SUMSURROUNDMATRIX_FUNC" = None
    self.summonotosurroundmatrix: "FMOD_DSP_PAN_SUMMONOTOSURROUNDMATRIX_FUNC" = None
    self.sumstereotosurroundmatrix: "FMOD_DSP_PAN_SUMSTEREOTOSURROUNDMATRIX_FUNC" = None
    self.getrolloffgain: "FMOD_DSP_PAN_GETROLLOFFGAIN_FUNC" = None

@dataclass  # was a struct
class FMOD_DSP_STATE_FUNCTIONS:
    self.alloc: "FMOD_DSP_ALLOC_FUNC" = None
    self.realloc: "FMOD_DSP_REALLOC_FUNC" = None
    self.free: "FMOD_DSP_FREE_FUNC" = None
    self.getsamplerate: "FMOD_DSP_GETSAMPLERATE_FUNC" = None
    self.getblocksize: "FMOD_DSP_GETBLOCKSIZE_FUNC" = None
    self.dft: "FMOD_DSP_STATE_DFT_FUNCTIONS" = None
    self.pan: "FMOD_DSP_STATE_PAN_FUNCTIONS" = None
    self.getspeakermode: "FMOD_DSP_GETSPEAKERMODE_FUNC" = None
    self.getclock: "FMOD_DSP_GETCLOCK_FUNC" = None
    self.getlistenerattributes: "FMOD_DSP_GETLISTENERATTRIBUTES_FUNC" = None
    self.log: "FMOD_DSP_LOG_FUNC" = None
    self.getuserdata: "FMOD_DSP_GETUSERDATA_FUNC" = None

@dataclass  # was a struct
class FMOD_DSP_STATE:
    self.instance: "void" = None
    self.plugindata: "void" = None
    self.channelmask: "FMOD_CHANNELMASK" = None
    self.source_speakermode: "FMOD_SPEAKERMODE" = None
    self.sidechaindata: "float" = None
    self.sidechainchannels: "int" = None
    self.functions: "FMOD_DSP_STATE_FUNCTIONS" = None
    self.systemobject: "int" = None

@dataclass  # was a struct
class FMOD_DSP_METERING_INFO:
    self.numsamples: "int" = None
    self.peaklevel = [None] * 32  # was float[32]
    self.rmslevel = [None] * 32  # was float[32]
    self.numchannels: "short" = None

#
# DSP Macros
FMOD_DSP_INIT_PARAMDESC_FLOAT = lambda _paramstruct, _name, _label, _description, _min, _max, _defaultval: None
memset(&(_paramstruct), 0, len(_paramstruct)); \
(_paramstruct).type = FMOD_DSP_PARAMETER_TYPE_FLOAT; \
strncpy((_paramstruct).name, _name, 15); \
strncpy((_paramstruct).label, _label, 15); \
(_paramstruct).description = _description; \
(_paramstruct).floatdesc.min = _min; \
(_paramstruct).floatdesc.max = _max; \
(_paramstruct).floatdesc.defaultval = _defaultval; \
(_paramstruct).floatdesc.mapping.type = FMOD_DSP_PARAMETER_FLOAT_MAPPING_TYPE_AUTO

FMOD_DSP_INIT_PARAMDESC_FLOAT_WITH_MAPPING = lambda _paramstruct, _name, _label, _description, _defaultval, _values, _positions: ;
memset(&(_paramstruct), 0, len(_paramstruct)); \
(_paramstruct).type = FMOD_DSP_PARAMETER_TYPE_FLOAT; \
strncpy((_paramstruct).name, _name , 15); \
strncpy((_paramstruct).label, _label, 15); \
(_paramstruct).description = _description; \
(_paramstruct).floatdesc.min = _values[0]; \
(_paramstruct).floatdesc.max = _values[len(_values) / len(float) - 1]; \
(_paramstruct).floatdesc.defaultval = _defaultval; \
(_paramstruct).floatdesc.mapping.type = FMOD_DSP_PARAMETER_FLOAT_MAPPING_TYPE_PIECEWISE_LINEAR; \
(_paramstruct).floatdesc.mapping.piecewiselinearmapping.numpoints = len(_values) / len(float); \
(_paramstruct).floatdesc.mapping.piecewiselinearmapping.pointparamvalues = _values; \
(_paramstruct).floatdesc.mapping.piecewiselinearmapping.pointpositions = _positions

FMOD_DSP_INIT_PARAMDESC_INT = lambda _paramstruct, _name, _label, _description, _min, _max, _defaultval, _goestoinf, _valuenames: None
memset(&(_paramstruct), 0, len(_paramstruct)); \
(_paramstruct).type = FMOD_DSP_PARAMETER_TYPE_INT; \
strncpy((_paramstruct).name, _name , 15); \
strncpy((_paramstruct).label, _label, 15); \
(_paramstruct).description = _description; \
(_paramstruct).intdesc.min = _min; \
(_paramstruct).intdesc.max = _max; \
(_paramstruct).intdesc.defaultval = _defaultval; \
(_paramstruct).intdesc.goestoinf = _goestoinf; \
(_paramstruct).intdesc.valuenames = _valuenames

FMOD_DSP_INIT_PARAMDESC_INT_ENUMERATED = lambda _paramstruct, _name, _label, _description, _defaultval, _valuenames: None
memset(&(_paramstruct), 0, len(_paramstruct)); \
(_paramstruct).type = FMOD_DSP_PARAMETER_TYPE_INT; \
strncpy((_paramstruct).name, _name , 15); \
strncpy((_paramstruct).label, _label, 15); \
(_paramstruct).description = _description; \
(_paramstruct).intdesc.min = 0; \
(_paramstruct).intdesc.max = len(_valuenames) / len(char*) - 1; \
(_paramstruct).intdesc.defaultval = _defaultval; \
(_paramstruct).intdesc.goestoinf = False; \
(_paramstruct).intdesc.valuenames = _valuenames

FMOD_DSP_INIT_PARAMDESC_BOOL = lambda _paramstruct, _name, _label, _description, _defaultval, _valuenames: None
memset(&(_paramstruct), 0, len(_paramstruct)); \
(_paramstruct).type = FMOD_DSP_PARAMETER_TYPE_BOOL; \
strncpy((_paramstruct).name, _name , 15); \
strncpy((_paramstruct).label, _label, 15); \
(_paramstruct).description = _description; \
(_paramstruct).booldesc.defaultval = _defaultval; \
(_paramstruct).booldesc.valuenames = _valuenames

FMOD_DSP_INIT_PARAMDESC_DATA = lambda _paramstruct, _name, _label, _description, _datatype: None
memset(&(_paramstruct), 0, len(_paramstruct)); \
(_paramstruct).type = FMOD_DSP_PARAMETER_TYPE_DATA; \
strncpy((_paramstruct).name, _name , 15); \
strncpy((_paramstruct).label, _label, 15); \
(_paramstruct).description = _description; \
(_paramstruct).datadesc.datatype = _datatype

FMOD_DSP_ALLOC = lambda _state, _size: None
(_state).functions.alloc(_size, FMOD_MEMORY_NORMAL, __FILE__)
FMOD_DSP_REALLOC = lambda _state, _ptr, _size: None
(_state).functions.realloc(_ptr, _size, FMOD_MEMORY_NORMAL, __FILE__)
FMOD_DSP_FREE = lambda _state, _ptr: None
(_state).functions.free(_ptr, FMOD_MEMORY_NORMAL, __FILE__)
FMOD_DSP_LOG = lambda _state, _level, _location, _format, ...: None
(_state).functions.log(_level, __FILE__, __LINE__, _location, _format, __VA_ARGS__)
FMOD_DSP_GETSAMPLERATE = lambda _state, _rate: None
(_state).functions.getsamplerate(_state, _rate)
FMOD_DSP_GETBLOCKSIZE = lambda _state, _blocksize: None
(_state).functions.getblocksize(_state, _blocksize)
FMOD_DSP_GETSPEAKERMODE = lambda _state, _speakermodemix, _speakermodeout: None
(_state).functions.getspeakermode(_state, _speakermodemix, _speakermodeout)
FMOD_DSP_GETCLOCK = lambda _state, _clock, _offset, _length: None
(_state).functions.getclock(_state, _clock, _offset, _length)
FMOD_DSP_GETLISTENERATTRIBUTES = lambda _state, _numlisteners, _attributes: None
(_state).functions.getlistenerattributes(_state, _numlisteners, _attributes)
FMOD_DSP_GETUSERDATA = lambda _state, _userdata: None
(_state).functions.getuserdata(_state, _userdata)
FMOD_DSP_DFT_FFTREAL = lambda _state, _size, _signal, _dft, _window, _signalhop: None
(_state).functions.dft.fftreal(_state, _size, _signal, _dft, _window, _signalhop)
FMOD_DSP_DFT_IFFTREAL = lambda _state, _size, _dft, _signal, _window, _signalhop: None
(_state).functions.dft.inversefftreal(_state, _size, _dft, _signal, _window, _signalhop)
FMOD_DSP_PAN_SUMMONOMATRIX = lambda _state, _sourcespeakermode, _lowfrequencygain, _overallgain, _matrix: None
(_state).functions.pan.summonomatrix(_state, _sourcespeakermode, _lowfrequencygain, _overallgain, _matrix)
FMOD_DSP_PAN_SUMSTEREOMATRIX = lambda _state, _sourcespeakermode, _pan, _lowfrequencygain, _overallgain, _matrixhop, _matrix: None
(_state).functions.pan.sumstereomatrix(_state, _sourcespeakermode, _pan, _lowfrequencygain, _overallgain, _matrixhop, _matrix)
FMOD_DSP_PAN_SUMSURROUNDMATRIX = lambda _state, _sourcespeakermode, _targetspeakermode, _direction, _extent, _rotation, _lowfrequencygain, _overallgain, _matrixhop, _matrix, _flags: None
(_state).functions.pan.sumsurroundmatrix(_state, _sourcespeakermode, _targetspeakermode, _direction, _extent, _rotation, _lowfrequencygain, _overallgain, _matrixhop, _matrix, _flags)
FMOD_DSP_PAN_SUMMONOTOSURROUNDMATRIX = lambda _state, _targetspeakermode, _direction, _extent, _lowfrequencygain, _overallgain, _matrixhop, _matrix: None
(_state).functions.pan.summonotosurroundmatrix(_state, _targetspeakermode, _direction, _extent, _lowfrequencygain, _overallgain, _matrixhop, _matrix)
FMOD_DSP_PAN_SUMSTEREOTOSURROUNDMATRIX = lambda _state, _targetspeakermode, _direction, _extent, _rotation, _lowfrequencygain, _overallgain, matrixhop, _matrix: None
(_state).functions.pan.sumstereotosurroundmatrix(_state, _targetspeakermode, _direction, _extent, _rotation, _lowfrequencygain, _overallgain, matrixhop, _matrix)
FMOD_DSP_PAN_GETROLLOFFGAIN = lambda _state, _rolloff, _distance, _mindistance, _maxdistance, _gain: None
(_state).functions.pan.getrolloffgain(_state, _rolloff, _distance, _mindistance, _maxdistance, _gain)

# #endif
