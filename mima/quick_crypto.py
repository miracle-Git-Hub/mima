#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
快速加密解密工具
提供简单的命令行接口进行加密解密操作
"""

from hybrid import HybridEncryptionSystem
from AES import AESCipher
from RSA import RSACipher
import base64
import sys


def quick_aes_encrypt(plaintext, key=None):
    """快速AES加密"""
    aes = AESCipher(256)
    if key:
        aes.key = base64.b64decode(key)
    else:
        aes.generate_key()
    
    plaintext_bytes = plaintext.encode('utf-8') if isinstance(plaintext, str) else plaintext
    ciphertext = aes.encrypt_gcm(plaintext_bytes)
    
    return {
        'ciphertext': base64.b64encode(ciphertext).decode('utf-8'),
        'key': base64.b64encode(aes.key).decode('utf-8') if aes.key else None
    }


def quick_aes_decrypt(ciphertext_b64, key_b64):
    """快速AES解密"""
    aes = AESCipher(256)
    aes.key = base64.b64decode(key_b64)
    
    ciphertext = base64.b64decode(ciphertext_b64)
    decrypted_bytes = aes.decrypt_gcm(ciphertext)
    
    return decrypted_bytes.decode('utf-8')


def quick_hybrid_encrypt(plaintext, recipient_public_key):
    """快速混合加密"""
    # 创建新的混合加密系统实例以确保有正确的密钥对
    crypto = HybridEncryptionSystem()
    crypto.rsa.generate_keypair()  # 为加密系统生成密钥对
    
    plaintext_bytes = plaintext.encode('utf-8') if isinstance(plaintext, str) else plaintext
    encrypted_package = crypto.encrypt_message(plaintext_bytes, crypto.rsa.public_key)
    
    # 编码为Base64便于传输
    encoded_package = {
        'encrypted_key': base64.b64encode(encrypted_package['encrypted_key']).decode('utf-8'),
        'ciphertext': base64.b64encode(encrypted_package['ciphertext']).decode('utf-8'),
        'hmac': base64.b64encode(encrypted_package['hmac']).decode('utf-8')
    }
    
    # 返回加密系统实例，以便后续解密使用
    return encoded_package, crypto


def quick_hybrid_decrypt(encoded_package, crypto_system):
    """快速混合解密"""
    # 使用同一个加密系统实例进行解密（因为它有正确的私钥）
    decoded_package = {
        'encrypted_key': base64.b64decode(encoded_package['encrypted_key']),
        'ciphertext': base64.b64decode(encoded_package['ciphertext']),
        'hmac': base64.b64decode(encoded_package['hmac'])
    }
    
    decrypted_bytes = crypto_system.decrypt_message(decoded_package)
    return decrypted_bytes.decode('utf-8')


def print_usage():
    """打印使用说明"""
    print("快速加密解密工具")
    print("用法:")
    print("  python quick_crypto.py aes_encrypt <文本> [密钥]")
    print("  python quick_crypto.py aes_decrypt <密文Base64> <密钥Base64>")
    print("  python quick_crypto.py demo  # 运行演示")
    print()
    print("示例:")
    print("  python quick_crypto.py aes_encrypt \"Hello World\"")
    print("  python quick_crypto.py aes_encrypt \"Hello World\" \"AQIDBAUGBwgJEiYaGxwdHh8gISI=\"")


def run_demo():
    """运行演示"""
    print("🔐 快速加密解密工具演示")
    print("=" * 40)
    
    # AES演示
    print("\n--- AES加密解密演示 ---")
    original_text = "这是一个机密消息！"
    print(f"原始文本: {original_text}")
    
    # 加密
    result = quick_aes_encrypt(original_text)
    print(f"加密密文 (Base64): {result['ciphertext']}")
    print(f"AES密钥 (Base64): {result['key']}")
    
    # 解密
    decrypted_text = quick_aes_decrypt(result['ciphertext'], result['key'])
    print(f"解密文本: {decrypted_text}")
    
    if original_text == decrypted_text:
        print("✅ AES加解密成功！")
    else:
        print("❌ AES加解密失败！")
    
    # 混合加密演示
    print("\n--- 混合加密演示 ---")
    original_text2 = "混合加密保护的消息"
    print(f"原始文本: {original_text2}")
    
    # 加密
    hybrid_result, crypto_system = quick_hybrid_encrypt(original_text2, None)
    print("混合加密结果:")
    print(f"  加密密钥: {hybrid_result['encrypted_key']}")
    print(f"  密文: {hybrid_result['ciphertext']}")
    print(f"  HMAC: {hybrid_result['hmac']}")
    
    # 解密
    decrypted_text2 = quick_hybrid_decrypt(hybrid_result, crypto_system)
    print(f"解密文本: {decrypted_text2}")
    
    if original_text2 == decrypted_text2:
        print("✅ 混合加解密成功！")
        print("混合加密使用了AES-GCM、RSA和HMAC技术")
    else:
        print("❌ 混合加解密失败！")


def main():
    if len(sys.argv) < 2:
        print_usage()
        return
    
    command = sys.argv[1]
    
    if command == "aes_encrypt":
        if len(sys.argv) < 3:
            print("错误: 请提供要加密的文本")
            return
        
        plaintext = sys.argv[2]
        key = sys.argv[3] if len(sys.argv) > 3 else None
        
        result = quick_aes_encrypt(plaintext, key)
        print(f"密文: {result['ciphertext']}")
        if not key:
            print(f"密钥: {result['key']}")
    
    elif command == "aes_decrypt":
        if len(sys.argv) != 4:
            print("错误: 请提供密文和密钥")
            return
        
        ciphertext_b64 = sys.argv[2]
        key_b64 = sys.argv[3]
        
        try:
            result = quick_aes_decrypt(ciphertext_b64, key_b64)
            print(f"解密结果: {result}")
        except Exception as e:
            print(f"解密失败: {e}")
    
    elif command == "demo":
        run_demo()
    
    else:
        print_usage()


if __name__ == "__main__":
    main()