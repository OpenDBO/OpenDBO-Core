#pragma once
// Encryption of the connection between the game client and a server, shared by both. See docs/LOGIN-SECURITY.md.
//
// Both sides send a one-time X25519 public key in their first packet (SYS_SECURE_KEY). From then on every packet body is
// encrypted with ChaCha20-Poly1305 (RFC 8439), with a key and a packet counter per direction. The tag goes into the 12
// bytes of the packet header nothing else uses, so packets keep their size. The first 4 bytes, length and sequence, stay
// readable but are covered by the tag.
//
// The key exchange alone does not say who is on the other side. GetBinding() is a value only the two ends of this one
// connection share: the login proof and the one-time keys between servers are tied to it, so someone who sits in between
// can't pass them on.
//
// X25519 uses the number format of the public-domain ref10 code, Poly1305 follows the public-domain poly1305-donna.

#include <atomic>

#include "NtlLoginProof.h"

namespace NtlSecureChannel
{
	enum
	{
		KEY_SIZE = 32,
		HEADER_SIZE = 16,		// STHeaderBase
		CLEAR_SIZE = 4,			// length, flag and sequence
		TAG_SIZE = HEADER_SIZE - CLEAR_SIZE,
		BINDING_SIZE = 32,
		KEY_PROOF_SIZE = 16,	// NTL_MAX_SIZE_AUTH_KEY
	};

	namespace Detail
	{
		inline uint32_t Load32(const uint8_t* p)
		{
			return static_cast<uint32_t>(p[0]) | static_cast<uint32_t>(p[1]) << 8 | static_cast<uint32_t>(p[2]) << 16 | static_cast<uint32_t>(p[3]) << 24;
		}

		inline void Store32(uint8_t* p, uint32_t v)
		{
			p[0] = static_cast<uint8_t>(v);
			p[1] = static_cast<uint8_t>(v >> 8);
			p[2] = static_cast<uint8_t>(v >> 16);
			p[3] = static_cast<uint8_t>(v >> 24);
		}

		// ---- X25519: numbers mod 2^255-19 in 10 signed limbs of 26 and 25 bits

		typedef int32_t FIELD[10];

		inline int LimbBits(int i) { return (i & 1) ? 25 : 26; }

		inline void Carry(int64_t (&h)[10], int i)
		{
			const int bits = LimbBits(i);
			const int64_t c = (h[i] + (int64_t(1) << (bits - 1))) >> bits;
			if (i < 9)
				h[i + 1] += c;
			else
				h[0] += c * 19;
			h[i] -= c * (int64_t(1) << bits);
		}

		inline void Reduce(FIELD& o, int64_t (&h)[10])
		{
			static const int s_order[] = { 0, 4, 1, 5, 2, 6, 3, 7, 4, 8, 9, 0 };
			for (int i : s_order)
				Carry(h, i);
			for (int i = 0; i < 10; i++)
				o[i] = static_cast<int32_t>(h[i]);
		}

		inline void Mul(FIELD& o, const FIELD& a, const FIELD& b)
		{
			// a limb that wraps around counts 19 times; two 25 bit limbs meet half a limb too low and count twice
			int64_t b19[10], h[10] = {};
			for (int j = 0; j < 10; j++)
				b19[j] = static_cast<int64_t>(b[j]) * 19;
			for (int i = 0; i < 10; i++)
			{
				const int64_t once = a[i];
				const int64_t odd = (i & 1) ? once * 2 : once;
				for (int j = 0; j < 10 - i; j++)
					h[i + j] += ((j & 1) ? odd : once) * b[j];
				for (int j = 10 - i; j < 10; j++)
					h[i + j - 10] += ((j & 1) ? odd : once) * b19[j];
			}
			Reduce(o, h);
		}

		inline void MulSmall(FIELD& o, const FIELD& a, int32_t n)
		{
			int64_t h[10];
			for (int i = 0; i < 10; i++)
				h[i] = static_cast<int64_t>(a[i]) * n;
			Reduce(o, h);
		}

		inline void Add(FIELD& o, const FIELD& a, const FIELD& b) { for (int i = 0; i < 10; i++) o[i] = a[i] + b[i]; }
		inline void Sub(FIELD& o, const FIELD& a, const FIELD& b) { for (int i = 0; i < 10; i++) o[i] = a[i] - b[i]; }

		inline void Swap(FIELD& p, FIELD& q, int32_t bit)	// when bit is 1, in constant time
		{
			const int32_t mask = -bit;
			for (int i = 0; i < 10; i++)
			{
				const int32_t t = mask & (p[i] ^ q[i]);
				p[i] ^= t;
				q[i] ^= t;
			}
		}

