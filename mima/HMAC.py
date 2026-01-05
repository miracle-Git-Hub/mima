import os

from cryptography.hazmat.primitives import hmac, hashes


class HMACAuth:
    def __init__(self, key: bytes = None):
        self.key = key or os.urandom(32)

    def compute(self, data: bytes) -> bytes:
        """计算HMAC-SHA256"""
        h = hmac.HMAC(self.key, hashes.SHA256())
        h.update(data)
        return h.finalize()

    def verify(self, data: bytes, mac: bytes) -> bool:
        """验证HMAC"""
        h = hmac.HMAC(self.key, hashes.SHA256())
        h.update(data)
        try:
            h.verify(mac)
            return True
        except Exception:
            return False