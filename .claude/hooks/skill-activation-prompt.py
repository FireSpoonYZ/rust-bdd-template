#!/usr/bin/env python3
import json
import sys

# 从 stdin 读取 hook input
try:
    input_data = json.load(sys.stdin)
    user_prompt = input_data.get("prompt", "")
    
    # 只有当 prompt 长度 >= 10 时才输出提醒
    if len(user_prompt.strip()) >= 10:
        reminder = "**CRITICAL REMINDER: Before proceeding, identify and load any relevant skills that would help you produce the highest-quality output. Tell me all skills you will load before any proceeding.**"
        print(reminder)
    # 否则不输出任何内容（空输出）
    
except Exception as e:
    # 出错时静默失败，不影响正常流程
    sys.exit(0)