		inline void Invert(FIELD& o, const FIELD& in)	// in^(p - 2)
		{
			FIELD c;
			memcpy(c, in, sizeof(c));
			for (int bit = 253; bit >= 0; bit--)
			{
				Mul(c, c, c);
				if (bit != 2 && bit != 4)
					Mul(c, c, in);
			}
			memcpy(o, c, sizeof(c));
		}

		inline void FromBytes(FIELD& o, const uint8_t (&in)[KEY_SIZE])
		{
			int64_t h[10];
			for (int i = 0, bit = 0; i < 10; bit += LimbBits(i), i++)
			{
				uint64_t v = 0;
				for (int b = 0; b < 5 && bit / 8 + b < KEY_SIZE; b++)
					v |= static_cast<uint64_t>(in[bit / 8 + b]) << (8 * b);
				h[i] = static_cast<int64_t>((v >> (bit % 8)) & ((uint64_t(1) << LimbBits(i)) - 1));	// drops the top bit
			}
			Reduce(o, h);
		}

		inline void ToBytes(uint8_t (&out)[KEY_SIZE], const FIELD& in)
		{
			int64_t h[10];
			for (int i = 0; i < 10; i++)
				h[i] = in[i];

			// q: how often p has to be taken off for the one number in [0, p)
			int64_t q = (19 * h[9] + (int64_t(1) << 24)) >> 25;
			for (int i = 0; i < 10; i++)
				q = (h[i] + q) >> LimbBits(i);
			h[0] += 19 * q;
			for (int i = 0; i < 10; i++)
			{
				const int64_t c = h[i] >> LimbBits(i);
				if (i < 9)
					h[i + 1] += c;
				h[i] -= c * (int64_t(1) << LimbBits(i));
			}

			memset(out, 0, sizeof(out));
			for (int i = 0, bit = 0; i < 10; bit += LimbBits(i), i++)
			{
				const uint64_t v = static_cast<uint64_t>(h[i]) << (bit % 8);
				for (int b = 0; b < 5 && bit / 8 + b < KEY_SIZE; b++)
					out[bit / 8 + b] |= static_cast<uint8_t>(v >> (8 * b));
			}
		}

		// the Montgomery ladder of RFC 7748
		inline void X25519(uint8_t (&out)[KEY_SIZE], const uint8_t (&secret)[KEY_SIZE], const uint8_t (&point)[KEY_SIZE])
		{
			uint8_t k[KEY_SIZE];
			memcpy(k, secret, sizeof(k));
			k[0] &= 248;
			k[31] = static_cast<uint8_t>((k[31] & 127) | 64);

			FIELD x1, x2 = { 1 }, z2 = {}, x3, z3 = { 1 };
			FromBytes(x1, point);
			memcpy(x3, x1, sizeof(x3));

			int32_t swap = 0;
			for (int t = 254; t >= 0; t--)
			{
				const int32_t bit = (k[t / 8] >> (t % 8)) & 1;
				Swap(x2, x3, swap ^ bit);
				Swap(z2, z3, swap ^ bit);
				swap = bit;

				FIELD a, aa, b, bb, c, d, da, cb, e, f;
				Add(a, x2, z2);
				Sub(b, x2, z2);
				Add(c, x3, z3);
				Sub(d, x3, z3);
				Mul(aa, a, a);
				Mul(bb, b, b);
				Mul(da, d, a);
				Mul(cb, c, b);
				Sub(e, aa, bb);
				Mul(x2, aa, bb);
				MulSmall(f, e, 121665);
				Add(f, f, aa);
				Mul(z2, e, f);
				Add(f, da, cb);
				Mul(x3, f, f);
				Sub(f, da, cb);
				Mul(f, f, f);
				Mul(z3, f, x1);
			}
			Swap(x2, x3, swap);
			Swap(z2, z3, swap);

			Invert(z2, z2);
			Mul(x2, x2, z2);
			ToBytes(out, x2);

			NtlLoginProof::SecureWipe(k, sizeof(k));
			NtlLoginProof::SecureWipe(x2, sizeof(x2));
			NtlLoginProof::SecureWipe(z2, sizeof(z2));
			NtlLoginProof::SecureWipe(x3, sizeof(x3));
			NtlLoginProof::SecureWipe(z3, sizeof(z3));
		}

		// ---- ChaCha20

		inline uint32_t Rotl(uint32_t x, int n) { return (x << n) | (x >> (32 - n)); }

