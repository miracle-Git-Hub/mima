from PBKDF2 import KeyDerivation
from AES import AESCipher


class SecureConfigManager:
    """安全配置文件管理器"""

    def __init__(self, master_password: str):
        self.master_key, self.salt = KeyDerivation.pbkdf2_derive(
            master_password,
            iterations=310000  # OWASP推荐值
        )
        self.aes = AESCipher(256)
        self.aes.key = self.master_key

    def encrypt_config(self, config: dict) -> bytes:
        """加密配置文件"""
        import json
        config_json = json.dumps(config).encode('utf-8')
        return self.aes.encrypt_gcm(config_json)

    def decrypt_config(self, encrypted_config: bytes) -> dict:
        """解密配置文件"""
        import json
        decrypted = self.aes.decrypt_gcm(encrypted_config)
        return json.loads(decrypted.decode('utf-8'))