import os
import time
from functools import lru_cache

from cryptography.hazmat.primitives import serialization


class OptimizedCrypto:
    def __init__(self):
        # 缓存常用的公钥序列化结果
        self._pubkey_cache = {}

    @lru_cache(maxsize=128)
    def get_serialized_pubkey(self, public_key):
        """缓存公钥序列化结果"""
        return public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )

    def batch_encrypt(self, messages: list, public_key):
        """批量加密优化"""
        # 为所有消息使用同一个会话密钥
        session_key = os.urandom(32)
        encrypted_key = self.rsa.encrypt(session_key, public_key)

        results = []
        self.aes.key = session_key

        for msg in messages:
            ciphertext = self.aes.encrypt_gcm(msg)
            results.append({
                'encrypted_key': encrypted_key,  # 重用
                'ciphertext': ciphertext
            })

        return results