from cryptography.hazmat.primitives import hashes
import hashlib


class HashFunctions:
    @staticmethod
    def sha256(data: bytes) -> bytes:
        """SHA-256哈希"""
        digest = hashes.Hash(hashes.SHA256())
        digest.update(data)
        return digest.finalize()

    @staticmethod
    def sha3_256(data: bytes) -> bytes:
        """SHA3-256哈希（抗量子候选）"""
        digest = hashes.Hash(hashes.SHA3_256())
        digest.update(data)
        return digest.finalize()

    @staticmethod
    def blake2b(data: bytes, key: bytes = None) -> bytes:
        """BLAKE2b哈希（快速且安全）"""
        if key:
            digest = hashes.Hash(hashes.BLAKE2b(64, key=key))
        else:
            digest = hashes.Hash(hashes.BLAKE2b(64))
        digest.update(data)
        return digest.finalize()