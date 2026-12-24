#pragma once
// Login proof and password storage (SCRAM, RFC 5802, with SHA-256), shared by the client and the servers.
//
// The game client never sends the password, only sha3-256(password) as 64 hex characters ("the hash" below). On its own
// that hash is as good as the password: whoever sees it on the wire or in the accounts table can log in with it.
//   - Storage: the accounts table keeps a record made from the hash with a random salt and a slow derivation.
//     The record can check a login, but it cannot be used to log in.
//   - Login: the client proves it knows the hash for a random server nonce, and the server proves it has the record.
//     Both are worth nothing afterwards, or on another connection.
//
//   salted    = PBKDF2-HMAC-SHA256(hash, salt, iterations)
//   clientKey = HMAC(salted, "Client Key")      storedKey = SHA256(clientKey)
//   proof     = clientKey XOR HMAC(storedKey, message)
//
// Record: $d1$ + base64(salt + storedKey), 63 characters, so it fits the 64 character columns the plain hash uses.
// "d1" stands for the sizes and ITERATIONS below; changing one of them needs a new name.
// Header-only like sha3.h, except for RandomBytes. See docs/LOGIN-SECURITY.md.

#include <stddef.h>
#include <stdint.h>
#include <string.h>
#include <string>

namespace NtlLoginProof
{
	enum
	{
		SALT_SIZE = 12,
		NONCE_SIZE = 32,
		KEY_SIZE = 32,				// SHA-256 digest
	};

	constexpr uint32_t ITERATIONS = 120000;			// of every $d1$ record; the client refuses less
	constexpr uint32_t MAX_ITERATIONS = 1000000;	// and works no longer than this for a server

	// from the system generator, at most 256 bytes; false when it fails. In NtlRandomGenerator.cpp
	bool RandomBytes(void* pBuffer, size_t size);

	// memset for secrets: the compiler drops a memset of memory nobody reads again
	inline void SecureWipe(void* pBuffer, size_t size)
	{
		volatile uint8_t* p = static_cast<volatile uint8_t*>(pBuffer);
		while (size-- > 0)
			*p++ = 0;
	}

	class CSha256
	{
	public:

		CSha256() { Init(); }

		void Init()
		{
			static const uint32_t s_init[8] = {
				0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19 };

			memcpy(m_state, s_init, sizeof(m_state));
			m_total = 0;
		}

		void Update(const void* pData, size_t size)
		{
			const uint8_t* p = static_cast<const uint8_t*>(pData);
			size_t used = static_cast<size_t>(m_total % 64);
			m_total += size;

			while (size > 0)
			{
				size_t take = 64 - used;
				if (take > size)
					take = size;

				memcpy(m_block + used, p, take);
				p += take;
				size -= take;
				used += take;

				if (used == 64)
				{
					Transform();
					used = 0;
				}
			}
		}

		void Final(uint8_t (&digest)[KEY_SIZE])
		{
			const uint64_t bits = m_total * 8;
			size_t used = static_cast<size_t>(m_total % 64);

			m_block[used++] = 0x80;
			if (used > 56)
			{
				memset(m_block + used, 0, 64 - used);
				Transform();
				used = 0;
			}
			memset(m_block + used, 0, 56 - used);
			for (int i = 0; i < 8; i++)
				m_block[56 + i] = static_cast<uint8_t>(bits >> (56 - 8 * i));
			Transform();

			for (int i = 0; i < 8; i++)
			{
				digest[i * 4] = static_cast<uint8_t>(m_state[i] >> 24);
				digest[i * 4 + 1] = static_cast<uint8_t>(m_state[i] >> 16);
				digest[i * 4 + 2] = static_cast<uint8_t>(m_state[i] >> 8);
				digest[i * 4 + 3] = static_cast<uint8_t>(m_state[i]);
			}
		}

	private:

		static uint32_t Rotr(uint32_t x, int n) { return (x >> n) | (x << (32 - n)); }

