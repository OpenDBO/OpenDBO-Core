#include "precomp_ntlpresentation.h"
#include "NtlTerrainShader.h"
// View/projection of the camera being rendered (d3d9device.c, set at every camera BeginUpdate).
extern "C" D3DMATRIX _RwD3D9D3D9ViewTransform;
extern "C" D3DMATRIX _RwD3D9D3D9ProjTransform;

#include <d3dx9.h>
#include <map>
#include <math.h>

#include "ntlworldcommon.h"
#include "ntlworldplugin.h"
#include "NtlWorldSector.h"
#include "NtlWorldShadow.h"
#include "NtlPLVisualManager.h"
#include "NtlPLWorldEntity.h"
#include "NtlWorldFieldManager.h"
#include "NtlPLLight.h"
#include "NtlTerrainShaderSource.h"

// D3D9 driver (Ntl_Plugin_World\driver\d3d9).
extern "C" void* RwD3D9TextureD3D(RwTexture* texture);

// How the original draws a sector (ntlworldplugin.cpp, _RpNtlWorldD3D9RenderCallback01, the path of
// every device with 8 texture stages):
//   pass 1: base (stage 0, m_TextureMatBase[0]) + up to two layers, each = splat texture (m_TextureMat[i][1])
//           into TEMP, then BLENDTEXTUREALPHA with the layer's alpha map (m_TextureMat[i][0]) over CURRENT;
//   pass 2..4: one more layer each (splat SELECT, alpha from the alpha map), blended over the frame buffer
//           with SRCALPHA / INVSRCALPHA;
//   every pass then modulates the baked sector shadow (camera-space position * m_matTex), modulates the
//   vertex colour (pre-lit) and subtracts the day/night factor (TFACTOR); the alpha is multiplied by the
//   vertex alpha on tile-transparent sectors. Fixed-function linear fog is applied to every pass.
// Sectors entirely behind the fog end keep their own path.
// Sampler layout of terrain_sm3.hlsl: s0..s4 alpha maps and s5 shadow through RenderWare's stage cache
// (RwD3D9SetTexture applies the texture's own filter and addressing, as in the original); s8 base,
// s9..s13 splat textures and s14 the slope map are bound directly (RenderWare caches stages 0..7 only).

