// crypto_ui.js - 混合加解密系统前端交互逻辑

// 后端API调用类
class CryptoAPI {
    static API_BASE = 'http://localhost:5000/api';

    // AES加密
    static async aesEncrypt(plaintext, key = null) {
        const response = await fetch(`${this.API_BASE}/aes/encrypt`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                plaintext: plaintext,
                key: key
            })
        });
        
        const result = await response.json();
        if (!result.success) {
            throw new Error(result.error || 'AES加密失败');
        }
        
        return result.data;
    }

    // AES解密
    static async aesDecrypt(ciphertext, key) {
        const response = await fetch(`${this.API_BASE}/aes/decrypt`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                ciphertext: ciphertext,
                key: key
            })
        });
        
        const result = await response.json();
        if (!result.success) {
            throw new Error(result.error || 'AES解密失败');
        }
        
        return result.data;
    }

    // RSA加密
    static async rsaEncrypt(plaintext) {
        const response = await fetch(`${this.API_BASE}/rsa/encrypt`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                plaintext: plaintext
            })
        });
        
        const result = await response.json();
        if (!result.success) {
            throw new Error(result.error || 'RSA加密失败');
        }
        
        return result.data;
    }

    // RSA解密
    static async rsaDecrypt(ciphertext) {
        const response = await fetch(`${this.API_BASE}/rsa/decrypt`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                ciphertext: ciphertext
            })
        });
        
        const result = await response.json();
        if (!result.success) {
            throw new Error(result.error || 'RSA解密失败');
        }
        
        return result.data;
    }

    // 混合加密
    static async hybridEncrypt(plaintext) {
        const response = await fetch(`${this.API_BASE}/hybrid/encrypt`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                plaintext: plaintext
            })
        });
        
        const result = await response.json();
        if (!result.success) {
            throw new Error(result.error || '混合加密失败');
        }
        
        return result.data;
    }

    // 混合解密
    static async hybridDecrypt(encryptedPackage) {
        const response = await fetch(`${this.API_BASE}/hybrid/decrypt`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                encrypted_package: encryptedPackage
            })
        });
        
        const result = await response.json();
        if (!result.success) {
            throw new Error(result.error || '混合解密失败');
        }
        
        return result.data;
    }

    // HMAC计算
    static async hmacCompute(data) {
        const response = await fetch(`${this.API_BASE}/hmac/compute`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                data: data
            })
        });
        
        const result = await response.json();
        if (!result.success) {
            throw new Error(result.error || 'HMAC计算失败');
        }
        
        return result.data;
    }

    // HMAC验证
    static async hmacVerify(data, hmac) {
        const response = await fetch(`${this.API_BASE}/hmac/verify`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                data: data,
                hmac: hmac
            })
        });
        
        const result = await response.json();
        if (!result.success) {
            throw new Error(result.error || 'HMAC验证失败');
        }
        
        return result.data;
    }

    // 配置加密
    static async configEncrypt(config, password) {
        const response = await fetch(`${this.API_BASE}/config/encrypt`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                config: config,
                password: password
            })
        });
        
        const result = await response.json();
        if (!result.success) {
            throw new Error(result.error || '配置加密失败');
        }
        
        return result.data;
    }

    // 配置解密
    static async configDecrypt(encryptedConfig, password) {
        const response = await fetch(`${this.API_BASE}/config/decrypt`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                encrypted_config: encryptedConfig,
                password: password
            })
        });
        
        const result = await response.json();
        if (!result.success) {
            throw new Error(result.error || '配置解密失败');
        }
        
        return result.data;
    }
}

// UI管理器
class UIManager {
    constructor() {
        this.init();
    }

    init() {
        this.setupTabNavigation();
        this.setupEventListeners();
    }

    setupTabNavigation() {
        const tabButtons = document.querySelectorAll('.tab-button');
        const tabContents = document.querySelectorAll('.tab-content');

        tabButtons.forEach(button => {
            button.addEventListener('click', (e) => {
                const tabId = e.target.getAttribute('data-tab');

                // 更新按钮状态
                tabButtons.forEach(btn => btn.classList.remove('active'));
                e.target.classList.add('active');

                // 显示对应内容
                tabContents.forEach(content => {
                    content.classList.remove('active');
                    if (content.id === `${tabId}-tab`) {
                        content.classList.add('active');
                    }
                });
            });
        });
    }

