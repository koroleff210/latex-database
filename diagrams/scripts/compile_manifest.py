from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEMPLATES_DIR = ROOT / "templates"
OUTPUT_DIR = ROOT / "output"
BUILD_DIR = OUTPUT_DIR / "_build"
ASSET_EXPORT_DIR = ROOT.parent / "assets" / "images" / "manual" / "diagrams"

TEX_WRAPPER_TEMPLATES = {
    "tikz": "standalone-diagram.tex",
    "pgfplots": "standalone-graph.tex",
}

DIRECT_WRAP_TEMPLATES = {
    "cpFieldDotRegion",
    "cpFieldCrossRegion",
    "cpFieldMarkerRegion",
    "cpBlock",
    "cpMass",
    "cpPulley",
    "cpStringSegment",
    "cpSpring",
    "cpIncline",
    "cpForceArrow",
    "cpGroundLine",
    "cpPointMass",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Compile a diagram manifest into PDF output.")
    parser.add_argument("--manifest", required=True, help="Path to the manifest JSON file.")
    parser.add_argument("--copy-to-assets", action="store_true", help="Force-copy the compiled PDF into assets/images/manual/diagrams.")
    return parser.parse_args()


def find_latex_engine() -> str | None:
    for name in ("pdflatex", "lualatex", "tectonic"):
        path = shutil.which(name)
        if path:
            return path
    return None


def manifest_to_keyvals(parameters: dict) -> str:
    parts: list[str] = []
    for key, value in parameters.items():
        if isinstance(value, bool):
            rendered = "true" if value else "false"
        elif isinstance(value, (int, float)):
            rendered = str(value)
        else:
            rendered = "{" + str(value) + "}"
        parts.append(f"{key}={rendered}")
    return ", ".join(parts)


def build_macro_call(template: str, parameters: dict) -> str:
    keyvals = manifest_to_keyvals(parameters)
    if template in DIRECT_WRAP_TEMPLATES:
        return "\\begin{tikzpicture}\n  \\" + template + "[" + keyvals + "]\n\\end{tikzpicture}\n"
    return "\\" + template + "[" + keyvals + "]\n"


def render_tex(engine: str, tex_path: Path, build_dir: Path) -> None:
    if Path(engine).name.lower() == "tectonic":
        subprocess.run([engine, str(tex_path)], cwd=build_dir, check=True)
        return

    subprocess.run(
        [engine, "-interaction=nonstopmode", "-halt-on-error", f"-output-directory={build_dir}", str(tex_path)],
        cwd=ROOT,
        check=True,
    )


def main() -> None:
    args = parse_args()
    manifest_path = Path(args.manifest).resolve()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    engine_key = manifest.get("engine", "tikz")
    template_name = TEX_WRAPPER_TEMPLATES.get(engine_key)
    if not template_name:
        raise SystemExit(f"Unsupported engine: {engine_key}")

    wrapper_path = TEMPLATES_DIR / template_name
    wrapper = wrapper_path.read_text(encoding="utf-8")
    macro_call = build_macro_call(manifest["template"], manifest.get("parameters", {}))

    basename = manifest.get("export", {}).get("basename", manifest_path.stem)
    family = manifest.get("family", "misc")
    build_dir = BUILD_DIR / family
    pdf_dir = OUTPUT_DIR / "pdf" / "manifests" / family
    build_dir.mkdir(parents=True, exist_ok=True)
    pdf_dir.mkdir(parents=True, exist_ok=True)

    lib_path = "../../../lib/"
    tex_source = wrapper.replace("{{CP_CONTENT}}", macro_call).replace("{{CP_LIB_PATH}}", lib_path)

    tex_path = build_dir / f"{basename}.tex"
    tex_path.write_text(tex_source, encoding="utf-8")

    latex_engine = find_latex_engine()
    output = {
        "manifest": str(manifest_path),
        "generated_tex": str(tex_path),
        "pdf": str(pdf_dir / f"{basename}.pdf"),
        "compiled": False,
    }

    if latex_engine:
        render_tex(latex_engine, tex_path, build_dir)
        built_pdf = build_dir / f"{basename}.pdf"
        if built_pdf.exists():
            shutil.copy2(built_pdf, pdf_dir / built_pdf.name)
            output["compiled"] = True

    copy_requested = args.copy_to_assets or manifest.get("export", {}).get("copy_to_assets", False)
    if copy_requested and output["compiled"]:
        target_dir = ASSET_EXPORT_DIR / family
        target_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(pdf_dir / f"{basename}.pdf", target_dir / f"{basename}.pdf")
        output["copied_asset_pdf"] = str(target_dir / f"{basename}.pdf")

    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