namespace
{
const int kStageBase = 8, kStageLayer = 9, kStageNormal = 14;
const int kShadowStage = 5;

struct SOptions
{
	bool enabled, filter, rangeFog, macro;
	int light;
};
SOptions g_Options = { false, false, false, false, 0 };

// Shaders: created once; a failure is remembered and the original path is used from then on.
bool g_ShadersTried = false;
void* g_Vs = NULL;
void* g_Ps[dNTL_SPLAT_LAYER_NUM + 1] = {};

// Declarations accepted by the vertex shader (POSITION, COLOR0, TEXCOORD0).
std::map<void*, bool> g_Declarations;

// Slope maps (option sun shading): object-space normals of the sector grid, one texel per vertex.
struct SNormalMap
{
	IDirect3DTexture9* texture;
	RpGeometry* geometry;
	float uv[2][4];
};
std::map<CNtlWorldSector*, SNormalMap> g_NormalMaps;
RwUInt32 g_NormalFrame = 0;
int g_NormalBuilt = 0;

// Option filtering: mipmapped copies of terrain textures that were loaded without mipmaps.
// The source is referenced while cached; when the cache holds the last reference the entry goes.
std::map<IDirect3DTexture9*, IDirect3DTexture9*> g_Mipped;
DWORD g_MippedSweep = 0;
RwUInt32 g_MippedFrame = 0;
int g_MippedBuilt = 0;

template <class T> void SafeRelease(T*& p) { if (p) { p->Release(); p = NULL; } }

IDirect3DDevice9* Device() { return static_cast<IDirect3DDevice9*>(RwD3D9GetCurrentD3DDevice()); }

bool Compile(const char* entry, const char* profile, int layers, ID3DXBuffer** code)
{
	char count[4] = { (char)('0' + (layers < 0 ? 0 : layers)), 0 };
	const D3DXMACRO defines[2] = { { "LAYERS", count }, { NULL, NULL } };
	ID3DXBuffer* errors = NULL;
	const HRESULT hr = D3DXCompileShader(TERRAIN_SHADER_SOURCE, (UINT)(sizeof(TERRAIN_SHADER_SOURCE) - 1),
		layers < 0 ? NULL : defines, NULL, entry, profile, 0, code, &errors, NULL);
	if (errors)
	{
		OutputDebugStringA((const char*)errors->GetBufferPointer());
		errors->Release();
	}
	return SUCCEEDED(hr) && *code;
}

bool CreateShaders()
{
	if (g_ShadersTried)
		return g_Vs != NULL;
	g_ShadersTried = true;
	const D3DCAPS9* caps = static_cast<const D3DCAPS9*>(RwD3D9GetCaps());
	if (!caps || caps->VertexShaderVersion < D3DVS_VERSION(3, 0) || caps->PixelShaderVersion < D3DPS_VERSION(3, 0))
	{
		OutputDebugStringA("Terrain shader: no shader model 3; original terrain path\n");
		return false;
	}
	// One vertex shader and one pixel shader per layer count (LAYERS = 0..dNTL_SPLAT_LAYER_NUM).
	ID3DXBuffer* code = NULL;
	bool ok = Compile("vs_main", "vs_3_0", -1, &code) &&
		RwD3D9CreateVertexShader(static_cast<const RwUInt32*>(code->GetBufferPointer()), &g_Vs) && g_Vs;
	SafeRelease(code);
	for (int i = 0; ok && i <= dNTL_SPLAT_LAYER_NUM; ++i)
	{
		ok = Compile("ps_main", "ps_3_0", i, &code) &&
			RwD3D9CreatePixelShader(static_cast<const RwUInt32*>(code->GetBufferPointer()), &g_Ps[i]) && g_Ps[i];
		SafeRelease(code);
	}
	if (!ok)
	{
		OutputDebugStringA("Terrain shader: shader creation failed; original terrain path\n");
		NtlTerrainShaderRelease();
		g_ShadersTried = true;
		return false;
	}
	return true;
}

bool DeclarationOk(void* declaration)
{
	if (!declaration)
		return false;
	std::map<void*, bool>::iterator found = g_Declarations.find(declaration);
	if (found != g_Declarations.end())
		return found->second;
	D3DVERTEXELEMENT9 elements[MAXD3DDECLLENGTH + 1];
	UINT count = MAXD3DDECLLENGTH + 1;
	bool position = false, color = false, uv = false;
	if (SUCCEEDED(static_cast<IDirect3DVertexDeclaration9*>(declaration)->GetDeclaration(elements, &count)))
	{
		for (UINT i = 0; i < count && elements[i].Stream != 0xFF; ++i)
		{
			const D3DVERTEXELEMENT9& e = elements[i];
			if (e.Usage == D3DDECLUSAGE_POSITION && e.UsageIndex == 0 && (e.Type == D3DDECLTYPE_FLOAT3 || e.Type == D3DDECLTYPE_FLOAT4))
				position = true;
			else if (e.Usage == D3DDECLUSAGE_COLOR && e.UsageIndex == 0 && (e.Type == D3DDECLTYPE_D3DCOLOR || e.Type == D3DDECLTYPE_FLOAT4))
				color = true;
			else if (e.Usage == D3DDECLUSAGE_TEXCOORD && e.UsageIndex == 0 && e.Type == D3DDECLTYPE_FLOAT2)
				uv = true;
		}
	}
	const bool ok = position && color && uv;
	if (!ok)
		OutputDebugStringA("Terrain shader: unexpected terrain vertex layout; original path for it\n");
	g_Declarations[declaration] = ok;
	return ok;
}

// RenderWare's filter table (d3d9rendst.c _RwD3D9FilterModeConvTable), indexed by RwTextureFilterMode.
void FilterOf(RwTextureFilterMode mode, DWORD& minmag, DWORD& mip)
{
	static const DWORD table[7][2] = {
		{ D3DTEXF_NONE, D3DTEXF_NONE }, { D3DTEXF_POINT, D3DTEXF_NONE }, { D3DTEXF_LINEAR, D3DTEXF_NONE },
		{ D3DTEXF_POINT, D3DTEXF_POINT }, { D3DTEXF_LINEAR, D3DTEXF_POINT }, { D3DTEXF_POINT, D3DTEXF_LINEAR },
		{ D3DTEXF_LINEAR, D3DTEXF_LINEAR } };
	const int i = (mode >= 0 && mode < 7) ? (int)mode : 2;
	minmag = table[i][0];
	mip = table[i][1];
}

void SweepMipped()
{
	const DWORD now = GetTickCount();
	if (now - g_MippedSweep < 2000)
		return;
	g_MippedSweep = now;
	for (std::map<IDirect3DTexture9*, IDirect3DTexture9*>::iterator it = g_Mipped.begin(); it != g_Mipped.end();)
	{
		IDirect3DTexture9* source = it->first;
		source->AddRef();
		if (source->Release() == 1) // only this cache still holds it: the RenderWare texture is gone
		{
			SafeRelease(it->second);
			source->Release();
			g_Mipped.erase(it++);
		}
		else
			++it;
	}
}

// A mipmapped copy of a texture without mipmaps (option filtering), or the texture itself.
IDirect3DTexture9* WithMips(IDirect3DTexture9* source)
{
	if (!g_Options.filter || source->GetLevelCount() > 1)
		return source;
	std::map<IDirect3DTexture9*, IDirect3DTexture9*>::iterator found = g_Mipped.find(source);
	if (found != g_Mipped.end())
		return found->second ? found->second : source;
	const size_t limit = sizeof(void*) == 8 ? 512 : 128;
	if (g_Mipped.size() >= limit)
		return source;
	if (g_MippedFrame != (RwUInt32)RWSRCGLOBAL(renderFrame))
	{
		g_MippedFrame = (RwUInt32)RWSRCGLOBAL(renderFrame);
		g_MippedBuilt = 0;
	}
	if (g_MippedBuilt >= 2) // spread the work over frames; the original texture is used meanwhile
		return source;
	++g_MippedBuilt;

	IDirect3DTexture9* copy = NULL;
	D3DSURFACE_DESC desc;
	if (SUCCEEDED(source->GetLevelDesc(0, &desc)) && desc.Width >= 16 && desc.Height >= 16 &&
		(desc.Pool == D3DPOOL_MANAGED || desc.Pool == D3DPOOL_SYSTEMMEM) &&
		SUCCEEDED(Device()->CreateTexture(desc.Width, desc.Height, 0, 0, desc.Format, D3DPOOL_MANAGED, &copy, NULL)))
	{
		IDirect3DSurface9* from = NULL;
		IDirect3DSurface9* to = NULL;
		bool ok = SUCCEEDED(source->GetSurfaceLevel(0, &from)) && SUCCEEDED(copy->GetSurfaceLevel(0, &to)) &&
			SUCCEEDED(D3DXLoadSurfaceFromSurface(to, NULL, NULL, from, NULL, NULL, D3DX_FILTER_NONE, 0));
		SafeRelease(from);
		SafeRelease(to);
		ok = ok && SUCCEEDED(D3DXFilterTexture(copy, NULL, 0, D3DX_FILTER_BOX));
		if (!ok)
			SafeRelease(copy);
	}
	source->AddRef();
	g_Mipped[source] = copy; // a failure is remembered (NULL) and not retried
	return copy ? copy : source;
}

// Binds a RenderWare texture to a sampler that RenderWare does not manage (8..15).
bool BindDirect(int stage, RwTexture* texture, RwInt32 anisotropy)
{
	IDirect3DTexture9* d3d = static_cast<IDirect3DTexture9*>(RwD3D9TextureD3D(texture));
	if (!d3d)
		return false;
	IDirect3DDevice9* device = Device();
	const D3DCAPS9* caps = static_cast<const D3DCAPS9*>(RwD3D9GetCaps());
	DWORD minmag, mip;
	FilterOf(RwTextureGetFilterMode(texture), minmag, mip);
	DWORD minFilter = minmag, magFilter = minmag;
	DWORD maxAnisotropy = 1;
	if (g_Options.filter)
	{
		d3d = WithMips(d3d);
		minFilter = magFilter = D3DTEXF_LINEAR;
		mip = d3d->GetLevelCount() > 1 ? D3DTEXF_LINEAR : D3DTEXF_NONE;
		if (anisotropy > 1)
		{
			minFilter = D3DTEXF_ANISOTROPIC;
			maxAnisotropy = anisotropy;
		}
	}
	else if (anisotropy > 1 && mip != D3DTEXF_NONE && minmag == D3DTEXF_LINEAR)
	{
		// Anisotropic filtering of mip-filtered linear textures.
		minFilter = D3DTEXF_ANISOTROPIC;
		magFilter = (caps->TextureFilterCaps & D3DPTFILTERCAPS_MAGFANISOTROPIC) ? D3DTEXF_ANISOTROPIC : D3DTEXF_LINEAR;
		maxAnisotropy = anisotropy;
	}
	device->SetTexture(stage, d3d);
	device->SetSamplerState(stage, D3DSAMP_ADDRESSU, (DWORD)RwTextureGetAddressingU(texture)); // same values as D3DTADDRESS
	device->SetSamplerState(stage, D3DSAMP_ADDRESSV, (DWORD)RwTextureGetAddressingV(texture));
	device->SetSamplerState(stage, D3DSAMP_MINFILTER, minFilter);
	device->SetSamplerState(stage, D3DSAMP_MAGFILTER, magFilter);
	device->SetSamplerState(stage, D3DSAMP_MIPFILTER, mip);
	device->SetSamplerState(stage, D3DSAMP_MAXANISOTROPY, maxAnisotropy);
	return true;
}

// Object-space slope map of the sector grid (positions as loaded; the grid is WorldSectorVertNum^2).
const SNormalMap* NormalMap(CNtlWorldSector* sector)
{
	RpGeometry* geometry = sector->m_pAtomic ? RpAtomicGetGeometry(sector->m_pAtomic) : NULL;
	std::map<CNtlWorldSector*, SNormalMap>::iterator found = g_NormalMaps.find(sector);
	if (found != g_NormalMaps.end())
	{
		if (found->second.geometry == geometry)
			return found->second.texture ? &found->second : NULL;
		SafeRelease(found->second.texture);
		g_NormalMaps.erase(found);
	}
	if (!geometry)
		return NULL;
	if (g_NormalFrame != (RwUInt32)RWSRCGLOBAL(renderFrame))
	{
		g_NormalFrame = (RwUInt32)RWSRCGLOBAL(renderFrame);
		g_NormalBuilt = 0;
	}
	if (g_NormalBuilt >= 4)
		return NULL;
	++g_NormalBuilt;

	SNormalMap map = {};
	map.geometry = geometry;
	g_NormalMaps[sector] = map; // a failure is remembered for this geometry
	const int n = dGET_WORLD_PARAM()->WorldSectorVertNum;
	RpMorphTarget* target = RpGeometryGetMorphTarget(geometry, 0);
	const RwV3d* v = target ? RpMorphTargetGetVertices(target) : NULL;
	if (!v || n < 2 || RpGeometryGetNumVertices(geometry) != n * n)
		return NULL;

	// Grid axes in object x/z: vertex (row i, column j) = v[j + i * n].
	const float jx = v[1].x - v[0].x, jz = v[1].z - v[0].z;
	const float ix = v[n].x - v[0].x, iz = v[n].z - v[0].z;
	const float det = jx * iz - ix * jz;
	if (fabsf(det) < 1e-6f)
		return NULL;
	IDirect3DTexture9* texture = NULL;
	if (FAILED(Device()->CreateTexture(n, n, 1, 0, D3DFMT_A8R8G8B8, D3DPOOL_MANAGED, &texture, NULL)))
		return NULL;
	D3DLOCKED_RECT rect;
	if (FAILED(texture->LockRect(0, &rect, NULL, 0)))
	{
		texture->Release();
		return NULL;
	}
	for (int i = 0; i < n; ++i)
	{
		DWORD* row = reinterpret_cast<DWORD*>(static_cast<BYTE*>(rect.pBits) + i * rect.Pitch);
		for (int j = 0; j < n; ++j)
		{
			const RwV3d& r = v[(j < n - 1 ? j + 1 : j) + i * n];
			const RwV3d& l = v[(j > 0 ? j - 1 : j) + i * n];
			const RwV3d& d = v[j + (i < n - 1 ? i + 1 : i) * n];
			const RwV3d& u = v[j + (i > 0 ? i - 1 : i) * n];
			RwV3d a = { r.x - l.x, r.y - l.y, r.z - l.z };
			RwV3d b = { d.x - u.x, d.y - u.y, d.z - u.z };
			RwV3d c = { a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x };
			float len = sqrtf(c.x * c.x + c.y * c.y + c.z * c.z);
			if (len < 1e-6f) { c.x = 0; c.y = 1; c.z = 0; len = 1; }
			if (c.y < 0) len = -len; // a heightfield faces up
			const DWORD nx = (DWORD)((c.x / len * .5f + .5f) * 255.f + .5f);
			const DWORD ny = (DWORD)((c.y / len * .5f + .5f) * 255.f + .5f);
			const DWORD nz = (DWORD)((c.z / len * .5f + .5f) * 255.f + .5f);
			row[j] = 0xff000000 | (nx << 16) | (ny << 8) | nz;
		}
	}
	texture->UnlockRect(0);

	// object (x, z) -> texel centre (column j, row i) of the grid.
	SNormalMap& out = g_NormalMaps[sector];
	out.texture = texture;
	const float s = 1.f / (det * n);
	out.uv[0][0] = iz * s;  out.uv[0][1] = -ix * s; out.uv[0][2] = -(iz * v[0].x - ix * v[0].z) * s + .5f / n; out.uv[0][3] = 0;
	out.uv[1][0] = -jz * s; out.uv[1][1] = jx * s;  out.uv[1][2] = -(-jz * v[0].x + jx * v[0].z) * s + .5f / n; out.uv[1][3] = 0;
	return &out;
}

// Direction toward the zone's sun and its brightness (0 when there is no directional light).
bool SunLight(RwV3d& toSun, float& brightness)
{
	CNtlPLVisualManager* scene = static_cast<CNtlPLVisualManager*>(GetSceneManager());
	CNtlPLWorldEntity* world = scene ? scene->GetWorld() : NULL;
	CNtlWorldFieldManager* fields = world ? world->GetWorldFieldMgr() : NULL;
	CNtlPLLight* lights = fields ? fields->GetNtlPLLight() : NULL;
	RpLight* sun = lights ? lights->GetDirectionalLight(0) : NULL;
	RwFrame* frame = sun ? RpLightGetFrame(sun) : NULL;
	if (!frame)
		return false;
	const RwMatrix* ltm = RwFrameGetLTM(frame);
	toSun.x = -ltm->at.x; toSun.y = -ltm->at.y; toSun.z = -ltm->at.z;
	const RwRGBAReal* color = RpLightGetColor(sun);
	brightness = color->red * .3f + color->green * .59f + color->blue * .11f;
	brightness = brightness < 0 ? 0 : brightness > 1 ? 1 : brightness;
	return brightness > 0;
}

void Transpose(const D3DXMATRIX& m, float out[16])
{
	for (int r = 0; r < 4; ++r)
		for (int c = 0; c < 4; ++c)
			out[c * 4 + r] = m.m[r][c];
}

void TexRows(const D3DXMATRIX& m, float out[8])
{
	// 2D texture coordinates go through the texture matrix as (u, v, 1, 0) (D3DTTFF_COUNT2).
	out[0] = m._11; out[1] = m._21; out[2] = m._31; out[3] = 0;
	out[4] = m._12; out[5] = m._22; out[6] = m._32; out[7] = 0;
}
} // namespace

