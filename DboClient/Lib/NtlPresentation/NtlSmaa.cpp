#include "precomp_ntlpresentation.h"
#include <d3d9.h>
#include <d3dx9.h>
#include <string.h>
#include "NtlDebug.h"
#include "NtlSmaa.h"
#include "NtlSmaaShader.h"
#include "smaa/AreaTex.h"
#include "smaa/SearchTex.h"

namespace
{
	bool g_Enabled = false;
	bool g_Failed = false;          // creation failed on this device: no retry until the next Release
	ID3DXEffect* g_Effect = NULL;
	IDirect3DTexture9* g_Area = NULL;
	IDirect3DTexture9* g_Search = NULL;
	IDirect3DTexture9* g_Edges = NULL;
	IDirect3DTexture9* g_Blend = NULL;
	UINT g_Width = 0, g_Height = 0;

	template <class T> void SafeRelease(T*& p) { if (p) { p->Release(); p = NULL; } }

	void ReleaseTargets()
	{
		SafeRelease(g_Edges); SafeRelease(g_Blend);
		g_Width = g_Height = 0;
	}

	bool FillTexture(IDirect3DTexture9* texture, const unsigned char* bytes, UINT rowBytes, UINT rows)
	{
		D3DLOCKED_RECT locked;
		if (FAILED(texture->LockRect(0, &locked, NULL, 0)))
			return false;
		for (UINT y = 0; y < rows; ++y)
			memcpy((unsigned char*)locked.pBits + y * locked.Pitch, bytes + y * rowBytes, rowBytes);
		texture->UnlockRect(0);
		return true;
	}

	bool Create(IDirect3DDevice9* device)
	{
		D3DCAPS9 caps;
		if (FAILED(device->GetDeviceCaps(&caps)) || caps.PixelShaderVersion < D3DPS_VERSION(3, 0) ||
			caps.VertexShaderVersion < D3DVS_VERSION(3, 0))
			return false;

		ID3DXBuffer* errors = NULL;
		HRESULT hr = D3DXCreateEffect(device, SMAA_SHADER_SOURCE, (UINT)strlen(SMAA_SHADER_SOURCE), NULL, NULL, 0, NULL, &g_Effect, &errors);
		if (errors)
		{
			DBO_WARNING_MESSAGE("SMAA effect error: " << (const char*)errors->GetBufferPointer());
			errors->Release();
		}
		if (FAILED(hr) || !g_Effect)
			return false;

		const char* techniques[] = { "SMAAEdge", "SMAAWeight", "SMAABlend" };
		for (int i = 0; i < 3; ++i)
		{
			D3DXHANDLE t = g_Effect->GetTechniqueByName(techniques[i]);
			if (!t || FAILED(g_Effect->ValidateTechnique(t)))
				return false;
		}

		// Area is RG8 (stored as A8L8, sampled as .ra), search is R8.
		return SUCCEEDED(device->CreateTexture(AREATEX_WIDTH, AREATEX_HEIGHT, 1, 0, D3DFMT_A8L8, D3DPOOL_MANAGED, &g_Area, NULL)) &&
			SUCCEEDED(device->CreateTexture(SEARCHTEX_WIDTH, SEARCHTEX_HEIGHT, 1, 0, D3DFMT_L8, D3DPOOL_MANAGED, &g_Search, NULL)) &&
			FillTexture(g_Area, areaTexBytes, AREATEX_PITCH, AREATEX_HEIGHT) &&
			FillTexture(g_Search, searchTexBytes, SEARCHTEX_PITCH, SEARCHTEX_HEIGHT);
	}

	bool EnsureTargets(IDirect3DDevice9* device, UINT width, UINT height)
	{
		if (g_Width == width && g_Height == height && g_Edges && g_Blend)
			return true;
		ReleaseTargets();
		IDirect3DTexture9** targets[] = { &g_Edges, &g_Blend };
		for (int i = 0; i < 2; ++i)
		{
			if (FAILED(device->CreateTexture(width, height, 1, D3DUSAGE_RENDERTARGET, D3DFMT_A8R8G8B8, D3DPOOL_DEFAULT, targets[i], NULL)))
			{
				ReleaseTargets();
				return false;
			}
		}
		g_Width = width;
		g_Height = height;
		return true;
	}

	bool Bind(IDirect3DDevice9* device, IDirect3DTexture9* texture, UINT width, UINT height, bool clear)
	{
		IDirect3DSurface9* surface = NULL;
		if (FAILED(texture->GetSurfaceLevel(0, &surface)))
			return false;
		for (DWORD i = 0; i < 8; ++i)
			device->SetTexture(i, NULL);
		bool ok = SUCCEEDED(device->SetRenderTarget(0, surface));
		surface->Release();
		D3DVIEWPORT9 v = { 0, 0, width, height, 0.0f, 1.0f };
		ok = SUCCEEDED(device->SetViewport(&v)) && ok;
		if (ok && clear)
			ok = SUCCEEDED(device->Clear(0, NULL, D3DCLEAR_TARGET, 0, 1.0f, 0));
		return ok;
	}

