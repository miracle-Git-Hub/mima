from ECC import ECCCipher
from HMAC import HMACAuth
from RSA import RSACipher
from AES import AESCipher


class HybridEncryptionSystem:
    def __init__(self):
        self.rsa = RSACipher(2048)
        self.aes = AESCipher(256)
        self.ec = ECCCipher()
        self.hmac_auth = HMACAuth()

    def encrypt_message(self, plaintext: bytes, recipient_public_key) -> dict:
        """混合加密：加密消息

        流程：
        1. 生成随机AES会话密钥
        2. 用AES加密明文
        3. 用RSA加密AES密钥
        4. 添加HMAC完整性保护
        """
        # 1. 生成AES会话密钥
        session_key = self.aes.generate_key()

        # 2. AES加密消息
        ciphertext = self.aes.encrypt_gcm(plaintext)

        # 3. RSA加密会话密钥
        encrypted_key = self.rsa.encrypt(session_key, recipient_public_key)

        # 4. 计算HMAC（密钥+密文）
        data_to_auth = encrypted_key + ciphertext
        hmac_value = self.hmac_auth.compute(data_to_auth)

        return {
            'encrypted_key': encrypted_key,
            'ciphertext': ciphertext,
            'hmac': hmac_value
        }

    def decrypt_message(self, encrypted_package: dict) -> bytes:
        """混合解密"""
        # 1. 验证HMAC
        data_to_auth = encrypted_package['encrypted_key'] + encrypted_package['ciphertext']
        if not self.hmac_auth.verify(data_to_auth, encrypted_package['hmac']):
            raise ValueError("HMAC验证失败，数据可能被篡改")

        # 2. RSA解密得到AES密钥
        session_key = self.rsa.decrypt(encrypted_package['encrypted_key'])

        # 3. 设置AES密钥并解密消息
        self.aes.key = session_key
        plaintext = self.aes.decrypt_gcm(encrypted_package['ciphertext'])

        return plaintext

    def secure_key_exchange(self, peer_public_key):
        """安全的密钥交换（使用ECDH）"""
        # 生成临时ECC密钥对（提供前向保密）
        temp_private, temp_public = self.ec.generate_keypair()

        # 执行ECDH密钥交换
        shared_secret = self.ec.ecdh_key_exchange(peer_public_key)

        # 派生AES密钥
        self.aes.key = shared_secret

        return temp_public, shared_secret