void NtlSetTerrainShader(bool enabled, bool filter, bool rangeFog, int lightPercent, bool macro)
{
	g_Options.enabled = enabled;
	g_Options.filter = filter;
	g_Options.rangeFog = rangeFog;
	g_Options.light = lightPercent < 0 ? 0 : lightPercent > 100 ? 100 : lightPercent;
	g_Options.macro = macro;
}

bool NtlTerrainShaderEnabled()
{
	return g_Options.enabled;
}

RwBool NtlTerrainShaderDraw(CNtlWorldSector* sector, RxD3D9InstanceData* instance, RxD3D9ResEntryHeader* header, RwBool useShadow)
{
	if (!g_Options.enabled || !sector || !sector->m_pTextureBase)
		return FALSE;
	if (!CreateShaders() || !DeclarationOk(header->vertexDeclaration))
		return FALSE;

	// States the shader does not reproduce: keep the original path.
	RwUInt32 clipPlanes = 0, fogEnable = 0, fogTable = 0, fogVertex = 0;
	RwD3D9GetRenderState(D3DRS_CLIPPLANEENABLE, &clipPlanes);
	RwD3D9GetRenderState(D3DRS_FOGENABLE, &fogEnable);
	RwD3D9GetRenderState(D3DRS_FOGTABLEMODE, &fogTable);
	RwD3D9GetRenderState(D3DRS_FOGVERTEXMODE, &fogVertex);
	// RenderWare's cache holds 0xFFFFFFFF for a state nobody has set since start-up or a device
	// reset; the device then has the D3D default, which is "off" for both of these.
	if (clipPlanes == 0xFFFFFFFF)
		clipPlanes = 0;
	if (fogEnable == 0xFFFFFFFF)
		fogEnable = 0;
	if (clipPlanes || (fogEnable && fogTable != D3DFOG_LINEAR && fogVertex != D3DFOG_LINEAR))
		return FALSE;

	int layers[dNTL_SPLAT_LAYER_NUM], count = 0;
	for (int i = 0; i < dNTL_SPLAT_LAYER_NUM; ++i)
	{
		if (!sector->m_pTextureSplat[i] || !sector->m_pTextureAlpha[i])
			continue;
		if (!RwTextureGetRaster(sector->m_pTextureAlpha[i]) || !RwD3D9TextureD3D(sector->m_pTextureSplat[i]))
			return FALSE;
		layers[count++] = i;
	}
	if (!RwD3D9TextureD3D(sector->m_pTextureBase))
		return FALSE;
	RwTexture* shadow = useShadow && sector->m_pNtlWorldShadow ? sector->m_pNtlWorldShadow->m_pTexShadow : NULL;
	if (shadow && !RwTextureGetRaster(shadow))
		shadow = NULL;

	if (g_Options.filter)
		SweepMipped();
	const RwInt32 anisotropy = g_Options.filter ? 4 : 1;
	RwInt32 maxAnisotropy = (RwInt32)static_cast<const D3DCAPS9*>(RwD3D9GetCaps())->MaxAnisotropy;
	if (!(static_cast<const D3DCAPS9*>(RwD3D9GetCaps())->TextureFilterCaps & D3DPTFILTERCAPS_MINFANISOTROPIC))
		maxAnisotropy = 1;
	const RwInt32 samplerAnisotropy = anisotropy > maxAnisotropy ? maxAnisotropy : anisotropy;

	// ---- vertex constants
	D3DXMATRIX world, view, projection, worldView, worldViewProj;
	RwD3D9GetTransform(D3DTS_WORLD, &world);
	memcpy(&view, &_RwD3D9D3D9ViewTransform, sizeof(view)); // camera matrices: the transform cache can be stale
	memcpy(&projection, &_RwD3D9D3D9ProjTransform, sizeof(projection));
	D3DXMatrixMultiply(&worldView, &world, &view);
	D3DXMatrixMultiply(&worldViewProj, &worldView, &projection);
	float vc[38 * 4] = {};
	Transpose(worldViewProj, &vc[0]);
	Transpose(worldView, &vc[16]);
	Transpose(world, &vc[32]);
	float* uv = &vc[12 * 4];
	D3DXMATRIX identity;
	D3DXMatrixIdentity(&identity);
	TexRows(sector->m_TextureMatBase[0], &uv[0]);
	for (int k = 0; k < dNTL_SPLAT_LAYER_NUM; ++k)
	{
		const D3DXMATRIX& splat = k < count ? sector->m_TextureMat[layers[k]][1] : identity;
		const D3DXMATRIX& alpha = k < count ? sector->m_TextureMat[layers[k]][0] : identity;
		TexRows(splat, &uv[(1 + k) * 8]);
		TexRows(alpha, &uv[(6 + k) * 8]);
	}
	if (shadow)
	{
		const RwMatrix& m = sector->m_pNtlWorldShadow->m_matTex; // set as a D3D texture matrix: rows right, up, at, pos
		float* s = &vc[34 * 4];
		s[0] = m.right.x; s[1] = m.up.x; s[2] = m.at.x; s[3] = m.pos.x;
		s[4] = m.right.y; s[5] = m.up.y; s[6] = m.at.y; s[7] = m.pos.y;
	}

	// ---- pixel constants
	float pc[6 * 4] = {};
	RwUInt32 tfactor = 0, fogColor = 0, fogStart = 0, fogEnd = 0;
	RwD3D9GetRenderState(D3DRS_TEXTUREFACTOR, &tfactor);
	pc[0] = ((tfactor >> 16) & 0xff) / 255.f; pc[1] = ((tfactor >> 8) & 0xff) / 255.f; pc[2] = (tfactor & 0xff) / 255.f;
	if (fogEnable)
	{
		RwD3D9GetRenderState(D3DRS_FOGCOLOR, &fogColor);
		RwD3D9GetRenderState(D3DRS_FOGSTART, &fogStart);
		RwD3D9GetRenderState(D3DRS_FOGEND, &fogEnd);
		float start, end;
		memcpy(&start, &fogStart, sizeof(float));
		memcpy(&end, &fogEnd, sizeof(float));
		pc[4] = ((fogColor >> 16) & 0xff) / 255.f; pc[5] = ((fogColor >> 8) & 0xff) / 255.f; pc[6] = (fogColor & 0xff) / 255.f;
		pc[7] = 1;
		pc[8] = start; pc[9] = end;
		pc[10] = end - start > 1e-4f ? 1.f / (end - start) : 1e4f;
		pc[11] = g_Options.rangeFog ? 1.f : 0.f;
	}
	pc[12] = sector->m_IsTileTransparency ? 1.f : 0.f;
	pc[13] = shadow ? 1.f : 0.f;
	const SNormalMap* normals = NULL;
	RwV3d toSun;
	float brightness = 0;
	if (g_Options.light > 0 && SunLight(toSun, brightness) && (normals = NormalMap(sector)) != NULL)
	{
		// Into object space (the sector frame is a rigid transform): rows of the world 3x3.
		RwV3d l = { toSun.x * world._11 + toSun.y * world._12 + toSun.z * world._13,
					toSun.x * world._21 + toSun.y * world._22 + toSun.z * world._23,
					toSun.x * world._31 + toSun.y * world._32 + toSun.z * world._33 };
		const float len = sqrtf(l.x * l.x + l.y * l.y + l.z * l.z);
		if (len > 1e-6f)
		{
			pc[16] = l.x / len; pc[17] = l.y / len; pc[18] = l.z / len;
			const float up = world._12 * pc[16] + world._22 * pc[17] + world._32 * pc[18]; // world up in object space
			pc[19] = up < 0 ? 0 : up > 1 ? 1 : up; // flat ground keeps its baked brightness
			pc[14] = g_Options.light * .01f * brightness;
		}
		float* n = &vc[36 * 4];
		memcpy(n, normals->uv, sizeof(normals->uv));
	}
	pc[15] = g_Options.macro ? .08f : 0.f;
	pc[20] = .72f; pc[21] = 1.28f;

	// ---- textures: alpha maps and shadow through RenderWare, the rest direct.
	for (int k = 0; k < count; ++k)
		RwD3D9SetTexture(sector->m_pTextureAlpha[layers[k]], k);
	RwD3D9SetTexture(shadow, kShadowStage);
	bool bound = BindDirect(kStageBase, sector->m_pTextureBase, samplerAnisotropy);
	for (int k = 0; bound && k < count; ++k)
		bound = BindDirect(kStageLayer + k, sector->m_pTextureSplat[layers[k]], samplerAnisotropy);
	IDirect3DDevice9* device = Device();
	if (normals)
	{
		device->SetTexture(kStageNormal, normals->texture);
		device->SetSamplerState(kStageNormal, D3DSAMP_ADDRESSU, D3DTADDRESS_CLAMP);
		device->SetSamplerState(kStageNormal, D3DSAMP_ADDRESSV, D3DTADDRESS_CLAMP);
		device->SetSamplerState(kStageNormal, D3DSAMP_MINFILTER, D3DTEXF_LINEAR);
		device->SetSamplerState(kStageNormal, D3DSAMP_MAGFILTER, D3DTEXF_LINEAR);
		device->SetSamplerState(kStageNormal, D3DSAMP_MIPFILTER, D3DTEXF_NONE);
	}

	if (bound)
	{
		RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, (void*)TRUE);
		RwRenderStateSet(rwRENDERSTATESRCBLEND, (void*)rwBLENDSRCALPHA);
		RwRenderStateSet(rwRENDERSTATEDESTBLEND, (void*)rwBLENDINVSRCALPHA);
		RwD3D9SetVertexShader(g_Vs);
		RwD3D9SetPixelShader(g_Ps[count]);
		RwD3D9SetVertexShaderConstant(0, vc, 38);
		RwD3D9SetPixelShaderConstant(0, pc, 6);
		_RpNtlWorldSectorDrawPrimitive(instance, header);
		RwD3D9SetPixelShader(NULL);
		RwD3D9SetVertexShader(instance->vertexShader);
	}

	for (int s = kStageBase; s <= kStageNormal; ++s)
		device->SetTexture(s, NULL);
	for (int k = 0; k < count; ++k)
		RwD3D9SetTexture(NULL, k);
	RwD3D9SetTexture(NULL, kShadowStage);
	if (bound)
	{
		RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, (void*)FALSE);
		RwRenderStateSet(rwRENDERSTATESRCBLEND, (void*)rwBLENDSRCALPHA);
		RwRenderStateSet(rwRENDERSTATEDESTBLEND, (void*)rwBLENDINVSRCALPHA);
	}
	return bound ? TRUE : FALSE;
}

