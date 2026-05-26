import requests, json

# IP-Adapter 权重对比 - light版：更保留角色特征
workflow = {
    "10": {"class_type": "LoadImage", "inputs": {"image": "ref_char.png"}},
    "12": {
        "class_type": "IPAdapterUnifiedLoader",
        "inputs": {"model": ["4", 0], "preset": "PLUS (high strength)"}
    },
    "14": {
        "class_type": "IPAdapterAdvanced",
        "inputs": {
            "model": ["12", 0],
            "ipadapter": ["12", 1],
            "image": ["10", 0],
            "weight": 0.6,
            "weight_type": "linear",
            "combine_embeds": "concat",
            "start_at": 0.0,
            "end_at": 0.6,
            "embeds_scaling": "V only"
        }
    },
    "4": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": "Deliberate_v2.safetensors"}},
    "5": {"class_type": "EmptyLatentImage", "inputs": {"width": 512, "height": 768, "batch_size": 1}},
    "6": {
        "class_type": "CLIPTextEncode",
        "inputs": {
            "text": "1girl, solo, long black hair, white and blue hanfu, sword, cherry blossom tree, petals falling, masterpiece, best quality, anime style",
            "clip": ["4", 1]
        }
    },
    "7": {"class_type": "CLIPTextEncode", "inputs": {"text": "nsfw, lowres, bad anatomy, bad hands, extra fingers, blurry, watermark", "clip": ["4", 1]}},
    "3": {"class_type": "KSampler", "inputs": {"model": ["14", 0], "positive": ["6", 0], "negative": ["7", 0], "latent_image": ["5", 0], "seed": 999999, "steps": 20, "cfg": 7, "sampler_name": "euler", "scheduler": "normal", "denoise": 1}},
    "8": {"class_type": "VAEDecode", "inputs": {"samples": ["3", 0], "vae": ["4", 2]}},
    "9": {"class_type": "SaveImage", "inputs": {"filename_prefix": "ip_test", "images": ["8", 0]}}
}

r = requests.post("http://127.0.0.1:8188/prompt", json={"prompt": workflow}, timeout=30)
data = r.json()
if "error" in data:
    print("ERROR:", json.dumps(data["error"], indent=2))
else:
    print(f"OK! prompt_id: {data['prompt_id']}")
