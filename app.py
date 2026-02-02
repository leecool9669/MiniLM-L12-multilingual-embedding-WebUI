# -*- coding: utf-8 -*-
"""paraphrase-multilingual-MiniLM-L12-v2 句子相似度 WebUI 演示（不加载真实模型权重）。"""
from __future__ import annotations

import gradio as gr


def fake_load_model():
    """模拟加载模型，实际不下载权重，仅用于界面演示。"""
    return "模型状态：paraphrase-multilingual-MiniLM-L12-v2 已就绪（演示模式，未加载真实权重）"


def fake_similarity(sent1: str, sent2: str) -> str:
    """模拟两句话的相似度计算并返回可视化描述。"""
    if not (sent1 or "").strip() or not (sent2 or "").strip():
        return "请输入两段文本以计算语义相似度。"
    lines = [
        "[演示] 已对两段文本进行相似度计算（未加载真实模型）。",
        f"句子 A：{sent1[:80]}{'...' if len(sent1) > 80 else ''}",
        f"句子 B：{sent2[:80]}{'...' if len(sent2) > 80 else ''}",
        "",
        "相似度得分（占位）：0.85",
        "说明：加载真实 paraphrase-multilingual-MiniLM-L12-v2 后，将在此显示 384 维向量相似度及可视化结果。",
    ]
    return "\n".join(lines)


def fake_embed(sentences: str) -> str:
    """模拟多句编码为 384 维向量的结果描述。"""
    if not (sentences or "").strip():
        return "请输入若干句子（每行一句），将编码为 384 维向量。"
    count = len([s for s in sentences.strip().split("\n") if s.strip()])
    return (
        f"[演示] 已将 {count} 句编码为 384 维稠密向量（未加载真实模型）。\n"
        "加载真实模型后，可在此展示向量维度与聚类、检索等可视化结果。"
    )


def build_ui():
    with gr.Blocks(title="paraphrase-multilingual-MiniLM-L12-v2 WebUI") as demo:
        gr.Markdown("## paraphrase-multilingual-MiniLM-L12-v2 · 多语言句子相似度 WebUI 演示")
        gr.Markdown(
            "本界面以交互方式展示多语言复述 MiniLM-L12 句子嵌入模型的典型使用流程，"
            "包括模型加载状态与句子相似度、向量编码结果展示。"
        )

        with gr.Row():
            load_btn = gr.Button("加载模型（演示）", variant="primary")
            status_box = gr.Textbox(label="模型状态", value="尚未加载", interactive=False)
        load_btn.click(fn=fake_load_model, outputs=status_box)

        with gr.Tabs():
            with gr.Tab("句子相似度"):
                gr.Markdown("在下方输入两段文本，模型将计算其语义相似度并可视化。")
                s1 = gr.Textbox(label="句子 A", placeholder="例如：这是一段中文示例。", lines=2)
                s2 = gr.Textbox(label="句子 B", placeholder="例如：这是另一段中文示例。", lines=2)
                sim_out = gr.Textbox(label="相似度结果说明", lines=8, interactive=False)
                sim_btn = gr.Button("计算相似度（演示）")
                sim_btn.click(fn=fake_similarity, inputs=[s1, s2], outputs=sim_out)

            with gr.Tab("批量编码"):
                gr.Markdown("输入多句（每行一句），将编码为 384 维稠密向量。")
                batch_in = gr.Textbox(
                    label="输入句子（每行一句）",
                    placeholder="第一句\n第二句\n第三句",
                    lines=5,
                )
                embed_out = gr.Textbox(label="编码结果说明", lines=6, interactive=False)
                embed_btn = gr.Button("编码（演示）")
                embed_btn.click(fn=fake_embed, inputs=batch_in, outputs=embed_out)

        gr.Markdown(
            "---\n*说明：当前为轻量级演示界面，未实际下载与加载 paraphrase-multilingual-MiniLM-L12-v2 模型参数。*"
        )

    return demo


def main():
    app = build_ui()
    app.launch(server_name="127.0.0.1", server_port=7862, share=False)


if __name__ == "__main__":
    main()
