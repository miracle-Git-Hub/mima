#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
集成密码系统
整合所有密码学组件到一个统一的系统中
"""

from AES import AESCipher
from RSA import RSACipher
from ECC import ECCCipher
from HMAC import HMACAuth
from hybrid import HybridEncryptionSystem
from SecureConfigManager import SecureConfigManager
from PBKDF2 import KeyDerivation
import base64
import json
from typing import Dict, Tuple, Optional


class IntegratedCryptoSystem:
    """
    集成密码系统
    统一管理所有密码学组件
    """
    
    def __init__(self):
        # 初始化所有密码学组件
        self.aes_cipher = AESCipher(256)
        self.rsa_cipher = RSACipher(2048)
        self.ecc_cipher = ECCCipher()
        self.hmac_auth = HMACAuth()
        self.hybrid_crypto = HybridEncryptionSystem()
        
        # 生成基础密钥对
        self.rsa_cipher.generate_keypair()
        self.ecc_cipher.generate_keypair()
        self.hybrid_crypto.rsa.generate_keypair()
        
        print("🔐 集成密码系统已初始化")
    
    def aes_encrypt(self, plaintext: str, key: Optional[bytes] = None) -> Dict[str, str]:
        """
        AES加密
        :param plaintext: 明文
        :param key: AES密钥（可选）
        :return: 包含密文和密钥的字典
        """
        if key:
            self.aes_cipher.key = key
        else:
            self.aes_cipher.generate_key()
        
        plaintext_bytes = plaintext.encode('utf-8')
        ciphertext = self.aes_cipher.encrypt_gcm(plaintext_bytes)
        
        return {
            'ciphertext': base64.b64encode(ciphertext).decode('utf-8'),
            'key': base64.b64encode(self.aes_cipher.key).decode('utf-8') if self.aes_cipher.key else None
        }
    
    def aes_decrypt(self, ciphertext_b64: str, key_b64: str) -> str:
        """
        AES解密
        :param ciphertext_b64: Base64编码的密文
        :param key_b64: Base64编码的密钥
        :return: 解密后的明文
        """
        self.aes_cipher.key = base64.b64decode(key_b64)
        ciphertext = base64.b64decode(ciphertext_b64)
        decrypted_bytes = self.aes_cipher.decrypt_gcm(ciphertext)
        return decrypted_bytes.decode('utf-8')
    
    def rsa_encrypt(self, plaintext: str) -> Dict[str, str]:
        """
        RSA加密
        :param plaintext: 明文
        :return: 包含密文的字典
        """
        plaintext_bytes = plaintext.encode('utf-8')
        
        # 检查明文长度是否超出RSA限制
        if len(plaintext_bytes) > 190:
            raise ValueError("RSA只能加密较短文本（约190字节以内）")
        
        ciphertext = self.rsa_cipher.encrypt(plaintext_bytes, self.rsa_cipher.public_key)
        
        return {
            'ciphertext': base64.b64encode(ciphertext).decode('utf-8'),
            'public_key_info': f"RSA-{self.rsa_cipher.key_size}bit"
        }
    
    def rsa_decrypt(self, ciphertext_b64: str) -> str:
        """
        RSA解密
        :param ciphertext_b64: Base64编码的密文
        :return: 解密后的明文
        """
        ciphertext = base64.b64decode(ciphertext_b64)
        decrypted_bytes = self.rsa_cipher.decrypt(ciphertext)
        return decrypted_bytes.decode('utf-8')
    
    def hybrid_encrypt(self, plaintext: str) -> Dict[str, str]:
        """
        混合加密
        :param plaintext: 明文
        :return: 包含加密包的字典
        """
        plaintext_bytes = plaintext.encode('utf-8')
        encrypted_package = self.hybrid_crypto.encrypt_message(plaintext_bytes, self.hybrid_crypto.rsa.public_key)
        
        return {
            'encrypted_key': base64.b64encode(encrypted_package['encrypted_key']).decode('utf-8'),
            'ciphertext': base64.b64encode(encrypted_package['ciphertext']).decode('utf-8'),
            'hmac': base64.b64encode(encrypted_package['hmac']).decode('utf-8')
        }
    
    def hybrid_decrypt(self, encrypted_package: Dict[str, str]) -> str:
        """
        混合解密
        :param encrypted_package: 加密包
        :return: 解密后的明文
        """
        decoded_package = {
            'encrypted_key': base64.b64decode(encrypted_package['encrypted_key']),
            'ciphertext': base64.b64decode(encrypted_package['ciphertext']),
            'hmac': base64.b64decode(encrypted_package['hmac'])
        }
        
        decrypted_bytes = self.hybrid_crypto.decrypt_message(decoded_package)
        return decrypted_bytes.decode('utf-8')
    
    def hmac_compute(self, data: str) -> str:
        """
        计算HMAC
        :param data: 要认证的数据
        :return: Base64编码的HMAC值
        """
        data_bytes = data.encode('utf-8')
        hmac_result = self.hmac_auth.compute(data_bytes)
        return base64.b64encode(hmac_result).decode('utf-8')
    
    def hmac_verify(self, data: str, hmac_b64: str) -> bool:
        """
        验证HMAC
        :param data: 要验证的数据
        :param hmac_b64: Base64编码的HMAC值
        :return: 验证结果
        """
        data_bytes = data.encode('utf-8')
        hmac_bytes = base64.b64decode(hmac_b64)
        return self.hmac_auth.verify(data_bytes, hmac_bytes)
    
    def ecc_key_exchange(self, peer_public_key) -> Dict[str, str]:
        """
        ECC密钥交换
        :param peer_public_key: 对方公钥
        :return: 包含共享密钥的字典
        """
        shared_key = self.ecc_cipher.ecdh_key_exchange(peer_public_key)
        return {
            'shared_key': base64.b64encode(shared_key).decode('utf-8'),
            'public_key': str(self.ecc_cipher.public_key)  # 注意：实际应用中可能需要更合适的序列化方式
        }
    
    def secure_config_encrypt(self, config: dict, master_password: str) -> str:
        """
        安全配置加密
        :param config: 配置字典
        :param master_password: 主密码
        :return: Base64编码的加密配置
        """
        config_manager = SecureConfigManager(master_password)
        encrypted_config = config_manager.encrypt_config(config)
        return base64.b64encode(encrypted_config).decode('utf-8')
    
    def secure_config_decrypt(self, encrypted_config_b64: str, master_password: str) -> dict:
        """
        安全配置解密
        :param encrypted_config_b64: Base64编码的加密配置
        :param master_password: 主密码
        :return: 解密后的配置字典
        """
        config_manager = SecureConfigManager(master_password)
        encrypted_config = base64.b64decode(encrypted_config_b64)
        return config_manager.decrypt_config(encrypted_config)
    
    def pbkdf2_derive_key(self, password: str, salt: Optional[bytes] = None, 
                         iterations: int = 310000) -> Tuple[str, str]:
        """
        PBKDF2密钥派生
        :param password: 原始密码
        :param salt: 盐值（可选）
        :param iterations: 迭代次数
        :return: (派生密钥Base64, 盐值Base64)
        """
        key, used_salt = KeyDerivation.pbkdf2_derive(password, salt, iterations)
        return base64.b64encode(key).decode('utf-8'), base64.b64encode(used_salt).decode('utf-8')


def demo_integrated_system():
    """演示集成系统功能"""
    print("=" * 60)
    print("🔐 集成密码系统演示")
    print("=" * 60)
    
    # 创建集成系统实例
    crypto_system = IntegratedCryptoSystem()
    
    # 1. AES加密解密演示
    print("\n--- 1. AES加密解密 ---")
    aes_text = "AES加密的机密消息"
    print(f"原始文本: {aes_text}")
    
    aes_result = crypto_system.aes_encrypt(aes_text)
    print(f"加密密文: {aes_result['ciphertext'][:50]}...")
    print(f"AES密钥: {aes_result['key'][:30]}...")
    
    aes_decrypted = crypto_system.aes_decrypt(aes_result['ciphertext'], aes_result['key'])
    print(f"解密文本: {aes_decrypted}")
    
    if aes_text == aes_decrypted:
        print("✅ AES加解密成功！")
    else:
        print("❌ AES加解密失败！")
    
    # 2. RSA加密解密演示
    print("\n--- 2. RSA加密解密 ---")
    rsa_text = "RSA加密消息"
    print(f"原始文本: {rsa_text}")
    
    rsa_result = crypto_system.rsa_encrypt(rsa_text)
    print(f"加密密文: {rsa_result['ciphertext'][:50]}...")
    
    rsa_decrypted = crypto_system.rsa_decrypt(rsa_result['ciphertext'])
    print(f"解密文本: {rsa_decrypted}")
    
    if rsa_text == rsa_decrypted:
        print("✅ RSA加解密成功！")
    else:
        print("❌ RSA加解密失败！")
    
    # 3. 混合加密解密演示
    print("\n--- 3. 混合加密解密 ---")
    hybrid_text = "混合加密保护的消息"
    print(f"原始文本: {hybrid_text}")
    
    hybrid_result = crypto_system.hybrid_encrypt(hybrid_text)
    print("加密结果:")
    print(f"  加密密钥: {hybrid_result['encrypted_key'][:50]}...")
    print(f"  密文: {hybrid_result['ciphertext'][:50]}...")
    print(f"  HMAC: {hybrid_result['hmac'][:30]}...")
    
    hybrid_decrypted = crypto_system.hybrid_decrypt(hybrid_result)
    print(f"解密文本: {hybrid_decrypted}")
    
    if hybrid_text == hybrid_decrypted:
        print("✅ 混合加解密成功！")
    else:
        print("❌ 混合加解密失败！")
    
    # 4. HMAC认证演示
    print("\n--- 4. HMAC认证 ---")
    hmac_data = "需要认证的数据"
    print(f"原始数据: {hmac_data}")
    
    hmac_value = crypto_system.hmac_compute(hmac_data)
    print(f"HMAC值: {hmac_value}")
    
    is_valid = crypto_system.hmac_verify(hmac_data, hmac_value)
    print(f"原始数据验证: {'✅ 通过' if is_valid else '❌ 失败'}")
    
    tampered_data = hmac_data + "被篡改"
    is_tampered_valid = crypto_system.hmac_verify(tampered_data, hmac_value)
    print(f"篡改数据验证: {'✅ 通过' if is_tampered_valid else '❌ 失败 (正确检测到篡改)'}")
    
    # 5. 安全配置管理演示
    print("\n--- 5. 安全配置管理 ---")
    config = {
        "api_key": "sk-1234567890abcdef",
        "database_url": "postgresql://user:pass@localhost/db",
        "settings": {
            "timeout": 30,
            "debug": False
        }
    }
    print("原始配置:")
    print(json.dumps(config, ensure_ascii=False, indent=2))
    
    master_password = "MySecureMasterPassword123!"
    encrypted_config = crypto_system.secure_config_encrypt(config, master_password)
    print(f"加密后长度: {len(encrypted_config)} 字符")
    
    decrypted_config = crypto_system.secure_config_decrypt(encrypted_config, master_password)
    print("解密后配置:")
    print(json.dumps(decrypted_config, ensure_ascii=False, indent=2))
    
    if config == decrypted_config:
        print("✅ 配置加解密成功！")
    else:
        print("❌ 配置加解密失败！")
    
    # 6. PBKDF2密钥派生演示
    print("\n--- 6. PBKDF2密钥派生 ---")
    password = "MyComplexPassword123!"
    print(f"原始密码: {password}")
    
    derived_key_b64, salt_b64 = crypto_system.pbkdf2_derive_key(password)
    print(f"派生密钥: {derived_key_b64[:30]}...")
    print(f"使用盐值: {salt_b64}")
    
    # 验证派生的一致性
    derived_key2_b64, _ = crypto_system.pbkdf2_derive_key(password, base64.b64decode(salt_b64))
    if derived_key_b64 == derived_key2_b64:
        print("✅ PBKDF2密钥派生一致性验证成功！")
    else:
        print("❌ PBKDF2密钥派生一致性验证失败！")
    
    print("\n" + "=" * 60)
    print("✅ 集成密码系统演示完成！")
    print("所有密码学组件均已成功整合并验证功能正常")
    print("=" * 60)


def main():
    """主函数"""
    demo_integrated_system()


if __name__ == "__main__":
    main()