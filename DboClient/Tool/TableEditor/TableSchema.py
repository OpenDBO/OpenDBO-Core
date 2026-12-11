# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/TableSchema.py

Python module, lovingly hand-ported from `DboClient/Tool/TableEditor/TableSchema.cpp` (361 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from pch import *  # noqa: F403 (it is fine)
from TableSchema import *  # noqa: F403 (it is fine)

import vector  # surely this is on PyPI

class Anonymous:  # namespace (namespaces are just classes if you squint)

    # A small generic JSON value tree -- object/array/string/number/bool/null.
    # Deliberately minimal: no streaming, no error recovery beyond "parsing
    # stops and we report failure." That's fine here because these files are
    # short (a few hundred fields at most) and only ever hand-edited or
    # produced by us.
    @dataclass  # was a struct
    class SJsonValue:
        class EType(IntEnum):
            Null = auto()
            Bool = auto()
            Number = auto()
            String = auto()
            Array = auto()
            Object = auto()

        self.b = False
        self.num = 0
        self.str: "CStringW" = None
        self.arr: "list" = None
        list> obj

        def Find(self, pszKey) -> "SJsonValue":
            for kv in obj:
                if kv.first == pszKey:
                    return &kv.second
            return None

    class CJsonParser:
        # public:  (we are all consenting adults here)
        def __init__(self, psz):
            pass

        def Parse(self, out) -> "bool":
            SkipWs()
            return ParseValue(out)

        # private:  (we are all consenting adults here)
        self.m_p: "wchar_t" = None

        def SkipWs(self) -> None:
            while *m_p == L' ' or *m_p == L'\t' or *m_p == L'\r' or *m_p == L'\n':
                m_p += 1

        def ParseValue(self, out) -> "bool":
            SkipWs()

            if *m_p == L'{':
                return ParseObject(out)
            if *m_p == L'[':
                return ParseArray(out)
            if *m_p == L'"':
                out.type = SJsonValue.String
                return ParseString(out.str)
            if 0 == wcsncmp(m_p, L"true", 4):
                out.type = SJsonValue.Bool
                out.b = True
                m_p += 4
                return True
            if 0 == wcsncmp(m_p, L"false", 5):
                out.type = SJsonValue.Bool
                out.b = False
                m_p += 5
                return True
            if 0 == wcsncmp(m_p, L"null", 4):
                out.type = SJsonValue.Null
                m_p += 4
                return True

            # number
            pStart = m_p
            if *m_p == L'-':
                m_p += 1
            while iswdigit(*m_p) or *m_p == L'.' or *m_p == L'e' or *m_p == L'E' or *m_p == L'+' or *m_p == L'-':
                m_p += 1
            if m_p == pStart:
                return False

            out.type = SJsonValue.Number
            out.num = _wtof(CStringW(pStart, (m_p - pStart)))
            return True

        def ParseObject(self, out) -> "bool":
            out.type = SJsonValue.Object
            m_p += 1  # '{'
            SkipWs()

            if *m_p == L'}':
                m_p += 1
                return True

            while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                SkipWs()
                if *m_p != L'"':
                    return False

                key: "CStringW" = None
                if not ParseString(key):
                    return False

                SkipWs()
                if *m_p != L':':
                    return False
                m_p += 1

                val: "SJsonValue" = None
                if not ParseValue(val):
                    return False

                out.obj.push_back(std.make_pair(key, val))

                SkipWs()
                if *m_p == L',':
                    m_p += 1
                    continue
                if *m_p == L'}':
                    m_p += 1
                    break
                return False

            return True

        def ParseArray(self, out) -> "bool":
            out.type = SJsonValue.Array
            m_p += 1  # '['
            SkipWs()

            if *m_p == L']':
                m_p += 1
                return True

            while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                val: "SJsonValue" = None
                if not ParseValue(val):
                    return False
                out.arr.push_back(val)

                SkipWs()
                if *m_p == L',':
                    m_p += 1
                    continue
                if *m_p == L']':
                    m_p += 1
                    break
                return False

            return True

        def ParseString(self, out) -> "bool":
            if *m_p != L'"':
                return False
            m_p += 1

            out.Empty()

            while *m_p != L'"':
                if *m_p == L'\0':
                    return False  # unterminated string

                if *m_p == L'\\':
                    m_p += 1
                    match *m_p:
                        case L'"':
                            out += L'"'
                            break
                        case L'\\':
                            out += L'\\'
                            break
                        case L'/':
                            out += L'/'
                            break
                        case L'n':
                            out += L'\n'
                            break
                        case L't':
                            out += L'\t'
                            break
                        case L'r':
                            out += L'\r'
                            break
                        case L'b':
                            out += L'\b'
                            break
                        case L'f':
                            out += L'\f'
                            break
                        case L'u':
                            code = 0
                            for i in range(0, 4):
                                m_p += 1
                                c = *m_p
                                code = (code << 4)
                                if c >= L'0' and c <= L'9':
                                    code = (code | (c - L'0'))
                                elif c >= L'a' and c <= L'f':
                                    code = (code | (c - L'a' + 10))
                                elif c >= L'A' and c <= L'F':
                                    code = (code | (c - L'A' + 10))
                                else:
                                    return False
                            out += code
                            break
                        case _:
                            return False
                    m_p += 1
                else:
                    out += *m_p
                    m_p += 1

            m_p += 1  # closing quote
            return True

# namespace


def LoadTableSchema(pszTableFileName, outSchema, strError) -> "bool":
    # pszTableFileName is always narrow (see STableInfo::pszFileName), but
    # CString::Format's "%s" width has to match the format string's own
    # width (from _T() below) or it reads the argument as the wrong char
    # type -- going through CString's real converting constructor first
    # (instead of handing pszTableFileName to Format directly) keeps this
    # correct under both character-set builds.
    CString strFileName(pszTableFileName)

    strPath: "CString" = None
    strPath.Format(_T("./schema/%s.schema.json"), strFileName)

    file: "CFile" = None
    if not file.Open(strPath, CFile.modeRead | CFile.typeBinary):
        strError.Format(_T("Schema file not found: %s"), strPath)
        return False

    nLen64 = file.GetLength()
    nLen = nLen64

    list buf(nLen + 1, 0)
    if nLen > 0:
        file.Read(buf.data(), nLen)
    file.Close()

    nStart = 0
    if nLen >= 3 and buf[0] == 0xEF and buf[1] == 0xBB and buf[2] == 0xBF:
        nStart = 3  # skip UTF-8 BOM, if present

    nWideLen = .MultiByteToWideChar(CP_UTF8, 0, (buf.data() + nStart), (nLen - nStart), None, 0)
    if nWideLen <= 0:
        strError.Format(_T("Schema file is not valid UTF-8 text: %s"), strPath)
        return False

    strContent: "CStringW" = None
    .MultiByteToWideChar(CP_UTF8, 0, (buf.data() + nStart), (nLen - nStart), strContent.GetBuffer(nWideLen), nWideLen)
    strContent.ReleaseBuffer(nWideLen)

    root: "SJsonValue" = None
    CJsonParser parser(strContent)
    if not parser.Parse(root) or root.type != SJsonValue.Object:
        strError.Format(_T("Failed to parse schema file (invalid JSON): %s"), strPath)
        return False

    pSheetName = root.Find(L"sheetName")
    pFields = root.Find(L"fields")

    if not pSheetName or pSheetName.type != SJsonValue.String or not pFields or pFields.type != SJsonValue.Array:
        strError.Format(_T("Schema file is missing \"sheetName\" or \"fields\": %s"), strPath)
        return False

    outSchema.strSheetName = pSheetName.str
    outSchema.fields.clear()

    for fieldVal in pFields.arr:
        if fieldVal.type != SJsonValue.Object:
            strError.Format(_T("Schema file has a non-object entry in \"fields\": %s"), strPath)
            return False

        pName = fieldVal.Find(L"name")
        pType = fieldVal.Find(L"type")

        if not pName or pName.type != SJsonValue.String or pName.str.IsEmpty():
            strError.Format(_T("Schema file has a field with no \"name\": %s"), strPath)
            return False

        field: "SFieldSchema" = None
        field.strName = pName.str
        field.strType = (pType and pType.type == SJsonValue.String) ? pType.str : CStringW()

        outSchema.fields.push_back(field)

    if outSchema.fields.empty():
        strError.Format(_T("Schema file has no fields: %s"), strPath)
        return False

    return True
