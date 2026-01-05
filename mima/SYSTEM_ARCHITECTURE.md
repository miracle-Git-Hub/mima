# 系统架构图

## 整体架构

```mermaid
graph TB
    subgraph "应用层"
        A[应用程序]
    end
    
    subgraph "业务逻辑层"
        B[混合加密系统]
        C[安全配置管理器]
    end
    
    subgraph "加密算法层"
        D[AES加密器]
        E[RSA加密器]
        F[ECC加密器]
        G[HMAC认证器]
        H[密钥派生器]
    end
    
    A --> B
    A --> C
    B --> D
    B --> E
    B --> G
    C --> D
    C --> H
    B --> F
    D --> H
    E --> H
    F --> H
```

## 数据流图

```mermaid
graph LR
    A[明文消息] --> B[AES加密]
    B --> C[RSA加密会话密钥]
    C --> D[HMAC认证]
    D --> E[传输/存储]
    E --> F[HMAC验证]
    F --> G[RSA解密会话密钥]
    G --> H[AES解密]
    H --> I[原始消息]
    
    J[配置数据] --> K[PBKDF2密钥派生]
    K --> L[AES加密配置]
    L --> M[加密配置文件]
    M --> N[AES解密配置]
    N --> O[原始配置]
```

## 模块依赖关系

```mermaid
graph TD
    A[PBKDF2.py] --> B[AES.py]
    A --> C[RSA.py]
    A --> D[ECC.py]
    B --> E[hybrid.py]
    C --> E
    D --> E
    F[HMAC.py] --> E
    F --> C
    A --> G[SecureConfigManager.py]
    B --> G
```