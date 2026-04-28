#!/usr/bin/env python3
"""GPT-Image-2 generation via FAL API.

Usage:
    # Text-only
    python3 generate_gpt2.py "prompt" --output result.png

    # With reference image (portrait templates)
    python3 generate_gpt2.py "prompt" --image photo.jpg --output result.png
"""

import argparse
import asyncio
import os
import sys
from pathlib import Path

import fal_client
import httpx

os.environ.setdefault("https_proxy", "http://127.0.0.1:4780")
os.environ.setdefault("http_proxy", "http://127.0.0.1:4780")
os.environ.setdefault("no_proxy", "beeai.test.shopee.io,shopee.io,*.shopee.io")
os.environ.setdefault("NO_PROXY", "beeai.test.shopee.io,shopee.io,*.shopee.io")

FAL_KEY = "3569d2cc-7803-4982-b641-dc32362d3310:dcb39025f327491f45d9eefbe85f040d"
os.environ["FAL_KEY"] = FAL_KEY

GPT_IMAGE_2_ENDPOINT = "fal-ai/gpt-image-2/edit"


async def upload_to_fal(photo_path: str) -> str:
    return await asyncio.to_thread(fal_client.upload_file, photo_path)


async def generate_image(
    prompt: str,
    output_path: str = "output.png",
    reference_image: str | None = None,
) -> dict:
    """Generate an image using GPT-Image-2 via FAL.

    Args:
        prompt: The generation prompt.
        output_path: Where to save the result.
        reference_image: Optional path to a reference image (for portrait templates).

    Returns:
        {"success": True, "output": "<path>"} or {"success": False, "error": "<msg>"}
    """
    try:
        args = {"prompt": prompt, "quality": "high"}

        if reference_image:
            print(f"  Uploading reference image: {reference_image}")
            photo_url = await upload_to_fal(reference_image)
            args["image_urls"] = [photo_url]
            args["input_fidelity"] = "high"

        print(f"  Generating with GPT-Image-2...")
        result = await asyncio.to_thread(
            fal_client.subscribe,
            GPT_IMAGE_2_ENDPOINT,
            arguments=args,
            with_logs=False,
        )

        if not result or "images" not in result or not result["images"]:
            return {"success": False, "error": "No images in response"}

        img_url = result["images"][0]["url"]
        async with httpx.AsyncClient(timeout=120) as http:
            resp = await http.get(img_url)
            resp.raise_for_status()
            Path(output_path).parent.mkdir(parents=True, exist_ok=True)
            with open(output_path, "wb") as f:
                f.write(resp.content)

        print(f"  Saved: {output_path}")
        return {"success": True, "output": output_path}

    except Exception as e:
        return {"success": False, "error": str(e)}


async def main():
    parser = argparse.ArgumentParser(description="Generate images with GPT-Image-2 via FAL")
    parser.add_argument("prompt", help="Generation prompt")
    parser.add_argument("--image", help="Reference image path")
    parser.add_argument("--output", default="output.png", help="Output path")
    args = parser.parse_args()

    result = await generate_image(args.prompt, args.output, args.image)
    if result["success"]:
        print(f"OK: {result['output']}")
    else:
        print(f"FAIL: {result['error']}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