		void Transform()
		{
			static const uint32_t k[64] = {
				0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
				0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
				0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
				0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
				0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
				0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
				0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
				0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2 };

			uint32_t w[64];
			for (int i = 0; i < 16; i++)
			{
				w[i] = (static_cast<uint32_t>(m_block[i * 4]) << 24) | (static_cast<uint32_t>(m_block[i * 4 + 1]) << 16)
					| (static_cast<uint32_t>(m_block[i * 4 + 2]) << 8) | static_cast<uint32_t>(m_block[i * 4 + 3]);
			}
			for (int i = 16; i < 64; i++)
			{
				const uint32_t s0 = Rotr(w[i - 15], 7) ^ Rotr(w[i - 15], 18) ^ (w[i - 15] >> 3);
				const uint32_t s1 = Rotr(w[i - 2], 17) ^ Rotr(w[i - 2], 19) ^ (w[i - 2] >> 10);
				w[i] = w[i - 16] + s0 + w[i - 7] + s1;
			}

			uint32_t a = m_state[0], b = m_state[1], c = m_state[2], d = m_state[3];
			uint32_t e = m_state[4], f = m_state[5], g = m_state[6], h = m_state[7];
			for (int i = 0; i < 64; i++)
			{
				const uint32_t t1 = h + (Rotr(e, 6) ^ Rotr(e, 11) ^ Rotr(e, 25)) + ((e & f) ^ (~e & g)) + k[i] + w[i];
				const uint32_t t2 = (Rotr(a, 2) ^ Rotr(a, 13) ^ Rotr(a, 22)) + ((a & b) ^ (a & c) ^ (b & c));
				h = g; g = f; f = e; e = d + t1;
				d = c; c = b; b = a; a = t1 + t2;
			}

			m_state[0] += a; m_state[1] += b; m_state[2] += c; m_state[3] += d;
			m_state[4] += e; m_state[5] += f; m_state[6] += g; m_state[7] += h;
		}

		uint32_t	m_state[8];
		uint64_t	m_total;
		uint8_t		m_block[64];
	};

	// assigning a keyed one restarts it, which is what makes Derive fast
	class CHmacSha256
	{
	public:

		CHmacSha256(const void* pKey, size_t size)
		{
			uint8_t pad[64] = { 0, };
			if (size > sizeof(pad))
			{
				uint8_t digest[KEY_SIZE];
				CSha256 hash;
				hash.Update(pKey, size);
				hash.Final(digest);
				memcpy(pad, digest, sizeof(digest));
			}
			else
				memcpy(pad, pKey, size);

			for (size_t i = 0; i < sizeof(pad); i++)
				pad[i] ^= 0x36;
			m_inner.Update(pad, sizeof(pad));

			for (size_t i = 0; i < sizeof(pad); i++)
				pad[i] ^= 0x36 ^ 0x5c;
			m_outer.Update(pad, sizeof(pad));
			SecureWipe(pad, sizeof(pad));
		}

		CHmacSha256(const CHmacSha256&) = default;
		CHmacSha256& operator=(const CHmacSha256&) = default;

		~CHmacSha256()
		{
			SecureWipe(&m_inner, sizeof(m_inner));
			SecureWipe(&m_outer, sizeof(m_outer));
		}

		void Update(const void* pData, size_t size) { m_inner.Update(pData, size); }

		// a string literal, without its end
		template <size_t N>
		void UpdateLabel(const char (&label)[N]) { m_inner.Update(label, N - 1); }

		void Final(uint8_t (&mac)[KEY_SIZE])
		{
			uint8_t digest[KEY_SIZE];
			m_inner.Final(digest);
			m_outer.Update(digest, sizeof(digest));
			m_outer.Final(mac);
		}

	private:

		CSha256		m_inner;
		CSha256		m_outer;
	};

	// one block of PBKDF2-HMAC-SHA256, which is all a 32 byte key needs
	inline void Derive(const void* pSecret, size_t secretSize, const void* pSalt, size_t saltSize, uint32_t iterations, uint8_t (&key)[KEY_SIZE])
	{
		const CHmacSha256 keyed(pSecret, secretSize);
		const uint8_t firstBlock[4] = { 0, 0, 0, 1 };

		uint8_t u[KEY_SIZE];
		CHmacSha256 mac = keyed;
		mac.Update(pSalt, saltSize);
		mac.Update(firstBlock, sizeof(firstBlock));
		mac.Final(u);
		memcpy(key, u, sizeof(key));

		for (uint32_t i = 1; i < iterations; i++)
		{
			mac = keyed;
			mac.Update(u, sizeof(u));
			mac.Final(u);
			for (int j = 0; j < KEY_SIZE; j++)
				key[j] ^= u[j];
		}
		SecureWipe(u, sizeof(u));
	}

