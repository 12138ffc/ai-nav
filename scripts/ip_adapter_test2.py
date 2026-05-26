import requests, json

# IP-Adapter 简化版：让 UnifiedLoader 自己加载 CLIP Vision
# 它内部会调用 CLIPVisionLoader 来加载模型
workflow = {
    "10": {
        "class_type": "LoadImage",
        "inputs": {"image": "ref_char.png"}
    },
    "12": {
        "class_type": "IPAdapterUnifiedLoader",
        "inputs": {
            "model": ["4", 0],
            "preset": "PLUS (high strength)"
        }
    },
    "14": {
        "class_type": "IPAdapterAdvanced",
        "inputs": {
            "model": ["12", 0],       # IPAdapterUnifiedLoader 输出的 MODEL
            "ipadapter": ["12", 1],    # IPAdapterUnifiedLoader 输出的 IPADAPTER
            "image": ["10", 0],        # 参考图
            "weight": 0.8,
            "weight_type": "style transfer precise",
            "combine_embeds": "concat",
            "start_at": 0.0,
            "end_at": 1.0,
            "embeds_scaling": "V only"
        }
    },
    "4": {
        "class_type": "CheckpointLoaderSimple",
        "inputs": {"ckpt_name": "Deliberate_v2.safetensors"}
    },
    "5": {
        "class_type": "EmptyLatentImage",
        "inputs": {"width": 512, "height": 768, "batch_size": 1}
    },
    "6": {
        "class_type": "CLIPTextEncode",
        "inputs": {
            "text": "1girl, long black hair, white and blue hanfu, holding sword, mountain peak, sunset, clouds, masterpiece, best quality, anime style",
            "clip": ["4", 1]
        }
    },
    "7": {
        "class_type": "CLIPTextEncode",
        "inputs": {
            "text": "nsfw, lowres, bad anatomy, bad hands, extra fingers, blurry, watermark",
            "clip": ["4", 1]
        }
    },
    "3": {
        "class_type": "KSampler",
        "inputs": {
            "model": ["14", 0],
            "positive": ["6", 0],
            "negative": ["7", 0],
            "latent_image": ["5", 0],
            "seed": 777777,
            "steps": 20,
            "cfg": 7,
            "sampler_name": "euler",
            "scheduler": "normal",
            "denoise": 1
        }
    },
    "8": {
        "class_type": "VAEDecode",
        "inputs": {"samples": ["3", 0], "vae": ["4", 2]}
    },
    "9": {
        "class_type": "SaveImage",
        "inputs": {"filename_prefix": "ip_test", "images": ["8", 0]}
    }
}

try:
    r = requests.post("http://127.0.0.1:8188/prompt", json={"prompt": workflow}, timeout=30)
    data = r.json()
    if "error" in data:
        print("ERROR:", json.dumps(data["error"], indent=2))
        if data.get("node_errors"):
            for nid, errs in data["node_errors"].items():
                print(f"\nNode #{nid} ({errs['class_type']}):")
                for e in errs["errors"]:
                    msg = f"  {e['type']}: {e['message']}"
                    if e["details"]:
                        msg += f" | {e['details']}"
                    print(msg)
    else:
        print(f"OK! prompt_id: {data['prompt_id']}")
except Exception as e:
    print(f"Failed: {e}")
