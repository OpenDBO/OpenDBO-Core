# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlDepthAtmosphereShader.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlDepthAtmosphereShader.h` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef NTL_DEPTH_ATMOSPHERE_SHADER_H  (preprocessor? i barely know her)
NTL_DEPTH_ATMOSPHERE_SHADER_H = True

# HLSL source of the depth atmosphere effect, compiled at run time by D3DX (like the FXAA effect),
# so no loose shader file is needed.

static const char DEPTH_ATMOSPHERE_SHADER_SOURCE[] =
"// Depth atmosphere (Direct3D 9 effect, fx_2_0 / vs_3_0 / ps_3_0).\n"
"// One full-screen pass drawn into the world target after the opaque world and the water,\n"
"// before the sorted transparent effects. It never reads the colour target: the result is\n"
"// alpha-blended (premultiplied) over it.\n"
"// Inputs:\n"
"//   depthTex    : world depth as an INTZ texture (raw non-linear depth in .r), sampled while\n"
"//                 it is NOT bound as the depth/stencil surface.\n"
"//   skyTex      : the frame right after the sky layer was drawn (half resolution) = what is\n"
"//                 really behind the geometry. Used to dissolve the far-clip cut.\n"
"//   skySmallTex : the same image at 1/32 resolution = soft sky colour behind each pixel.\n"
"// Terms:\n"
"//   haze     : exponential fog with height falloff relative to the camera (valleys fill up,\n" "//              peaks stay clear), calibrated to the zone's fog range and limited to what the\n"
"//              fixed-function fog leaves clear (no double fogging).\n"
"//   colour   : the zone's fog colour for level / downward rays, the sky colour behind the\n"
"//              pixel for upward rays (mountains and towers take the tint of the sky).\n"
"//   far fade : geometry dissolves into the captured sky before the far clip plane.\n"
"// Sky pixels (cleared depth) are discarded.\n"
"\n"
"float4 gRtMetrics;   // target being drawn: (1/w, 1/h, w, h)\n"
"float2 gDepthScale;  // region uv -> depth uv (region size / depth texture size)\n"
"float4 gClip;        // (near*far, far, far-near, 0): viewZ = x / (y - d*z)\n"
"float4 gView;        // (viewWindowX, viewWindowY, 0, 0)\n"
"float4 gCamY;        // world Y of the camera axes: (screen-right, up, at, 0)\n"
"float4 gHaze;        // (start distance, density, 1/height scale, max amount)\n"
"float4 gFogColor;    // rgb = zone fog colour (day/night applied), a = sky tint weight\n"
"float4 gLegacyFog;   // (start, 1/(end-start), weight, 0) of the fixed-function fog, on view z\n"
"float4 gFarFade;     // (start, 1/(end-start), 0, 0) on view z\n"
"float2 gSkyStep;     // one skySmallTex texel (uv)\n"
"\n"
"texture depthTex
\n"
"texture skyTex
\n"
"texture skySmallTex
\n"
"\n"
"sampler2D depthP
"sampler2D skyL
"sampler2D skyS
"\n"
"// Largest float below 1: the cleared depth (exactly 1) is sky, everything else is geometry.\n"
"static const float kSkyDepth = 0.99999994
\n"
"\n"
"// Full-screen quad in clip space
D3D9 half-pixel correction for the bound target.\n"
"void QuadVS(inout float4 position : POSITION, inout float2 texcoord : TEXCOORD0)\n"
"
"\n"
"float3 SkySoft(float2 uv)\n"
"{\n"
"    float3 c = tex2Dlod(skyS, float4(uv, 0.0, 0.0)).rgb * 0.36;\n"
"    c += tex2Dlod(skyS, float4(uv + float2( gSkyStep.x, 0.0), 0.0, 0.0)).rgb * 0.16;\n"
"    c += tex2Dlod(skyS, float4(uv + float2(-gSkyStep.x, 0.0), 0.0, 0.0)).rgb * 0.16;\n"
"    c += tex2Dlod(skyS, float4(uv + float2(0.0,  gSkyStep.y), 0.0, 0.0)).rgb * 0.16;\n"
"    c += tex2Dlod(skyS, float4(uv + float2(0.0, -gSkyStep.y), 0.0, 0.0)).rgb * 0.16;\n"
" return c
\n"
"}\n"
"\n"
"float4 AtmospherePS(float2 uv : TEXCOORD0) : COLOR0\n"
"{\n"
"    float d = tex2Dlod(depthP, float4(uv * gDepthScale, 0.0, 0.0)).r;\n"
"    clip(kSkyDepth - d);\n"
"    float z = gClip.x / (gClip.y - d * gClip.z);\n"
"\n"
"    float3 ray = float3((uv * float2(2.0, -2.0) + float2(-1.0, 1.0)) * gView.xy, 1.0);\n"
"    float rayLength = length(ray);\n"
" float dist = z * rayLength
\n"
"    float dirY = dot(ray, gCamY.xyz) / rayLength;   // world-space slope of the view ray\n"
"\n"
"    // Exponential height fog, density 1 at the camera altitude: integral along the ray.\n"
"    float x = clamp(dist * dirY * gHaze.z, -2.0, 6.0);\n"
"    float height = abs(x) < 0.01 ? 1.0 - 0.5 * x : (1.0 - exp(-x)) / x;\n"
"    float haze = (1.0 - exp(-gHaze.y * max(dist - gHaze.x, 0.0) * height)) * gHaze.w;\n"
"    // The fixed-function fog already covers its own range: only fill what it leaves clear.\n"
"    haze *= 1.0 - gLegacyFog.z * saturate((z - gLegacyFog.x) * gLegacyFog.y);\n"
"\n"
"    float3 hazeColor = lerp(gFogColor.rgb, SkySoft(uv), gFogColor.a * smoothstep(-0.03, 0.12, dirY));\n"
"\n"
"    float fade = saturate((z - gFarFade.x) * gFarFade.y);\n"
"    fade = fade * fade * (3.0 - 2.0 * fade);\n"
"    float3 behind = tex2Dlod(skyL, float4(uv, 0.0, 0.0)).rgb;\n"
"\n"
"    // lerp(lerp(scene, hazeColor, haze), behind, fade), premultiplied for One / InvSrcAlpha.\n"
"    float keep = (1.0 - haze) * (1.0 - fade);\n"
"    return float4(hazeColor * (haze * (1.0 - fade)) + behind * fade, 1.0 - keep);\n"
"}\n"
"\n"
"technique Atmosphere { pass P0 { VertexShader = compile vs_3_0 QuadVS(); PixelShader = compile ps_3_0 AtmospherePS();\n"
" ZEnable = False
ZWriteEnable = False
AlphaTestEnable = False
CullMode = None
\n"
" AlphaBlendEnable = True
BlendOp = Add
SrcBlend = One
DestBlend = InvSrcAlpha
SeparateAlphaBlendEnable = False
\n"
" SRGBWriteEnable = False
StencilEnable = False
FogEnable = False
ScissorTestEnable = False
ColorWriteEnable = 7
} }\n"

# #endif
