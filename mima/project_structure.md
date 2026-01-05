# 安全密码系统项目结构

## 项目概述
一个综合性的安全密码系统，整合了多种现代加密算法和技术。

## 项目结构
```
secure_crypto_system/
├── src/
│   ├── __init__.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── aes_cipher.py          # AES加密实现
│   │   ├── rsa_cipher.py          # RSA加密实现
│   │   ├── ecc_cipher.py          # ECC加密实现
│   │   ├── hmac_auth.py           # HMAC认证实现
│   │   └── pbkdf2_derive.py       # PBKDF2密钥派生实现
│   ├── hybrid/
│   │   ├── __init__.py
│   │   └── hybrid_crypto.py       # 混合加密系统
│   ├── config/
│   │   ├── __init__.py
│   │   └── secure_config.py       # 安全配置管理
│   ├── utils/
│   │   ├── __init__.py
│   │   └── encoding_utils.py      # 编码工具
│   └── api/
│       ├── __init__.py
│       └── crypto_api.py          # 统一API接口
├── tests/
│   ├── __init__.py
│   ├── test_aes.py
│   ├── test_rsa.py
│   ├── test_ecc.py
│   ├── test_hybrid.py
│   └── test_config.py
├── examples/
│   ├── __init__.py
│   ├── simple_usage.py
│   ├── advanced_usage.py
│   └── cli_tool.py
├── docs/
│   ├── README.md
│   ├── API.md
│   └── SECURITY.md
├── requirements.txt
├── setup.py
└── main.py
```

## 核心模块说明

### 1. Core模块
- **AES加密**: 提供AES-GCM和AES-CBC加密模式
- **RSA加密**: 提供非对称加密和数字签名
- **ECC加密**: 提供椭圆曲线加密和ECDH密钥协商
- **HMAC认证**: 提供消息完整性验证
- **PBKDF2**: 提供安全的密钥派生功能

### 2. Hybrid模块
- **混合加密系统**: 结合多种加密技术的安全通信方案

### 3. Config模块
- **安全配置管理**: 保护敏感配置文件

### 4. Utils模块
- **编码工具**: 提供Base64等编码转换功能

### 5. API模块
- **统一API接口**: 为上层应用提供简单的加密解密接口