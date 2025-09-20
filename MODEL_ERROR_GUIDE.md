# 🚨 模型访问错误解决指南

## 错误信息
```
Error code: 403 - {'error': {'message': 'Project does not have access to model `whisper-1`', 'type': 'invalid_request_error', 'param': None, 'code': 'model_not_found'}}
```

## 🔍 问题原因

这个错误表示你的OpenAI账户无法访问`whisper-1`模型，可能的原因：

1. **免费试用限制** - 免费账户可能没有Whisper API访问权限
2. **账户余额不足** - 需要有充值余额才能使用付费API
3. **区域限制** - 某些地区可能有访问限制
4. **账户状态** - 账户可能需要验证或升级

## 🛠️ 解决方案

### 方案1: 检查账户状态（推荐）

1. **登录OpenAI平台**: https://platform.openai.com/
2. **检查使用限额**: https://platform.openai.com/account/usage
3. **查看账单余额**: https://platform.openai.com/account/billing
4. **确认API权限**: https://platform.openai.com/api-keys

### 方案2: 升级账户

如果你使用的是免费试用账户：

1. 访问 https://platform.openai.com/account/billing
2. 添加付款方式
3. 充值最少 $5 USD
4. 等待几分钟让系统更新权限

### 方案3: 使用其他模型名称

有时模型名称可能不同，尝试以下命令检查可用模型：

```bash
# 检查可用模型
python check_models.py

# 或使用API密钥参数
python check_models.py "your-api-key-here"
```

### 方案4: 尝试不同的模型名称

根据OpenAI文档，可能的Whisper模型名称：
- `whisper-1` (标准)
- `whisper-large` (如果可用)
- `whisper-base` (如果可用)

使用不同模型名称测试：
```bash
python simple_transcriber.py -m whisper-1 audio.mp3
```

## 🔧 快速诊断

运行以下命令进行快速诊断：

```bash
# 1. 检查API密钥是否设置
echo $OPENAI_API_KEY

# 2. 检查可用模型
python check_models.py

# 3. 测试API连接
python -c "import openai; client = openai.OpenAI(); print('API连接正常')"
```

## 💰 费用说明

Whisper API收费标准：
- **$0.006 / 分钟** 音频
- 1小时音频 ≈ $0.36 USD
- 最少充值：$5 USD

## 🆘 仍然无法解决？

1. **联系OpenAI支持**: https://help.openai.com/
2. **查看状态页面**: https://status.openai.com/
3. **社区论坛**: https://community.openai.com/
4. **重新生成API密钥**: https://platform.openai.com/api-keys

## 📋 临时替代方案

如果暂时无法使用Whisper API，可以考虑：

1. **本地Whisper**: 安装OpenAI的开源Whisper
2. **其他服务**: Google Speech-to-Text, Azure Speech
3. **在线工具**: 各种在线音频转录服务

---

**记住**: 大多数情况下，充值$5-10到你的OpenAI账户就能解决这个问题！ 💳