void NtlTerrainShaderSectorRelease(CNtlWorldSector* sector)
{
	std::map<CNtlWorldSector*, SNormalMap>::iterator found = g_NormalMaps.find(sector);
	if (found == g_NormalMaps.end())
		return;
	SafeRelease(found->second.texture);
	g_NormalMaps.erase(found);
}

void NtlTerrainShaderRelease()
{
	// At engine shutdown the device may already be gone: then the objects went with it.
	if (!RwD3D9GetCurrentD3DDevice())
	{
		g_Vs = NULL;
		memset(g_Ps, 0, sizeof(g_Ps));
		g_ShadersTried = false;
		g_Declarations.clear();
		g_NormalMaps.clear();
		g_Mipped.clear();
		return;
	}
	if (g_Vs)
		RwD3D9DeleteVertexShader(g_Vs);
	g_Vs = NULL;
	for (int i = 0; i <= dNTL_SPLAT_LAYER_NUM; ++i)
	{
		if (g_Ps[i])
			RwD3D9DeletePixelShader(g_Ps[i]);
		g_Ps[i] = NULL;
	}
	g_ShadersTried = false;
	g_Declarations.clear();
	for (std::map<CNtlWorldSector*, SNormalMap>::iterator it = g_NormalMaps.begin(); it != g_NormalMaps.end(); ++it)
		SafeRelease(it->second.texture);
	g_NormalMaps.clear();
	for (std::map<IDirect3DTexture9*, IDirect3DTexture9*>::iterator it = g_Mipped.begin(); it != g_Mipped.end(); ++it)
	{
		IDirect3DTexture9* source = it->first;
		SafeRelease(it->second);
		source->Release();
	}
	g_Mipped.clear();
}