		inline void QuarterRound(uint32_t& a, uint32_t& b, uint32_t& c, uint32_t& d)
		{
			a += b; d = Rotl(d ^ a, 16);
			c += d; b = Rotl(b ^ c, 12);
			a += b; d = Rotl(d ^ a, 8);
			c += d; b = Rotl(b ^ c, 7);
		}

		// one block of key stream; the nonce is 4 zero bytes and the packet counter
		inline void ChaChaBlock(const uint8_t* pKey, uint64_t packet, uint32_t block, uint8_t (&out)[64])
		{
			uint32_t in[16] = { 0x61707865, 0x3320646e, 0x79622d32, 0x6b206574 };
			for (int i = 0; i < 8; i++)
				in[4 + i] = Load32(pKey + 4 * i);
			in[12] = block;
			in[13] = 0;
			in[14] = static_cast<uint32_t>(packet);
			in[15] = static_cast<uint32_t>(packet >> 32);

			uint32_t x[16];
			memcpy(x, in, sizeof(x));
			for (int i = 0; i < 10; i++)
			{
				QuarterRound(x[0], x[4], x[8], x[12]);
				QuarterRound(x[1], x[5], x[9], x[13]);
				QuarterRound(x[2], x[6], x[10], x[14]);
				QuarterRound(x[3], x[7], x[11], x[15]);
				QuarterRound(x[0], x[5], x[10], x[15]);
				QuarterRound(x[1], x[6], x[11], x[12]);
				QuarterRound(x[2], x[7], x[8], x[13]);
				QuarterRound(x[3], x[4], x[9], x[14]);
			}
			for (int i = 0; i < 16; i++)
				Store32(out + 4 * i, x[i] + in[i]);
		}

		inline void ChaChaXor(const uint8_t* pKey, uint64_t packet, uint8_t* p, size_t size)
		{
			uint8_t stream[64];
			for (uint32_t block = 1; size > 0; block++)	// block 0 makes the Poly1305 key
			{
				ChaChaBlock(pKey, packet, block, stream);
				const size_t take = size < sizeof(stream) ? size : sizeof(stream);
				for (size_t i = 0; i < take; i++)
					p[i] ^= stream[i];
				p += take;
				size -= take;
			}
		}

		// ---- Poly1305, 5 limbs of 26 bits. The messages here are whole blocks: RFC 8439 pads both parts to 16 bytes

		class CPoly1305
		{
		public:

			explicit CPoly1305(const uint8_t* pKey)	// 32 bytes, for one message
			{
				m_r[0] = Load32(pKey) & 0x3ffffff;
				m_r[1] = (Load32(pKey + 3) >> 2) & 0x3ffff03;
				m_r[2] = (Load32(pKey + 6) >> 4) & 0x3ffc0ff;
				m_r[3] = (Load32(pKey + 9) >> 6) & 0x3f03fff;
				m_r[4] = (Load32(pKey + 12) >> 8) & 0x00fffff;
				memset(m_h, 0, sizeof(m_h));
				for (int i = 0; i < 4; i++)
					m_pad[i] = Load32(pKey + 16 + 4 * i);
			}

			void UpdatePadded(const uint8_t* p, size_t size)
			{
				for (; size >= 16; p += 16, size -= 16)
					Block(p);
				if (size > 0)
				{
					uint8_t last[16] = { 0, };
					memcpy(last, p, size);
					Block(last);
				}
			}

			void Final(uint8_t (&tag)[16])
			{
				uint32_t h0 = m_h[0], h1 = m_h[1], h2 = m_h[2], h3 = m_h[3], h4 = m_h[4];
				uint32_t c = h1 >> 26; h1 &= 0x3ffffff;
				h2 += c; c = h2 >> 26; h2 &= 0x3ffffff;
				h3 += c; c = h3 >> 26; h3 &= 0x3ffffff;
				h4 += c; c = h4 >> 26; h4 &= 0x3ffffff;
				h0 += c * 5; c = h0 >> 26; h0 &= 0x3ffffff;
				h1 += c;

				// h - p, taken when h was not smaller
				uint32_t g0 = h0 + 5; c = g0 >> 26; g0 &= 0x3ffffff;
				uint32_t g1 = h1 + c; c = g1 >> 26; g1 &= 0x3ffffff;
				uint32_t g2 = h2 + c; c = g2 >> 26; g2 &= 0x3ffffff;
				uint32_t g3 = h3 + c; c = g3 >> 26; g3 &= 0x3ffffff;
				uint32_t g4 = h4 + c - (1 << 26);
				const uint32_t mask = (g4 >> 31) - 1;
				h0 = (h0 & ~mask) | (g0 & mask);
				h1 = (h1 & ~mask) | (g1 & mask);
				h2 = (h2 & ~mask) | (g2 & mask);
				h3 = (h3 & ~mask) | (g3 & mask);
				h4 = (h4 & ~mask) | (g4 & mask);

				const uint32_t w[4] = { h0 | (h1 << 26), (h1 >> 6) | (h2 << 20), (h2 >> 12) | (h3 << 14), (h3 >> 18) | (h4 << 8) };
				uint64_t f = 0;
				for (int i = 0; i < 4; i++)
				{
					f = static_cast<uint64_t>(w[i]) + m_pad[i] + (f >> 32);
					Store32(tag + 4 * i, static_cast<uint32_t>(f));
				}
			}