    setupEventListeners() {
        // 混合加密事件
        document.getElementById('hybrid-encrypt-btn').addEventListener('click', () => this.hybridEncrypt());
        document.getElementById('hybrid-decrypt-btn').addEventListener('click', () => this.hybridDecrypt());

        // AES加密事件
        document.getElementById('aes-encrypt-btn').addEventListener('click', () => this.aesEncrypt());
        document.getElementById('aes-decrypt-btn').addEventListener('click', () => this.aesDecrypt());

        // RSA加密事件
        document.getElementById('rsa-encrypt-btn').addEventListener('click', () => this.rsaEncrypt());
        document.getElementById('rsa-decrypt-btn').addEventListener('click', () => this.rsaDecrypt());

        // HMAC事件
        document.getElementById('hmac-compute-btn').addEventListener('click', () => this.hmacCompute());
        document.getElementById('hmac-verify-btn').addEventListener('click', () => this.hmacVerify());

        // 安全配置事件
        document.getElementById('config-encrypt-btn').addEventListener('click', () => this.configEncrypt());
        document.getElementById('config-decrypt-btn').addEventListener('click', () => this.configDecrypt());
    }

    async hybridEncrypt() {
        const plaintext = document.getElementById('hybrid-text').value;
        if (!plaintext) {
            alert('请输入要加密的文本');
            return;
        }

        try {
            this.setLoadingState('hybrid', true);
            const result = await CryptoAPI.hybridEncrypt(plaintext);
            
            document.getElementById('hybrid-encrypted-key').value = result.encrypted_key;
            document.getElementById('hybrid-ciphertext').value = result.ciphertext;
            document.getElementById('hybrid-hmac').value = result.hmac;
            
            alert('混合加密成功！');
        } catch (error) {
            console.error('混合加密失败:', error);
            alert('加密失败: ' + error.message);
        } finally {
            this.setLoadingState('hybrid', false);
        }
    }

    async hybridDecrypt() {
        const encryptedKey = document.getElementById('hybrid-encrypted-key').value;
        const ciphertext = document.getElementById('hybrid-ciphertext').value;
        const hmac = document.getElementById('hybrid-hmac').value;

        if (!encryptedKey || !ciphertext || !hmac) {
            alert('请先进行加密或输入完整的加密包');
            return;
        }

        try {
            this.setLoadingState('hybrid', true);
            const encryptedPackage = {
                encrypted_key: encryptedKey,
                ciphertext: ciphertext,
                hmac: hmac
            };
            
            const result = await CryptoAPI.hybridDecrypt(encryptedPackage);
            document.getElementById('hybrid-decrypted').value = result;
            
            alert('混合解密成功！');
        } catch (error) {
            console.error('混合解密失败:', error);
            alert('解密失败: ' + error.message);
        } finally {
            this.setLoadingState('hybrid', false);
        }
    }

    async aesEncrypt() {
        const plaintext = document.getElementById('aes-text').value;
        const key = document.getElementById('aes-key').value || null;
        
        if (!plaintext) {
            alert('请输入要加密的文本');
            return;
        }

        try {
            this.setLoadingState('aes', true);
            const result = await CryptoAPI.aesEncrypt(plaintext, key);
            
            document.getElementById('aes-ciphertext').value = result.ciphertext;
            if (result.key) {
                document.getElementById('aes-key-result').value = result.key;
            }
            
            alert('AES加密成功！');
        } catch (error) {
            console.error('AES加密失败:', error);
            alert('加密失败: ' + error.message);
        } finally {
            this.setLoadingState('aes', false);
        }
    }

    async aesDecrypt() {
        const ciphertext = document.getElementById('aes-ciphertext').value;
        const key = document.getElementById('aes-key-result').value;

        if (!ciphertext || !key) {
            alert('请先进行加密或输入密文和密钥');
            return;
        }

        try {
            this.setLoadingState('aes', true);
            const result = await CryptoAPI.aesDecrypt(ciphertext, key);
            document.getElementById('aes-decrypted').value = result;
            
            alert('AES解密成功！');
        } catch (error) {
            console.error('AES解密失败:', error);
            alert('解密失败: ' + error.message);
        } finally {
            this.setLoadingState('aes', false);
        }
    }

    async rsaEncrypt() {
        const plaintext = document.getElementById('rsa-text').value;
        if (!plaintext) {
            alert('请输入要加密的文本');
            return;
        }

        if (plaintext.length > 190) {
            alert('RSA仅支持较短文本（约190字节以内）');
            return;
        }

        try {
            this.setLoadingState('rsa', true);
            const result = await CryptoAPI.rsaEncrypt(plaintext);
            document.getElementById('rsa-ciphertext').value = result.ciphertext;
            
            alert('RSA加密成功！');
        } catch (error) {
            console.error('RSA加密失败:', error);
            alert('加密失败: ' + error.message);
        } finally {
            this.setLoadingState('rsa', false);
        }
    }

