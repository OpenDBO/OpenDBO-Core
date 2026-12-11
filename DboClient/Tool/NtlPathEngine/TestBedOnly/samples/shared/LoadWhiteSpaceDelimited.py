# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/TestBedOnly/samples/shared/LoadWhiteSpaceDelimited.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/TestBedOnly/samples/shared/LoadWhiteSpaceDelimited.cpp` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# #pragma warning(disable : 4786)

from LoadWhiteSpaceDelimited import *  # noqa: F403 (it is fine)
from Error import *  # noqa: F403 (it is fine)
from SimpleDOM import *  # noqa: F403 (it is fine)
import istream  # surely this is on PyPI

using str

void: "static" = None
def ReadToken(is, token):
    is >> token
    while token == "[#":
        # token is a comment start
        # skip tokens until comment end
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            is >> token
        while token != "#]":

            # then read the first token after the comment end
            # (which may in turn be another commend start)
            is >> token

void: "static" = None
def LoadElement(element, is, result):
    assertR(element.size() > 1)
    result._name = element.c_str() + 1
    while 1:
        token: "string" = None
        ReadToken(is, token)
        assertR(token.size() >= 1)
        if token[0] == '<':
            if token.size() > 1:
                if result._name != token.c_str() + 1:
                    attributes = [None] * 3  # was char[3]
                    attributes[0] = "closing_tag"
                    attributes[1] = token.c_str() + 1
                    attributes[2] = 0
                    Error("Fatal", "Parsing white space delimited script - closing tag does not agree.", attributes)
            return
        if token[0] == '>':
            result._children.push_back(cSimpleDOM())
            LoadElement(token, is, result._children.back())
        else:
            assertR(token[0] == '.')
            assertR(token.size() > 1)
            attribute = token.c_str() + 1
            value: "string" = None
            ReadToken(is, value)
            assertR(not value.empty())
            if value[value.size() - 1] == '<':
                attributes = [None] * 3  # was char[3]
                attributes[0] = "value"
                attributes[1] = value.c_str()
                attributes[2] = 0
                Error("Warning", "Value ends in '<' character, is this intended?", attributes)
            result._attributes[attribute] = value

void
def LoadWhiteSpaceDelimited(is, result):
    result.clear()
    token: "string" = None
    ReadToken(is, token)
    assertR(token.size() > 1)
    assertR(token[0] == '>')
    LoadElement(token, is, result)
