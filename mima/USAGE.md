# 混合加解密系统 - 前端界面使用说明

## 项目概述

这是一个基于Python后端和Web前端的混合加解密系统，集成了AES、RSA、ECC、HMAC等多种密码学算法。

## 功能模块

### 1. 混合加密
- 结合AES、RSA和HMAC算法
- 提供高强度的安全加密
- 包含完整性验证
- 加密：输入明文，输出加密密钥、密文和HMAC
- 解密：输入加密密钥、密文和HMAC，输出解密明文

### 2. AES加密
- 使用AES-GCM模式
- 支持256位密钥
- 提供机密性和完整性
- 加密：输入明文和可选密钥，输出密文和密钥
- 解密：输入密文和密钥，输出解密明文

### 3. RSA加密
- 使用RSA-OAEP填充
- 2048位密钥长度
- 适用于密钥传输
- 加密：输入短文本，输出密文
- 解密：输入密文，输出解密明文

### 4. HMAC认证
- 使用HMAC-SHA256
- 提供消息完整性验证
- 防止数据篡改
- 计算：输入数据，输出HMAC值
- 验证：输入数据和HMAC值，输出验证结果

### 5. 安全配置
- 配置文件加密存储
- 使用PBKDF2密钥派生
- 保护敏感信息
- 加密：输入JSON配置和主密码，输出加密配置
- 解密：输入加密配置和主密码，输出解密配置

## 安装步骤

1. 安装Python依赖：
   ```bash
   pip install -r requirements.txt
   ```

2. 启动后端服务：
   ```bash
   python run_crypto_system.py
   ```

3. 访问前端界面：
   - 打开 `crypto_ui.html` 文件
   - 或访问 `http://localhost:5000` 查看API文档

## 系统架构

```mermaid
graph TB
    A[前端界面<br/>crypto_ui.html] --> B[Web API<br/>http://localhost:5000]
    B --> C[AES加密<br/>AES.py]
    B --> D[RSA加密<br/>RSA.py]
    B --> E[ECC加密<br/>ECC.py]
    B --> F[HMAC认证<br/>HMAC.py]
    B --> G[混合加密<br/>hybrid.py]
    B --> H[配置管理<br/>SecureConfigManager.py]
    B --> I[密钥派生<br/>PBKDF2.py]
```

## API接口说明

- `/api/hybrid/encrypt` - 混合加密
- `/api/hybrid/decrypt` - 混合解密
- `/api/aes/encrypt` - AES加密
- `/api/aes/decrypt` - AES解密
- `/api/rsa/encrypt` - RSA加密
- `/api/rsa/decrypt` - RSA解密
- `/api/hmac/compute` - 计算HMAC
- `/api/hmac/verify` - 验证HMAC
- `/api/config/encrypt` - 加密配置
- `/api/config/decrypt` - 解密配置

## 安全特性

1. **多层加密**: 结合对称和非对称加密算法
2. **完整性验证**: 使用HMAC确保数据完整性
3. **密钥管理**: 安全的密钥生成和存储
4. **前向保密**: 支持ECC密钥交换实现前向保密
5. **配置保护**: 敏感配置加密存储

## 技术栈

- **前端**: HTML, CSS, JavaScript
- **后端**: Python Flask
- **加密算法**: AES, RSA, ECC, HMAC, PBKDF2
- **协议**: RESTful API

## 使用场景

- 安全通信协议实现
- 配置文件加密存储
- 敏感数据保护
- API安全传输
- 端到端加密系统