# 混合加密系统 - 完整算法流程图

## 综合算法流程图

```mermaid
graph TB
    subgraph "AES算法详细流程"
        A["AES加密输入<br/>明文[128位] + 密钥"] --> B["初始轮密钥加<br/>State = PlainText ⊕ RoundKey[0]"]
        B --> C["轮函数开始<br/>循环Nr轮 [Nr=10/12/14]"]
        C --> D["字节替换 [SubBytes]<br/>使用S-Box进行非线性替换"]
        D --> E["行移位 [ShiftRows]<br/>第0行不变, 第1行左移1字节<br/>第2行左移2字节, 第3行左移3字节"]
        E --> F["列混合 [MixColumns]<br/>除最后一轮外<br/>GF[2^8]域上的矩阵乘法"]
        F --> G["轮密钥加 [AddRoundKey]<br/>与对应轮密钥异或"]
        G --> H{"是否最后一轮?"}
        H -->|否| I["下一轮"]
        I --> D
        H -->|是| J["最终轮函数<br/>不执行MixColumns"]
        J --> K["字节替换 [SubBytes]"]
        K --> L["行移位 [ShiftRows]"]
        L --> M["最终轮密钥加<br/>与RoundKey[Nr]异或"]
        M --> N["输出加密结果<br/>128位密文"]
    end

    subgraph "RSA算法详细流程"
        O["RSA密钥生成"] --> P["选择两个大素数p和q<br/>p ≠ q, |p| ≈ |q|"]
        P --> Q["计算n = p × q<br/>n为RSA模数"]
        Q --> R["计算欧拉函数φ[n] = [p-1] × [q-1]"]
        R --> S["选择公钥指数e<br/>1 < e < φ[n], gcd[e, φ[n]] = 1<br/>通常e = 65537"]
        S --> T["计算私钥指数d<br/>d ≡ e^[-1] [mod φ[n]]<br/>使用扩展欧几里得算法"]
        T --> U["公钥: [n, e]<br/>私钥: [n, d]"]
        
        U --> V["--- 加密过程 ---"]
        V --> W["明文M转换为整数<br/>0 ≤ M < n"]
        W --> X["计算密文C<br/>C ≡ M^e [mod n]<br/>使用模幂运算"]
        X --> Y["输出密文C"]
        
        Y --> Z["--- 解密过程 ---"]
        Z --> AA["输入密文C和私钥d"]
        AA --> BB["计算明文M<br/>M ≡ C^d [mod n]<br/>使用模幂运算<br/>或使用中国剩余定理优化"]
        BB --> CC["输出明文M"]
    end

    subgraph "ECC算法详细流程"
        DD["ECC椭圆曲线参数"] --> EE["选择椭圆曲线方程<br/>y² = x³ + ax + b [mod p]<br/>定义在有限域Fp上"]
        EE --> FF["选择基点G<br/>G为曲线上一点<br/>具有大素数阶n"]
        FF --> GG["验证曲线参数<br/>4a³ + 27b² ≠ 0 [mod p]"]
        
        GG --> HH["--- 密钥生成 ---"]
        HH --> II["选择私钥d<br/>1 < d < n<br/>随机选择"]
        II --> JJ["计算公钥Q<br/>Q = d × G<br/>椭圆曲线点乘运算"]
        JJ --> KK["公钥: Q<br/>私钥: d"]
        
        KK --> LL["--- ECDH密钥交换 ---"]
        LL --> MM["用户A生成临时密钥对<br/>私钥da, 公钥QA = da×G"]
        MM --> NN["用户B生成临时密钥对<br/>私钥db, 公钥QB = db×G"]
        NN --> OO["用户A计算共享密钥<br/>S = da × QB = da×db×G"]
        OO --> PP["用户B计算共享密钥<br/>S = db × QA = db×da×G"]
        PP --> QQ["双方获得相同共享密钥S"]
    end

    subgraph "HMAC算法详细流程"
        RR["HMAC算法输入<br/>密钥K, 消息M"] --> SS["处理密钥K<br/>如果|K| > 块大小b字节<br/>则K = Hash[K]<br/>如果|K| < 块大小b字节<br/>则用0填充至b字节"]
        SS --> TT["生成内部密钥填充<br/>K ⊕ ipad<br/>ipad = 0x36重复b次"]
        TT --> UU["连接内部密钥和消息<br/>[K ⊕ ipad] CONCAT M"]
        UU --> VV["第一次哈希运算<br/>Hash[[K ⊕ ipad] CONCAT M]"]
        VV --> WW["生成外部密钥填充<br/>K ⊕ opad<br/>opad = 0x5C重复b次"]
        WW --> XX["连接外部密钥和第一次哈希结果<br/>[K ⊕ opad] CONCAT Hash[[K ⊕ ipad] CONCAT M]"]
        XX --> YY["第二次哈希运算<br/>Hash[[K ⊕ opad] CONCAT Hash[[K ⊕ ipad] CONCAT M]]"]
        YY --> ZZ["输出HMAC值<br/>最终认证码"]
        
        ZZ --> AAA["--- HMAC验证过程 ---"]
        AAA --> BBB["接收方收到消息M'和HMAC值"]
        BBB --> CCC["使用相同密钥K和消息M'<br/>重新计算HMAC'"]
        CCC --> DDD["比较HMAC与HMAC'<br/>HMAC ?= HMAC'"]
        DDD --> EEE{"匹配?"}
        EEE -->|是| FFF["验证通过<br/>消息完整且来自可信源"]
        EEE -->|否| GGG["验证失败<br/>消息可能被篡改"]
    end

    subgraph "混合加密系统流程"
        HHH["混合加密开始<br/>输入明文P"] --> III["生成随机AES会话密钥K_aes<br/>256位随机数生成器"]
        III --> JJJ["AES-GCM加密明文<br/>密文C_aes = AES_Enc[K_aes, P]<br/>认证标签T = GCM_Auth[K_aes, P]"]
        JJJ --> KKK["使用接收方RSA公钥加密AES密钥<br/>K_encrypted = RSA_Enc[K_rsa_public, K_aes]"]
        KKK --> LLL["组合认证数据<br/>Data = K_encrypted CONCAT C_aes"]
        LLL --> MMM["计算HMAC-SHA256<br/>HMAC = HMAC[K_hmac, Data]"]
        MMM --> NNN["输出完整加密包<br/>{K_encrypted, C_aes, T, HMAC}"]
        
        NNN --> OOO["--- 解密过程 ---"]
        OOO --> PPP["接收方收到加密包<br/>{K_encrypted, C_aes, T, HMAC}"]
        PPP --> QQQ["验证HMAC完整性<br/>HMAC_verify[K_hmac, K_encrypted CONCAT C_aes, HMAC]"]
        QQQ --> RRR{"HMAC验证通过?"}
        RRR -->|否| SSS["抛出错误<br/>数据可能被篡改"]
        RRR -->|是| TTT["RSA解密AES密钥<br/>K_aes = RSA_Dec[K_rsa_private, K_encrypted]"]
        TTT --> UUU["AES-GCM解密并验证<br/>P = AES_Dec[K_aes, C_aes, T]"]
        UUU --> VVV["输出解密明文P"]
    end

    style A fill:#e1f5fe
    style N fill:#e8f5e8
    style O fill:#fff3e0
    style CC fill:#f1f8e9
    style DD fill:#e0f2f1
    style QQ fill:#e8f5e8
    style RR fill:#f3e5f5
    style GGG fill:#ffebee
    style HHH fill:#e1f5fe
    style VVV fill:#e8f5e8