		private:

			void Block(const uint8_t* p)
			{
				const uint64_t r0 = m_r[0], r1 = m_r[1], r2 = m_r[2], r3 = m_r[3], r4 = m_r[4];
				const uint64_t s1 = r1 * 5, s2 = r2 * 5, s3 = r3 * 5, s4 = r4 * 5;

				const uint64_t h0 = m_h[0] + (Load32(p) & 0x3ffffff);
				const uint64_t h1 = m_h[1] + ((Load32(p + 3) >> 2) & 0x3ffffff);
				const uint64_t h2 = m_h[2] + ((Load32(p + 6) >> 4) & 0x3ffffff);
				const uint64_t h3 = m_h[3] + ((Load32(p + 9) >> 6) & 0x3ffffff);
				const uint64_t h4 = m_h[4] + ((Load32(p + 12) >> 8) | (1 << 24));

				uint64_t d0 = h0 * r0 + h1 * s4 + h2 * s3 + h3 * s2 + h4 * s1;
				uint64_t d1 = h0 * r1 + h1 * r0 + h2 * s4 + h3 * s3 + h4 * s2;
				uint64_t d2 = h0 * r2 + h1 * r1 + h2 * r0 + h3 * s4 + h4 * s3;
				uint64_t d3 = h0 * r3 + h1 * r2 + h2 * r1 + h3 * r0 + h4 * s4;
				uint64_t d4 = h0 * r4 + h1 * r3 + h2 * r2 + h3 * r1 + h4 * r0;

				uint64_t c = d0 >> 26; m_h[0] = static_cast<uint32_t>(d0) & 0x3ffffff;
				d1 += c; c = d1 >> 26; m_h[1] = static_cast<uint32_t>(d1) & 0x3ffffff;
				d2 += c; c = d2 >> 26; m_h[2] = static_cast<uint32_t>(d2) & 0x3ffffff;
				d3 += c; c = d3 >> 26; m_h[3] = static_cast<uint32_t>(d3) & 0x3ffffff;
				d4 += c; c = d4 >> 26; m_h[4] = static_cast<uint32_t>(d4) & 0x3ffffff;
				c = m_h[0] + c * 5;
				m_h[0] = static_cast<uint32_t>(c) & 0x3ffffff;
				m_h[1] += static_cast<uint32_t>(c >> 26);
			}

			uint32_t	m_r[5];
			uint32_t	m_h[5];
			uint32_t	m_pad[4];
		};

		inline void Tag(const uint8_t* pKey, uint64_t packet, const uint8_t* pClear, size_t clearSize, const uint8_t* pBody, size_t bodySize, uint8_t (&tag)[16])
		{
			uint8_t block[64];
			ChaChaBlock(pKey, packet, 0, block);

			CPoly1305 poly(block);
			poly.UpdatePadded(pClear, clearSize);
			poly.UpdatePadded(pBody, bodySize);

			uint8_t sizes[16] = { 0, };
			Store32(sizes, static_cast<uint32_t>(clearSize));
			Store32(sizes + 8, static_cast<uint32_t>(bodySize));
			poly.UpdatePadded(sizes, sizeof(sizes));
			poly.Final(tag);
			NtlLoginProof::SecureWipe(block, sizeof(block));
		}
	}

	// One end of a connection. Seal() and Open() may run on different threads, each on one at a time
	class CChannel
	{
	public:

		CChannel() = default;

		// a copy would use the same key and counter for two different packets, which breaks both
		CChannel(const CChannel&) = delete;
		CChannel& operator=(const CChannel&) = delete;

		~CChannel()
		{
			NtlLoginProof::SecureWipe(m_secret, sizeof(m_secret));
			NtlLoginProof::SecureWipe(m_sealKey, sizeof(m_sealKey));
			NtlLoginProof::SecureWipe(m_openKey, sizeof(m_openKey));
		}