    async rsaDecrypt() {
        const ciphertext = document.getElementById('rsa-ciphertext').value;

        if (!ciphertext) {
            alert('请先进行加密或输入密文');
            return;
        }

        try {
            this.setLoadingState('rsa', true);
            const result = await CryptoAPI.rsaDecrypt(ciphertext);
            document.getElementById('rsa-decrypted').value = result;
            
            alert('RSA解密成功！');
        } catch (error) {
            console.error('RSA解密失败:', error);
            alert('解密失败: ' + error.message);
        } finally {
            this.setLoadingState('rsa', false);
        }
    }

    async hmacCompute() {
        const data = document.getElementById('hmac-data').value;
        if (!data) {
            alert('请输入要认证的数据');
            return;
        }

        try {
            this.setLoadingState('hmac', true);
            const result = await CryptoAPI.hmacCompute(data);
            document.getElementById('hmac-result').value = result;
            
            alert('HMAC计算成功！');
        } catch (error) {
            console.error('HMAC计算失败:', error);
            alert('计算失败: ' + error.message);
        } finally {
            this.setLoadingState('hmac', false);
        }
    }

    async hmacVerify() {
        const data = document.getElementById('hmac-data').value;
        const hmac = document.getElementById('hmac-value').value;

        if (!data || !hmac) {
            alert('请输入数据和HMAC值');
            return;
        }

        try {
            this.setLoadingState('hmac', true);
            const result = await CryptoAPI.hmacVerify(data, hmac);
            document.getElementById('hmac-verification').value = 
                result ? '✅ HMAC验证通过 - 数据完整性确认' : '❌ HMAC验证失败 - 数据可能被篡改';
            
            alert(result ? 'HMAC验证通过！' : 'HMAC验证失败！');
        } catch (error) {
            console.error('HMAC验证失败:', error);
            alert('验证失败: ' + error.message);
        } finally {
            this.setLoadingState('hmac', false);
        }
    }

    async configEncrypt() {
        const configText = document.getElementById('config-data').value;
        const password = document.getElementById('config-password').value;

        if (!configText) {
            alert('请输入配置数据');
            return;
        }

        if (!password) {
            alert('请输入主密码');
            return;
        }

        try {
            // 验证JSON格式
            JSON.parse(configText);
        } catch (e) {
            alert('配置数据不是有效的JSON格式');
            return;
        }

        try {
            this.setLoadingState('config', true);
            const result = await CryptoAPI.configEncrypt(JSON.parse(configText), password);
            document.getElementById('config-encrypted').value = result;
            
            alert('配置加密成功！');
        } catch (error) {
            console.error('配置加密失败:', error);
            alert('加密失败: ' + error.message);
        } finally {
            this.setLoadingState('config', false);
        }
    }

    async configDecrypt() {
        const encryptedConfig = document.getElementById('config-encrypted-input').value;
        const password = document.getElementById('config-password').value;

        if (!encryptedConfig) {
            alert('请输入加密的配置数据');
            return;
        }

        if (!password) {
            alert('请输入主密码');
            return;
        }

        try {
            this.setLoadingState('config', true);
            const result = await CryptoAPI.configDecrypt(encryptedConfig, password);
            document.getElementById('config-decrypted').value = JSON.stringify(result, null, 2);
            
            alert('配置解密成功！');
        } catch (error) {
            console.error('配置解密失败:', error);
            alert('解密失败: ' + error.message);
        } finally {
            this.setLoadingState('config', false);
        }
    }

    setLoadingState(tab, isLoading) {
        const buttons = document.querySelectorAll(`#${tab}-tab .button-group button`);
        buttons.forEach(button => {
            if (isLoading) {
                button.classList.add('loading');
                button.disabled = true;
            } else {
                button.classList.remove('loading');
                button.disabled = false;
            }
        });
    }
}

// 页面加载完成后初始化UI管理器
document.addEventListener('DOMContentLoaded', () => {
    new UIManager();
});

// 添加一些实用工具函数
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        alert('已复制到剪贴板！');
    }).catch(err => {
        console.error('复制失败:', err);
    });
}

// 为所有结果文本框添加复制功能
document.addEventListener('click', (e) => {
    if (e.target.classList.contains('result-item') || e.target.tagName === 'TEXTAREA') {
        const textarea = e.target.tagName === 'TEXTAREA' ? e.target : e.target.querySelector('textarea');
        if (textarea && textarea.hasAttribute('readonly')) {
            textarea.addEventListener('focus', () => {
                textarea.select();
            });
        }
    }
});