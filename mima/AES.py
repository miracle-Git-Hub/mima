from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding as sym_padding
import os


class AESCipher:
    def __init__(self, key_size=256):
        """初始化AES加密器

        Args:
            key_size: 密钥长度，可选128、192、256位
        """
        self.key_size = key_size
        self.key = None

    def generate_key(self):
        """生成随机AES密钥"""
        self.key = os.urandom(self.key_size // 8)  # 字节长度=位数/8
        return self.key

    def encrypt_gcm(self, plaintext: bytes, associated_data: bytes = None) -> bytes:
        """AES-GCM加密

        Args:
            plaintext: 明文数据
            associated_data: 关联数据（额外认证但不加密）

        Returns:
            bytes: IV(12字节) + Tag(16字节) + 密文
        """
        if not self.key:
            raise ValueError("密钥未初始化")

        # 生成随机IV（推荐12字节）
        iv = os.urandom(12)

        # 创建加密器
        cipher = Cipher(
            algorithms.AES(self.key),
            modes.GCM(iv)
        )
        encryptor = cipher.encryptor()

        # 添加关联数据（可选）
        if associated_data:
            encryptor.authenticate_additional_data(associated_data)

        # 加密
        ciphertext = encryptor.update(plaintext) + encryptor.finalize()

        # 获取认证标签
        tag = encryptor.tag

        # 返回: IV + Tag + 密文
        return iv + tag + ciphertext

    def decrypt_gcm(self, ciphertext_data: bytes, associated_data: bytes = None) -> bytes:
        """AES-GCM解密"""
        if not self.key:
            raise ValueError("密钥未初始化")

        # 解析数据：IV(12) + Tag(16) + 密文
        iv = ciphertext_data[:12]
        tag = ciphertext_data[12:28]
        ciphertext = ciphertext_data[28:]

        # 创建解密器
        cipher = Cipher(
            algorithms.AES(self.key),
            modes.GCM(iv, tag)
        )
        decryptor = cipher.decryptor()

        # 添加关联数据
        if associated_data:
            decryptor.authenticate_additional_data(associated_data)

        # 解密
        try:
            plaintext = decryptor.update(ciphertext) + decryptor.finalize()
            return plaintext
        except Exception as e:
            raise ValueError(f"解密失败或认证失败: {e}")

    def encrypt_cbc(self, plaintext: bytes) -> bytes:
        """AES-CBC加密（兼容性方案）"""
        # 生成随机IV
        iv = os.urandom(16)

        # PKCS7填充
        padder = sym_padding.PKCS7(128).padder()
        padded_data = padder.update(plaintext) + padder.finalize()

        # 加密
        cipher = Cipher(algorithms.AES(self.key), modes.CBC(iv))
        encryptor = cipher.encryptor()
        ciphertext = encryptor.update(padded_data) + encryptor.finalize()

        return iv + ciphertext