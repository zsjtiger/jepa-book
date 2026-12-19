#!/usr/bin/env python3
"""Convert all 18 source markdown files into chapters/*.qmd with embedded SVG/PNG figures."""

import os
import re

SRC_DIR = "/Users/routine/.gemini/antigravity/scratch/jepa_full_book/source_md"
DST_DIR = "/Users/routine/.gemini/antigravity/scratch/jepa_full_book/chapters"
os.makedirs(DST_DIR, exist_ok=True)

# Mapping from source markdown filename -> (output qmd name, list of (fig_num, title, stem), strip_first_h1_part)
FILE_MAP = [
    ("00_前言.md", "00_preface.qmd", [
        ("图 0-1", "全书结构脉络与学习路线图", "fig0_1_book_roadmap"),
    ], False),
    ("01_第1章_为什么要在像素之外预测.md", "ch01.qmd", [
        ("图 1-1", "高维像素环境空间与自然语义流形的投影对比", "fig1_1_manifold_projection"),
        ("图 1-2", "像素重建模型与表征预测模型 (JEPA) 的梯度回传对比", "fig1_2_gradient_dilution"),
        ("图 1-3", "信息论维恩图：输入 H(x)、目标 H(y) 与表征 z 的信息覆盖关系", "fig1_3_information_venn"),
        ("图 1-4", "不同建模范式在“干扰不变性”与“结构等变性”二维平面上的位置", "fig1_4_invariance_equivariance"),
        ("图 1-5", "自监督学习四代范式的演进脉络", "fig1_5_ssl_evolution"),
    ], True),
    ("02_第2章_能量模型与预测的统一视角.md", "ch02.qmd", [
        ("图 2-1", "固定上下文 x 下能量地形 Eθ(x, y) 的一维剖面", "fig2_1_energy_landscape"),
        ("图 2-2", "对比式能量塑形与正则化/架构式能量塑形的几何对照", "fig2_2_energy_shaping"),
        ("图 2-3", "潜变量 JEPA（Latent-Variable JEPA）完整信息流与容量约束", "fig2_3_latent_jepa"),
    ], False),
    ("03_第3章_数学基础与符号体系.md", "ch03.qmd", [
        ("图 3-1", "熵、条件熵与互信息的几何关系", "fig3_1_info_venn"),
        ("图 3-2", "四种典型协方差特征值谱形态与有效秩对比", "fig3_2_erank_spectra"),
        ("图 3-3", "对称梯度流与停止梯度半梯度流计算图对比", "fig3_3_stopgrad_graph"),
    ], False),
    ("04_第4章_联合嵌入架构.md", "ch04.qmd", [
        ("图 4-1", "联合嵌入预测架构（JEPA）数据流与参数耦合全景图", "fig4_1_jepa_overview"),
        ("图 4-2", "L2、L1 与平滑 L1 (β = 1.0) 的梯度幅值对比", "fig4_2_loss_gradients"),
        ("图 4-3", "单步训练迭代中的前向、反向与 EMA 同步时序", "fig4_3_ema_step_timeline"),
        ("图 4-4", "MoCo、BYOL、DINO 与 JEPA 四代动量编码器架构对比", "fig4_4_momentum_evolution"),
    ], True),
    ("05_第5章_避免表征坍塌.md", "ch05.qmd", [
        ("图 5-1", "防坍塌机制在优化地形中建立的势垒", "fig5_1_collapse_barrier"),
        ("图 5-2", "表征空间的三种典型几何状态（三维示意投影）", "fig5_2_geometry_states"),
        ("图 5-3", "对比方法（行推开）与非对比特征正则（列去相关）的矩阵对照", "fig5_3_row_vs_col"),
        ("图 5-4", "DirectPred 隐式动力学与可预测性相变分岔", "fig5_4_directpred_dynamics"),
    ], False),
    ("06_第6章_掩码预测策略.md", "ch06.qmd", [
        ("图 6-1", "I-JEPA 多块空间掩码（14×14 图块网格）示意", "fig6_1_multiblock_grid"),
        ("图 6-2", "Mini-batch 零填充掩码对齐流水线", "fig6_2_batch_mask_pipeline"),
        ("图 6-3", "三维时空管块掩码（Tube Masking）几何示意", "fig6_3_tube_masking"),
        ("图 6-4", "掩码比例 p 对下游语义质量与模型规模最优点的倒 U 型影响", "fig6_4_mask_ratio_scaling"),
        ("图 6-5", "图像与视频掩码预测的黄金相区对照", "fig6_5_mask_phase_diagram"),
    ], False),
    ("07_第7章_JEPA与Transformer.md", "ch07.qmd", [
        ("图 7-1", "三种 Transformer 注意力掩码结构对比", "fig7_1_attention_patterns"),
        ("图 7-2", "窄瓶颈预测器的张量形状与维度变换数据流", "fig7_2_predictor_tensor_flow"),
        ("图 7-3", "MAE、BEiT 与 I/V-JEPA 三大掩码范式全景对照", "fig7_3_mae_beit_jepa"),
    ], False),
    ("08_第8章_I-JEPA：图像中的表征预测.md", "ch08.qmd", [
        ("图 8-1", "I-JEPA 完整架构与 M = 4 并行目标预测流程", "fig8_1_ijepa_arch"),
        ("图 8-2", "局部切片目标与全图语境化目标的机制对比", "fig8_2_contextual_target"),
        ("图 8-3", "冻结线性探测准确率随 Transformer 层深的变化趋势", "fig8_3_layer_probe_curve"),
        ("图 8-4", "主流自监督范式达到同等强语义表征的相对 GPU 算力开销", "fig8_4_compute_comparison"),
    ], True),
    ("09_第9章_V-JEPA：视频中的时序理解.md", "ch09.qmd", [
        ("图 9-1", "V-JEPA 三维时空管块（Tubelet）投影与序列展平", "fig9_1_vjepa_tubelet"),
        ("图 9-2", "V-JEPA 贯穿全部时间步的时空柱状掩码", "fig9_2_vjepa_spacetime_mask"),
        ("图 9-3", "外观—运动能力光谱对照（冻结骨干 + 注意力探针）", "fig9_3_appearance_motion_spectrum"),
    ], False),
    ("10_第10章_更大规模的视频世界模型.md", "ch10.qmd", [
        ("图 10-1", "大规模视频语料库策展四阶段流水线", "fig10_1_video_curation_pipeline"),
        ("图 10-2", "大规模视频世界模型的分布式训练系统栈", "fig10_2_distributed_training_stack"),
        ("图 10-3", "冻结视频编码器（ViT-g >1B）的五大通用下游能力", "fig10_3_vjepa2_downstream"),
        ("图 10-4", "隐空间惊奇度与物理直觉违背检测（VoE）", "fig10_4_surprise_voe"),
    ], False),
    ("11_第11章_规划与控制.md", "ch11.qmd", [
        ("图 11-1", "基于 JEPA 世界模型的潜空间滚动时域规划闭环（MPC）", "fig11_1_latent_mpc_loop"),
        ("图 11-2", "动作条件预测器的多模态令牌排布与块因果掩码", "fig11_2_ac_predictor_tokens"),
        ("图 11-3", "教师强制与多步自回归滚动双分支训练目标", "fig11_3_tf_vs_rollout"),
    ], True),
    ("12_第12章_JEPA与通用智能.md", "ch12.qmd", [
        ("图 12-1", "自主机器智能的六模块认知架构全景图", "fig12_1_lecun_cognitive_arch"),
        ("图 12-2", "物理/像素模拟器与表征世界模型（JEPA）对比", "fig12_2_sim_vs_jepa_wm"),
        ("图 12-3", "JEPA 与大语言模型（LLM）的三条核心融合路径", "fig12_3_jepa_llm_fusion"),
        ("图 12-4", "分层时间抽象世界模型（H-JEPA）架构", "fig12_4_hierarchical_jepa"),
    ], False),
    ("13_第13章_未来的应用.md", "ch13.qmd", [
        ("图 13-1", "多模态时空 JEPA 自动驾驶规划流水线", "fig13_1_autonomous_driving"),
        ("图 13-2", "面向长程柔性操作的具身机器人分层架构", "fig13_2_embodied_agent"),
    ], False),
    ("14_后记.md", "14_afterword.qmd", [], False),
    ("15_附录A_符号表.md", "appA.qmd", [], False),
    ("16_附录B_核心代码实现示例.md", "appB.qmd", [], False),
    ("17_附录C_延伸阅读与开源资源.md", "appC.qmd", [], False),
]

