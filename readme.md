# 智谱AI Bigmodel ApiKey 漏洞检验 & JWT令牌生成和验证工具

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.6%2B-blue.svg)](https://www.python.org/)

## 功能说明
本工具用于生成智谱AI API的JWT访问令牌，并可选择验证令牌的有效性。

## 许可证
本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

## 维护者
**deanjon**

## 使用方法

### 1. 安装依赖
```bash
pip install PyJWT requests
```

### 2. 运行工具
```bash
python bigmodel_apikey_auth.py
```

### 3. 按提示操作
- 输入您的API Key
- 工具将自动生成JWT令牌
- 选择是否测试API访问

## 文件说明
- `bigmodel_apikey_auth.py`: 交互式工具脚本
- `readme.md`: 本说明文件

## 使用流程
1. 运行`bigmodel_apikey_auth.py`
2. 输入您的API Key (格式: abcdef1234567890.uvwxyz9876543210)
3. 程序将自动生成JWT令牌
4. 选择是否测试API访问
5. 如果测试成功，可将JWT设置为浏览器cookie:
   ```javascript
   document.cookie = "bigmodel_token_production=<YOUR_JWT>; path=/";
   ```

## 功能特点
- 🔄 **一体化工具**: 集成JWT生成和API测试功能
- 🖥️ **交互式界面**: 无需修改代码，直接输入API Key即可使用
- ✅ **验证机制**: 可选择测试生成的JWT令牌是否有效
- 📋 **清晰输出**: 提供详细的执行结果和使用说明
- 🛡️ **错误处理**: 完善的异常处理机制