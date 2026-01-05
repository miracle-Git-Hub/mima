#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
启动脚本
用于运行集成密码系统
"""

from integrated_crypto_system import demo_integrated_system, IntegratedCryptoSystem
import sys


def main():
    """主函数"""
    print("🔐 集成密码系统")
    print("=" * 40)
    
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        # 运行完整演示
        demo_integrated_system()
    else:
        # 提供交互式菜单
        print("请选择操作:")
        print("1. 运行完整演示")
        print("2. 启动交互式工具")
        print("3. 退出")
        
        while True:
            try:
                choice = input("\n请输入选项 (1-3): ").strip()
                
                if choice == '1':
                    print()
                    demo_integrated_system()
                elif choice == '2':
                    run_interactive_tool()
                elif choice == '3':
                    print("\n👋 感谢使用集成密码系统！")
                    break
            except KeyboardInterrupt:
                print("\n\n👋 感谢使用集成密码系统！")
                break
            except Exception as e:
                print(f"❌ 发生错误: {e}")


def run_interactive_tool():
    """运行交互式工具"""
    print("\n🔧 启动交互式密码工具")
    print("请选择加密类型:")
    print("1. AES加密/解密")
    print("2. RSA加密/解密")
    print("3. 混合加密/解密")
    print("4. HMAC认证")
    print("5. 配置管理")
    print("6. 返回主菜单")
    
    # 创建系统实例
    crypto_system = IntegratedCryptoSystem()
    
    while True:
        try:
            sub_choice = input("\n请选择 (1-6): ").strip()
            
            if sub_choice == '1':
                # AES加密解密
                action = input("选择操作 (encrypt/decrypt): ").strip().lower()
                if action == 'encrypt':
                    text = input("输入要加密的文本: ")
                    result = crypto_system.aes_encrypt(text)
                    print(f"加密结果: {result['ciphertext']}")
                    print(f"密钥: {result['key']}")
                elif action == 'decrypt':
                    ciphertext = input("输入密文 (Base64): ")
                    key = input("输入密钥 (Base64): ")
                    try:
                        result = crypto_system.aes_decrypt(ciphertext, key)
                        print(f"解密结果: {result}")
                    except Exception as e:
                        print(f"解密失败: {e}")
                else:
                    print("无效操作")
                    
            elif sub_choice == '2':
                # RSA加密解密
                action = input("选择操作 (encrypt/decrypt): ").strip().lower()
                if action == 'encrypt':
                    text = input("输入要加密的文本: ")
                    try:
                        result = crypto_system.rsa_encrypt(text)
                        print(f"加密结果: {result['ciphertext']}")
                    except ValueError as e:
                        print(f"加密失败: {e}")
                elif action == 'decrypt':
                    ciphertext = input("输入密文 (Base64): ")
                    try:
                        result = crypto_system.rsa_decrypt(ciphertext)
                        print(f"解密结果: {result}")
                    except Exception as e:
                        print(f"解密失败: {e}")
                else:
                    print("无效操作")
                    
            elif sub_choice == '3':
                # 混合加密解密
                action = input("选择操作 (encrypt/decrypt): ").strip().lower()
                if action == 'encrypt':
                    text = input("输入要加密的文本: ")
                    result = crypto_system.hybrid_encrypt(text)
                    print("加密结果:")
                    print(f"  加密密钥: {result['encrypted_key']}")
                    print(f"  密文: {result['ciphertext']}")
                    print(f"  HMAC: {result['hmac']}")
                elif action == 'decrypt':
                    encrypted_key = input("输入加密密钥 (Base64): ")
                    ciphertext = input("输入密文 (Base64): ")
                    hmac_val = input("输入HMAC (Base64): ")
                    
                    try:
                        package = {
                            'encrypted_key': encrypted_key,
                            'ciphertext': ciphertext,
                            'hmac': hmac_val
                        }
                        result = crypto_system.hybrid_decrypt(package)
                        print(f"解密结果: {result}")
                    except Exception as e:
                        print(f"解密失败: {e}")
                else:
                    print("无效操作")
                    
            elif sub_choice == '4':
                # HMAC认证
                data = input("输入要认证的数据: ")
                hmac_val = crypto_system.hmac_compute(data)
                print(f"HMAC值: {hmac_val}")
                
                verify = input("是否验证? (y/n): ").strip().lower()
                if verify == 'y':
                    verify_data = input("输入要验证的数据: ")
                    verify_hmac = input("输入HMAC值: ")
                    result = crypto_system.hmac_verify(verify_data, verify_hmac)
                    print(f"验证结果: {'通过' if result else '失败'}")
                    
            elif sub_choice == '5':
                # 配置管理
                action = input("选择操作 (encrypt/decrypt): ").strip().lower()
                if action == 'encrypt':
                    print("注意: 配置应为JSON格式")
                    config_str = input("输入配置 (JSON格式): ")
                    import json
                    try:
                        config = json.loads(config_str)
                        password = input("输入主密码: ")
                        result = crypto_system.secure_config_encrypt(config, password)
                        print(f"加密配置: {result}")
                    except json.JSONDecodeError:
                        print("JSON格式错误")
                    except Exception as e:
                        print(f"加密失败: {e}")
                elif action == 'decrypt':
                    encrypted_config = input("输入加密配置 (Base64): ")
                    password = input("输入主密码: ")
                    try:
                        result = crypto_system.secure_config_decrypt(encrypted_config, password)
                        import json
                        print(f"解密配置: {json.dumps(result, indent=2, ensure_ascii=False)}")
                    except Exception as e:
                        print(f"解密失败: {e}")
                else:
                    print("无效操作")
                    
            elif sub_choice == '6':
                break
            else:
                print("❌ 无效选项，请输入 1-6")
                
        except KeyboardInterrupt:
            print("\n返回主菜单...")
            break
        except Exception as e:
            print(f"❌ 发生错误: {e}")


if __name__ == "__main__":
    main()