		// a new key pair for this connection; false when the system has no random numbers
		bool Start()
		{
			static const uint8_t s_base[KEY_SIZE] = { 9 };

			if (!NtlLoginProof::RandomBytes(m_secret, sizeof(m_secret)))
				return false;

			Detail::X25519(m_public, m_secret, s_base);
			return true;
		}

		const uint8_t (&GetPublicKey() const)[KEY_SIZE] { return m_public; }

		// with the public key of the other side; false when that is no usable key
		bool Finish(const uint8_t (&peerPublic)[KEY_SIZE], bool bServer)
		{
			uint8_t shared[KEY_SIZE];
			Detail::X25519(shared, m_secret, peerPublic);
			NtlLoginProof::SecureWipe(m_secret, sizeof(m_secret));

			uint8_t any = 0;
			for (int i = 0; i < KEY_SIZE; i++)
				any |= shared[i];
			if (any == 0)
				return false;

			if (bServer)
				MakeKeys(shared, peerPublic, m_public, m_openKey, m_sealKey);
			else
				MakeKeys(shared, m_public, peerPublic, m_sealKey, m_openKey);
			NtlLoginProof::SecureWipe(shared, sizeof(shared));

			m_bReady = true;
			return true;
		}

		bool IsReady() const { return m_bReady; }

		// the same on both ends of this connection and on no other; only once it is ready
		const uint8_t (&GetBinding() const)[BINDING_SIZE] { return m_binding; }

		// pPacket is the whole packet, header included
		void Seal(uint8_t* pPacket, size_t size)
		{
			uint8_t tag[16];
			Detail::ChaChaXor(m_sealKey, m_nSealed, pPacket + HEADER_SIZE, size - HEADER_SIZE);
			Detail::Tag(m_sealKey, m_nSealed, pPacket, CLEAR_SIZE, pPacket + HEADER_SIZE, size - HEADER_SIZE, tag);
			memcpy(pPacket + CLEAR_SIZE, tag, TAG_SIZE);
			++m_nSealed;
		}

		// false when the packet was not sent by the other end, or was changed, repeated or left out on the way
		bool Open(uint8_t* pPacket, size_t size)
		{
			uint8_t tag[16];
			Detail::Tag(m_openKey, m_nOpened, pPacket, CLEAR_SIZE, pPacket + HEADER_SIZE, size - HEADER_SIZE, tag);
			if (!NtlLoginProof::SameBytes(pPacket + CLEAR_SIZE, tag, TAG_SIZE))
				return false;

			Detail::ChaChaXor(m_openKey, m_nOpened, pPacket + HEADER_SIZE, size - HEADER_SIZE);
			++m_nOpened;
			return true;
		}

	private:

		typedef uint8_t KEY[KEY_SIZE];

		void MakeKeys(const KEY& shared, const KEY& client, const KEY& server, KEY& clientToServer, KEY& serverToClient)
		{
			MakeKey(shared, "DBO client to server", client, server, clientToServer);
			MakeKey(shared, "DBO server to client", client, server, serverToClient);
			MakeKey(shared, "DBO binding", client, server, m_binding);
		}

		template <size_t N>
		static void MakeKey(const KEY& shared, const char (&label)[N], const KEY& client, const KEY& server, KEY& key)
		{
			NtlLoginProof::CHmacSha256 mac(shared, sizeof(shared));
			mac.UpdateLabel(label);
			mac.Update(client, sizeof(client));
			mac.Update(server, sizeof(server));
			mac.Final(key);
		}

		std::atomic<bool>	m_bReady{ false };
		uint64_t			m_nSealed = 0;
		uint64_t			m_nOpened = 0;
		uint8_t				m_secret[KEY_SIZE] = {};
		uint8_t				m_public[KEY_SIZE] = {};
		uint8_t				m_sealKey[KEY_SIZE] = {};
		uint8_t				m_openKey[KEY_SIZE] = {};
		uint8_t				m_binding[BINDING_SIZE] = {};
	};

	// The one-time key a server hands out for the next one is never sent back. Each side proves it has it, for this
	// connection: the client with bServer false, the server with bServer true
	inline void ProveKey(const void* pAuthKey, const uint8_t (&binding)[BINDING_SIZE], bool bServer, uint8_t (&proof)[KEY_PROOF_SIZE])
	{
		uint8_t digest[NtlLoginProof::KEY_SIZE];
		NtlLoginProof::CHmacSha256 mac(pAuthKey, KEY_PROOF_SIZE);
		if (bServer)
			mac.UpdateLabel("DBO server");
		else
			mac.UpdateLabel("DBO client");
		mac.Update(binding, sizeof(binding));
		mac.Final(digest);
		memcpy(proof, digest, sizeof(proof));
	}
}
