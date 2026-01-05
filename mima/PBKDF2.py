import os

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import base64


class KeyDerivation:
    @staticmethod
    def pbkdf2_derive(password: str, salt: bytes = None,
                      iterations: int = 100000, length: int = 32) -> tuple:
        """从密码派生密钥

        Args:
            password: 密码字符串
            salt: 盐值（如无则随机生成）
            iterations: 迭代次数
            length: 派生密钥长度

        Returns:
            tuple: (派生密钥, 使用的盐)
        """
        if salt is None:
            salt = os.urandom(16)

        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=length,
            salt=salt,
            iterations=iterations
        )

        key = kdf.derive(password.encode('utf-8'))
        return key, salt

    @staticmethod
    def hkdf_derive(ikm: bytes, salt: bytes = None,
                    info: bytes = b'', length: int = 32) -> bytes:
        """HKDF密钥派生

        Args:
            ikm: 输入密钥材料
            salt: 盐值
            info: 上下文信息
            length: 输出密钥长度

        Returns:
            派生密钥
        """
        hkdf = HKDF(
            algorithm=hashes.SHA256(),
            length=length,
            salt=salt,
            info=info
        )
        return hkdf.derive(ikm)