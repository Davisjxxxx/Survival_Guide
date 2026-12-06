"""Generate original photorealistic candidates for one scene brief on the local ComfyUI backend.

Composes the scene prompt with the regional identity suffix, submits a FLUX.2 [klein] 4B
workflow to ComfyUI, saves each image with a complete provenance record and the exact
workflow JSON. Production uses only the Apache-2.0 model declared in backend.json.

    python generate.py --scene scenes/Z04-S02-cloth-straining.json --variant A --seeds 11 12 13 \
        --out <dir> --producer-id <agent-or-person>
"""

import argparse
import datetime as dt
import hashlib
import json
import time
import urllib.parse
import urllib.request
import uuid
from pathlib import Path

PIPELINE = Path(__file__).resolve().parent
REPO = PIPELINE.parents[2]
BACKEND = json.loads((PIPELINE / "backend.json").read_text())


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def canonical_sha256(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def workflow(prompt, seed, width, height, steps, prefix):
    """API-format FLUX.2 [klein] 4B text-to-image graph. No input images."""
    model = BACKEND["production_model"]
    return {
        "1": {"class_type": "UnetLoaderGGUF", "inputs": {"unet_name": model["diffusion_model"]["file"]}},
        "2": {"class_type": "CLIPLoaderGGUF", "inputs": {"clip_name": model["text_encoder"]["file"], "type": "flux2"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": model["vae"]["file"]}},
        "4": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt, "clip": ["2", 0]}},
        "5": {"class_type": "EmptyFlux2LatentImage", "inputs": {"width": width, "height": height, "batch_size": 1}},
        "6": {"class_type": "Flux2Scheduler", "inputs": {"steps": steps, "width": width, "height": height}},
        "7": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": model["sampler"]}},
        "8": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
        "9": {"class_type": "BasicGuider", "inputs": {"model": ["1", 0], "conditioning": ["4", 0]}},
        "10": {"class_type": "SamplerCustomAdvanced", "inputs": {
            "noise": ["8", 0], "guider": ["9", 0], "sampler": ["7", 0], "sigmas": ["6", 0], "latent_image": ["5", 0]}},
        "11": {"class_type": "VAEDecode", "inputs": {"samples": ["10", 0], "vae": ["3", 0]}},
        "12": {"class_type": "SaveImage", "inputs": {"images": ["11", 0], "filename_prefix": prefix}},
    }


def request(server, path, payload=None, timeout=30):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(server + path, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return response.read()


def render(server, graph, timeout_s):
    client = uuid.uuid4().hex
    queued = json.loads(request(server, "/prompt", {"prompt": graph, "client_id": client}))
    prompt_id = queued["prompt_id"]
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        history = json.loads(request(server, f"/history/{prompt_id}"))
        if prompt_id in history:
            entry = history[prompt_id]
            status = entry.get("status", {})
            if status.get("status_str") == "error":
                raise RuntimeError(f"ComfyUI error: {json.dumps(status)[:800]}")
            images = entry.get("outputs", {}).get("12", {}).get("images", [])
            if images:
                image = images[0]
                query = urllib.parse.urlencode(
                    {"filename": image["filename"], "subfolder": image["subfolder"], "type": image["type"]})
                return request(server, f"/view?{query}", timeout=120), prompt_id
        time.sleep(2)
    raise TimeoutError(f"render {prompt_id} exceeded {timeout_s} s")


def runtime(server):
    stats = json.loads(request(server, "/system_stats"))
    device = (stats.get("devices") or [{}])[0]
    return {
        "comfyui_version": stats["system"]["comfyui_version"],
        "pytorch_version": stats["system"].get("pytorch_version"),
        "device": device.get("name"),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--scene", type=Path, required=True)
    parser.add_argument("--variant", default="A", help="Prompt variant key in the scene brief's prompts.")
    parser.add_argument("--seeds", type=int, nargs="+", required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--producer-id", required=True)
    parser.add_argument("--prompt-override", help="Replace the scene prompt for this run; recorded in provenance.")
    parser.add_argument("--steps", type=int, default=BACKEND["production_model"]["steps"])
    parser.add_argument("--server", default=BACKEND["endpoint"])
    parser.add_argument("--timeout", type=int, default=1800)
    args = parser.parse_args()

    scene_path = args.scene.resolve()
    scene = json.loads(scene_path.read_text())
    identity_name = scene["identity_profile"].split("@")[0]
    identity_path = PIPELINE / "identity" / f"{identity_name}.json"
    identity = json.loads(identity_path.read_text())
    if f"{identity['identity_id']}@{identity['version']}" != scene["identity_profile"]:
        raise SystemExit("identity profile version does not match the scene brief")
    width, height = BACKEND["production_model"]["width"], BACKEND["production_model"]["height"]
    if args.variant not in scene["prompts"]:
        raise SystemExit(f"unknown prompt variant {args.variant!r}; brief offers {sorted(scene['prompts'])}")
    scene_prompt = args.prompt_override or scene["prompts"][args.variant]
    prompt = f"{scene_prompt} {identity['prompt_suffix']}"
    args.out.mkdir(parents=True, exist_ok=True)
    env = runtime(args.server)
    model = BACKEND["production_model"]

    for seed in args.seeds:
        tag = "X" if args.prompt_override else args.variant
        candidate_id = f"{scene['scene_id']}-b{scene['brief_version']}-{tag}-s{seed}-n{args.steps}"
        graph = workflow(prompt, seed, width, height, args.steps, candidate_id)
        started = time.time()
        data, prompt_id = render(args.server, graph, args.timeout)
        image_path = args.out / f"{candidate_id}.png"
        image_path.write_bytes(data)
        (args.out / f"{candidate_id}.workflow.json").write_text(json.dumps(graph, indent=1))
        provenance = {
            "asset_id": scene["scene_id"],
            "candidate_id": candidate_id,
            "medium": "original_generated_photorealistic",
            "file": image_path.name,
            "sha256": sha256_file(image_path),
            "pixels": [width, height],
            "scene_brief": str(scene_path.relative_to(REPO)),
            "scene_brief_sha256": sha256_file(scene_path),
            "identity_profile": scene["identity_profile"],
            "identity_profile_sha256": sha256_file(identity_path),
            "generator": {
                "engine": "ComfyUI",
                "engine_version": env["comfyui_version"],
                "pytorch_version": env["pytorch_version"],
                "device": env["device"],
                "workflow_sha256": canonical_sha256(graph),
                "workflow_file": f"{candidate_id}.workflow.json",
                "model_file": model["diffusion_model"]["file"],
                "model_sha256": model["diffusion_model"]["sha256"],
                "model_licence": model["diffusion_model"]["licence"],
                "text_encoder_file": model["text_encoder"]["file"],
                "text_encoder_sha256": model["text_encoder"]["sha256"],
                "vae_file": model["vae"]["file"],
                "vae_sha256": model["vae"]["sha256"],
                "seed": seed,
                "steps": args.steps,
                "sampler": model["sampler"],
                "guidance": model["guidance"],
                "width": width,
                "height": height,
                "comfy_prompt_id": prompt_id,
                "render_seconds": round(time.time() - started, 1),
            },
            "scene_brief_version": scene["brief_version"],
            "prompt_variant": tag,
            "prompt": prompt,
            "prompt_override": bool(args.prompt_override),
            "input_images": [],
            "producer_id": args.producer_id,
            "created_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        }
        (args.out / f"{candidate_id}.provenance.json").write_text(json.dumps(provenance, indent=1))
        print(f"{candidate_id}  {provenance['sha256'][:16]}  {provenance['generator']['render_seconds']} s")


if __name__ == "__main__":
    main()
