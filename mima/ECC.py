from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


class ECCCipher:
    def __init__(self, curve=ec.SECP256R1):
        """初始化ECC，默认使用P-256曲线"""
        self.curve = curve
        self.private_key = None
        self.public_key = None

    def generate_keypair(self):
        """生成ECC密钥对"""
        self.private_key = ec.generate_private_key(self.curve())
        self.public_key = self.private_key.public_key()
        return self.private_key, self.public_key

    def ecdh_key_exchange(self, peer_public_key):
        """ECDH密钥交换"""
        shared_key = self.private_key.exchange(ec.ECDH(), peer_public_key)

        # 使用HKDF派生最终密钥
        derived_key = HKDF(
            algorithm=hashes.SHA256(),
            length=32,  # AES-256密钥长度
            salt=None,
            info=b'ecdh key derivation'
        ).derive(shared_key)

        return derived_key

    def sign(self, data: bytes) -> bytes:
        """ECDSA签名"""
        signature = self.private_key.sign(
            data,
            ec.ECDSA(hashes.SHA256())
        )
        return signature

    def verify(self, data: bytes, signature: bytes, public_key=None) -> bool:
        """验证ECDSA签名"""
        if public_key is None:
            public_key = self.public_key

        try:
            public_key.verify(
                signature,
                data,
                ec.ECDSA(hashes.SHA256())
            )
            return True
        except Exception:
            return False