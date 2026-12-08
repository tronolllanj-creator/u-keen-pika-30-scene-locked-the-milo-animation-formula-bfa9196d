# u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d: formula written to entry.txt.
import os

formula = """F4: Visual-Heavy Production. Scenes: rainy street, claustrophobic alley, mossy bridge, intense lantern glow. Rembrandt lighting, warm amber points. Palette: jewel-tone cyan shadows, tangerine midtones. Sweep crane shots at 24fps. CHARACTER LOCK: orange tabby cat, bright emerald green eyes, soft cream chest, vibrant red woolen scarf, identical physical proportions, rig-consistent silhouette. SOUND LOCK: steady heavy rainfall on cobblestones, low warm electrical hum from lantern, melancholy solo cello melody, zero speech. Workflow: SDXL + ControlNet depth, Juggernaut XL v9, 1024x1024, seed 99999, steps 40, CFG 6.5, negative: plastic skin, 3D render, bad anatomy, overexposed. Prompt: [Scene], masterwork painting, raytraced."""

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, "entry.txt")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(formula)

if __name__ == "__main__":
    main()
