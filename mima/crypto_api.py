#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
crypto_api.py - 混合加解密系统Web API接口
提供RESTful API接口供前端调用
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import base64
import json
from integrated_crypto_system import IntegratedCryptoSystem


app = Flask(__name__)
CORS(app)  # 允许跨域请求

# 初始化集成密码系统
crypto_system = IntegratedCryptoSystem()


@app.route('/')
def index():
    """API根路径"""
    return jsonify({
        "message": "混合加解密系统API",
        "version": "1.0",
        "endpoints": {
            "/api/aes/encrypt": "AES加密",
            "/api/aes/decrypt": "AES解密",
            "/api/rsa/encrypt": "RSA加密",
            "/api/rsa/decrypt": "RSA解密",
            "/api/hybrid/encrypt": "混合加密",
            "/api/hybrid/decrypt": "混合解密",
            "/api/hmac/compute": "计算HMAC",
            "/api/hmac/verify": "验证HMAC",
            "/api/config/encrypt": "加密配置",
            "/api/config/decrypt": "解密配置"
        }
    })


@app.route('/api/aes/encrypt', methods=['POST'])
def aes_encrypt():
    """AES加密接口"""
    try:
        data = request.json
        plaintext = data.get('plaintext', '')
        key_b64 = data.get('key', None)
        
        key = base64.b64decode(key_b64) if key_b64 else None
        result = crypto_system.aes_encrypt(plaintext, key)
        
        return jsonify({
            "success": True,
            "data": result
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400


@app.route('/api/aes/decrypt', methods=['POST'])
def aes_decrypt():
    """AES解密接口"""
    try:
        data = request.json
        ciphertext_b64 = data.get('ciphertext', '')
        key_b64 = data.get('key', '')
        
        result = crypto_system.aes_decrypt(ciphertext_b64, key_b64)
        
        return jsonify({
            "success": True,
            "data": result
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400


@app.route('/api/rsa/encrypt', methods=['POST'])
def rsa_encrypt():
    """RSA加密接口"""
    try:
        data = request.json
        plaintext = data.get('plaintext', '')
        
        result = crypto_system.rsa_encrypt(plaintext)
        
        return jsonify({
            "success": True,
            "data": result
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400


@app.route('/api/rsa/decrypt', methods=['POST'])
def rsa_decrypt():
    """RSA解密接口"""
    try:
        data = request.json
        ciphertext_b64 = data.get('ciphertext', '')
        
        result = crypto_system.rsa_decrypt(ciphertext_b64)
        
        return jsonify({
            "success": True,
            "data": result
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400


@app.route('/api/hybrid/encrypt', methods=['POST'])
def hybrid_encrypt():
    """混合加密接口"""
    try:
        data = request.json
        plaintext = data.get('plaintext', '')
        
        result = crypto_system.hybrid_encrypt(plaintext)
        
        return jsonify({
            "success": True,
            "data": result
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400


@app.route('/api/hybrid/decrypt', methods=['POST'])
def hybrid_decrypt():
    """混合解密接口"""
    try:
        data = request.json
        encrypted_package = data.get('encrypted_package', {})
        
        result = crypto_system.hybrid_decrypt(encrypted_package)
        
        return jsonify({
            "success": True,
            "data": result
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400


@app.route('/api/hmac/compute', methods=['POST'])
def hmac_compute():
    """计算HMAC接口"""
    try:
        data = request.json
        text = data.get('data', '')
        
        result = crypto_system.hmac_compute(text)
        
        return jsonify({
            "success": True,
            "data": result
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400


@app.route('/api/hmac/verify', methods=['POST'])
def hmac_verify():
    """验证HMAC接口"""
    try:
        data = request.json
        text = data.get('data', '')
        hmac_b64 = data.get('hmac', '')
        
        result = crypto_system.hmac_verify(text, hmac_b64)
        
        return jsonify({
            "success": True,
            "data": result
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400


@app.route('/api/config/encrypt', methods=['POST'])
def config_encrypt():
    """加密配置接口"""
    try:
        data = request.json
        config = data.get('config', {})
        master_password = data.get('password', '')
        
        result = crypto_system.secure_config_encrypt(config, master_password)
        
        return jsonify({
            "success": True,
            "data": result
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400


@app.route('/api/config/decrypt', methods=['POST'])
def config_decrypt():
    """解密配置接口"""
    try:
        data = request.json
        encrypted_config_b64 = data.get('encrypted_config', '')
        master_password = data.get('password', '')
        
        result = crypto_system.secure_config_decrypt(encrypted_config_b64, master_password)
        
        return jsonify({
            "success": True,
            "data": result
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)