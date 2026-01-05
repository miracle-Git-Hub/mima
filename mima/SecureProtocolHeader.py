class SecureProtocolHeader:
    """安全协议头设计"""

    @staticmethod
    def create_header(session_id: bytes, sequence_num: int,
                      message_type: int, iv: bytes) -> bytes:
        """创建协议头
        格式：
        +--------+--------+--------+--------+--------+
        | 版本(1) | 类型(1)| 序列号(4)| 会话ID(16)| IV(12) |
        +--------+--------+--------+--------+--------+
        """
        header = bytearray()
        header.append(0x01)  # 协议版本
        header.append(message_type)  # 消息类型
        header.extend(sequence_num.to_bytes(4, 'big'))  # 序列号
        header.extend(session_id[:16])  # 会话ID
        header.extend(iv[:12])  # 初始化向量

        return bytes(header)