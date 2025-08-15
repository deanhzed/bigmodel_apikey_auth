import jwt
import time
import requests
import json

def generate_jwt(api_key):
    """生成JWT令牌"""
    # 提取ID和Secret
    try:
        api_key_id, api_key_secret = api_key.split(".")
    except ValueError:
        print("API Key格式错误，需包含.分隔")
        return None

    # Payload（参考Demo）
    st = int(time.time() * 1000)  # 毫秒时间戳
    payload = {
        "api_key": api_key_id,
        "timestamp": st,
        "exp": st + 1000 * 60 * 60  # 1小时后过期
    }

    # 生成JWT（HS256算法）
    try:
        token = jwt.encode(payload, api_key_secret, algorithm="HS256", headers={"alg": "HS256", "sign_type": "SIGN"})
        return token
    except Exception as e:
        print("生成JWT失败:", str(e))
        return None

def test_api(jwt_token):
    """测试API请求"""
    url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
    headers = {
        "Authorization": f"Bearer {jwt_token}",
        "Content-Type": "application/json"
    }
    body = {
        "model": "glm-4-flash",
        "stream": False,  # 非流式响应，便于测试
        "messages": [{"role": "user", "content": "Hello"}]
    }

    try:
        response = requests.post(url, headers=headers, json=body)
        print("\n=== API测试结果 ===")
        print("状态码:", response.status_code)
        print("响应内容:", response.text[:500])
        print("Cookies:", response.cookies.get_dict())
        return response.status_code == 200
    except Exception as e:
        print("API请求失败:", str(e))
        return False

def main():
    print("智谱AI JWT令牌生成和验证工具")
    print("=" * 40)
    
    # 交互式输入API Key
    api_key = input("请输入您的API Key (格式: abcdef1234567890.uvwxyz9876543210): ").strip()
    
    if not api_key:
        print("API Key不能为空")
        return
    
    # 生成JWT
    print("\n正在生成JWT令牌...")
    jwt_token = generate_jwt(api_key)
    
    if not jwt_token:
        return
    
    print("生成的JWT令牌:")
    print(jwt_token)
    
    # 询问是否测试API
    test_choice = input("\n是否要测试API访问? (y/n): ").strip().lower()
    
    if test_choice in ['y', 'yes']:
        print("\n正在测试API访问...")
        success = test_api(jwt_token)
        
        if success:
            print("\n✅ API测试成功！JWT令牌有效")
            print("\n如需在浏览器中使用，请在浏览器控制台执行:")
            print(f'document.cookie = "bigmodel_token_production={jwt_token}; path=/";')
        else:
            print("\n❌ API测试失败！请检查API Key和网络连接")
    else:
        print("\n跳过API测试。如需在浏览器中使用，请在浏览器控制台执行:")
        print(f'document.cookie = "bigmodel_token_production={jwt_token}; path=/";')

if __name__ == "__main__":
    main()