	// true when both are equal; takes the same time wherever they differ
	inline bool SameBytes(const void* pLeft, const void* pRight, size_t size)
	{
		const uint8_t* l = static_cast<const uint8_t*>(pLeft);
		const uint8_t* r = static_cast<const uint8_t*>(pRight);
		uint8_t diff = 0;
		for (size_t i = 0; i < size; i++)
			diff |= static_cast<uint8_t>(l[i] ^ r[i]);
		return diff == 0;
	}

	struct sRECORD
	{
		uint32_t	iterations;
		uint8_t		salt[SALT_SIZE];
		uint8_t		storedKey[KEY_SIZE];
	};

	// what the proof signs; both sides fill it from the packets of this one login
	struct sMESSAGE
	{
		const void*		pUserId;		// the user id field exactly as sent
		size_t			userIdSize;
		const uint8_t*	pServerNonce;	// NONCE_SIZE
		const uint8_t*	pClientNonce;	// NONCE_SIZE
		const uint8_t*	pChannel;		// KEY_SIZE, NtlSecureChannel::CChannel::GetBinding(): the proof is only good on this connection
	};

	namespace Detail
	{
		inline void ClientKey(const char* pszHash, const uint8_t* pSalt, uint32_t iterations, uint8_t (&key)[KEY_SIZE])
		{
			uint8_t salted[KEY_SIZE];
			Derive(pszHash, strlen(pszHash), pSalt, SALT_SIZE, iterations, salted);
			CHmacSha256 mac(salted, sizeof(salted));
			mac.UpdateLabel("Client Key");
			mac.Final(key);
			SecureWipe(salted, sizeof(salted));
		}

		inline void StoredKey(const uint8_t (&clientKey)[KEY_SIZE], uint8_t (&storedKey)[KEY_SIZE])
		{
			CSha256 hash;
			hash.Update(clientKey, sizeof(clientKey));
			hash.Final(storedKey);
		}

		inline void Signature(const sRECORD& record, const sMESSAGE& message, bool bServer, uint8_t (&signature)[KEY_SIZE])
		{
			uint8_t count[4];
			for (int i = 0; i < 4; i++)
				count[i] = static_cast<uint8_t>(record.iterations >> (8 * i));

			CHmacSha256 mac(record.storedKey, sizeof(record.storedKey));
			if (bServer)
				mac.UpdateLabel("DBO-SERVER-1");
			else
				mac.UpdateLabel("DBO-CLIENT-1");
			mac.Update(message.pUserId, message.userIdSize);
			mac.Update(message.pServerNonce, NONCE_SIZE);
			mac.Update(message.pClientNonce, NONCE_SIZE);
			mac.Update(message.pChannel, KEY_SIZE);
			mac.Update(record.salt, sizeof(record.salt));
			mac.Update(count, sizeof(count));
			mac.Final(signature);
		}

		inline const char* Alphabet() { return "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"; }

		inline std::string ToBase64(const uint8_t* p, size_t size)	// without padding
		{
			std::string out;
			uint32_t bits = 0;
			int count = 0;
			for (size_t i = 0; i < size; i++)
			{
				bits = bits << 8 | p[i];
				for (count += 8; count >= 6; count -= 6)
					out += Alphabet()[bits >> (count - 6) & 63];
			}
			if (count > 0)
				out += Alphabet()[bits << (6 - count) & 63];
			return out;
		}

		inline bool FromBase64(const char* psz, uint8_t* p, size_t size)	// exactly size bytes
		{
			uint32_t bits = 0;
			int count = 0;
			size_t done = 0;
			for (; *psz; psz++)
			{
				const char* pFound = strchr(Alphabet(), *psz);
				if (!pFound)
					return false;
				bits = bits << 6 | static_cast<uint32_t>(pFound - Alphabet());
				count += 6;
				if (count >= 8)
				{
					count -= 8;
					if (done == size)
						return false;
					p[done++] = static_cast<uint8_t>(bits >> count);
				}
			}
			return done == size && count < 6;
		}
	}

