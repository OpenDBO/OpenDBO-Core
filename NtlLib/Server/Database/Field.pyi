# -*- coding: utf-8 -*-
"""
NtlLib/Server/Database/Field.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/Database/Field.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __FIELD_H__  (preprocessor? i barely know her)
__FIELD_H__ = True

class Field:
    # public:  (we are all consenting adults here)

    def SetValue(self, value) -> None:
        mValue = value

    def GetString(self) -> "char":
        return mValue ? mValue : ""
    def GetFloat(self) -> "float":
        return mValue ? float(atof(mValue)) : 0
    def GetBool(self) -> "bool":
        return mValue ? atoi(mValue) > 0 : False
    def GetBYTE(self) -> "BYTE":
        return mValue ? BYTE(atol(mValue)) : 0
    def GetWORD(self) -> "WORD":
        return mValue ? WORD(atol(mValue)) : 0
    def GetINT(self) -> "int":
        return mValue ? int(atol(mValue)) : 0
    def GetUInt32(self) -> "int":
        return mValue ? int(atoll(mValue)) : 0
    def GetDWORD(self) -> "DWORD":
        return mValue ? DWORD(atoll(mValue)) : 0
    def GetUInt64(self) -> "UINT64":
        if mValue:
            value: "UINT64" = None
            sscanf_s(mValue, "%llu", value)
            return value
        else:
            return 0

    # private:  (we are all consenting adults here)
    self.mValue: "char" = None

# #endif
