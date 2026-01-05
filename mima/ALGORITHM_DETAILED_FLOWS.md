# 混合加密系统 - 详细算法流程图

本项目包含多种加密算法的详细内部实现流程图，展示了算法的具体步骤和操作。

## 流程图文件列表

### 1. AES算法详细流程图
- **文件**: [aes_detailed_flow.mermaid](aes_detailed_flow.mermaid)
- **内容**: 展示AES加密算法的完整流程，包括：
  - 初始轮密钥加
  - 多轮加密循环（字节替换、行移位、列混合、轮密钥加）
  - 密钥扩展算法
  - 各操作的具体实现步骤

### 2. RSA算法详细流程图
- **文件**: [rsa_detailed_flow.mermaid](rsa_detailed_flow.mermaid)
- **内容**: 展示RSA算法的完整流程，包括：
  - 密钥生成过程（选择素数、计算模数、生成公私钥）
  - 加密和解密过程
  - OAEP填充机制
  - 各步骤的数学运算表示

### 3. ECC算法详细流程图
- **文件**: [ecc_detailed_flow.mermaid](ecc_detailed_flow.mermaid)
- **内容**: 展示椭圆曲线密码算法的完整流程，包括：
  - 椭圆曲线参数选择
  - 密钥生成过程
  - ECDH密钥交换机制
  - 点乘运算实现
  - 各步骤的具体操作

### 4. HMAC算法详细流程图
- **文件**: [hmac_detailed_flow.mermaid](hmac_detailed_flow.mermaid)
- **内容**: 展示HMAC算法的完整流程，包括：
  - 内部和外部密钥填充
  - 双层哈希运算过程
  - 验证机制
  - 安全特性说明

### 5. 混合加密系统详细流程图
- **文件**: [hybrid_detailed_flow.mermaid](hybrid_detailed_flow.mermaid)
- **内容**: 展示混合加密系统中各算法如何协同工作，包括：
  - 完整的加密解密流程
  - 各算法的集成方式
  - 安全特性整合

## 算法内部操作说明

### AES算法操作详解
- **字节替换 (SubBytes)**: 使用S-Box进行非线性替换
- **行移位 (ShiftRows)**: 第0行不变, 第1行左移1字节, 第2行左移2字节, 第3行左移3字节
- **列混合 (MixColumns)**: 在GF[2^8]域上的矩阵乘法
- **轮密钥加 (AddRoundKey)**: 与对应轮密钥异或

### RSA算法操作详解
- **密钥生成**: 选择大素数p和q，计算n=p×q，计算φ[n]=[p-1]×[q-1]，选择公钥e，计算私钥d
- **加密**: C ≡ M^e [mod n]
- **解密**: M ≡ C^d [mod n]

### ECC算法操作详解
- **密钥生成**: 选择椭圆曲线和基点G，随机选择私钥d，计算公钥Q=d×G
- **ECDH密钥交换**: 用户A计算S=da×QB，用户B计算S=db×QA

### HMAC算法操作详解
- **内部处理**: K⊕ipad（ipad=0x36重复b次）
- **外部处理**: K⊕opad（opad=0x5C重复b次）
- **双层哈希**: Hash[(K⊕opad) || Hash[(K⊕ipad) || M]]

## 使用方法

这些Mermaid流程图可以：

1. 在支持Mermaid的编辑器中直接查看
2. 在GitHub上直接渲染查看
3. 使用在线Mermaid编辑器查看（如Mermaid Live Editor）
4. 集成到文档系统中

## 安全特性

- **AES-GCM**: 提供机密性+完整性，计数器模式+GMAC认证
- **RSA-OAEP**: 语义安全，最优非对称加密填充
- **HMAC-SHA256**: 数据完整性，抗长度扩展攻击
- **ECDH**: 前向保密，每次会话使用不同密钥

这些详细流程图有助于理解加密算法的内部实现机制和安全特性。