CODE_BLOCK_RE = re.compile(r"```([^\n]*)\n(.*?)```", re.S)


def is_diagram_block(lang: str, body: str) -> bool:
    lg = lang.strip().lower()
    if lg in ("python", "py", "bash", "sh", "yaml", "json", "c", "cpp", "bibtex"):
        return False
    if lg in ("text", "plaintext") and not any(ch in body for ch in "┌┐└┘│─┬┴├┤┼▼▲►◄→←╭╮╯╰═║"):
        return False
    return any(ch in body for ch in "┌┐└┘│─┬┴├┤┼▼▲►◄→←╭╮╯╰═║") or lg == ""


def convert_all() -> None:
    for src_name, dst_name, figs, strip_part in FILE_MAP:
        src_path = os.path.join(SRC_DIR, src_name)
        with open(src_path, "r", encoding="utf-8") as f:
            text = f.read()

        if strip_part:
            text = re.sub(r"^#\s*(第一部分|第二部分|第三部分|第四部分)[^\n]*\n+", "", text, count=1)

        # Clean double-escaped markdown bold markers if any (e.g. \*\*)
        text = text.replace(r"\*\*", "**")

        # Mark unnumbered headings for preface/afterword
        if dst_name in ("00_preface.qmd", "14_afterword.qmd"):
            text = re.sub(r"^(#\s+[^\n]+)$", r"\1 {.unnumbered}", text, count=1)

        fig_idx = 0

        def repl(match: re.Match) -> str:
            nonlocal fig_idx
            lang, body = match.group(1), match.group(2)
            if is_diagram_block(lang, body) and fig_idx < len(figs):
                fnum, ftitle, stem = figs[fig_idx]
                fig_idx += 1
                return (
                    f"![{fnum} {ftitle}](../figures/{stem}.png){{width=100%}}\n\n"
                    f"::: {{.content-visible when-format=\"html\"}}\n"
                    f"*[查看 / 下载可编辑 SVG 源文件：{stem}.svg](../figures/{stem}.svg)*\n"
                    f":::"
                )
            return match.group(0)

        converted = CODE_BLOCK_RE.sub(repl, text)
        assert fig_idx == len(figs), f"Mismatch in {src_name}: replaced {fig_idx}, expected {len(figs)}"

        dst_path = os.path.join(DST_DIR, dst_name)
        with open(dst_path, "w", encoding="utf-8") as f:
            f.write(converted)
        print(f"[OK] {dst_name:18s} ({fig_idx} figures embedded)")


if __name__ == "__main__":
    convert_all()
