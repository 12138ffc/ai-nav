"""ComfyUI API 测试：出一张古风修真角色图"""
import json, urllib.request, uuid, random, time

API = "http://127.0.0.1:8188"

def queue_prompt(prompt_workflow):
    """提交工作流到ComfyUI队列"""
    data = json.dumps({"prompt": prompt_workflow}).encode("utf-8")
    req = urllib.request.Request(f"{API}/prompt", data=data, 
        headers={"Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(req).read())

def get_history(prompt_id):
    """获取执行结果"""
    req = urllib.request.Request(f"{API}/history/{prompt_id}")
    return json.loads(urllib.request.urlopen(req).read())

def get_image(filename, subfolder, folder_type="output"):
    """下载生成的图片"""
    params = urllib.parse.urlencode({
        "filename": filename, "subfolder": subfolder, "type": folder_type
    })
    req = urllib.request.Request(f"{API}/view?{params}")
    return urllib.request.urlopen(req).read()

# ======= 工作流定义 =======
# 使用 Counterfeit-V3.0_fp32 模型
CHECKPOINT = "Counterfeit-V3.0_fp32.safetensors"

prompt = {
    "3": {  # KSampler
        "class_type": "KSampler",
        "inputs": {
            "seed": random.randint(1, 2**32-1),
            "steps": 30,
            "cfg": 7.0,
            "sampler_name": "euler",
            "scheduler": "normal",
            "denoise": 1.0,
            "model": ["4", 0],
            "positive": ["6", 0],
            "negative": ["7", 0],
            "latent_image": ["5", 0]
        }
    },
    "4": {  # CheckpointLoaderSimple
        "class_type": "CheckpointLoaderSimple",
        "inputs": {"ckpt_name": CHECKPOINT}
    },
    "5": {  # EmptyLatentImage - 竖屏 9:16 768x1344
        "class_type": "EmptyLatentImage",
        "inputs": {"width": 768, "height": 1344, "batch_size": 1}
    },
    "6": {  # CLIPTextEncode - 正向提示词
        "class_type": "CLIPTextEncode",
        "inputs": {
            "text": """masterpiece, best quality, ancient chinese cultivation style, 
a young male cultivator in flowing blue robes, long black hair with jade hairpin, 
standing on a stone martial stage, wind blowing robes, glowing spiritual energy around hands,
epic atmosphere, dramatic lighting, detailed face, 3D anime style, 
like A Will Eternal anime, martial arts competition background, crowd watching""",
            "clip": ["4", 1]
        }
    },
    "7": {  # CLIPTextEncode - 反向提示词
        "class_type": "CLIPTextEncode",
        "inputs": {
            "text": "nsfw, lowres, bad anatomy, bad hands, text, error, extra digit, fewer digits, cropped, worst quality, low quality, normal quality, jpeg artifacts, signature, watermark, username, blurry",
            "clip": ["4", 1]
        }
    },
    "8": {  # VAEDecode
        "class_type": "VAEDecode",
        "inputs": {
            "samples": ["3", 0],
            "vae": ["4", 2]
        }
    },
    "9": {  # SaveImage
        "class_type": "SaveImage",
        "inputs": {
            "filename_prefix": "test_cultivator",
            "images": ["8", 0]
        }
    }
}

print(f"使用模型: {CHECKPOINT}")
print("提交工作流...")

try:
    result = queue_prompt(prompt)
    prompt_id = result["prompt_id"]
    print(f"任务已提交! Prompt ID: {prompt_id}")
    
    # 轮询等待
    for i in range(120):
        time.sleep(1)
        try:
            history = get_history(prompt_id)
            if prompt_id in history:
                outputs = history[prompt_id]["outputs"]
                for node_id, node_output in outputs.items():
                    for output in node_output.get("images", []):
                        img_data = get_image(output["filename"], output.get("subfolder", ""))
                        save_path = f"C:\\Users\\15978\\.openclaw\\workspace\\manhua-demo\\{output['filename']}"
                        with open(save_path, "wb") as f:
                            f.write(img_data)
                        print(f"✅ 图片已保存: {save_path}")
                        print(f"   尺寸: {output.get('width','?')}x{output.get('height','?')}")
                
                # 打印执行信息
                exec_info = history[prompt_id].get("status", {}).get("exec_info", {})
                print(f"   耗时: {exec_info.get('queue_remaining', 0)}s | 完成!")
                break
        except Exception as e:
            pass
        
        if i % 10 == 0 and i > 0:
            print(f"  等待中... ({i}s)")
    else:
        print("❌ 超时，任务未完成")
        
except Exception as e:
    print(f"❌ 失败: {e}")
    import traceback
    traceback.print_exc()