	bool DrawPass(IDirect3DDevice9* device, const char* technique)
	{
		struct Vertex { float x, y, z, u, v; };
		const Vertex quad[4] = { { -1.f, 1.f, 0.f, 0.f, 0.f }, { 1.f, 1.f, 0.f, 1.f, 0.f },
								 { -1.f, -1.f, 0.f, 0.f, 1.f }, { 1.f, -1.f, 0.f, 1.f, 1.f } };
		UINT passes = 0;
		if (FAILED(g_Effect->SetTechnique(technique)) || FAILED(g_Effect->Begin(&passes, 0)))
			return false;
		bool ok = true;
		for (UINT pass = 0; pass < passes && ok; ++pass)
		{
			if (FAILED(g_Effect->BeginPass(pass)))
			{
				ok = false;
				break;
			}
			device->SetFVF(D3DFVF_XYZ | D3DFVF_TEX1);
			device->SetRenderState(D3DRS_SCISSORTESTENABLE, FALSE);
			device->SetRenderState(D3DRS_COLORWRITEENABLE, 15);
			device->SetRenderState(D3DRS_FOGENABLE, FALSE);
			ok = SUCCEEDED(device->DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, quad, sizeof(Vertex)));
			g_Effect->EndPass();
		}
		g_Effect->End();
		return ok;
	}
}

void NtlSmaa::SetEnabled(bool enabled)
{
	g_Enabled = enabled;
}

bool NtlSmaa::IsEnabled()
{
	return g_Enabled;
}

bool NtlSmaa::Render(RwTexture* source)
{
	if (!g_Enabled || g_Failed || !source)
		return false;
	IDirect3DDevice9* device = (IDirect3DDevice9*)RwD3D9GetCurrentD3DDevice();
	RwRaster* raster = RwTextureGetRaster(source);
	if (!device || !raster)
		return false;
	const UINT width = (UINT)RwRasterGetWidth(raster);
	const UINT height = (UINT)RwRasterGetHeight(raster);
	if (!width || !height)
		return false;

	if (!g_Effect)
	{
		if (!Create(device))
		{
			DBO_WARNING_MESSAGE("SMAA unavailable, using FXAA");
			Release();
			g_Failed = true;
			return false;
		}
	}
	if (!EnsureTargets(device, width, height))
		return false;

	// The D3D9 texture of the source raster, through RenderWare's own texture binding.
	RwD3D9SetTexture(source, 0);
	IDirect3DBaseTexture9* input = NULL;
	if (FAILED(device->GetTexture(0, &input)) || !input)
		return false;

	// Everything below talks to the device directly: snapshot the whole device state so RenderWare's
	// render state cache still matches afterwards (stream source, FVF, textures, samplers).
	IDirect3DStateBlock9* state = NULL;
	IDirect3DSurface9* target = NULL;
	D3DVIEWPORT9 viewport;
	if (FAILED(device->CreateStateBlock(D3DSBT_ALL, &state)) || FAILED(device->GetRenderTarget(0, &target)) ||
		FAILED(device->GetViewport(&viewport)))
	{
		SafeRelease(state);
		SafeRelease(target);
		input->Release();
		return false;
	}

	bool ok = true;

	const float metrics[4] = { 1.0f / width, 1.0f / height, (float)width, (float)height };
	ok = ok && SUCCEEDED(g_Effect->SetVector("gRtMetrics", (const D3DXVECTOR4*)metrics));
	ok = ok && SUCCEEDED(g_Effect->SetTexture("colorTex", input)) && Bind(device, g_Edges, width, height, true) &&
		DrawPass(device, "SMAAEdge");
	ok = ok && SUCCEEDED(g_Effect->SetTexture("edgesTex", g_Edges)) && SUCCEEDED(g_Effect->SetTexture("areaTex", g_Area)) &&
		SUCCEEDED(g_Effect->SetTexture("searchTex", g_Search)) && Bind(device, g_Blend, width, height, true) &&
		DrawPass(device, "SMAAWeight");
	ok = ok && SUCCEEDED(g_Effect->SetTexture("blendTex", g_Blend)) &&
		SUCCEEDED(device->SetRenderTarget(0, target)) && SUCCEEDED(device->SetViewport(&viewport)) &&
		DrawPass(device, "SMAABlend");

	// Never keep the targets bound inside the effect across a device reset.
	g_Effect->SetTexture("colorTex", NULL);
	g_Effect->SetTexture("edgesTex", NULL);
	g_Effect->SetTexture("blendTex", NULL);
	device->SetRenderTarget(0, target);
	device->SetViewport(&viewport);
	state->Apply();
	state->Release();
	target->Release();
	input->Release();
	return ok;
}

void NtlSmaa::Release()
{
	ReleaseTargets();
	SafeRelease(g_Area);
	SafeRelease(g_Search);
	SafeRelease(g_Effect);
	g_Failed = false;
}
