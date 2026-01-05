import unittest

from ECC import ECCCipher
from HMAC import HMACAuth
from hybrid import HybridEncryptionSystem


class TestCryptoAlgorithms(unittest.TestCase):
    def setUp(self):
        self.crypto = HybridEncryptionSystem()
        self.crypto.rsa.generate_keypair()
        self.test_message = b"Hello, Secure World!"

    def test_aes_encryption_decryption(self):
        """测试AES加解密"""
        self.crypto.aes.generate_key()
        ciphertext = self.crypto.aes.encrypt_gcm(self.test_message)
        plaintext = self.crypto.aes.decrypt_gcm(ciphertext)
        self.assertEqual(plaintext, self.test_message)

    def test_hybrid_encryption(self):
        """测试混合加密"""
        encrypted = self.crypto.encrypt_message(
            self.test_message,
            self.crypto.rsa.public_key
        )
        decrypted = self.crypto.decrypt_message(encrypted)
        self.assertEqual(decrypted, self.test_message)

    def test_ecdh_key_agreement(self):
        """测试ECDH密钥协商"""
        # 创建两个实体
        alice = ECCCipher()
        bob = ECCCipher()

        alice.generate_keypair()
        bob.generate_keypair()

        # Alice和Bob分别计算共享密钥
        alice_shared = alice.ecdh_key_exchange(bob.public_key)
        bob_shared = bob.ecdh_key_exchange(alice.public_key)

        # 两个共享密钥应该相同
        self.assertEqual(alice_shared, bob_shared)

    def test_hmac_integrity(self):
        """测试HMAC完整性保护"""
        hmac = HMACAuth()
        data = b"Important data"
        mac = hmac.compute(data)

        # 验证正确数据
        self.assertTrue(hmac.verify(data, mac))

        # 验证篡改数据
        tampered_data = data + b"tampered"
        self.assertFalse(hmac.verify(tampered_data, mac))


if __name__ == '__main__':
    unittest.main()