	// is this column value a record, or still the plain hash?
	inline bool IsRecord(const char* pszStored) { return strncmp(pszStored, "$d1$", 4) == 0; }

	inline bool ParseRecord(const char* pszStored, sRECORD& record)
	{
		uint8_t data[SALT_SIZE + KEY_SIZE];
		if (!IsRecord(pszStored) || !Detail::FromBase64(pszStored + 4, data, sizeof(data)))
			return false;

		record.iterations = ITERATIONS;
		memcpy(record.salt, data, SALT_SIZE);
		memcpy(record.storedKey, data + SALT_SIZE, KEY_SIZE);
		return true;
	}

	inline std::string FormatRecord(const sRECORD& record)
	{
		uint8_t data[SALT_SIZE + KEY_SIZE];
		memcpy(data, record.salt, SALT_SIZE);
		memcpy(data + SALT_SIZE, record.storedKey, KEY_SIZE);
		return "$d1$" + Detail::ToBase64(data, sizeof(data));
	}

	// a new record for a hash; false when the system has no random numbers
	inline bool MakeRecord(const char* pszHash, sRECORD& record)
	{
		if (!RandomBytes(record.salt, sizeof(record.salt)))
			return false;

		uint8_t clientKey[KEY_SIZE];
		record.iterations = ITERATIONS;
		Detail::ClientKey(pszHash, record.salt, record.iterations, clientKey);
		Detail::StoredKey(clientKey, record.storedKey);
		SecureWipe(clientKey, sizeof(clientKey));
		return true;
	}

	// checks a hash sent by the client against the column, whether that is still the plain hash or a record
	inline bool CheckHash(const char* pszStored, const char* pszHash)
	{
		if (!IsRecord(pszStored))
		{
			const size_t size = strlen(pszStored);
			return size == strlen(pszHash) && SameBytes(pszStored, pszHash, size);
		}

		sRECORD record;
		if (!ParseRecord(pszStored, record))
			return false;

		uint8_t clientKey[KEY_SIZE], storedKey[KEY_SIZE];
		Detail::ClientKey(pszHash, record.salt, record.iterations, clientKey);
		Detail::StoredKey(clientKey, storedKey);
		SecureWipe(clientKey, sizeof(clientKey));
		return SameBytes(storedKey, record.storedKey, sizeof(storedKey));
	}

	// client side; serverProof is what the real server answers with
	inline void MakeProof(const char* pszHash, const uint8_t* pSalt, uint32_t iterations, const sMESSAGE& message, uint8_t (&proof)[KEY_SIZE], uint8_t (&serverProof)[KEY_SIZE])
	{
		sRECORD record;
		uint8_t clientKey[KEY_SIZE];
		record.iterations = iterations;
		memcpy(record.salt, pSalt, sizeof(record.salt));
		Detail::ClientKey(pszHash, record.salt, iterations, clientKey);
		Detail::StoredKey(clientKey, record.storedKey);

		Detail::Signature(record, message, true, serverProof);
		Detail::Signature(record, message, false, proof);
		for (int i = 0; i < KEY_SIZE; i++)
			proof[i] ^= clientKey[i];
		SecureWipe(clientKey, sizeof(clientKey));
		SecureWipe(&record, sizeof(record));
	}

	// server side, after CheckProof: only a server that has the record of the account can make it
	inline void MakeServerProof(const sRECORD& record, const sMESSAGE& message, uint8_t (&serverProof)[KEY_SIZE])
	{
		Detail::Signature(record, message, true, serverProof);
	}

	// server side: cheap, the slow derivation is done by the client
	inline bool CheckProof(const sRECORD& record, const sMESSAGE& message, const uint8_t (&proof)[KEY_SIZE])
	{
		uint8_t clientKey[KEY_SIZE], storedKey[KEY_SIZE];
		Detail::Signature(record, message, false, clientKey);
		for (int i = 0; i < KEY_SIZE; i++)
			clientKey[i] ^= proof[i];
		Detail::StoredKey(clientKey, storedKey);
		SecureWipe(clientKey, sizeof(clientKey));
		return SameBytes(storedKey, record.storedKey, sizeof(storedKey));
	}
}
