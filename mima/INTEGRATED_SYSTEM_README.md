# 集成密码系统

## 项目概述

这是一个综合性的密码学系统，整合了多种现代加密算法和技术，提供统一的API接口，便于在各种应用场景中使用。

## 系统架构

```
┌─────────────────────────────────────────────────────────────┐
│                    集成密码系统                              │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐ │
│  │   AES模块    │  │   RSA模块    │  │     混合加密模块     │ │
│  │  (对称加密)  │  │ (非对称加密)  │  │  (AES+RSA+HMAC)   │ │
│  └─────────────┘  └─────────────┘  └─────────────────────┘ │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐ │
│  │   ECC模块    │  │  HMAC模块    │  │    配置管理模块     │ │
│  │ (椭圆曲线)   │  │ (消息认证)   │  │   (配置加密)      │ │
│  └─────────────┘  └─────────────┘  └─────────────────────┘ │
│  ┌─────────────┐                                          │
│  │ PBKDF2模块   │                                          │
│  │ (密钥派生)   │                                          │
│  └─────────────┘                                          │
└─────────────────────────────────────────────────────────────┘
```

## 功能特性

### 1. AES加密 (高级加密标准)
- 支持AES-256-GCM模式（推荐）
- 提供认证加密，确保数据完整性和机密性
- 安全的随机密钥生成

### 2. RSA加密 (非对称加密)
- RSA-2048位密钥对生成
- OAEP填充方案，提供语义安全性
- 支持数字签名和验证

### 3. ECC加密 (椭圆曲线加密)
- 使用P-256曲线
- ECDH密钥协商协议
- ECDSA数字签名

### 4. HMAC认证
- HMAC-SHA256消息认证码
- 防止数据篡改
- 完整的消息完整性验证

### 5. 混合加密系统
- 结合AES、RSA和HMAC的优势
- 用于安全的消息传输
- 会话密钥管理

### 6. 安全配置管理
- 保护敏感配置文件
- 使用主密码加密配置
- 防止配置泄露

### 7. PBKDF2密钥派生
- 从用户密码安全派生加密密钥
- OWASP推荐的迭代次数
- 防止彩虹表攻击

## 安装和使用

### 依赖安装
```bash
pip install cryptography
```

### 基本使用
```python
from integrated_crypto_system import IntegratedCryptoSystem

# 创建系统实例
crypto = IntegratedCryptoSystem()

# AES加密示例
result = crypto.aes_encrypt("机密消息")
decrypted = crypto.aes_decrypt(result['ciphertext'], result['key'])

# RSA加密示例
rsa_result = crypto.rsa_encrypt("RSA消息")
rsa_decrypted = crypto.rsa_decrypt(rsa_result['ciphertext'])

# 混合加密示例
hybrid_result = crypto.hybrid_encrypt("混合加密消息")
hybrid_decrypted = crypto.hybrid_decrypt(hybrid_result)
```

### 运行演示
```bash
python integrated_crypto_system.py
```

## API参考

### IntegratedCryptoSystem类

#### AES加密解密
- `aes_encrypt(plaintext: str, key: Optional[bytes] = None) -> Dict[str, str]`
- `aes_decrypt(ciphertext_b64: str, key_b64: str) -> str`

#### RSA加密解密
- `rsa_encrypt(plaintext: str) -> Dict[str, str]`
- `rsa_decrypt(ciphertext_b64: str) -> str`

#### 混合加密解密
- `hybrid_encrypt(plaintext: str) -> Dict[str, str]`
- `hybrid_decrypt(encrypted_package: Dict[str, str]) -> str`

#### HMAC认证
- `hmac_compute(data: str) -> str`
- `hmac_verify(data: str, hmac_b64: str) -> bool`

#### 配置管理
- `secure_config_encrypt(config: dict, master_password: str) -> str`
- `secure_config_decrypt(encrypted_config_b64: str, master_password: str) -> dict`

#### 密钥派生
- `pbkdf2_derive_key(password: str, salt: Optional[bytes] = None, iterations: int = 310000) -> Tuple[str, str]`

## 安全最佳实践

### 密钥管理
- 使用安全的随机数生成器生成密钥
- 定期轮换密钥
- 安全存储私钥和主密码

### 算法选择
- 优先使用AES-GCM提供认证加密
- RSA-2048或更高位数确保安全性
- 使用ECC在资源受限环境中提高效率

### 参数配置
- AES密钥长度：256位
- RSA密钥长度：2048位或更高
- PBKDF2迭代次数：至少100,000次（推荐310,000次）
- 随机数生成：使用加密安全的随机数生成器

## 应用场景

### 1. 安全通信
使用混合加密系统保护消息传输，结合AES的高效性和RSA的安全性。

### 2. 数据存储
使用AES加密敏感数据，确保数据在存储过程中的安全性。

### 3. 配置保护
使用安全配置管理器保护系统配置文件，防止敏感信息泄露。

### 4. 用户认证
使用HMAC验证用户凭据，确保身份认证的安全性。

### 5. 密钥管理
使用PBKDF2和ECDH管理加密密钥，提供安全的密钥派生和协商机制。

## 错误处理

系统包含完善的错误处理机制：

- **RSA长度限制错误**：当尝试加密过长文本时抛出
- **密钥未初始化错误**：在加密前检查密钥是否已生成
- **认证失败错误**：HMAC验证失败时的处理

## 扩展性

系统设计具有良好的扩展性：

- 模块化架构，易于添加新的加密算法
- 统一的API接口，简化集成过程
- 清晰的代码结构，便于维护和升级

## 许可证

本项目仅供学习和研究使用。

## 贡献

欢迎提交Issue和Pull Request来改进系统。